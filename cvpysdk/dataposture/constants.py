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

"""Constants and Enums for Data Posture 360 module."""

from enum import IntEnum
from typing import Tuple


class ScanStatus(IntEnum):
    """Enumeration for Data Posture 360 resource scan status."""

    SCANNED = 7
    NOT_SCANNED = 9


class Severity(IntEnum):
    """Enumeration for resource risk severity and policy violation severity."""

    LOW = 1
    MODERATE = 2
    HIGH = 3
    CRITICAL = 4


class RiskCategory(IntEnum):
    """Enumeration for data (risk) categories shown on the Data categories tile."""

    PCI = 0
    PII = 1
    PHI = 2
    OPERATIONAL = 3
    PII_LINKABLE = 6
    SECRETS = 7


class PolicyCategory(IntEnum):
    """Enumeration for Risk Analysis policy categories."""

    ACCESS_CONTROL = 1
    GOVERNANCE = 2
    LIFECYCLE = 3
    OPTIMIZATION = 4
    PRIVACY_AND_COMPLIANCE = 5
    SECURITY = 6


class PolicyType(IntEnum):
    """Enumeration for Risk Analysis policy types (``policyList.type``).

    Built-in policies are type 1; policies created from the Policies page are type 2.
    Member names are inferred.
    """

    SYSTEM = 1
    CUSTOM = 2


class PolicyResourceType(IntEnum):
    """Resource (workload) types whose policy violations query is known.

    Values are the ``workloadType`` of the ``RiskAnalysis/Policy/<id>/Resources`` rows.
    ``NAS`` is inferred from the resource names.
    """

    NAS = 5001
    SHAREPOINT = 5007


class CatalogResourceType(IntEnum):
    """Resource (workload) types that have a Data Catalog page.

    Values are the ``resourceType`` of the Data Catalog page route
    (``/dataSecurity/dataCatalog?resourceId=<client id>&resourceType=<value>``)
    and the ``workloadType`` of the matching Resources page row.
    """

    SHAREPOINT = 5007
    ONEDRIVE = 8007
    TEAMS = 8036
    EXCHANGE = 12007
    FILE_SYSTEM = 12022


class SensitivityLevel(IntEnum):
    """Sensitivity levels of the Data Catalog sensitivity tile.

    The level of an entity is its ``dsSensitivity`` in ``DatasecurityGroup/RiskCategoriesEntities``.
    Level 1 holds the items without any extracted entity. Member names are inferred.
    """

    NONE = 1
    LOW = 2
    MEDIUM = 3
    HIGH = 4


# GUID of the built-in "Publicly Accessible Sensitive Data" policy used by the
# Exposed sensitive items tile.
EXPOSED_SENSITIVE_DATA_POLICY_GUID: str = "a82762fd-74cc-4df0-bd33-f08840b78efb"

# The Overview page requests a single resource row; only the filter counts are used.
RESOURCE_SUMMARY_LIMIT: int = 1

# Page size used by the Resources page grid.
RESOURCES_PAGE_SIZE: int = 200

# ``dcube/dynamicfederated/<entity type>/<entity id>`` entity type of a client.
DATA_CATALOG_ENTITY_TYPE: int = 3

# Page size used to read the items grid of the Data Catalog page.
DATA_CATALOG_ITEMS_PAGE_SIZE: int = 1000

# Number of buckets the Data Catalog page requests for its terms facets.
DATA_CATALOG_FACET_LIMIT: int = 10

# File extensions behind the Data Catalog file type facet (File System, OneDrive, SharePoint).
DOCUMENT_EXTENSIONS: Tuple[str, ...] = (
    'csv', 'doc', 'docx', 'dot', 'mpp', 'pdf', 'ppt', 'pptx', 'ps', 'rtf', 'txt', 'xls', 'xlsx',
    'xlsm', 'pptm', 'docm', 'pdax', 'xml', 'xhtml', 'xps', 'rpt', 'oxps',
)
MEDIA_EXTENSIONS: Tuple[str, ...] = (
    'avi', 'bmp', 'gif', 'jpeg', 'jpg', 'mid', 'mp3', 'mp4', 'mpeg', 'mpg', 'png', 'qt', 'wav',
    'wmv', 'mov',
)
ARCHIVE_EXTENSIONS: Tuple[str, ...] = (
    'arj', 'bz2', 'cab', 'cpio', 'gz', 'jar', 'rar', 'tar', 'tgz', 'Z', 'zip',
)

# ``limit`` of ``RiskAnalysis/Policy`` that returns every policy (sent by the Policies page).
POLICY_LIST_ALL: int = -1

# Page size of the violations grid on the Policy details page.
POLICY_VIOLATIONS_PAGE_SIZE: int = 50

# Policy rule group logical operators.
RULE_OPERATOR_AND: str = "AND"
RULE_OPERATOR_OR: str = "OR"

# Policy rule conditions sent by the Policies page. The server returns the legacy
# condition ``is`` for built-in policies; the page sends it back as ``equalTo``.
RULE_CONDITION_EQUAL_TO: str = "equalTo"
RULE_CONDITION_CONTAINS: str = "contains"
RULE_CONDITION_BETWEEN: str = "between"
RULE_CONDITION_LEGACY_IS: str = "is"

# ``TeamsItemType`` codes listed by the Teams item type facet. Code 4 is the UI's
# pseudo type for Teams folders (TeamsItemType 10 with DocumentType 4).
TEAMS_ITEM_TYPES: Tuple[int, ...] = (1, 4, 5, 6, 8, 10, 15, 20, 25, 30, 50, 55, 60)

# ---------------------------------------------------------------------------
# Response key constants (returned by DataPostureOverview methods)
# ---------------------------------------------------------------------------
TOTAL_VIOLATIONS: str = "total_violations"
"""Key for the total number of violations on the Risk score tile."""
OVERALL_RISK_SCORE: str = "overall_risk_score"
"""Key for the overall risk score (0 - 100)."""
SEVERITY_RESOURCE_COUNT: str = "severity_resource_count"
"""Key for the ``{severity: resource_count}`` mapping on the Risk score tile."""

TOP_POLICY_VIOLATIONS: str = "top_policy_violations"
"""Key for the list of policies shown on the Latest policy violations tile."""
SEVERITY_VIOLATIONS: str = "severity_violations"
"""Key for the ``{severity: {violations, resourcesCount}}`` mapping on the Violations by severity tile."""
DAILY_VIOLATION_SUMMARY: str = "daily_violation_summary"
"""Key for the current vs past violations and daily trend on the Violations over time tile."""

TOTAL_RESOURCE_COUNT: str = "total_resource_count"
"""Key for the total number of Data Posture 360 resources."""
RESOURCES: str = "resources"
"""Key for the per-resource risk overview entries."""
SCAN_STATUS_COUNT: str = "scan_status_count"
"""Key for the ``{scan_status: resource_count}`` mapping."""
RISK_STATUS_COUNT: str = "risk_status_count"
"""Key for the ``{risk_status: resource_count}`` mapping."""
RESOURCE_TYPE_COUNT: str = "resource_type_count"
"""Key for the ``{workload_type: resource_count}`` mapping."""
RISK_CATEGORY_COUNT: str = "risk_category_count"
"""Key for the ``{risk_category: count}`` mapping (resource count on filters, item count on risk overview)."""

# ---------------------------------------------------------------------------
# Risk overview entry key constants (By resources / By regions)
# ---------------------------------------------------------------------------
RESOURCE_ID: str = "resource_id"
RESOURCE_NAME: str = "resource_name"
CLIENT_ID: str = "client_id"
WORKLOAD_TYPE: str = "workload_type"
SCAN_STATUS: str = "scan_status"
LAST_SCAN_TIME: str = "last_scan_time"
JOB_ID: str = "job_id"
RISK_STATUS: str = "risk_status"
RISK_SCORE: str = "risk_score"
DUPLICATE_FILES_COUNT: str = "duplicate_files_count"
FILES_COUNT_BY_AGE: str = "files_count_by_age"
DATA_SECURITY_GROUPS: str = "data_security_groups"
"""Key for the ``{client_group_id: client_group_name}`` mapping of a resource."""
IS_CLOUD_RESOURCE: str = "is_cloud_resource"
REGION: str = "region"
"""Key for the cloud asset region of a resource (``None`` for non-cloud resources)."""
CLOUD_ACCOUNT_ID: str = "cloud_account_id"
CLOUD_CONNECTION_ID: str = "cloud_connection_id"
REGION_ID: str = "region_id"
REGION_NAME: str = "region_name"
RESOURCE_COUNT: str = "resource_count"
WORKLOAD_TYPES: str = "workload_types"

# ---------------------------------------------------------------------------
# Data Catalog key constants (returned by DataCatalogResource / DataPostureDataCatalog)
# ---------------------------------------------------------------------------
TOTAL_ITEM_COUNT: str = "total_item_count"
"""Key for the number of items of the resource (Solr ``numFound``)."""
ITEMS: str = "items"
"""Key for the list of item documents of the Data Catalog items grid."""
SITE_GUID: str = "site_guid"
ITEM_COUNT: str = "item_count"
SAMPLE_URL: str = "sample_url"
ENTITY_ID: str = "entity_id"
ENTITY_KEY: str = "entity_key"
ENTITY_NAME: str = "entity_name"
ENTITY_TYPE: str = "entity_type"
ENABLED: str = "enabled"
IS_SYSTEM_DEFINED: str = "is_system_defined"
SENSITIVITY_LEVEL: str = "sensitivity_level"
RISK_CATEGORY: str = "risk_category"

# ---------------------------------------------------------------------------
# Policy key constants (returned by DataPosturePolicy / DataPosturePolicies)
# ---------------------------------------------------------------------------
POLICY_ID: str = "policy_id"
POLICY_NAME: str = "policy_name"
POLICY_DESCRIPTION: str = "description"
POLICY_TYPE: str = "policy_type"
POLICY_CATEGORY: str = "category"
SEVERITY: str = "severity"
VIOLATIONS: str = "violations"
GUIDANCE: str = "guidance"
POLICY_RULE: str = "policy_rule"
"""Key for the policy rule (``{"rootRuleGroup": {...}}``) as returned by the server."""
SOLR_QUERY: str = "solr_query"
STRUCTURED_QUERY: str = "structured_query"
YEAR_LIMIT: str = "year_limit"
SCANNED_AT: str = "scanned_at"
RISK_CATEGORIES: str = "risk_categories"
"""Key for the list of ``RiskCategory`` codes of a policy resource (unique, server order)."""
TOTAL_POLICY_COUNT: str = "total_policy_count"
CATEGORY_COUNT: str = "category_count"
"""Key for the ``{policy_category: policy_count}`` mapping."""
SEVERITY_COUNT: str = "severity_count"
"""Key for the ``{severity: policy_count}`` mapping."""
POLICY_TYPE_COUNT: str = "policy_type_count"
"""Key for the ``{policy_type: policy_count}`` mapping."""
