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

"""Module for Cloud Configuration (Cloud Config) SDK operations.

Classes:
    CloudConfig:
        Provides methods to interact with the Cloud Config REST APIs.

        Methods:
            create_hypervisor()             -- Create a new Cloud Config hypervisor / connection.
            get_client_details()            -- Retrieve Cloud Config client details and subclient map.
            get_discovery_subclient_id()    -- Extract the discovery subclient ID from client details.
            update_subclient()              -- Update a Cloud Config subclient (e.g., assign a plan).
            get_subclient_details()         -- Retrieve details for a Cloud Config subclient.
            create_subclient()              -- Create a new Cloud Config subclient (configuration group).
            restore_subclient()             -- Trigger a restore job for a Cloud Config subclient.
            create_azure_protection_group() -- Create an Azure protection group (Nova).
            get_azure_protection_groups()   -- List Azure protection groups matching a name.
            delete_protection_group()       -- Delete a protection group by ID.
            get_subclients_by_name()        -- List Cloud Config subclients matching a name.
            reset_azure_restore()           -- Reset an Azure Cloud Config restore and clean up recovered resources.
            reset_restore()                 -- Alias of reset_azure_restore(), kept for backward compatibility.
            reset_gcp_restore()             -- Reset a GCP Cloud Config restore and clean up recovered resources.
"""

from typing import Any, Dict, List, Optional
from urllib.parse import quote

from .exception import SDKException
from .job import Job


class CloudConfig:
    """Provides Cloud Configuration SDK operations via v4/Cloud/CloudConfig and v4/Hypervisor APIs.

    Args:
        commcell_object (Commcell): The Commcell object to use for communication.

    Example:
        >>> cloud_config = CloudConfig(commcell)
        >>> client_id = cloud_config.create_hypervisor(payload)
        >>> details = cloud_config.get_client_details(client_id)
        >>> discovery_subclient_id = cloud_config.get_discovery_subclient_id(details)
    """

    def __init__(self, commcell_object):
        """Initialize CloudConfig with a Commcell object.

        Args:
            commcell_object (Commcell): The Commcell instance used for API communication.
        """
        self._commcell = commcell_object
        self._cvpysdk_object = commcell_object._cvpysdk_object
        self._services = commcell_object._services

    def create_hypervisor(self, payload: Dict[str, Any]) -> int:
        """Create a new Cloud Config hypervisor (connection) via POST /v4/Hypervisor.

        Args:
            payload (dict): Request payload for hypervisor creation. Must include fields like
                ``name``, ``hypervisorType``, ``enableCloudConfigProtection``, ``credentials``,
                ``accessNodes``, ``subscriptionId``, etc.

        Returns:
            int: The client ID of the newly created hypervisor.

        Raises:
            SDKException: If the API call fails or the response is unexpected.

        Example:
            >>> payload = {
            ...     "skipCredentialValidation": False,
            ...     "useHostedInfrastructure": False,
            ...     "name": "automation-connection",
            ...     "hypervisorType": "AZURE_V2",
            ...     "enableCloudConfigProtection": True,
            ...     "credentials": {"id": 8, "name": "lalith-dev2-app-creds"},
            ...     "accessNodes": [{"id": "4", "name": "lalith-cloudconfig-proxy-lincs2", "type": 3}],
            ...     "subscriptionId": "fe424870-d00f-487e-9034-717b1845202d",
            ...     "useManagedIdentity": False,
            ...     "AzureCloudConfigAuthType": "APPLICATION"
            ... }
            >>> client_id = cloud_config.create_hypervisor(payload)
        """
        url = self._services['CREATE_CLOUD_CONFIG_HYPERVISOR']
        flag, response = self._cvpysdk_object.make_request('POST', url=url, payload=payload)

        if flag:
            if response.json():
                resp = response.json()
                response_node = resp.get('response', {})
                error_code = response_node.get('errorCode', resp.get('errorCode', 0))
                if error_code != 0:
                    error_message = response_node.get('errorMessage') or resp.get('errorMessage', 'Unknown error')
                    raise SDKException('Response', '101', error_message)
                # POST /v4/Hypervisor returns {"response": {"hypervisorId": <id>, ...}}
                client_id = response_node.get('hypervisorId') or resp.get('hypervisorId') or resp.get('clientId')
                if client_id is None:
                    raise SDKException('Response', '102', 'hypervisorId not found in hypervisor creation response')
                return int(client_id)
            else:
                raise SDKException('Response', '102')
        else:
            response_string = self._commcell._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def get_client_details(self, client_id: int) -> Dict[str, Any]:
        """Retrieve Cloud Config client details via GET /v4/Cloud/CloudConfig/Client/{clientId}.

        Args:
            client_id (int): The client ID of the hypervisor whose details are needed.

        Returns:
            dict: The full response JSON containing client details and subclient list.

        Raises:
            SDKException: If the API call fails or the response is unexpected.

        Example:
            >>> details = cloud_config.get_client_details(414)
            >>> discovery_id = cloud_config.get_discovery_subclient_id(details)
        """
        url = self._services['GET_CLOUD_CONFIG_CLIENT_DETAILS'] % client_id
        flag, response = self._cvpysdk_object.make_request('GET', url=url)

        if flag:
            if response.json():
                return response.json()
            else:
                raise SDKException('Response', '102')
        else:
            response_string = self._commcell._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def get_discovery_subclient_id(self, client_details: Dict[str, Any]) -> int:
        """Extract the discovery subclient ID from the Cloud Config client details response.

        The response contains a top-level ``discoverySubclient`` object with an ``id`` field::

            {"discoverySubclient": {"name": "default", "id": 807, ...}}

        Args:
            client_details (dict): Response dict from :meth:`get_client_details`.

        Returns:
            int: The subclient ID of the discovery subclient.

        Raises:
            SDKException: If the discovery subclient ID is not found in the response.

        Example:
            >>> details = cloud_config.get_client_details(414)
            >>> disc_id = cloud_config.get_discovery_subclient_id(details)
        """
        discovery_subclient = client_details.get('discoverySubclient', {})
        subclient_id = discovery_subclient.get('id')
        if not subclient_id:
            raise SDKException(
                'Response', '102',
                'discoverySubclient.id not found in Cloud Config client details response'
            )
        return int(subclient_id)

    def update_subclient(self, subclient_id: int, payload: Dict[str, Any]) -> bool:
        """Update a Cloud Config subclient via PUT /v4/Cloud/CloudConfig/Subclient/{subclientId}.

        Typically used to assign or change the backup plan for a subclient.

        Args:
            subclient_id (int): The ID of the subclient to update.
            payload (dict): Update payload, e.g. ``{"plan": {"name": "plan-name", "id": 1}}``.

        Returns:
            bool: True if the update was successful.

        Raises:
            SDKException: If the API call fails or the response is unexpected.

        Example:
            >>> cloud_config.update_subclient(
            ...     304,
            ...     {"plan": {"name": "lalith-azure-cloud-plan1", "id": 1}}
            ... )
        """
        url = self._services['UPDATE_CLOUD_CONFIG_SUBCLIENT'] % subclient_id
        flag, response = self._cvpysdk_object.make_request('PUT', url=url, payload=payload)

        if flag:
            return True
        else:
            response_string = self._commcell._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def get_subclient_details(self, subclient_id: int) -> Dict[str, Any]:
        """Retrieve details of a Cloud Config subclient via GET /v4/Cloud/CloudConfig/Subclient/{subclientId}.

        Args:
            subclient_id (int): The subclient ID to query.

        Returns:
            dict: The full response JSON containing subclient details.

        Raises:
            SDKException: If the API call fails or the response is unexpected.

        Example:
            >>> details = cloud_config.get_subclient_details(304)
        """
        url = self._services['GET_CLOUD_CONFIG_SUBCLIENT_DETAILS'] % subclient_id
        flag, response = self._cvpysdk_object.make_request('GET', url=url)

        if flag:
            if response.json():
                return response.json()
            else:
                raise SDKException('Response', '102')
        else:
            response_string = self._commcell._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def create_subclient(self, payload: Dict[str, Any]) -> int:
        """Create a new Cloud Config subclient (configuration group) via POST /v4/Cloud/CloudConfig/Subclient.

        Args:
            payload (dict): Creation payload. Must include ``name``, ``content``,
                ``hypervisor``, and ``plan`` fields.

        Returns:
            int: The subclient ID of the newly created configuration group subclient.

        Raises:
            SDKException: If the API call fails or the response is unexpected.

        Example:
            >>> payload = {
            ...     "name": "automation-configgroup",
            ...     "content": {
            ...         "contentRuleGroups": [{
            ...             "matchRule": "ALL",
            ...             "rules": [
            ...                 {"type": "RESOURCE_GROUP", "condition": "EQUALS", "value": "open-emr"},
            ...                 {"type": "TAG_VALUE", "condition": "EQUALS", "value": "opnemr-true"}
            ...             ]
            ...         }]
            ...     },
            ...     "hypervisor": {"id": 414, "name": "automation-hyp1-2608"},
            ...     "plan": {"id": 1, "name": "lalith-azure-cloud-plan1"}
            ... }
            >>> subclient_id = cloud_config.create_subclient(payload)
        """
        url = self._services['CREATE_CLOUD_CONFIG_SUBCLIENT']
        flag, response = self._cvpysdk_object.make_request('POST', url=url, payload=payload)

        if flag:
            if response.json():
                resp = response.json()
                response_node = resp.get('response', {})
                error_code = response_node.get('errorCode', resp.get('errorCode', 0))
                if error_code != 0:
                    error_message = response_node.get('errorMessage') or resp.get('errorMessage', 'Unknown error')
                    raise SDKException('Response', '101', error_message)
                # POST /v4/Cloud/CloudConfig/Subclient returns {"response": {"entity": {"subclientId": <id>}}}
                subclient_id = response_node.get('entity', {}).get('subclientId') or resp.get('subclientId')
                if not subclient_id:
                    raise SDKException('Response', '102', 'subclientId not found in create subclient response')
                return int(subclient_id)
            else:
                raise SDKException('Response', '102')
        else:
            response_string = self._commcell._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def backup_subclient(self, subclient_id: int, backup_level: str = "Full") -> 'Job':
        """Trigger a backup on a Cloud Config subclient via the standard SUBCLIENT_BACKUP endpoint.

        Args:
            subclient_id (int): The subclient ID to back up.
            backup_level (str): Backup level. Supported values: ``"Full"``, ``"Incremental"``,
                ``"Differential"``, ``"Synthetic_full"``. Defaults to ``"Full"``.

        Returns:
            Job: A Job instance representing the triggered backup job.

        Raises:
            SDKException: If the API call fails or the response is unexpected.

        Example:
            >>> job = cloud_config.backup_subclient(304, backup_level="Full")
            >>> job.wait_for_completion()
        """
        backup_request = backup_level.lower()
        url = self._services['SUBCLIENT_BACKUP'] % (subclient_id, backup_request)
        flag, response = self._cvpysdk_object.make_request('POST', url=url)

        if flag:
            if response.json():
                resp = response.json()
                job_id = resp.get('jobIds', [None])[0]
                if job_id is None:
                    raise SDKException('Response', '102', 'jobId not found in backup response')
                return Job(self._commcell, int(job_id))
            else:
                raise SDKException('Response', '102')
        else:
            response_string = self._commcell._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def restore_subclient(
        self,
        subclient_id: int,
        payload: Dict[str, Any]
    ) -> 'Job':
        """Trigger a restore job for a Cloud Config subclient via POST /v4/Cloud/CloudConfig/Subclient/{subclientId}/Restore.

        Args:
            subclient_id (int): The subclient ID to restore from.
            payload (dict): Restore payload including ``cloudConfigDestinationInfo`` with
                Azure region mapping, restore configuration, destination connection client ID,
                subclient list, and source job ID.

        Returns:
            Job: A Job instance representing the triggered restore job.

        Raises:
            SDKException: If the API call fails or the response is unexpected.

        Example:
            >>> payload = {
            ...     "cloudConfigDestinationInfo": {
            ...         "azure": {
            ...             "regionMapping": [{"sourceRegion": "eastus", "targetRegion": "southindia"}],
            ...             "restoreConfiguration": {
            ...                 "enablePrivateIpRetention": True,
            ...                 "resourceGroupMapping": [],
            ...                 "vnetMapping": [],
            ...                 "tags": [],
            ...                 "resourcePrefixConfiguration": {
            ...                     "resourceNamePrefix": "automation-recovery-prefix-",
            ...                     "applyPrefixToGloballyUniqueOnly": True
            ...                 }
            ...             }
            ...         },
            ...         "destCloudConnectionClientId": 414,
            ...         "cloudConfigSubclients": [{"id": 304, "name": "cr7-group1-0605"}]
            ...     },
            ...     "jobId": 26473
            ... }
            >>> job = cloud_config.restore_subclient(304, payload)
            >>> job.wait_for_completion()
        """
        url = self._services['RESTORE_CLOUD_CONFIG_SUBCLIENT'] % subclient_id
        flag, response = self._cvpysdk_object.make_request('POST', url=url, payload=payload)

        if flag:
            if response.json():
                resp = response.json()
                error_code = resp.get('errorCode', 0)
                if error_code != 0:
                    error_message = resp.get('errorMessage', 'Unknown error')
                    raise SDKException('Response', '101', error_message)
                job_id = resp.get('jobId') or resp.get('jobIds', [None])[0]
                if job_id is None:
                    raise SDKException('Response', '102', 'jobId not found in restore response')
                return Job(self._commcell, int(job_id))
            else:
                raise SDKException('Response', '102')
        else:
            response_string = self._commcell._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def get_restore_metadata(self, job_id: int, client_id: int) -> Dict[str, Any]:
        """Fetch restore metadata for a Cloud Config restore job.

        Calls GET /v4/Cloud/CloudConfig/Job/{jobId}/RestoreMetadata?clientId={clientId}.

        Args:
            job_id (int): Restore job ID.
            client_id (int): Hypervisor client ID for RBAC check.

        Returns:
            dict: Restore metadata response containing fields such as
                ``recoveredCloudResourceGroupIds``.

        Raises:
            SDKException: If the API call fails or returns invalid data.
        """
        url = self._services['GET_CLOUD_CONFIG_RESTORE_METADATA'] % (job_id, client_id)
        flag, response = self._cvpysdk_object.make_request('GET', url=url)

        if flag:
            if response.json():
                return response.json()
            raise SDKException('Response', '102')

        response_string = self._commcell._update_response_(response.text)
        raise SDKException('Response', '101', response_string)

    def reset_azure_restore(
        self,
        subclient_id: int,
        restore_job_id: int,
        recovered_resource_group_ids: list
    ) -> bool:
        """Reset an Azure Cloud Config restore job and clean up recovered Azure resources.

        Calls POST /v4/Cloud/CloudConfig/Subclient/{subclientId}/Restore/{restoreJobId}/reset.

        Args:
            subclient_id (int): Cloud Config subclient ID used for restore.
            restore_job_id (int): Restore job ID.
            recovered_resource_group_ids (list): Recovered resource group IDs from restore metadata.

        Returns:
            bool: True if reset API call succeeds.

        Raises:
            SDKException: If API call fails or returns errorCode != 0.
        """
        payload = {
            "azure": {
                "recoveredResourceGroupIds": recovered_resource_group_ids
            }
        }
        return self._reset_restore(subclient_id, restore_job_id, payload)

    def reset_restore(
        self,
        subclient_id: int,
        restore_job_id: int,
        recovered_resource_group_ids: list
    ) -> bool:
        """Reset an Azure Cloud Config restore job (backward compatible alias).

        Note:
            This method is Azure specific. It delegates to :meth:`reset_azure_restore`
            and is kept only so existing callers do not break. New code should call
            :meth:`reset_azure_restore`, or :meth:`reset_gcp_restore` for GCP.

        Args:
            subclient_id (int): Cloud Config subclient ID used for restore.
            restore_job_id (int): Restore job ID.
            recovered_resource_group_ids (list): Recovered resource group IDs from restore metadata.

        Returns:
            bool: True if reset API call succeeds.

        Raises:
            SDKException: If API call fails or returns errorCode != 0.
        """
        return self.reset_azure_restore(subclient_id, restore_job_id, recovered_resource_group_ids)

    def reset_gcp_restore(self, subclient_id: int, restore_job_id: int) -> bool:
        """Reset a GCP Cloud Config restore job and clean up the recovered resources.

        Calls POST /v4/Cloud/CloudConfig/Subclient/{subclientId}/Restore/{restoreJobId}/reset
        with an empty ``gcp`` body; the server works out the recovered resources itself.

        Args:
            subclient_id (int): Cloud Config subclient ID used for restore.
            restore_job_id (int): Restore job ID.

        Returns:
            bool: True if reset API call succeeds.

        Raises:
            SDKException: If API call fails or returns errorCode != 0.

        Example:
            >>> cloud_config.reset_gcp_restore(33, 188)
        """
        return self._reset_restore(subclient_id, restore_job_id, {"gcp": {}})

    def _reset_restore(self, subclient_id: int, restore_job_id: int, payload: Dict[str, Any]) -> bool:
        """Send the restore reset request with a cloud specific payload.

        Args:
            subclient_id (int): Cloud Config subclient ID used for restore.
            restore_job_id (int): Restore job ID.
            payload (dict): Cloud specific reset payload.

        Returns:
            bool: True if reset API call succeeds.

        Raises:
            SDKException: If API call fails or returns errorCode != 0.
        """
        url = self._services['RESET_CLOUD_CONFIG_SUBCLIENT_RESTORE'] % (subclient_id, restore_job_id)
        flag, response = self._cvpysdk_object.make_request('POST', url=url, payload=payload)

        if flag:
            if response.json():
                resp = response.json()
                error_code = resp.get('errorCode', 0)
                if error_code != 0:
                    error_message = resp.get('errorMessage', 'Unknown error')
                    raise SDKException('Response', '101', error_message)
                return True
            raise SDKException('Response', '102')

        response_string = self._commcell._update_response_(response.text)
        raise SDKException('Response', '101', response_string)

    def create_azure_protection_group(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Create an Azure protection group via POST /V4/protectiongroup/azure.

        Args:
            payload (dict): Protection group payload with ``name``, ``cloudConnection``,
                ``content``, ``workloads``, ``plan``, ``allCloudAccounts`` and ``cloudAccounts``.

        Returns:
            dict: Response containing the ``id`` and ``name`` of the created protection group.

        Raises:
            SDKException: If the API call fails or the response is unexpected.

        Example:
            >>> pg = cloud_config.create_azure_protection_group(payload)
            >>> print(pg['id'], pg['name'])
        """
        url = self._services['CREATE_AZURE_PROTECTION_GROUP']
        flag, response = self._cvpysdk_object.make_request('POST', url=url, payload=payload)

        if flag:
            if response.json():
                resp = response.json()
                error_code = resp.get('errorCode', 0)
                if error_code != 0:
                    raise SDKException('Response', '101', resp.get('errorMessage', 'Unknown error'))
                if resp.get('id') is None:
                    raise SDKException('Response', '102', 'id not found in protection group creation response')
                return resp
            raise SDKException('Response', '102')

        response_string = self._commcell._update_response_(response.text)
        raise SDKException('Response', '101', response_string)

    def get_azure_protection_groups(self, name: str) -> List[Dict[str, Any]]:
        """List Azure protection groups with the given name via GET /V4/protectiongroup/azure.

        Args:
            name (str): Exact protection group name to filter on.

        Returns:
            list: Protection group dicts (each has ``id`` and ``name``). Empty when none match.

        Raises:
            SDKException: If the API call fails or the response is unexpected.

        Example:
            >>> pgs = cloud_config.get_azure_protection_groups("automation-pg")
        """
        url = self._services['GET_AZURE_PROTECTION_GROUPS'] % quote(name, safe='')
        flag, response = self._cvpysdk_object.make_request('GET', url=url)

        if flag:
            if response.json():
                return response.json().get('protectionGroups', [])
            raise SDKException('Response', '102')

        response_string = self._commcell._update_response_(response.text)
        raise SDKException('Response', '101', response_string)

    def delete_protection_group(self, protection_group_id: int) -> bool:
        """Delete a protection group via DELETE /V4/ProtectionGroup/{pgId}.

        Args:
            protection_group_id (int): ID of the protection group to delete.

        Returns:
            bool: True if the delete request was accepted.

        Raises:
            SDKException: If the API call fails or the response reports an error.

        Example:
            >>> cloud_config.delete_protection_group(12)
        """
        url = self._services['DELETE_PROTECTION_GROUP'] % protection_group_id
        flag, response = self._cvpysdk_object.make_request('DELETE', url=url)

        if flag:
            if response.text and response.json().get('errorCode', 0) != 0:
                raise SDKException('Response', '101', response.json().get('errorMessage', 'Unknown error'))
            return True

        response_string = self._commcell._update_response_(response.text)
        raise SDKException('Response', '101', response_string)

    def get_subclients_by_name(self, name: str) -> List[Dict[str, Any]]:
        """List Cloud Config subclients with the given name via GET /v4/Cloud/CloudConfig/Subclients.

        Args:
            name (str): Exact subclient name to filter on.

        Returns:
            list: Subclient dicts (each has ``id``, ``name``, ``hypervisor``, ``instance``, ``plan``, ...).
                Empty when no subclient matches.

        Raises:
            SDKException: If the API call fails or the response is unexpected.

        Example:
            >>> subclients = cloud_config.get_subclients_by_name("discovery-test-pg1-0812")
        """
        url = self._services['GET_CLOUD_CONFIG_SUBCLIENTS'] % quote(name, safe='')
        flag, response = self._cvpysdk_object.make_request('GET', url=url)

        if flag:
            if response.json():
                return response.json().get('subclients', [])
            raise SDKException('Response', '102')

        response_string = self._commcell._update_response_(response.text)
        raise SDKException('Response', '101', response_string)
