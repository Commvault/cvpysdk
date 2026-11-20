# -*- coding: utf-8 -*-

# --------------------------------------------------------------------------
# Copyright Commvault Systems, Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
# --------------------------------------------------------------------------

"""
Response parsing helpers shared by the Data Posture 360 modules.

Functions:
    get_response()          - Issue a request and return the validated JSON response.
    to_int()                - Convert a value to int, or None when missing / not numeric.
    sum_by_key()            - Build ``{key: summed_count}`` from a list of dicts.
    name_values_to_dict()   - Convert a ``nameValues`` / ``*Filters`` list to ``{int: int}``.
    parse_filter_counts()   - Parse the filter counts of a ``DatasecurityGroup/Resources`` response.
    parse_data_summary()    - Parse duplicates, data age and data category counts of an entry.
    parse_resource_node()   - Parse a ``nodeList`` entry into a normalized resource dict.
    normalize_facets()      - Convert whole-number floats of a Solr ``facets`` block to int.
    parse_buckets()         - Convert Solr terms facet ``buckets`` to ``{value: count}``.
    parse_query_facets()    - Collect ``{prefix}<name>`` query facet counts as ``{name: count}``.
    parse_entity_details()  - Parse a ``RiskCategoriesEntities`` response into entity dicts.
    parse_aggregation()     - Parse a ``V4/<entity>/aggregate`` count response into ``{int: int}``.
    parse_policy_row()      - Parse a ``RiskAnalysis/Policy`` list row into a policy dict.
    parse_policy_details()  - Parse a ``RiskAnalysis/Policy/<id>`` policy into a policy dict.
    parse_policy_resource() - Parse a ``RiskAnalysis/Policy/<id>/Resources`` row into a resource dict.
    normalize_rule_group()  - Normalize a policy rule group the way the Policies page sends it.
"""

import copy
from typing import Any, Callable, Dict, List, Optional

from .constants import (
    CLIENT_ID,
    CLOUD_ACCOUNT_ID,
    CLOUD_CONNECTION_ID,
    DATA_SECURITY_GROUPS,
    DUPLICATE_FILES_COUNT,
    ENABLED,
    ENTITY_ID,
    ENTITY_KEY,
    ENTITY_NAME,
    ENTITY_TYPE,
    FILES_COUNT_BY_AGE,
    GUIDANCE,
    IS_CLOUD_RESOURCE,
    IS_SYSTEM_DEFINED,
    JOB_ID,
    LAST_SCAN_TIME,
    POLICY_CATEGORY,
    POLICY_DESCRIPTION,
    POLICY_ID,
    POLICY_NAME,
    POLICY_RULE,
    POLICY_TYPE,
    REGION,
    RESOURCE_COUNT,
    RESOURCE_ID,
    RESOURCE_NAME,
    RESOURCE_TYPE_COUNT,
    RISK_CATEGORIES,
    RISK_CATEGORY,
    RISK_CATEGORY_COUNT,
    RISK_SCORE,
    RISK_STATUS,
    RISK_STATUS_COUNT,
    RULE_CONDITION_EQUAL_TO,
    RULE_CONDITION_LEGACY_IS,
    RULE_OPERATOR_AND,
    SCAN_STATUS,
    SCAN_STATUS_COUNT,
    SCANNED_AT,
    SENSITIVITY_LEVEL,
    SEVERITY,
    SOLR_QUERY,
    STRUCTURED_QUERY,
    TOTAL_RESOURCE_COUNT,
    VIOLATIONS,
    WORKLOAD_TYPE,
    YEAR_LIMIT,
)
from ..exception import SDKException


def get_response(
    cvpysdk_object: Any,
    update_response: Callable[[str], str],
    url: str,
    method: str = 'GET',
    payload: Optional[Any] = None,
) -> Dict[str, Any]:
    """Issue a request and return the validated JSON response.

    Args:
        cvpysdk_object: ``commcell._cvpysdk_object`` used to make the request.
        update_response: ``commcell._update_response_`` used to format failures.
        url: Fully formatted API URL.
        method: HTTP method (default ``GET``).
        payload: Request body for ``POST`` requests (optional).

    Returns:
        The response JSON dict. An empty dict is valid (no data yet).

    Raises:
        SDKException: If the request fails, the response is not a JSON
            object, or the response carries a non-zero ``errorCode``.

    Example:
        >>> response_json = get_response(commcell._cvpysdk_object, commcell._update_response_, url)
        >>> response_json = get_response(cvpysdk_object, update_response, url, 'POST', {"searchParams": []})
    """
    flag, response = cvpysdk_object.make_request(method, url, payload)

    if flag:
        try:
            response_json = response.json()
        except ValueError:
            raise SDKException('Response', '102')
        if not isinstance(response_json, dict):
            raise SDKException('Response', '102')
        error_code = response_json.get('errorCode', 0)
        if error_code:
            raise SDKException(
                'Response', '102', response_json.get('errorMessage') or f'Error code: {error_code}'
            )
        return response_json
    raise SDKException('Response', '101', update_response(response.text))


def to_int(value: Any) -> Optional[int]:
    """Convert ``value`` to ``int``, returning ``None`` when it is missing or not numeric.

    Args:
        value: Raw value from the response (int or numeric string).

    Returns:
        The integer value, or ``None``.

    Example:
        >>> to_int("7"), to_int(None)
        (7, None)
    """
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def sum_by_key(items: Any, key_field: str, value_field: str) -> Dict[int, int]:
    """Build ``{int(item[key_field]): sum(int(item[value_field]))}`` from a list of dicts.

    The server can repeat a key (e.g. the same ``riskCategory`` twice for one
    resource); repeated keys are summed, matching the server-side region totals.

    Args:
        items: List of dicts from the response.
        key_field: Field holding the integer key.
        value_field: Field holding the integer count.

    Returns:
        Dict ``{key: total_count}``. Entries with a non-integer key or value are skipped.

    Example:
        >>> sum_by_key([{"riskCategory": 0, "count": 2}, {"riskCategory": 0, "count": 3}], "riskCategory", "count")
        {0: 5}
    """
    mapping: Dict[int, int] = {}
    for item in items or []:
        key = to_int(item.get(key_field))
        value = to_int(item.get(value_field, 0))
        if key is None or value is None:
            continue
        mapping[key] = mapping.get(key, 0) + value
    return mapping


def name_values_to_dict(name_values: Any) -> Dict[int, int]:
    """Convert a ``[{"name": "7", "value": "2"}, ...]`` list to ``{7: 2}``.

    Args:
        name_values: ``nameValues`` / ``*Filters`` list from the response.

    Returns:
        Dict ``{int(name): int(value)}``.

    Example:
        >>> name_values_to_dict([{"name": "7", "value": "2"}])
        {7: 2}
    """
    return sum_by_key(name_values, 'name', 'value')


def parse_filter_counts(response_json: Dict[str, Any]) -> Dict[str, Any]:
    """Parse the total and filter counts of a ``DatasecurityGroup/Resources`` response.

    Args:
        response_json: ``DatasecurityGroup/Resources`` response JSON.

    Returns:
        Dict with ``total_resource_count``, ``scan_status_count``, ``risk_status_count``,
        ``resource_type_count`` and ``risk_category_count``.

    Example:
        >>> counts = parse_filter_counts(response_json)
        >>> counts["total_resource_count"]
        45
    """
    return {
        TOTAL_RESOURCE_COUNT: int(response_json.get('totalClientCount', 0)),
        SCAN_STATUS_COUNT:    name_values_to_dict(response_json.get('scanStatusFilters')),
        RISK_STATUS_COUNT:    name_values_to_dict(response_json.get('riskStatusFilters')),
        RESOURCE_TYPE_COUNT:  name_values_to_dict(response_json.get('resourceTypeFilters')),
        RISK_CATEGORY_COUNT:  name_values_to_dict(response_json.get('riskCategoriesFilters')),
    }


def parse_data_summary(entry: Dict[str, Any]) -> Dict[str, Any]:
    """Extract duplicates, data age and data category counts from a resource or region entry.

    Args:
        entry: ``resourceDetails`` or region entry carrying ``dataSummary`` and ``riskCategories``.

    Returns:
        Dict with ``duplicate_files_count``, ``files_count_by_age`` and ``risk_category_count``.

    Example:
        >>> parse_data_summary({"dataSummary": {"duplicateFilesCount": 2}, "riskCategories": []})
        {'duplicate_files_count': 2, 'files_count_by_age': {}, 'risk_category_count': {}}
    """
    data_summary = entry.get('dataSummary') or {}
    return {
        DUPLICATE_FILES_COUNT: int(data_summary.get('duplicateFilesCount', 0)),
        FILES_COUNT_BY_AGE:    {
            age: int(count) for age, count in (data_summary.get('filesCountByAge') or {}).items()
        },
        RISK_CATEGORY_COUNT:   sum_by_key(entry.get('riskCategories'), 'riskCategory', 'count'),
    }


def parse_resource_node(node: Dict[str, Any]) -> Dict[str, Any]:
    """Parse a ``nodeList`` entry of ``RiskOverview`` / ``Resources`` into a normalized dict.

    Args:
        node: ``nodeList`` entry with ``resourceDetails`` and ``clientEntity``.

    Returns:
        Dict with ``resource_id``, ``resource_name``, ``client_id``, ``workload_type``,
        ``scan_status``, ``last_scan_time``, ``job_id``, ``risk_status``, ``risk_score``,
        ``duplicate_files_count``, ``files_count_by_age``, ``risk_category_count``,
        ``data_security_groups``, ``is_cloud_resource``, ``region``, ``cloud_account_id``
        and ``cloud_connection_id``. Fields the server omits are ``None``
        (``client_id``, ``job_id``, ``risk_status``, cloud fields) or ``0``.

    Example:
        >>> resource = parse_resource_node(response_json["nodeList"][0])
        >>> resource["resource_name"]
        'fsn03063c1us02'
    """
    details = node.get('resourceDetails') or {}
    resource = details.get('resource') or {}
    cloud_details = details.get('cloudResourceDetails') or {}
    return {
        RESOURCE_ID:          to_int(resource.get('resourceId')),
        RESOURCE_NAME:        resource.get('resourceName', ''),
        CLIENT_ID:            to_int((node.get('clientEntity') or {}).get('clientId')),
        WORKLOAD_TYPE:        to_int(details.get('workloadType')),
        SCAN_STATUS:          to_int(details.get('scanStatus')),
        LAST_SCAN_TIME:       int(details.get('lastScanTime', 0)),
        JOB_ID:               to_int(details.get('jobId')),
        RISK_STATUS:          to_int(details.get('riskStatus')),
        RISK_SCORE:           int(details.get('riskScore', 0)),
        **parse_data_summary(details),
        DATA_SECURITY_GROUPS: {
            int(group['clientGroupId']): group.get('clientGroupName', '')
            for group in details.get('dataSecurityGroups') or []
            if 'clientGroupId' in group
        },
        IS_CLOUD_RESOURCE:    bool(details.get('isCloudResource', False)),
        REGION:               cloud_details.get('assetRegion'),
        CLOUD_ACCOUNT_ID:     cloud_details.get('accountID'),
        CLOUD_CONNECTION_ID:  to_int(cloud_details.get('cloudConnectionID')),
    }


def normalize_facets(value: Any) -> Any:
    """Convert whole-number floats of a Solr ``facets`` block to ``int``, recursively.

    Solr returns ``sum()`` aggregations as floats (``930488223.0``).

    Args:
        value: Facet value (dict, list or scalar).

    Returns:
        A copy of ``value`` with whole-number floats replaced by ints.

    Example:
        >>> normalize_facets({"count": 2, "size": 10.0})
        {'count': 2, 'size': 10}
    """
    if isinstance(value, dict):
        return {key: normalize_facets(item) for key, item in value.items()}
    if isinstance(value, list):
        return [normalize_facets(item) for item in value]
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


def parse_buckets(facet: Any) -> Dict[str, int]:
    """Convert a Solr terms facet to ``{value: count}``, keeping the server order.

    Args:
        facet: Terms facet dict holding ``buckets`` (``[{"val": ..., "count": ...}]``).

    Returns:
        Dict ``{str(val): count}``. Empty when the facet is missing.

    Example:
        >>> parse_buckets({"buckets": [{"val": "PII", "count": 220}]})
        {'PII': 220}
    """
    return {
        str(bucket.get('val')): int(bucket.get('count', 0))
        for bucket in (facet or {}).get('buckets') or []
    }


def parse_query_facets(facets: Dict[str, Any], prefix: str, names: List[Any]) -> Dict[Any, int]:
    """Collect the counts of the ``{prefix}{name}`` query facets.

    Args:
        facets: Solr ``facets`` block.
        prefix: Facet name prefix, e.g. ``"date_"``.
        names: Facet name suffixes to collect, in the order to return them.

    Returns:
        Dict ``{name: count}``. A facet missing from the response counts as 0.

    Example:
        >>> parse_query_facets({"date_1 year+": {"count": 4}}, "date_", ["1 year+"])
        {'1 year+': 4}
    """
    return {
        name: int((facets.get(f'{prefix}{name}') or {}).get('count', 0))
        for name in names
    }


def parse_entity_details(response_json: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Parse a ``DatasecurityGroup/RiskCategoriesEntities`` response into entity dicts.

    Args:
        response_json: ``RiskCategoriesEntities`` response JSON.

    Returns:
        List of dicts with ``entity_id``, ``entity_key``, ``entity_name``, ``entity_type``,
        ``risk_category``, ``sensitivity_level``, ``enabled`` and ``is_system_defined``,
        in the server order (the order the Data Catalog page builds its queries in).

    Example:
        >>> entities = parse_entity_details(response_json)
        >>> entities[0]["entity_key"]
        'finance_tags'
    """
    entities = []
    for category in response_json.get('riskCategoryEntityInfo') or []:
        for entity in category.get('entityDetails') or []:
            entity_xml = entity.get('entityXML') or {}
            entities.append({
                ENTITY_ID:          to_int(entity.get('entityId')),
                ENTITY_KEY:         entity_xml.get('entityKey'),
                ENTITY_NAME:        entity.get('entityName', ''),
                ENTITY_TYPE:        to_int(entity.get('entityType')),
                RISK_CATEGORY:      to_int(category.get('riskCategory')),
                SENSITIVITY_LEVEL:  to_int(entity_xml.get('dsSensitivity')),
                ENABLED:            bool(entity.get('enabled', False)),
                IS_SYSTEM_DEFINED:  bool(entity_xml.get('isSystemDefinedEntity', False)),
            })
    return entities


def parse_aggregation(response_json: Dict[str, Any]) -> Dict[int, int]:
    """Parse a ``V4/<entity>/aggregate?groupBy=<field>&func=count`` response into ``{value: count}``.

    Args:
        response_json: Aggregate response JSON holding ``aggregation``.

    Returns:
        Dict ``{int(group by value): count}``. Repeated values are summed.

    Example:
        >>> parse_aggregation({"aggregation": [{"funcValue": "6", "groupByVals": [{"value": "2"}]}]})
        {2: 6}
    """
    counts: Dict[int, int] = {}
    for item in response_json.get('aggregation') or []:
        group_by_values = item.get('groupByVals') or []
        value = to_int(group_by_values[0].get('value')) if group_by_values else None
        count = to_int(item.get('funcValue'))
        if value is None or count is None:
            continue
        counts[value] = counts.get(value, 0) + count
    return counts


def parse_policy_row(row: Dict[str, Any]) -> Dict[str, Any]:
    """Parse a ``policyList`` entry of ``RiskAnalysis/Policy`` into a policy dict.

    Args:
        row: ``policyList`` entry (``policy``, ``type``, ``category``, ``severity``,
            ``violations``, ``resources``).

    Returns:
        Dict with ``policy_id``, ``policy_name``, ``policy_type``, ``category``,
        ``severity``, ``violations`` and ``resource_count``.

    Example:
        >>> parse_policy_row(row)["policy_name"]
        'GDPR PHI'
    """
    policy = row.get('policy') or {}
    return {
        POLICY_ID:          to_int(policy.get('policyId')),
        POLICY_NAME:        policy.get('policyName', ''),
        POLICY_TYPE:        to_int(row.get('type')),
        POLICY_CATEGORY:    to_int(row.get('category')),
        SEVERITY:           to_int(row.get('severity')),
        VIOLATIONS:         to_int(row.get('violations')) or 0,
        RESOURCE_COUNT:     to_int(row.get('resources')) or 0,
    }


def parse_policy_details(policy: Dict[str, Any]) -> Dict[str, Any]:
    """Parse the ``policy`` block of ``RiskAnalysis/Policy/<id>`` into a policy dict.

    Args:
        policy: ``policy`` block of the response.

    Returns:
        The :func:`parse_policy_row` keys plus ``description``, ``guidance``,
        ``policy_rule``, ``solr_query``, ``structured_query`` and ``year_limit``.

    Example:
        >>> details = parse_policy_details(response_json["policy"])
        >>> details["policy_rule"]["rootRuleGroup"]["logicalOperator"]
        'AND'
    """
    details = parse_policy_row(policy)
    details.update({
        POLICY_DESCRIPTION: (policy.get('policy') or {}).get('policyDescription', ''),
        GUIDANCE:           policy.get('guidance', ''),
        POLICY_RULE:        copy.deepcopy(policy.get('policyRule') or {}),
        SOLR_QUERY:         policy.get('solrQuery', ''),
        STRUCTURED_QUERY:   policy.get('structuredQuery', ''),
        YEAR_LIMIT:         to_int(policy.get('yearLimit')),
    })
    return details


def parse_policy_resource(entry: Dict[str, Any]) -> Dict[str, Any]:
    """Parse a ``resources`` entry of ``RiskAnalysis/Policy/<id>/Resources`` into a resource dict.

    Args:
        entry: ``resources`` entry (``scannedAt``, ``violations``, ``resource``).

    Returns:
        Dict with ``resource_id``, ``resource_name``, ``client_id``, ``workload_type``,
        ``risk_status``, ``risk_categories`` (unique, server order), ``violations``
        and ``scanned_at`` (epoch seconds).

    Example:
        >>> parse_policy_resource(entry)["client_id"]
        6224
    """
    resource = entry.get('resource') or {}
    resource_details = resource.get('resourceDetails') or {}
    risk_categories: List[int] = []
    for item in resource_details.get('riskCategories') or []:
        risk_category = to_int(item.get('riskCategory'))
        if risk_category is not None and risk_category not in risk_categories:
            risk_categories.append(risk_category)
    return {
        RESOURCE_ID:        to_int((resource_details.get('resource') or {}).get('resourceId')),
        RESOURCE_NAME:      (resource_details.get('resource') or {}).get('resourceName', ''),
        CLIENT_ID:          to_int((resource.get('clientEntity') or {}).get('clientId')),
        WORKLOAD_TYPE:      to_int(resource_details.get('workloadType')),
        RISK_STATUS:        to_int(resource_details.get('riskStatus')),
        RISK_CATEGORIES:    risk_categories,
        VIOLATIONS:         to_int(entry.get('violations')) or 0,
        SCANNED_AT:         to_int(entry.get('scannedAt')) or 0,
    }


def normalize_rule_group(group: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    """Normalize a policy rule group the way the Policies page sends it.

    Every group gets ``logicalOperator`` (default ``AND``), ``atomicRules`` and
    ``ruleComponents`` lists, and the legacy condition ``is`` returned for built-in
    policies becomes ``equalTo``. Other keys are kept unchanged.

    Args:
        group: Rule group (``rootRuleGroup`` or a ``ruleComponents`` entry).

    Returns:
        A normalized deep copy of ``group``.

    Example:
        >>> normalize_rule_group({"logicalOperator": "OR",
        ...                       "atomicRules": [{"attribute": "x", "condition": "is", "value": "y"}]})
        {'logicalOperator': 'OR', 'atomicRules': [{'attribute': 'x', 'condition': 'equalTo', 'value': 'y'}], 'ruleComponents': []}
    """
    normalized = copy.deepcopy(group or {})
    normalized['logicalOperator'] = normalized.get('logicalOperator') or RULE_OPERATOR_AND
    atomic_rules = []
    for rule in normalized.get('atomicRules') or []:
        if rule.get('condition') == RULE_CONDITION_LEGACY_IS:
            rule['condition'] = RULE_CONDITION_EQUAL_TO
        atomic_rules.append(rule)
    normalized['atomicRules'] = atomic_rules
    normalized['ruleComponents'] = [
        normalize_rule_group(component) for component in normalized.get('ruleComponents') or []
    ]
    return normalized
