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
Module for the Data Posture 360 Policies (``RiskAnalysis/Policy``).

The Policies (``/dataSecurity/policies``) lists the Risk Analysis policies with their
violation and resource counts and creates, edits and deletes them. The policy details
(``/dataSecurity/policy``) lists the resources a policy found violations on and, for one
resource, runs the policy's Solr query against
``dcube/dynamicfederated/3/<client id>/default?isDataSecurity=true``.

Functions:
    build_rule()                        - Build an atomic policy rule.
    build_rule_group()                  - Build a policy rule group.

Classes:
    DataPosturePolicy:
        Represents a single Risk Analysis policy. Details are loaded lazily.

        Methods:
            __init__()                  - Initialize a DataPosturePolicy.
            to_dict()                   - Get a copy of the policy details.
            refresh()                   - Reload the policy details.
            update()                    - Edit the policy.
            get_resources()             - Get the resources the policy found violations on.
            get_resource()              - Get one policy resource by name.
            search()                    - Run the policy's Solr query on a resource index.
            get_violation_summary()     - Get the violation filter counts of a resource.
            get_violations()            - Get limited portion of the violations of a resource.
            get_all_violations()        - Get every violation of a resource.

        Properties:
            policy_id                   - Get the policy id.
            policy_name                 - Get or set the policy name.
            description                 - Get or set the policy description.
            policy_type                 - Get the policy type.
            category                    - Get or set the policy category.
            severity                    - Get or set the policy severity.
            guidance                    - Get or set the policy guidance.
            policy_rule                 - Get or set the policy rule.
            solr_query                  - Get the Solr query the server built from the rule.
            structured_query            - Get the structured query of the policy.
            year_limit                  - Get the year limit of the policy.
            violations                  - Get the number of violations.
            resource_count              - Get the number of resources with violations.

    DataPosturePolicies:
        Manager class for the policies listed on the Data Posture 360 Policies.

        Methods:
            __init__()                  - Initialize the DataPosturePolicies manager.
            has_policy()                - Check if a policy exists.
            get_policy()                - Get a policy by name.
            get_policy_by_id()          - Get a policy by id.
            filter_policies()           - Get policies with optional filtering.
            add()                       - Create a policy.
            delete()                    - Delete a policy.
            refresh()                   - Refresh the policies cache by fetching latest data.
            __len__()                   - Get the number of policies.

        Properties:
            all_policies                - Get the list of all policies.
            summary                     - Get the total and filter counts of the Policies.
"""

import json
from typing import Any, Dict, List, Optional, TYPE_CHECKING

from .constants import (
    GUIDANCE,
    ITEMS,
    POLICY_CATEGORY,
    POLICY_DESCRIPTION,
    POLICY_ID,
    POLICY_LIST_ALL,
    POLICY_NAME,
    POLICY_RULE,
    POLICY_TYPE,
    POLICY_TYPE_COUNT,
    POLICY_VIOLATIONS_PAGE_SIZE,
    CATEGORY_COUNT,
    DATA_CATALOG_ENTITY_TYPE,
    DATA_CATALOG_ITEMS_PAGE_SIZE,
    RESOURCE_COUNT,
    RESOURCE_NAME,
    RULE_OPERATOR_AND,
    SEVERITY,
    SEVERITY_COUNT,
    SOLR_QUERY,
    STRUCTURED_QUERY,
    TOTAL_ITEM_COUNT,
    TOTAL_POLICY_COUNT,
    VIOLATIONS,
    WORKLOAD_TYPE,
    YEAR_LIMIT,
    PolicyResourceType,
    PolicyType,
)
from .utils import (
    get_response,
    normalize_facets,
    normalize_rule_group,
    parse_aggregation,
    parse_buckets,
    parse_policy_details,
    parse_policy_resource,
    parse_policy_row,
)
from ..exception import SDKException

if TYPE_CHECKING:
    from ..commcell import Commcell


_VIOLATION_FACET_FIELDS = ['OwnerName', 'entities_extracted', 'risk_category_ssv']
_VIOLATION_ITEM_FIELDS = [
    'FileExtension', 'DocumentType', 'entities_extracted', 'contentid', 'AccessTime',
    'AllowFullControlUsername', 'AllowModifyUsername', 'AllowWriteUsername', 'CreatedTime',
    'Department', 'FileName', 'ModifiedTime', 'OwnerName', 'Size', 'Url', 'risk_category_ssv',
]

# Facet fields and grid columns of the Policy details, per resource type.
_VIOLATION_PROFILES: Dict[PolicyResourceType, Dict[str, List[str]]] = {
    PolicyResourceType.NAS: {
        'facet_fields': _VIOLATION_FACET_FIELDS,
        'item_fields': _VIOLATION_ITEM_FIELDS,
    },
    PolicyResourceType.SHAREPOINT: {
        'facet_fields': _VIOLATION_FACET_FIELDS + ['OwnerID'],
        'item_fields': _VIOLATION_ITEM_FIELDS + ['SPObjectURL', 'OwnerID'],
    },
}

# ``policyList.<field>`` group by fields of the Policies filter counts.
_AGGREGATE_FIELDS = {
    CATEGORY_COUNT: 'policyList.category',
    SEVERITY_COUNT: 'policyList.severity',
    POLICY_TYPE_COUNT: 'policyList.type',
}


def build_rule(
    attribute: str,
    condition: str,
    value: Optional[Any] = None,
    from_value: Optional[Any] = None,
    to_value: Optional[Any] = None,
) -> Dict[str, Any]:
    """Build an atomic policy rule.

    Args:
        attribute: Item attribute, e.g. ``"Department"``, ``"AccessTime"``,
            ``"risk_category_ssv"`` or ``"entities_extracted"``.
        condition: Rule condition, e.g. ``"equalTo"``, ``"contains"`` or ``"between"``.
        value: Value to compare with. For ``between`` it defaults to ``from_value``,
            as sent by the Policies.
        from_value: Lower bound of a ``between`` rule (optional).
        to_value: Upper bound of a ``between`` rule (optional).

    Returns:
        The atomic rule dict.

    Raises:
        SDKException: If no value is given.

    Example:
        >>> build_rule('Department', 'contains', 'Finance')
        {'attribute': 'Department', 'condition': 'contains', 'value': 'Finance'}
        >>> build_rule('AccessTime', 'between', from_value='2026-11-01T20:49:02.927Z',
        ...            to_value='2026-11-05T20:49:15.398Z')
    """
    rule: Dict[str, Any] = {'attribute': attribute, 'condition': condition}
    if from_value is not None or to_value is not None:
        rule['from'] = from_value
        rule['to'] = to_value
        if value is None:
            value = from_value
    if value is None:
        raise SDKException('DataPosture', '102', f'A value is required for the [{attribute}] rule')
    rule['value'] = value
    return rule


def build_rule_group(
    logical_operator: str = RULE_OPERATOR_AND,
    rules: Optional[List[Dict[str, Any]]] = None,
    groups: Optional[List[Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """Build a policy rule group.

    Pass the outermost group as ``policy_rule`` to :meth:`DataPosturePolicies.add` or
    :meth:`DataPosturePolicy.update`.

    Args:
        logical_operator: ``"AND"`` or ``"OR"`` (default ``"AND"``).
        rules: Atomic rules built with :func:`build_rule` (optional).
        groups: Nested rule groups built with :func:`build_rule_group` (optional).

    Returns:
        The rule group dict.

    Example:
        >>> owners = build_rule_group('OR', [build_rule('AllowModifyUsername', 'contains', 'testuser1'),
        ...                                  build_rule('AllowModifyUsername', 'contains', 'testuser2')])
        >>> rule = build_rule_group('AND', [build_rule('Department', 'contains', 'Finance')], [owners])
    """
    return {
        'logicalOperator': logical_operator,
        'atomicRules': list(rules or []),
        'ruleComponents': list(groups or []),
    }


def _to_root_rule_group(policy_rule: Dict[str, Any]) -> Dict[str, Any]:
    """Return the normalized root rule group of a rule group or ``{"rootRuleGroup": ...}`` dict."""
    if not isinstance(policy_rule, dict) or not policy_rule:
        raise SDKException('DataPosture', '101', 'policy_rule must be a non-empty dict')
    return normalize_rule_group(policy_rule.get('rootRuleGroup', policy_rule))


def _violation_profile(workload_type: int) -> Dict[str, List[str]]:
    """Return the facet fields and grid columns of the Policy details for a resource type."""
    try:
        return _VIOLATION_PROFILES[PolicyResourceType(int(workload_type))]
    except (TypeError, ValueError, KeyError):
        raise SDKException(
            'DataPosture', '102',
            f'Policy violations of workload type [{workload_type}] are not supported; '
            f'supported types: {[member.name for member in _VIOLATION_PROFILES]}. Use search() instead'
        )


class DataPosturePolicy:
    """Represents a single Data Posture 360 (Risk Analysis) policy.

    The policy details are loaded on first use and cached until :meth:`refresh` or an edit.
    Enum values can be decoded with :mod:`cvpysdk.dataposture.constants`
    (``PolicyType``, ``PolicyCategory``, ``Severity``).
    """

    def __init__(self, commcell: 'Commcell', policy_id: int, policy_name: Optional[str] = None) -> None:
        """Initialize a DataPosturePolicy instance.

        Args:
            commcell: Commcell object used to make API requests.
            policy_id: Policy id.
            policy_name: Policy name (optional; read from the server when not given).

        Returns:
            None

        Example:
            >>> policy = DataPosturePolicy(commcell, 12, 'GDPR PHI')
        """
        self._commcell = commcell
        self._cvpysdk_object = commcell._cvpysdk_object
        self._services = commcell._services
        self._update_response_ = commcell._update_response_
        self._policy_id = int(policy_id)
        self._policy_name = policy_name
        self._details: Optional[Dict[str, Any]] = None

    def __repr__(self) -> str:
        """Get the string representation of the policy.

        Returns:
            String with the policy name and id.
        """
        return f'DataPosturePolicy(name={self._policy_name!r}, id={self._policy_id})'

    def to_dict(self) -> Dict[str, Any]:
        """Get a copy of the policy details.

        Returns:
            Dict keyed by the policy key constants in :mod:`cvpysdk.dataposture.constants`.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> policy.to_dict()["severity"]
            1
        """
        return parse_policy_details(self._raw_policy())

    def refresh(self) -> None:
        """Reload the policy details from ``RiskAnalysis/Policy/<id>``.

        Returns:
            None

        Raises:
            SDKException: If the API request fails, returns an error, or the policy does not exist.

        Example:
            >>> policy.refresh()
        """
        url = self._services['RISK_ANALYSIS_POLICY'] % self._policy_id
        response_json = get_response(self._cvpysdk_object, self._update_response_, url)
        policy = response_json.get('policy')
        if not policy:
            raise SDKException('DataPosture', '102', f'Risk Analysis policy [{self._policy_id}] not found')
        self._details = policy
        self._policy_name = (policy.get('policy') or {}).get('policyName', self._policy_name)

    def update(
        self,
        policy_name: Optional[str] = None,
        description: Optional[str] = None,
        category: Optional[int] = None,
        severity: Optional[int] = None,
        guidance: Optional[str] = None,
        policy_rule: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Edit the policy. Arguments left as None keep their current value.

        The current policy is reloaded first, then sent back with the changes the same way
        the Policies Edit dialog does.

        Args:
            policy_name: New policy name (optional).
            description: New description (optional).
            category: New ``PolicyCategory`` (optional).
            severity: New ``Severity`` (optional).
            guidance: New guidance text (optional).
            policy_rule: New rule group built with :func:`build_rule_group`, or a
                ``{"rootRuleGroup": ...}`` dict (optional).

        Returns:
            None

        Raises:
            SDKException: If an input is invalid, or the API request fails or returns an error.

        Example:
            >>> policy.update(severity=Severity.MODERATE)
            >>> policy.update(policy_rule=build_rule_group('AND', [build_rule('Department', 'contains', 'HR')]))
        """
        for argument in (policy_name, description, guidance):
            if argument is not None and not isinstance(argument, str):
                raise SDKException('DataPosture', '101')
        if policy_name is not None and not policy_name.strip():
            raise SDKException('DataPosture', '102', 'Policy name cannot be empty')

        self.refresh()
        current = parse_policy_details(self._details)
        root_rule_group = (
            _to_root_rule_group(policy_rule) if policy_rule is not None
            else normalize_rule_group((current[POLICY_RULE] or {}).get('rootRuleGroup'))
        )
        payload = {
            'policy': {
                'policy': {
                    'policyName': current[POLICY_NAME] if policy_name is None else policy_name,
                    'policyDescription': current[POLICY_DESCRIPTION] if description is None else description,
                },
                'type': current[POLICY_TYPE],
                'category': int(current[POLICY_CATEGORY] if category is None else category),
                'severity': int(current[SEVERITY] if severity is None else severity),
                'guidance': current[GUIDANCE] if guidance is None else guidance,
                'policyRule': {'rootRuleGroup': root_rule_group},
            }
        }
        url = self._services['RISK_ANALYSIS_POLICY'] % self._policy_id
        get_response(self._cvpysdk_object, self._update_response_, url, 'PUT', payload)
        self._details = None
        self._policy_name = payload['policy']['policy']['policyName']

    def get_resources(self) -> List[Dict[str, Any]]:
        """Get the resources the policy found violations on (Policy details grid).

        Returns:
            List of dicts with ``resource_id``, ``resource_name``, ``client_id``,
            ``workload_type``, ``risk_status``, ``risk_categories``, ``violations``
            and ``scanned_at``.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> for resource in policy.get_resources():
            ...     print(resource['resource_name'], resource['violations'])
        """
        url = self._services['RISK_ANALYSIS_POLICY_RESOURCES'] % self._policy_id
        response_json = get_response(self._cvpysdk_object, self._update_response_, url)
        return [parse_policy_resource(entry) for entry in response_json.get('resources') or []]

    def get_resource(self, resource_name: str, workload_type: Optional[int] = None) -> Dict[str, Any]:
        """Get one resource of :meth:`get_resources` by name.

        Args:
            resource_name: Resource name (case-insensitive).
            workload_type: Workload type, needed when the same name exists for more
                than one workload type (optional).

        Returns:
            The resource dict.

        Raises:
            SDKException: If the API request fails, no resource matches, or more than one matches.

        Example:
            >>> resource = policy.get_resource('CommVault_DP360_SP')
            >>> policy.get_violation_summary(resource['client_id'], resource['workload_type'])
        """
        matches = [
            resource for resource in self.get_resources()
            if resource[RESOURCE_NAME].lower() == resource_name.lower()
            and (workload_type is None or resource[WORKLOAD_TYPE] == int(workload_type))
        ]
        if not matches:
            raise SDKException(
                'DataPosture', '102', f'Policy [{self.policy_name}] has no violations on resource [{resource_name}]'
            )
        if len(matches) > 1:
            raise SDKException(
                'DataPosture', '102',
                f'{len(matches)} resources named [{resource_name}] found for policy [{self.policy_name}]; '
                f'pass workload_type'
            )
        return matches[0]

    def search(
        self,
        client_id: int,
        rows: int = 0,
        start: Optional[int] = None,
        fields: Optional[List[str]] = None,
        facet_fields: Optional[List[str]] = None,
        filter_queries: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        """Run the policy's Solr query on the index of one resource.

        Args:
            client_id: Client id of the resource (``client_id`` of :meth:`get_resources`).
            rows: Number of documents to return (default 0, facets only).
            start: Offset of the first document (optional).
            fields: Field list (``fl``) of the returned documents (optional).
            facet_fields: Fields to return terms facets (all buckets) for (optional).
            filter_queries: Extra ``fq`` clauses added after the policy query (optional).

        Returns:
            The raw Solr response JSON (``response``, ``facets``).

        Raises:
            SDKException: If the policy has no Solr query, or the API request fails or returns an error.

        Example:
            >>> response = policy.search(6224, rows=5, fields=['FileName', 'Size'])
            >>> response['response']['numFound']
            92
        """
        solr_query = self.solr_query
        if not solr_query:
            raise SDKException('DataPosture', '102', f'Policy [{self.policy_name}] has no Solr query')

        params: List[Dict[str, str]] = [
            {'key': 'wt', 'value': 'json'},
            {'key': 'defType', 'value': 'edismax'},
            {'key': 'useDCubeReq', 'value': 'true'},
            {'key': 'q', 'value': '*:*'},
            {'key': 'rows', 'value': str(int(rows))},
        ]
        if start is not None:
            params.append({'key': 'start', 'value': str(int(start))})
        if facet_fields:
            json_facet = {field: {'field': field, 'limit': -1, 'type': 'terms'} for field in facet_fields}
            params.append({'key': 'facet', 'value': 'true'})
            params.append({'key': 'shards.tolerant', 'value': 'true'})
            params.append({'key': 'json.facet', 'value': json.dumps(json_facet, separators=(',', ':'))})
        for field in fields or []:
            params.append({'key': 'fl', 'value': field})
        for filter_query in [solr_query] + list(filter_queries or []):
            params.append({'key': 'fq', 'value': filter_query})

        url = self._services['DATA_POSTURE_DATA_CATALOG_SEARCH'] % (DATA_CATALOG_ENTITY_TYPE, int(client_id))
        return get_response(self._cvpysdk_object, self._update_response_, url, 'POST', {'searchParams': params})

    def get_violation_summary(self, client_id: int, workload_type: int) -> Dict[str, Any]:
        """Get the violation filter counts of one resource (Policy details filters).

        Args:
            client_id: Client id of the resource (``client_id`` of :meth:`get_resources`).
            workload_type: Workload type of the resource, see ``PolicyResourceType``.

        Returns:
            Dict with ``total_item_count`` plus ``{value: item_count}`` dicts keyed by the
            Solr field names: ``OwnerName``, ``entities_extracted``, ``risk_category_ssv``
            and, for SharePoint, ``OwnerID``.

        Raises:
            SDKException: If the workload type is not supported, or the API request fails.

        Example:
            >>> summary = policy.get_violation_summary(6224, PolicyResourceType.SHAREPOINT)
            >>> summary['total_item_count'], summary['risk_category_ssv']['PHI']
            (92, 92)
        """
        facet_fields = _violation_profile(workload_type)['facet_fields']
        response_json = self.search(client_id, facet_fields=facet_fields)
        facets = normalize_facets(dict(response_json.get('facets') or {}))
        summary: Dict[str, Any] = {
            TOTAL_ITEM_COUNT: int((response_json.get('response') or {}).get('numFound', 0)),
        }
        for field in facet_fields:
            summary[field] = parse_buckets(facets.get(field))
        return summary

    def get_violations(
        self,
        client_id: int,
        workload_type: int,
        start: int = 0,
        rows: int = POLICY_VIOLATIONS_PAGE_SIZE,
    ) -> Dict[str, Any]:
        """Get limited portion of the violations of one resource.

        Args:
            client_id: Client id of the resource (``client_id`` of :meth:`get_resources`).
            workload_type: Workload type of the resource, see ``PolicyResourceType``.
            start: Offset of the first item (default 0).
            rows: Number of items to return (default 50).

        Returns:
            Dict with ``total_item_count`` and ``items`` (list of item dicts; fields the
            server has no value for are missing).

        Raises:
            SDKException: If the workload type is not supported, or the API request fails.

        Example:
            >>> page = policy.get_violations(5115, PolicyResourceType.NAS)
            >>> page['total_item_count'], page['items'][0]['FileName']
            (3, 'test_doc01.txt')
        """
        item_fields = _violation_profile(workload_type)['item_fields']
        response_json = self.search(client_id, rows=rows, start=start, fields=item_fields)
        response = response_json.get('response') or {}
        return {
            TOTAL_ITEM_COUNT: int(response.get('numFound', 0)),
            ITEMS: list(response.get('docs') or []),
        }

    def get_all_violations(
        self,
        client_id: int,
        workload_type: int,
        max_items: Optional[int] = None,
        page_size: int = DATA_CATALOG_ITEMS_PAGE_SIZE,
    ) -> List[Dict[str, Any]]:
        """Get every violation of one resource.

        Resources can hold millions of violations; pass ``max_items`` to bound the read.

        Args:
            client_id: Client id of the resource (``client_id`` of :meth:`get_resources`).
            workload_type: Workload type of the resource, see ``PolicyResourceType``.
            max_items: Stop after this many items (optional, default all).
            page_size: Items per request (default 1000).

        Returns:
            List of item dicts.

        Raises:
            SDKException: If the workload type is not supported, or the API request fails.

        Example:
            >>> items = policy.get_all_violations(6224, PolicyResourceType.SHAREPOINT, max_items=50)
        """
        items: List[Dict[str, Any]] = []
        start = 0
        while max_items is None or len(items) < max_items:
            rows = page_size if max_items is None else min(page_size, max_items - len(items))
            page = self.get_violations(client_id, workload_type, start=start, rows=rows)
            items.extend(page[ITEMS])
            start += len(page[ITEMS])
            if not page[ITEMS] or start >= page[TOTAL_ITEM_COUNT]:
                break
        return items

    @property
    def policy_id(self) -> int:
        """Get the policy id.

        Returns:
            The policy id
        """
        return self._policy_id

    @property
    def policy_name(self) -> str:
        """Get the policy name.

        Returns:
            The policy name
        """
        if self._policy_name is None:
            self._raw_policy()
        return self._policy_name

    @policy_name.setter
    def policy_name(self, value: str) -> None:
        """Rename the policy.

        Args:
            value: New policy name.
        """
        self.update(policy_name=value)

    @property
    def description(self) -> str:
        """Get the policy description.

        Returns:
            The policy description
        """
        return self.to_dict()[POLICY_DESCRIPTION]

    @description.setter
    def description(self, value: str) -> None:
        """Set the policy description.

        Args:
            value: New description.
        """
        self.update(description=value)

    @property
    def policy_type(self) -> Optional[int]:
        """Get the policy type.

        Returns:
            The ``PolicyType`` code
        """
        return self.to_dict()[POLICY_TYPE]

    @property
    def category(self) -> Optional[int]:
        """Get the policy category.

        Returns:
            The ``PolicyCategory`` code
        """
        return self.to_dict()[POLICY_CATEGORY]

    @category.setter
    def category(self, value: int) -> None:
        """Set the policy category.

        Args:
            value: New ``PolicyCategory``.
        """
        self.update(category=value)

    @property
    def severity(self) -> Optional[int]:
        """Get the policy severity.

        Returns:
            The ``Severity`` code
        """
        return self.to_dict()[SEVERITY]

    @severity.setter
    def severity(self, value: int) -> None:
        """Set the policy severity.

        Args:
            value: New ``Severity``.
        """
        self.update(severity=value)

    @property
    def guidance(self) -> str:
        """Get the policy guidance.

        Returns:
            The guidance text
        """
        return self.to_dict()[GUIDANCE]

    @guidance.setter
    def guidance(self, value: str) -> None:
        """Set the policy guidance.

        Args:
            value: New guidance text.
        """
        self.update(guidance=value)

    @property
    def policy_rule(self) -> Dict[str, Any]:
        """Get the policy rule as returned by the server.

        Returns:
            Dict ``{"rootRuleGroup": {...}}``
        """
        return self.to_dict()[POLICY_RULE]

    @policy_rule.setter
    def policy_rule(self, value: Dict[str, Any]) -> None:
        """Set the policy rule.

        Args:
            value: Rule group built with :func:`build_rule_group`, or a ``{"rootRuleGroup": ...}`` dict.
        """
        self.update(policy_rule=value)

    @property
    def solr_query(self) -> str:
        """Get the Solr query the server built from the policy rule.

        Returns:
            The Solr query used as the filter query of the violations search
        """
        return self.to_dict()[SOLR_QUERY]

    @property
    def structured_query(self) -> str:
        """Get the structured query of the policy.

        Returns:
            The structured query (may be empty)
        """
        return self.to_dict()[STRUCTURED_QUERY]

    @property
    def year_limit(self) -> Optional[int]:
        """Get the year limit of the policy.

        Returns:
            The year limit
        """
        return self.to_dict()[YEAR_LIMIT]

    @property
    def violations(self) -> int:
        """Get the number of violations.

        Returns:
            The number of violations of the policy
        """
        return self.to_dict()[VIOLATIONS]

    @property
    def resource_count(self) -> int:
        """Get the number of resources with violations.

        Returns:
            The number of resources
        """
        return self.to_dict()[RESOURCE_COUNT]

    def _raw_policy(self) -> Dict[str, Any]:
        """Return the cached ``policy`` block, loading it on first use."""
        if self._details is None:
            self.refresh()
        return self._details


class DataPosturePolicies:
    """Manager class for the policies listed on the Data Posture 360 Policies.

    The policy list and the filter counts are loaded lazily and cached until :meth:`refresh`
    is called (``add`` and ``delete`` refresh them).
    """

    def __init__(self, commcell: 'Commcell') -> None:
        """Initialize the DataPosturePolicies manager.

        Args:
            commcell: Commcell object used to make API requests.

        Returns:
            None

        Example:
            >>> from cvpysdk.commcell import Commcell
            >>> commcell = Commcell('webconsole_hostname', 'username', 'password')
            >>> policies = DataPosturePolicies(commcell)
        """
        self._commcell = commcell
        self._cvpysdk_object = commcell._cvpysdk_object
        self._services = commcell._services
        self._update_response_ = commcell._update_response_
        self._policies: List[Dict[str, Any]] = []
        self._summary: Dict[str, Any] = {}
        self._is_loaded = False

    def has_policy(self, policy_name: str) -> bool:
        """Check if a policy exists.

        Args:
            policy_name: Policy name (case-insensitive).

        Returns:
            True if the policy exists, False otherwise

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> policies.has_policy('GDPR PHI')
            True
        """
        return bool(self._find(policy_name))

    def get_policy(self, policy_name: str) -> DataPosturePolicy:
        """Get a policy by name.

        Args:
            policy_name: Policy name (case-insensitive).

        Returns:
            The matching DataPosturePolicy

        Raises:
            SDKException: If the API request fails, no policy matches, or more than one matches.

        Example:
            >>> policy = policies.get_policy('GDPR PHI')
            >>> print(policy.severity, policy.violations)
        """
        matches = self._find(policy_name)
        if not matches:
            raise SDKException('DataPosture', '102', f'Risk Analysis policy [{policy_name}] not found')
        if len(matches) > 1:
            raise SDKException(
                'DataPosture', '102',
                f'{len(matches)} Risk Analysis policies named [{policy_name}] found; use get_policy_by_id'
            )
        return DataPosturePolicy(self._commcell, matches[0][POLICY_ID], matches[0][POLICY_NAME])

    def get_policy_by_id(self, policy_id: int) -> DataPosturePolicy:
        """Get a policy by id, without loading the policy list.

        Args:
            policy_id: Policy id.

        Returns:
            The DataPosturePolicy (details are loaded on first use)

        Example:
            >>> policy = policies.get_policy_by_id(12)
            >>> policy.policy_name
            'GDPR PHI'
        """
        return DataPosturePolicy(self._commcell, policy_id)

    def filter_policies(
        self,
        policy_type: Optional[int] = None,
        category: Optional[int] = None,
        severity: Optional[int] = None,
        has_violations: Optional[bool] = None,
    ) -> List[Dict[str, Any]]:
        """Get policies with optional filtering.

        Args:
            policy_type: Filter by ``PolicyType`` (optional).
            category: Filter by ``PolicyCategory`` (optional).
            severity: Filter by ``Severity`` (optional).
            has_violations: Keep policies with (True) or without (False) violations (optional).

        Returns:
            List of policy dicts matching all given filters

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> custom = policies.filter_policies(policy_type=PolicyType.CUSTOM)
            >>> critical = policies.filter_policies(severity=Severity.CRITICAL)
        """
        filtered = []
        for policy in self.all_policies:
            if policy_type is not None and policy[POLICY_TYPE] != policy_type:
                continue
            if category is not None and policy[POLICY_CATEGORY] != category:
                continue
            if severity is not None and policy[SEVERITY] != severity:
                continue
            if has_violations is not None and bool(policy[VIOLATIONS]) != has_violations:
                continue
            filtered.append(policy)
        return filtered

    def add(
        self,
        policy_name: str,
        category: int,
        severity: int,
        policy_rule: Dict[str, Any],
        description: str = '',
        guidance: str = '',
    ) -> DataPosturePolicy:
        """Create a policy

        Args:
            policy_name: Name of the new policy.
            category: ``PolicyCategory`` of the policy.
            severity: ``Severity`` of the policy.
            policy_rule: Rule group built with :func:`build_rule_group`, or a
                ``{"rootRuleGroup": ...}`` dict.
            description: Policy description (optional).
            guidance: Remediation guidance (optional).

        Returns:
            The created DataPosturePolicy

        Raises:
            SDKException: If an input is invalid, the policy already exists, or the
                API request fails or returns an error.

        Example:
            >>> rule = build_rule_group('AND', [build_rule('Department', 'contains', 'Finance')])
            >>> policy = policies.add('Finance data', PolicyCategory.GOVERNANCE, Severity.CRITICAL, rule,
            ...                       description='Finance department items')
        """
        if not isinstance(policy_name, str) or not isinstance(description, str) or not isinstance(guidance, str):
            raise SDKException('DataPosture', '101')
        if not policy_name.strip():
            raise SDKException('DataPosture', '102', 'Policy name cannot be empty')
        if self.has_policy(policy_name):
            raise SDKException('DataPosture', '102', f'Risk Analysis policy [{policy_name}] already exists')

        payload = {
            'policy': {
                'policy': {'policyName': policy_name, 'policyDescription': description},
                'type': int(PolicyType.CUSTOM),
                'category': int(category),
                'severity': int(severity),
                'guidance': guidance,
                'policyRule': {'rootRuleGroup': _to_root_rule_group(policy_rule)},
            }
        }
        response_json = get_response(
            self._cvpysdk_object, self._update_response_, self._services['RISK_ANALYSIS_POLICY_ADD'], 'POST', payload
        )
        policy_id = (response_json.get('policy') or {}).get('policyId')
        if policy_id is None:
            raise SDKException('Response', '102', 'Policy id missing from the create policy response')
        self.refresh()
        return DataPosturePolicy(self._commcell, policy_id, policy_name)

    def delete(self, policy_name: str) -> None:
        """Delete a policy.

        Args:
            policy_name: Policy name (case-insensitive).

        Returns:
            None

        Raises:
            SDKException: If the policy does not exist, more than one matches, or the
                API request fails or returns an error.

        Example:
            >>> policies.delete('Finance data')
        """
        policy = self.get_policy(policy_name)
        url = self._services['RISK_ANALYSIS_POLICY'] % policy.policy_id
        get_response(self._cvpysdk_object, self._update_response_, url, 'DELETE')
        self.refresh()

    def refresh(self) -> None:
        """Refresh the policy list and filter counts by fetching latest data.

        Returns:
            None

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> policies.refresh()
        """
        url = self._services['RISK_ANALYSIS_POLICIES'] % POLICY_LIST_ALL
        response_json = get_response(self._cvpysdk_object, self._update_response_, url)
        policies = [parse_policy_row(row) for row in response_json.get('policyList') or []]

        summary: Dict[str, Any] = {
            TOTAL_POLICY_COUNT: int(response_json.get('RAPoliciesCount', len(policies))),
        }
        for key, group_by in _AGGREGATE_FIELDS.items():
            aggregate_url = self._services['RISK_ANALYSIS_POLICY_AGGREGATE'] % group_by
            summary[key] = parse_aggregation(
                get_response(self._cvpysdk_object, self._update_response_, aggregate_url)
            )

        self._policies = policies
        self._summary = summary
        self._is_loaded = True

    def __len__(self) -> int:
        """Get the number of policies.

        Returns:
            The number of policies
        """
        return len(self.all_policies)

    @property
    def all_policies(self) -> List[Dict[str, Any]]:
        """Get the list of all policies, in the server order.

        Returns:
            List of dicts with ``policy_id``, ``policy_name``, ``policy_type``, ``category``,
            ``severity``, ``violations`` and ``resource_count``.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> for policy in policies.all_policies:
            ...     print(policy['policy_name'], policy['violations'])
        """
        if not self._is_loaded:
            self.refresh()
        return [dict(policy) for policy in self._policies]

    @property
    def summary(self) -> Dict[str, Any]:
        """Get the total and filter counts of the Policies.

        Returns:
            Dict with ``total_policy_count`` and the ``{code: policy_count}`` dicts
            ``category_count``, ``severity_count`` and ``policy_type_count``.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> policies.summary['policy_type_count']
            {2: 6, 1: 14}
        """
        if not self._is_loaded:
            self.refresh()
        return {key: dict(value) if isinstance(value, dict) else value for key, value in self._summary.items()}

    def _find(self, policy_name: str) -> List[Dict[str, Any]]:
        """Return the cached policies whose name matches ``policy_name`` (case-insensitive)."""
        if not isinstance(policy_name, str):
            raise SDKException('DataPosture', '101')
        name = policy_name.lower()
        return [policy for policy in self.all_policies if policy[POLICY_NAME].lower() == name]
