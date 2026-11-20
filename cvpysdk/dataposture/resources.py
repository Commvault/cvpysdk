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
Module for managing Data Posture 360 resources (``DatasecurityGroup/Resources``).

Classes:
    DataPostureResource:
        Represents a single Data Posture 360 resource row.

        Methods:
            __init__()              - Initialize a DataPostureResource from a parsed resource dict.
            to_dict()               - Get a copy of the parsed resource dict.

        Properties:
            resource_id             - Get the resource id.
            name                    - Get the resource name.
            client_id               - Get the client id (None for cloud resources).
            workload_type           - Get the workload (resource) type.
            scan_status             - Get the scan status.
            last_scan_time          - Get the last scan time (epoch seconds, 0 if never scanned).
            job_id                  - Get the last scan job id.
            risk_status             - Get the risk status.
            risk_score              - Get the risk score.
            duplicate_files_count   - Get the duplicate files count.
            files_count_by_age      - Get the files count by age bucket.
            risk_category_count     - Get the ``{risk_category: count}`` mapping.
            data_security_groups    - Get the ``{client_group_id: client_group_name}`` mapping.
            is_cloud_resource       - Check whether the resource is a cloud resource.
            region                  - Get the cloud asset region.
            cloud_account_id        - Get the cloud account id.
            cloud_connection_id     - Get the cloud connection id.

    DataPostureResources:
        Manager class for the resources listed on the Data Posture 360 Resources.

        Methods:
            __init__()              - Initialize the DataPostureResources manager.
            has_resource()          - Check if a resource exists.
            get_resource()          - Get a resource by name.
            filter_resources()      - Get resources with optional filtering.
            refresh()               - Refresh the resources cache by fetching latest data.
            __len__()               - Get the number of resources.

        Properties:
            all_resources           - Get the list of all resources.
            summary                 - Get the total and filter counts of the Resources.
"""

from typing import Any, Dict, List, Optional, TYPE_CHECKING

from .constants import (
    CLIENT_ID,
    CLOUD_ACCOUNT_ID,
    CLOUD_CONNECTION_ID,
    DATA_SECURITY_GROUPS,
    DUPLICATE_FILES_COUNT,
    FILES_COUNT_BY_AGE,
    IS_CLOUD_RESOURCE,
    JOB_ID,
    LAST_SCAN_TIME,
    REGION,
    RESOURCE_ID,
    RESOURCE_NAME,
    RESOURCES_PAGE_SIZE,
    RISK_CATEGORY_COUNT,
    RISK_SCORE,
    RISK_STATUS,
    SCAN_STATUS,
    TOTAL_RESOURCE_COUNT,
    WORKLOAD_TYPE,
)
from .utils import get_response, parse_filter_counts, parse_resource_node
from ..exception import SDKException

if TYPE_CHECKING:
    from ..commcell import Commcell


class DataPostureResource:
    """Represents a single Data Posture 360 resource.

    Enum values can be decoded with :mod:`cvpysdk.dataposture.constants`
    (``ScanStatus``, ``RiskCategory``).
    """

    def __init__(self, resource_details: Dict[str, Any]) -> None:
        """Initialize a DataPostureResource instance.

        Args:
            resource_details: Resource dict as returned by
                :func:`~cvpysdk.dataposture.utils.parse_resource_node`.

        Returns:
            None

        Example:
            >>> resource = DataPostureResource(parse_resource_node(node))
            >>> print(resource.name)
        """
        self._details = resource_details

    def __repr__(self) -> str:
        """Get the string representation of the resource.

        Returns:
            String with the resource name and workload type.
        """
        return f'DataPostureResource(name={self.name!r}, workload_type={self.workload_type})'

    def to_dict(self) -> Dict[str, Any]:
        """Get a copy of the parsed resource dict.

        Returns:
            Dict keyed by the resource key constants in :mod:`cvpysdk.dataposture.constants`.

        Example:
            >>> resource.to_dict()["risk_score"]
            100
        """
        return dict(self._details)

    @property
    def resource_id(self) -> Optional[int]:
        """Get the resource id.

        Returns:
            The resource id
        """
        return self._details[RESOURCE_ID]

    @property
    def name(self) -> str:
        """Get the resource name.

        Returns:
            The resource name
        """
        return self._details[RESOURCE_NAME]

    @property
    def client_id(self) -> Optional[int]:
        """Get the client id.

        Returns:
            The client id, or None for cloud resources
        """
        return self._details[CLIENT_ID]

    @property
    def workload_type(self) -> Optional[int]:
        """Get the workload (resource) type.

        Returns:
            The workload type id
        """
        return self._details[WORKLOAD_TYPE]

    @property
    def scan_status(self) -> Optional[int]:
        """Get the scan status.

        Returns:
            The scan status (see ``ScanStatus``)
        """
        return self._details[SCAN_STATUS]

    @property
    def last_scan_time(self) -> int:
        """Get the last scan time.

        Returns:
            Epoch seconds of the last scan, 0 if never scanned
        """
        return self._details[LAST_SCAN_TIME]

    @property
    def job_id(self) -> Optional[int]:
        """Get the last scan job id.

        Returns:
            The job id, or None if not returned
        """
        return self._details[JOB_ID]

    @property
    def risk_status(self) -> Optional[int]:
        """Get the risk status.

        Returns:
            The risk status, or None if not returned
        """
        return self._details[RISK_STATUS]

    @property
    def risk_score(self) -> int:
        """Get the risk score.

        Returns:
            The risk score (0 - 100)
        """
        return self._details[RISK_SCORE]

    @property
    def duplicate_files_count(self) -> int:
        """Get the duplicate files count.

        Returns:
            The duplicate files count
        """
        return self._details[DUPLICATE_FILES_COUNT]

    @property
    def files_count_by_age(self) -> Dict[str, int]:
        """Get the files count by age bucket.

        Returns:
            Dict ``{age_bucket: files_count}``
        """
        return dict(self._details[FILES_COUNT_BY_AGE])

    @property
    def risk_category_count(self) -> Dict[int, int]:
        """Get the data category counts.

        Returns:
            Dict ``{risk_category: count}`` (see ``RiskCategory``)
        """
        return dict(self._details[RISK_CATEGORY_COUNT])

    @property
    def data_security_groups(self) -> Dict[int, str]:
        """Get the data security groups the resource belongs to.

        Returns:
            Dict ``{client_group_id: client_group_name}``
        """
        return dict(self._details[DATA_SECURITY_GROUPS])

    @property
    def is_cloud_resource(self) -> bool:
        """Check whether the resource is a cloud resource.

        Returns:
            True for cloud resources, False otherwise
        """
        return self._details[IS_CLOUD_RESOURCE]

    @property
    def region(self) -> Optional[str]:
        """Get the cloud asset region.

        Returns:
            The region, or None for non-cloud resources
        """
        return self._details[REGION]

    @property
    def cloud_account_id(self) -> Optional[str]:
        """Get the cloud account id.

        Returns:
            The cloud account id, or None for non-cloud resources
        """
        return self._details[CLOUD_ACCOUNT_ID]

    @property
    def cloud_connection_id(self) -> Optional[int]:
        """Get the cloud connection id.

        Returns:
            The cloud connection id, or None for non-cloud resources
        """
        return self._details[CLOUD_CONNECTION_ID]


class DataPostureResources:
    """Manager class for the resources listed on the Data Posture 360 Resources.

    Resources are loaded lazily, and cached until :meth:`refresh`
    is called.
    """

    def __init__(self, commcell: 'Commcell') -> None:
        """Initialize the DataPostureResources manager.

        Args:
            commcell: Commcell object used to make API requests.

        Returns:
            None

        Example:
            >>> from cvpysdk.commcell import Commcell
            >>> commcell = Commcell('webconsole_hostname', 'username', 'password')
            >>> resources = DataPostureResources(commcell)
        """
        self._commcell = commcell
        self._cvpysdk_object = commcell._cvpysdk_object
        self._services = commcell._services
        self._update_response_ = commcell._update_response_
        self._resources: List[DataPostureResource] = []
        self._summary: Dict[str, Any] = {}
        self._is_loaded = False

    def has_resource(
        self,
        resource_name: str,
        workload_type: Optional[int] = None,
        cloud_connection_id: Optional[int] = None,
    ) -> bool:
        """Check if a resource exists.

        Args:
            resource_name: Resource name (case-insensitive).
            workload_type: Workload type to match (optional).
            cloud_connection_id: Cloud connection id to match (optional).

        Returns:
            True if at least one matching resource exists, False otherwise

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> resources.has_resource('fsn03063c1us02')
            True
        """
        return bool(self._find(resource_name, workload_type, cloud_connection_id))

    def get_resource(
        self,
        resource_name: str,
        workload_type: Optional[int] = None,
        cloud_connection_id: Optional[int] = None,
    ) -> DataPostureResource:
        """Get a resource by name.

        A cloud asset discovered through several cloud connections is listed once
        per connection, so pass ``cloud_connection_id`` to pick one of them.

        Args:
            resource_name: Resource name (case-insensitive).
            workload_type: Workload type to match, needed when the same name
                exists for more than one workload type (optional).
            cloud_connection_id: Cloud connection id to match, needed when the same
                cloud asset is listed for more than one cloud connection (optional).

        Returns:
            The matching DataPostureResource

        Raises:
            SDKException: If the API request fails, no resource matches, or
                more than one resource matches.

        Example:
            >>> resource = resources.get_resource('fsn03063c1us02')
            >>> print(resource.risk_score)
            >>> rds = resources.get_resource('database-dg', cloud_connection_id=5397)
        """
        matches = self._find(resource_name, workload_type, cloud_connection_id)
        if not matches:
            raise SDKException('Response', '102', f'Data Posture resource [{resource_name}] not found')
        if len(matches) > 1:
            raise SDKException(
                'Response', '102',
                f'{len(matches)} Data Posture resources named [{resource_name}] found; '
                f'pass workload_type or cloud_connection_id'
            )
        return matches[0]

    def filter_resources(
        self,
        workload_type: Optional[int] = None,
        scan_status: Optional[int] = None,
        risk_status: Optional[int] = None,
        risk_category: Optional[int] = None,
        data_security_group: Optional[str] = None,
        is_cloud_resource: Optional[bool] = None,
        cloud_connection_id: Optional[int] = None,
    ) -> List[DataPostureResource]:
        """Get resources with optional filtering.

        Args:
            workload_type: Filter by workload (resource) type (optional).
            scan_status: Filter by scan status, see ``ScanStatus`` (optional).
            risk_status: Filter by risk status (optional).
            risk_category: Keep resources holding data of this ``RiskCategory`` (optional).
            data_security_group: Keep resources in this data security group, by name,
                case-insensitive (optional).
            is_cloud_resource: Filter cloud / non-cloud resources (optional).
            cloud_connection_id: Filter by cloud connection id (optional).

        Returns:
            List of DataPostureResource objects matching all given filters

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> scanned = resources.filter_resources(scan_status=ScanStatus.SCANNED)
            >>> with_pii = resources.filter_resources(risk_category=RiskCategory.PII)
        """
        group_name = data_security_group.lower() if data_security_group is not None else None
        filtered = []
        for resource in self.all_resources:
            if workload_type is not None and resource.workload_type != workload_type:
                continue
            if scan_status is not None and resource.scan_status != scan_status:
                continue
            if risk_status is not None and resource.risk_status != risk_status:
                continue
            if risk_category is not None and not resource.risk_category_count.get(risk_category):
                continue
            if group_name is not None and group_name not in (
                    name.lower() for name in resource.data_security_groups.values()):
                continue
            if is_cloud_resource is not None and resource.is_cloud_resource != is_cloud_resource:
                continue
            if cloud_connection_id is not None and resource.cloud_connection_id != cloud_connection_id:
                continue
            filtered.append(resource)
        return filtered

    def refresh(self, hard_refresh: bool = False) -> None:
        """Refresh the resources cache by fetching latest data.

        Args:
            hard_refresh: Ask the server to recompute the resources. This can take minutes on
                large setups.

        Returns:
            None

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> resources.refresh()
            >>> resources.refresh(hard_refresh=True)
        """
        resources: List[DataPostureResource] = []
        summary: Dict[str, Any] = {}
        start = 0
        while True:
            url = self._services['DATA_POSTURE_RESOURCES_PAGE'] % (start, RESOURCES_PAGE_SIZE)
            if hard_refresh and start == 0:
                url += '&hardRefresh=true'
            response_json = get_response(self._cvpysdk_object, self._update_response_, url)
            if start == 0:
                summary = parse_filter_counts(response_json)
            nodes = response_json.get('nodeList') or []
            resources.extend(DataPostureResource(parse_resource_node(node)) for node in nodes)
            start += len(nodes)
            if not nodes or start >= summary[TOTAL_RESOURCE_COUNT]:
                break

        self._resources = resources
        self._summary = summary
        self._is_loaded = True

    def __len__(self) -> int:
        """Get the number of resources.

        Returns:
            The number of resources
        """
        return len(self.all_resources)

    @property
    def all_resources(self) -> List[DataPostureResource]:
        """Get the list of all resources, sorted by name.

        Returns:
            List of DataPostureResource objects

        Example:
            >>> for resource in resources.all_resources:
            ...     print(resource.name, resource.scan_status)
        """
        if not self._is_loaded:
            self.refresh()
        return list(self._resources)

    @property
    def summary(self) -> Dict[str, Any]:
        """Get the total and filter counts shown on the Resources.

        Returns:
            Dict with ``total_resource_count``, ``scan_status_count``,
            ``risk_status_count``, ``resource_type_count`` and ``risk_category_count``,
            as returned by the server. ``risk_category_count`` counts category rows, so a
            resource that reports the same category more than once is counted more than once.

        Example:
            >>> resources.summary["total_resource_count"]
            45
        """
        if not self._is_loaded:
            self.refresh()
        return dict(self._summary)

    def _find(
        self,
        resource_name: str,
        workload_type: Optional[int],
        cloud_connection_id: Optional[int],
    ) -> List[DataPostureResource]:
        """Get the resources matching a name and optional workload type / cloud connection.

        Args:
            resource_name: Resource name (case-insensitive).
            workload_type: Workload type to match (optional).
            cloud_connection_id: Cloud connection id to match (optional).

        Returns:
            List of matching DataPostureResource objects
        """
        name = resource_name.lower()
        return [
            resource for resource in self.all_resources
            if resource.name.lower() == name
            and (workload_type is None or resource.workload_type == workload_type)
            and (cloud_connection_id is None or resource.cloud_connection_id == cloud_connection_id)
        ]
