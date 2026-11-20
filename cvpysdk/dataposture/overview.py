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
Module for Data Posture 360 overview API interactions.

Classes
-------
DataPostureOverview
    Thin wrapper around the Commvault Data Posture 360 REST APIs that back the
    Overview page tiles:

    * Scan coverage                 — ``DatasecurityGroup/Overview/ScanCoverage``
    * Risk score                    — ``DatasecurityGroup/Overview/RiskScore``
    * Data categories               — ``DatasecurityGroup/Overview/DataCategories``
    * Risk overview (By resources)  — ``DatasecurityGroup/Overview/RiskOverview``
    * Risk overview (By regions)    — ``DatasecurityGroup/Overview/RiskOverviewByRegion``
    * Violations over time,
      Violations by severity,
      Latest policy violations      — ``RiskAnalysis/Policy/Overview``
    * Exposed sensitive items       — ``RiskAnalysis/Policy/WorkloadViolations``
                                      and ``RiskAnalysis/Policy`` (by GUID)
    * Resource filter counts        — ``DatasecurityGroup/Resources``

Usage::

    from cvpysdk.dataposture.overview import DataPostureOverview

    overview = DataPostureOverview(commcell)

    # Scan coverage tile
    scan_coverage = overview.get_scan_coverage()

    # Risk score tile
    risk_score = overview.get_risk_score()

    # Violations over time / by severity / latest policy violations tiles
    policy_overview = overview.get_policy_overview()
"""

from typing import Any, Dict, List, TYPE_CHECKING
from urllib.parse import quote

from .constants import (
    DAILY_VIOLATION_SUMMARY,
    EXPOSED_SENSITIVE_DATA_POLICY_GUID,
    OVERALL_RISK_SCORE,
    REGION_ID,
    REGION_NAME,
    RESOURCE_COUNT,
    RESOURCE_SUMMARY_LIMIT,
    RESOURCES,
    RISK_SCORE,
    SEVERITY_RESOURCE_COUNT,
    SEVERITY_VIOLATIONS,
    TOP_POLICY_VIOLATIONS,
    TOTAL_RESOURCE_COUNT,
    TOTAL_VIOLATIONS,
    WORKLOAD_TYPES,
)
from .utils import (
    get_response,
    name_values_to_dict,
    parse_data_summary,
    parse_filter_counts,
    parse_resource_node,
    sum_by_key,
    to_int,
)
from ..exception import SDKException

if TYPE_CHECKING:
    from ..commcell import Commcell


class DataPostureOverview:
    """Wrapper around the Commvault Data Posture 360 overview REST APIs.

    Provides one method per Overview page tile. Enum values in the returned
    dicts can be decoded with the enums in :mod:`cvpysdk.dataposture.constants`
    (``ScanStatus``, ``Severity``, ``RiskCategory``, ``PolicyCategory``).

    This class is intentionally stateless between calls — each method issues
    a fresh API request so results always reflect the current server state.

    Parameters
    ----------
    commcell:
        A connected :class:`~cvpysdk.commcell.Commcell` (or tenant commcell)
        object used for all REST requests.

    Example::

        from cvpysdk.dataposture.overview import DataPostureOverview

        overview = DataPostureOverview(commcell)
        coverage = overview.get_scan_coverage()
        score    = overview.get_risk_score()
    """

    def __init__(self, commcell: 'Commcell') -> None:
        """Initialize the DataPostureOverview object.

        Args:
            commcell: Commcell object used to make API requests.

        Returns:
            None

        Example:
            >>> from cvpysdk.commcell import Commcell
            >>> commcell = Commcell('webconsole_hostname', 'username', 'password')
            >>> overview = DataPostureOverview(commcell)
        """
        self._commcell = commcell
        self._cvpysdk_object = commcell._cvpysdk_object
        self._services = commcell._services
        self._update_response_ = commcell._update_response_

    # ------------------------------------------------------------------
    # Public API methods
    # ------------------------------------------------------------------

    def get_scan_coverage(self) -> Dict[int, int]:
        """Fetch the Scan coverage tile data from ``DatasecurityGroup/Overview/ScanCoverage``.

        Returns:
            Dict ``{scan_status: resource_count}``. Decode keys with
            :class:`~cvpysdk.dataposture.constants.ScanStatus`.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example::

            coverage = overview.get_scan_coverage()
            scanned  = coverage.get(ScanStatus.SCANNED, 0)
        """
        response_json = self._get_response(self._services['DATA_POSTURE_SCAN_COVERAGE'])
        return name_values_to_dict(response_json.get('nameValues'))

    def get_risk_score(self) -> Dict[str, Any]:
        """Fetch the Risk score tile data from ``DatasecurityGroup/Overview/RiskScore``.

        Returns:
            Dict with the following keys:

            * ``"total_violations"``         — total number of violations
            * ``"overall_risk_score"``       — overall risk score (0 - 100)
            * ``"severity_resource_count"``  — ``{severity: resource_count}``

        Raises:
            SDKException: If the API request fails or returns an error.

        Example::

            risk_score = overview.get_risk_score()
            critical   = risk_score["severity_resource_count"].get(Severity.CRITICAL, 0)
        """
        response_json = self._get_response(self._services['DATA_POSTURE_RISK_SCORE'])
        return {
            TOTAL_VIOLATIONS:        int(response_json.get('totalViolations', 0)),
            OVERALL_RISK_SCORE:      int(response_json.get('overallRiskScore', 0)),
            SEVERITY_RESOURCE_COUNT: sum_by_key(
                response_json.get('severitySummary'), 'severity', 'resourcesCount'
            ),
        }

    def get_data_categories(self) -> Dict[int, int]:
        """Fetch the Data categories tile data from ``DatasecurityGroup/Overview/DataCategories``.

        Returns:
            Dict ``{risk_category: resource_count}``. Decode keys with
            :class:`~cvpysdk.dataposture.constants.RiskCategory`.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example::

            categories = overview.get_data_categories()
            pii_count  = categories.get(RiskCategory.PII, 0)
        """
        response_json = self._get_response(self._services['DATA_POSTURE_DATA_CATEGORIES'])
        return name_values_to_dict(response_json.get('nameValues'))

    def get_risk_overview_by_resource(self) -> Dict[str, Any]:
        """Fetch the Risk overview (By resources) tile data from ``DatasecurityGroup/Overview/RiskOverview``.

        Returns:
            Dict with the following keys:

            * ``"total_resource_count"``  — total number of resources
            * ``"resources"``             — top resources returned by the server (not all
              resources), each a dict as returned by
              :func:`~cvpysdk.dataposture.utils.parse_resource_node`
              (``resource_name``, ``workload_type``, ``scan_status``, ``risk_score``,
              ``risk_category_count``, ``data_security_groups``, ...).
              ``job_id`` / ``risk_status`` / ``client_id`` are ``None`` when not returned.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example::

            risk_overview = overview.get_risk_overview_by_resource()
            for resource in risk_overview["resources"]:
                print(resource["resource_name"], resource["risk_score"])
        """
        response_json = self._get_response(self._services['DATA_POSTURE_RISK_OVERVIEW'])
        return {
            TOTAL_RESOURCE_COUNT: int(response_json.get('totalClientCount', 0)),
            RESOURCES:            [parse_resource_node(node) for node in response_json.get('nodeList') or []],
        }

    def get_risk_overview_by_region(self) -> List[Dict[str, Any]]:
        """Fetch the Risk overview (By regions) tile data from ``DatasecurityGroup/Overview/RiskOverviewByRegion``.

        Returns:
            List of region dicts, each with ``region_id``, ``region_name``,
            ``resource_count``, ``risk_score``, ``workload_types``,
            ``duplicate_files_count``, ``files_count_by_age`` and
            ``risk_category_count``.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example::

            regions = overview.get_risk_overview_by_region()
            names   = [region["region_name"] for region in regions]
        """
        response_json = self._get_response(self._services['DATA_POSTURE_RISK_OVERVIEW_BY_REGION'])
        return [
            {
                REGION_ID:      int(region.get('regionId', 0)),
                REGION_NAME:    region.get('regionName', ''),
                RESOURCE_COUNT: int(region.get('resourceCount', 0)),
                RISK_SCORE:     int(region.get('riskScore', 0)),
                WORKLOAD_TYPES: [int(workload) for workload in region.get('workloadTypes') or []],
                **parse_data_summary(region),
            }
            for region in response_json.get('regionRiskOverviewList') or []
        ]

    def get_policy_overview(self) -> Dict[str, Any]:
        """Fetch policy violation data from ``RiskAnalysis/Policy/Overview``.

        Backs the Violations over time, Violations by severity and Latest
        policy violations tiles.

        Returns:
            Dict with the following keys:

            * ``"top_policy_violations"``    — list of policies with ``policyId``,
              ``policyName``, ``severity``, ``category``, ``violationCount``,
              ``lastWeekViolationCount``, ``violationChangePercentage``
            * ``"severity_violations"``      — ``{severity: {"violations": int, "resourcesCount": int}}``
            * ``"daily_violation_summary"``  — dict with ``currentViolations``,
              ``pastViolations``, ``changePercentage`` and ``dailyViolationTrends``

        Raises:
            SDKException: If the API request fails or returns an error.

        Example::

            policy_overview = overview.get_policy_overview()
            current = policy_overview["daily_violation_summary"].get("currentViolations", 0)
        """
        response_json = self._get_response(self._services['RISK_ANALYSIS_POLICY_OVERVIEW'])
        severity_violations: Dict[int, Dict[str, int]] = {}
        for item in response_json.get('severitySummary') or []:
            severity = to_int(item.get('severity'))
            if severity is None:
                continue
            entry = severity_violations.setdefault(severity, {'violations': 0, 'resourcesCount': 0})
            entry['violations'] += int(item.get('violations', 0))
            entry['resourcesCount'] += int(item.get('resourcesCount', 0))
        return {
            TOP_POLICY_VIOLATIONS:   response_json.get('topPolicyViolations') or [],
            SEVERITY_VIOLATIONS:     severity_violations,
            DAILY_VIOLATION_SUMMARY: response_json.get('dailyViolationSummary') or {},
        }

    def get_workload_violations(self) -> Dict[int, Dict[str, Any]]:
        """Fetch the Exposed sensitive items tile data from ``RiskAnalysis/Policy/WorkloadViolations``.

        Returns:
            Dict ``{workload_category: summary}`` where ``summary`` has
            ``currentWeekViolations``, ``lastWeekViolations``,
            ``changePercentage`` and ``dailyViolationTrends``.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example::

            workload_violations = overview.get_workload_violations()
            total = sum(item["currentWeekViolations"] for item in workload_violations.values())
        """
        response_json = self._get_response(self._services['RISK_ANALYSIS_WORKLOAD_VIOLATIONS'])
        return {
            int(item['workloadCategory']): item
            for item in response_json.get('workloadViolationSummary') or []
            if 'workloadCategory' in item
        }

    def get_policy_by_guid(self, guid: str = EXPOSED_SENSITIVE_DATA_POLICY_GUID) -> Dict[str, Any]:
        """Fetch a Risk Analysis policy's id and violation counts by its GUID.

        Args:
            guid: Policy GUID. Defaults to the built-in "Publicly Accessible
                Sensitive Data" policy used by the Exposed sensitive items tile.

        Returns:
            Dict with ``violations``, ``resources`` and ``policy`` (``policyId``).

        Raises:
            SDKException: If the API request fails, returns an error, or no
                policy matches the GUID.

        Example::

            policy    = overview.get_policy_by_guid()
            policy_id = policy["policy"]["policyId"]
        """
        url = self._services['RISK_ANALYSIS_POLICY_BY_GUID'] % quote(guid, safe='')
        response_json = self._get_response(url)
        policy_list = response_json.get('policyList') or []
        if not policy_list:
            raise SDKException('Response', '102', f'No Risk Analysis policy found with GUID [{guid}]')
        return policy_list[0]

    def get_resource_summary(self) -> Dict[str, Any]:
        """Fetch the resource filter counts from ``DatasecurityGroup/Resources``.

        Returns:
            Dict with the following keys:

            * ``"total_resource_count"``  — total number of resources
            * ``"scan_status_count"``     — ``{scan_status: resource_count}``
            * ``"risk_status_count"``     — ``{risk_status: resource_count}``
            * ``"resource_type_count"``   — ``{workload_type: resource_count}``
            * ``"risk_category_count"``   — ``{risk_category: resource_count}``

        Raises:
            SDKException: If the API request fails or returns an error.

        Example::

            summary = overview.get_resource_summary()
            print(summary["total_resource_count"])
        """
        response_json = self._get_response(self._services['DATA_POSTURE_RESOURCES'] % RESOURCE_SUMMARY_LIMIT)
        return parse_filter_counts(response_json)

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _get_response(self, url: str) -> Dict[str, Any]:
        """Issue a GET request and return the validated JSON response.

        Args:
            url: Fully formatted API URL.

        Returns:
            The response JSON dict.

        Raises:
            SDKException: If the request fails or the response is invalid.
        """
        return get_response(self._cvpysdk_object, self._update_response_, url)
