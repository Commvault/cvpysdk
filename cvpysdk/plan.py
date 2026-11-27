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

"""Main file for performing plan operations.

Plans,PlanTypes and Plan are the classes defined in this file.

Plans: Class for representing all the plans in the commcell

PlanTypes : Class for representing plan types

Plan: Class for representing a single plan of the commcell

Plans
=====

    __init__(commcell_object)   --  initialise object of plans class of the commcell

    __str__()                   --  returns all the plans associated with the commcell

    __repr__()                  --  returns the string for the instance of the plans class

    __len__()                   --  returns the number of plans added to the Commcell

    __getitem__()               --  returns the name of the plan for the given plan Id
    or the details for the given plan name

    _get_plans()                --  gets all the plans associated with the commcell specified

    _get_plan_template()        --  gets the Plan subtype's JSON template

    add()                       --  adds a new Plan to the CommCell

    has_plan()                  --  checks if a plan exists with the given name or not

    get()                       --  returns the instance of the Plans class

    delete()                    --  deletes the plan from the commcell

    refresh()                   --  refresh the plans associated with the commcell

    add_data_classification_plan()-  Adds data classification plan to the commcell

    add_risk_analysis_dc_plan() --  Adds Risk Analysis data classification plan to the commcell

    add_data_posture_plan()     --  Creates a Data Posture 360 plan

    get_supported_solutions()   --  returns the supported solutions for plans

    add_archiver_plan()         --  Adds a new archiver plan to the commcell

    add_exchange_plan()         --  Adds a new exchange plan to the commcell

    create_server_plan()        --  creates a new server plan to the commcell

    _get_fl_parameters()        --  Returns the fl parameters to be passed in the mongodb caching api call

    _get_sort_parameters()      --  Returns the sort parameters to be passed in the mongodb caching api call

    _get_fq_parameters()        --  Returns the fq parameters based on the fq list passed

    get_plans_cache()           --  Returns plan cache in response

     create_threat_detection_plan() --  Creates a new threat detection plan in the commcell

Attributes
----------

    **all_plans**   --  returns the dict consisting of plans and their details

    **all_plans_cache** --  Returns the dictionary consisting of all the plans cache present in mongoDB

    **all_plans_prop**  --  Return complete GET API response

Plan
====

    __init__()                  -- initialise instance of the plan for the commcell

    __repr__()                  -- return the plan name, the instance is associated with

    _get_plan_id()              -- method to get the plan id, if not specified in __init__

    _get_plan_properties()      -- get the properties of this plan

    _update_plan_props()        -- method to update plan properties

    _get_associated_entities()  -- method to get list of entities associated to a plan

    _enable_content_indexing_o365_plan() --method to enable content indexing for O365 plan

    derive_and_add()            -- add new plan by deriving from the parent Plan object

    plan_name                   --  returns the name of the plan

    plan_id                     --  returns the ID of the plan

    refresh()                   --  refresh the properties of the plan

    associate_user()            --  associates users to the plan

    modify_schedule()           --  modifies the RPO schedules of the plan

    add_storage_copy()          --  adds a storage pool as a copy to the plan

    disable_full_schedule()     --  disables the full schedule of a plan

    share()                     --  shares plan with given user by associating given role

    schedule()                  --  create/delete schedule on DC Plan

    edit_plan()                 --  edit plan options

    edit_risk_analysis_dc_plan()--  Edit Risk Analysis Data Classification Plan options

    update_data_posture_plan()  --  Updates a Data Posture 360 plan

    get_data_posture_plan_properties() -- Gets Data Posture 360 plan details

    update_security_associations() -- to update security associations of a plan

    get_plan_properties()       --  method to get the properties of the plan fetched via v4 API

    get_storage_copy_details()  --  method to get storage copy details

    get_storage_copy_id()       --  method to get storage copy id

    add_copy()                  --  method to add a copy to the plan

    edit_copy()                 --  method to edit a copy of the plan

    clone_copy()                --  method to clone a copy of the plan

    delete_copy()               --  method to delete a copy from the plan

    add_region()                --  method to add a region to the plan

    remove_region()             --  method to remove a region from the plan

    associate_company()         -- method to associate a company with the plan

    get_schedule_properties()   --  method to get the schedule properties of the plan

    add_schedule()              --  method to add a schedule to the plan

    edit_schedule()             --  method to edit a schedule of the plan

    delete_schedule()           --  method to delete a schedule from the plan

    get_job_stagger_duration()  --  method to get the stagger duration for a schedule

    set_job_stagger_duration()  --  method to set or clear the stagger duration for a schedule

    is_job_staggering_enabled() --  method to check if job staggering is enabled for a schedule

    edit_snapshot_options()     --  method to edit snapshot options of the plan

    update_backup_content()     --  method to update backup content of the plan

    enable_data_aging()         --  Enable data aging for the copy of the plan

    enable_log_backup_to_disk() --  Enables log backup to disk on the plan

    disable_log_backup_to_disk()--  Disables log backup to disk on the plan

    update_threat_detection_plan() --  Update threat detection plan options

    get_storage_policies()        --  Return StoragePolicy objects associated with a plan

    get_storage_policy()          --  Return one plan-scoped StoragePolicy by name or ID

    create_storage_policy()       --  Add a plan-scoped StoragePolicy with a primary copy

    delete_storage_policy()       --  Delete a plan-scoped StoragePolicy

    get_log_plans()               --  Return available related log Plan objects

    get_incremental_plans()       --  Return available related incremental Plan objects

    update_storage_policy_association() -- Reassociate Subclient objects to a plan policy

    _get_storage_policy_service_keys() -- Select endpoints for the plan subtype

    _make_plan_storage_policy_request() -- Send a plan policy API request and validate errors

    _get_storage_policy_endpoint()     -- Build a plan-scoped policy endpoint

    _get_entity_identity()             -- Parse an ID/name identity from an API response

    _get_related_plan_choices()       -- Resolve log/incremental selector results to Plan objects

    _validate_plan_policy_object()     -- Validate plan and CommCell ownership


Plan Attributes
----------------
    **storage_policies**          --  returns plan-scoped StoragePolicy objects

    **plan_id**                 --  returns the id of the plan

    **plan_name**               --  returns the name of the plan

    **sla_in_minutes**          --  returns the SLA/RPO of the plan

    **plan_type**               --  returns the type of the plan

    **subtype**                 --  returns the subtype of the plan

    **override_entities**       --  returns the override restrictions of the plan

    **storage_policy**          --  returns the storage policy of the plan

    **schedule_policies**       --  returns the schedule policy of the plan

    **subclient_policy**        --  returns the subclient policy of the plan

    **associated_entities**     --  returns all the backup entities associated with the plan

    **operation_window**        --  returns the incremental operation window set by the plan

    **full_operation_window**   --  returns the full operation window set by the plan

    **associated_entities**     --  returns all the entities associated with the plan

    **content_indexing_props**  --  returns the DC plan related properties from the plan

    **region_id**               --  Returns the Backup destination region id

    **company**                 --  Returns the company of the plan

    **resources**               --  Returns the resources stored in storage resource pool

    **applicable_solutions**    --  returns applicable solutions configured on server plan

    **data_schedule_policy**    --  returns the data schedule policy of the plan

    **log_schedule_policy**     --  returns the log schedule policy of the plan

    **snap_schedule_policy**    --  returns the snap schedule policy of the plan

    **content_indexing**        --  returns the status of content indexing of O365 plan

    **all_copies**              --  returns all the copies for a plan

    **is_log_backup_to_disk_enabled**  -- returns true if log backup to disk is enabled

"""
from __future__ import unicode_literals

import copy
from enum import Enum
from typing import List, Dict, Union, Any, Optional, TYPE_CHECKING, Tuple
import math

from .activateapps.entity_manager import EntityManagerTypes

from .constants import threat_detection_plan_json
from .exception import SDKException
from .security.security_association import SecurityAssociation
from .activateapps.constants import TargetApps, PlanConstants
from .policies.storage_policies import StoragePolicy, _make_storage_policy_request
from .policies.schedule_policies import SchedulePolicy
from .storage_pool import StoragePool, StorageType, StoragePoolType

if TYPE_CHECKING:
    from .commcell import Commcell
    from .policies.storage_policies import StoragePolicyCopy
    from .subclient import Subclient

from functools import reduce
ARCHIVER_PLAN_MIN_RETENTION = 1825  # 5 years in days
PLAN_ENTITY_TYPE = 158 # Entity type id for plan``


def _get_data_posture_entity_detection(commcell: 'Commcell', options: Dict[str, Any]) -> Dict[str, List[Dict[str, int]]]:
    """Build Data Posture entity references from names or ids, preserving caller order."""
    detection = {}
    entity_manager = None
    for field, names_key, ids_key in (
            ('entities', 'entity_list', 'entity_ids'),
            ('classifiers', 'classifier_list', 'classifier_ids')):
        if names_key in options and ids_key in options:
            raise SDKException('Plan', '102', f'Pass either {names_key} or {ids_key}, not both')
        if ids_key in options:
            ids = options[ids_key]
            if not isinstance(ids, list) or any(
                    not isinstance(value, int) or isinstance(value, bool) or value <= 0 for value in ids):
                raise SDKException('Plan', '101')
        elif names_key in options:
            names = options[names_key]
            if not isinstance(names, list) or any(not isinstance(name, str) or not name.strip() for name in names):
                raise SDKException('Plan', '101')
            ids = []
            if names:
                if entity_manager is None:
                    entity_manager = commcell.activate.entity_manager()
                ids = entity_manager.get_entity_ids(names)
        else:
            continue
        detection[field] = [{'id': value} for value in ids]
    return detection


def _validate_data_posture_options(options: Dict[str, Any]) -> None:
    """Validate Data Posture plan options."""
    supported = {
        'entity_list', 'entity_ids', 'classifier_list', 'classifier_ids', 'schedule',
        'include_docs', 'exclude_path', 'min_doc_size', 'max_doc_size', 'enable_ocr', 'ocr_language'
    }
    unknown = set(options) - supported
    if unknown:
        raise SDKException('Plan', '102', f'Unsupported Data Posture options: {", ".join(sorted(unknown))}')
    if 'include_docs' in options and not isinstance(options['include_docs'], str):
        raise SDKException('Plan', '101')
    if 'exclude_path' in options and (
            not isinstance(options['exclude_path'], list) or
            any(not isinstance(path, str) for path in options['exclude_path'])):
        raise SDKException('Plan', '101')
    for key in ('min_doc_size', 'max_doc_size', 'ocr_language'):
        if key in options and (not isinstance(options[key], int) or isinstance(options[key], bool)):
            raise SDKException('Plan', '101')
        if key in options and options[key] < 0:
            raise SDKException('Plan', '102', f'{key} cannot be negative')
    if options.get('min_doc_size', 0) > options.get('max_doc_size', float('inf')):
        raise SDKException('Plan', '102', 'Minimum document size is larger than the maximum')
    if 'enable_ocr' in options and not isinstance(options['enable_ocr'], bool):
        raise SDKException('Plan', '101')
    if 'schedule' in options:
        schedule = options['schedule']
        if not isinstance(schedule, dict) or not isinstance(schedule.get('pattern'), dict):
            raise SDKException('Plan', '101')
        pattern = schedule['pattern']
        if not isinstance(schedule.get('name'), str) or not pattern.get('scheduleFrequencyType'):
            raise SDKException('Plan', '102', 'A schedule needs a name and a frequency type')
        for key in ('frequency', 'startTime'):
            value = pattern.get(key)
            if not isinstance(value, int) or isinstance(value, bool):
                raise SDKException('Plan', '101')
        if pattern['frequency'] < 1 or not 0 <= pattern['startTime'] < 86400:
            raise SDKException('Plan', '102', 'Invalid schedule frequency or start time')


class PlanTypes(Enum):
    """Class Enum to represent different plan types

    Attributes:
        Any (int): Represents any plan type.
        DLO (int): Represents the DLO plan type.
        MSP (int): Represents the MSP plan type.
        FS (int): Represents the FS plan type.
        SNAP (int): Represents the SNAP plan type.
        VSA (int): Represents the VSA plan type.
        EXCHANGE (int): Represents the EXCHANGE plan type.
        DC (int): Represents the DC plan type.
        EDISCOVERY (int): Represents the EDISCOVERY plan type.
        ARCHIVER (int): Represents the ARCHIVER plan type.

    Usage:
        >>> plan_type = PlanTypes.DLO
        >>> print(plan_type.value)
        1
    """
    Any = 0
    DLO = 1
    MSP = 2
    FS = 3
    SNAP = 4
    VSA = 5
    EXCHANGE = 6
    DC = 7
    EDISCOVERY = 8
    ARCHIVER = 9

class PlanSubTypes(Enum):
    """Class Enum to represent different plan subtypes

    Attributes:
        SERVER: Represents the Server plan subtype
        SERVER_FS: Represents the Server plan File System subtype
        SERVER_VSA: Represents the Server plan VSA subtyoe
        LAPTOP: Represents the Laptop Plan subtype
        DATABASE: Represents the Database Plan subtype
        EXCHANGE_USER: Represents the Exchange Plan User subtype
        EXCHANGE_JOUNRAL: Represents the Exchange Plan Journal subtype
        OFFICE_365: Represents the Office 365 Plan subtype
        DYNAMICS_365: Represents the Dynamics 365 Plan subtype
        DATA_CLASSIFICATION: Represents the Data Classification Plan subtype
        ARCHIVER: Represents the Archiver Plan subtype

    Usage:
        >>> plan_subtype = PlanSubTypes.SERVER_FS
        >>> print(plan_subtype.value)
        50331655
    """
    SERVER = 33554437
    SERVER_FS = 50331655
    SERVER_VSA = 83886085
    LAPTOP = 33554439
    DATABASE = 33579013
    EXCHANGE_USER = 100859907
    EXCHANGE_JOURNAL = 100794372
    OFFICE_365 = 100859937
    DYNAMICS_365 = 100794391
    DATA_CLASSIFICATION = 117506053
    ARCHIVER = 150994951

class _PayloadGeneratorPlanV4:
    """Class to provide payload for creating/modifying server plans using V4 API.

    Attributes:
        __commcell: Commcell object associated with this payload generator.

    Usage:
        # Initialize the payload generator
        payload_generator = _PayloadGeneratorPlanV4(commcell)
    """

    def __init__(self, commcell: 'Commcell') -> None:
        """Initialize the _PayloadGeneratorPlanV4 class instance"""
        self.__commcell = commcell

    def get_copy_payload(self, copy_details: dict, is_aux_copy: bool = False, gacp: bool = False, worm: bool = False) -> dict:
        """
        Method to get single copy details payload based on the provided configuration.

        Args:
            copy_details (dict): Configuration for the copy.
                                 Should contain the following keys:
                                     - 'storage_name' (str): Name of the storage.
                                     - 'retentionPeriodDays' (int): Retention days for the copy (Default: 30 days)
                                     - 'backupDestinationName' (str): Name of the copy (Default: 'Primary')
                                     - 'region_name' (str, optional): Name of the region
                                     - 'storageTemplateTags' (dict): To indentify storage based on tags (Needed only for Global Plans)
            is_aux_copy  (bool): Indicates if the copy is an aux copy. Default: False
            gacp        (bool): Indicates if the plan is a tape pool plan. Default: False
            worm        (bool): Indicates if the plan is a WORM storage plan. Default: False

        Returns:
            dict: Copy details as a dictionary.

        Raises:
            SDKException: If storage details are missing in the copy configuration.

        Usage:
            # Example 1: Get copy payload with storage name
            copy_details = {'storage_name': 'StoragePool1', 'retentionPeriodDays': 60, 'backupDestinationName': 'PrimaryCopy'}
            payload = payload_generator.get_copy_payload(copy_details)

            # Example 2: Get copy payload with storage template tags
            copy_details = {'storageTemplateTags': {'key1': 'value1'}, 'retentionPeriodDays': 90, 'backupDestinationName': 'SecondaryCopy'}
            payload = payload_generator.get_copy_payload(copy_details)

            # Example 3: Get aux copy payload
            copy_details = {'storage_name': 'StoragePool2', 'retentionPeriodDays': 30, 'backupDestinationName': 'AuxCopy1'}
            payload = payload_generator.get_copy_payload(copy_details, is_aux_copy=True)
        """
        # validate the input
        if 'storageTemplateTags' not in copy_details and 'storage_name' not in copy_details:
            raise SDKException('Plan', '102', 'Storage details is required for copy configuration.')

        temp_dict = copy_details.copy()  # make a copy of the input to avoid modifying the original input

        payload = {
            "backupDestinationName": copy_details.get("backupDestinationName", "Primary"),
            "retentionPeriodDays": copy_details.get("retentionPeriodDays", 30),
            "useExtendedRetentionRules": False,
            "overrideRetentionSettings": True,
            "backupStartTime": -1,
        }
        if gacp or worm:
            if copy_details.get("retentionPeriodDays") is not None:
                payload["retentionPeriodDays"] = copy_details.get("retentionPeriodDays")
            else:
                payload.update({'overrideRetentionSettings': False})
                del payload['retentionPeriodDays']

        # If storage_name is provided, update the payload with storage details
        if 'storage_name' in copy_details:
            storage_pool = self.__commcell.storage_pools.get(copy_details["storage_name"])
            payload['storagePool'] = {
                "id": int(storage_pool.storage_pool_id),
                "name": storage_pool.storage_pool_name
            }
            payload['storageType'] = StorageType(storage_pool.storage_pool_properties['storagePoolDetails']['storageType']).name
            if gacp:
                payload['storagePool']['type'] = StoragePoolType.SECONDARY_COPY.value #To fetch maxstreamNums from the pool to inherit in copy

        # Add aux copy specific properties
        if is_aux_copy:
            payload["backupsToCopy"] = copy_details.get("backupsToCopy", "All_JOBS")
            if full_backup_types_to_copy := copy_details.get("fullBackupTypesToCopy"):
                payload["fullBackupTypesToCopy"] = full_backup_types_to_copy

        # Add region if available
        if region_name := copy_details.get("region_name"):
            payload["region"] = {"id": int(self.__commcell.regions.get(region_name).region_id)}

            # remove the keys that are already set and doesnot match payload keys
            temp_dict.pop('region_name')

        # If the input as advanced properties like extended retention or others, update the payload
        payload = self.update_payload(original_payload=payload, update_info_dict=temp_dict)

        return payload

    def get_backupdestinations_payload(self, destinations_config: List[dict]) -> list:
        """
        Method to get the payload for multiple copies based on the provided configuration.

        Args:
            destinations_config (list): List of dictionaries representing copy configurations.
                                        Each dictionary should contain the following keys:
                                            - 'storage_name' (str): Name of the storage.
                                            - 'retentionPeriodDays' (int): Retention days for the copy (Default: 30 days)
                                            - 'backupDestinationName' (str): Name of the copy (Default: 'Primary')
                                            - 'region_name' (str, optional): Name of the region

        Returns:
            list: Backup destinations payload as a list.

        Usage:
            # Example: Get backup destinations payload
            destinations_config = [
                {'storage_name': 'StoragePool1', 'retentionPeriodDays': 60, 'backupDestinationName': 'PrimaryCopy'},
                {'storage_name': 'StoragePool2', 'retentionPeriodDays': 30, 'backupDestinationName': 'AuxCopy1'}
            ]
            payload = payload_generator.get_backupdestinations_payload(destinations_config)
        """
        backup_destinations = []

        # primary copy
        copy_details = self.get_copy_payload(destinations_config[0], is_aux_copy=False)
        backup_destinations.append(copy_details)

        # aux copies
        for copy_config in destinations_config[1:]:
            copy_details = self.get_copy_payload(copy_config, is_aux_copy=True)
            backup_destinations.append(copy_details)

        return backup_destinations

    def get_schedule_payload(self, schedule_details: dict) -> dict:
        """
        Method to get the payload for a single schedule based on the provided configuration.

        Args:
            schedule_details (dict): Configuration for the schedule.
                                     - Should contain the following
                                         - backupType (str): Type of backup schedule
                                         - scheduleOperation (str): Operation to perform on the schedule. (Default: ADD)

                                     - For scheduleOperation = MODIFY / DELETE:
                                         - scheduleId (int): ID of the schedule
                                         - policyId (int): ID of the policy

        Returns:
            dict: Schedule details as a dictionary.

        Raises:
            SDKException: If 'backupType' is missing or if 'scheduleId' and 'policyId' are missing for MODIFY/DELETE operations.

        Usage:
            # Example 1: Get schedule payload for adding a schedule
            schedule_details = {'backupType': 'INCREMENTAL'}
            payload = payload_generator.get_schedule_payload(schedule_details)

            # Example 2: Get schedule payload for modifying a schedule
            schedule_details = {'backupType': 'INCREMENTAL', 'scheduleOperation': 'MODIFY', 'scheduleId': 123, 'policyId': 456}
            payload = payload_generator.get_schedule_payload(schedule_details)
        """
        # Validate the input
        if 'backupType' not in schedule_details:
            raise SDKException('Plan', '102', 'backupType is required for schedule configuration.')

        operation_type = schedule_details.get('scheduleOperation', 'ADD')
        if operation_type in ['MODIFY', 'DELETE']:
            if 'scheduleId' not in schedule_details or 'policyId' not in schedule_details:
                raise SDKException('Plan', '102', 'scheduleId and policyId are required for MODIFY / DELETE operations.')

        payload = dict()
        backup_type = schedule_details['backupType']

        # Set default values for the payload
        if backup_type == "TRANSACTIONLOG":
            payload['schedulePattern'] = {
                "scheduleFrequencyType": "AUTOMATIC",
                "maxBackupIntervalInMins": 240
            }
            payload['scheduleOption'] = {
                "useDiskCacheForLogBackups": False,
                "commitFrequencyInHours": 8,
                "logsDiskUtilizationPercent": 80,
                "logFilesThreshold": 50
            }
            payload['forDatabasesOnly'] = True
        elif backup_type == "INCREMENTAL":
            payload['schedulePattern'] = {
                "scheduleFrequencyType": "DAILY",
                "startTime": 75600,
                "frequency": 1
            }
            payload['forDatabasesOnly'] = False
        elif backup_type == "SYNTHETICFULL":
            payload['schedulePattern'] = {
                "scheduleFrequencyType": "AUTOMATIC",
                "startTime": 75600,
                "frequency": 90,
                "daysBetweenSyntheticFulls": 90
            }
            payload['forDatabasesOnly'] = False
            payload['scheduleName'] = "Synthetic Fulls"

        payload['scheduleOperation'] = operation_type

        # Update the payload with the provided input details
        # This will override the default values
        # This will also set advanced properties for schedule if provided in the input
        payload = self.update_payload(original_payload=payload, update_info_dict=schedule_details)

        return payload

    def get_rpo_payload(self, schedules: list[dict]) -> dict:
        """
        Method to get the payload for multiple schedules based on the provided configuration

        Args:
            schedules (list): List of dictionaries representing schedule configurations.
                              - Each dictionary should contain the following
                                  - backupType (str): Type of backup
                                  - scheduleOperation (str): Operation to perform on the schedule. (Default: ADD)

        Returns:
            dict: Full schedule payload as a dictionary.

        Usage:
            # Example: Get RPO payload for multiple schedules
            schedules = [
                {'backupType': 'INCREMENTAL'},
                {'backupType': 'TRANSACTIONLOG'}
            ]
            payload = payload_generator.get_rpo_payload(schedules)
        """
        schedules_payload = []

        for schedule_config in schedules:
            schedule_details = self.get_schedule_payload(schedule_config)
            schedules_payload.append(schedule_details)

        return {"schedules": schedules_payload}

    def get_create_server_plan_payload(self, plan_name: str, backup_destinations: List[dict], schedules: List[dict], **additional_params) -> dict:
        """
        Method to get a payload for creating a server plan.

        Args:
            plan_name          (str): Name of the backup plan.
            backup_destinations (list): List of dictionaries representing backup destinations.
            schedules           (list): List of dictionaries representing backup schedules.
            additional_params   (dict): Additional parameters for the plan. Include:
                                        - rpo_backup_window (list, optional): Backup window for RPO schedules.
                                        - full_backup_window (list, optional): Backup window for full backup schedules.
                                        - enable_backup_copy (bool, optional): Enable backup copy.
                                        - backup_copy_rpo_mins (int, optional): RPO for backup copy in minutes.
                                        - snap_retention_days (int, optional): Retention period in days.
                                        - snap_recovery_points (int, optional): Snap recovery point.

        Returns:
            dict: Payload for creating a backup plan.

        Usage:
            # Example: Get create server plan payload
            backup_destinations = [
                {'storage_name': 'StoragePool1', 'retentionPeriodDays': 60, 'backupDestinationName': 'PrimaryCopy'}
            ]
            schedules = [
                {'backupType': 'INCREMENTAL'}
            ]
            additional_params = {'snap_retention_days': 30}
            payload = payload_generator.get_create_server_plan_payload('MyPlan', backup_destinations, schedules, **additional_params)
        """
        plan_payload = {
            "planName": plan_name,
            "backupDestinations": self.get_backupdestinations_payload(backup_destinations),
            "rpo": {
                "backupFrequency": self.get_rpo_payload(schedules),
                "backupWindow": additional_params.get("rpo_backup_window", []),
                "fullBackupWindow": additional_params.get("full_backup_window", [])
            },
            "snapshotOptions": {
                "enableBackupCopy": additional_params.get("enable_backup_copy", True),
                "backupCopyRPOMins": additional_params.get("backup_copy_rpo_mins", 240)
            }
        }

        if snap_recovery_points := additional_params.get("snap_recovery_points"):
            plan_payload["snapshotOptions"]["snapRecoveryPoints"] = snap_recovery_points
            plan_payload["snapshotOptions"]["retentionRuleType"] = 'SNAP_RECOVERY_POINTS'
        else:
            plan_payload["snapshotOptions"]["retentionPeriodDays"] = additional_params.get("snap_retention_days", 30)
            plan_payload["snapshotOptions"]["retentionRuleType"] = 'RETENTION_PERIOD'

        return plan_payload

    def update_payload(self, original_payload: dict, update_info_dict: dict) -> dict:
        """
        Recursively update the original dictionary with the values from the update dictionary.

        This function handles nested dictionaries, allowing for updates at different levels of depth.

        Args:
            original_payload (dict): The original dictionary to be updated.
            update_info_dict (dict): The dictionary containing values for update.

        Returns:
            dict: The updated dictionary.

        Usage:
            # Example: Update a nested dictionary
            original = {'a': 1, 'b': {'c': 2, 'd': 3}}
            update = {'b': {'d': 4}, 'e': 5}
            updated = update_payload(original, update)
        """
        for key, value in update_info_dict.items():
            if isinstance(value, dict):
                original_payload[key] = self.update_payload(original_payload.get(key, {}), value)
            else:
                original_payload[key] = value
        return original_payload

class Plans(object):
    """Class for representing all the plans in the commcell.

    Attributes:
        _all_plans_props (Any): Placeholder for all plans properties.
        _commcell_object (object): Instance of the Commcell class.
        _cvpysdk_object (object): Instance of the cvpysdk class.
        _services (dict): Dictionary of service URLs.
        _update_response_ (callable): Method to update the response string.
        _PLANS (str): Service URL for plans.
        _V4_DC_PLANS (str): Service URL for v4 data center plans.
        _V4_PLANS (str): Service URL for v4 server plans.
        _V4_GLOBAL_PLANS (str): Service URL for v4 global server plans.
        _plans (dict): Dictionary of plans.
        _plans_cache (dict): Cache of plans.
        filter_query_count (int): Count of filter queries.

    Usage:
        >>> plans = Plans(commcell_object)
    """

    def __init__(self, commcell_object: 'Commcell') -> None:
        """Initialize object of Plans class.

        Args:
            commcell_object (object): Instance of the Commcell class.

        Returns:
            None
        """

        self._all_plans_props = None
        self._commcell_object = commcell_object

        self._cvpysdk_object = commcell_object._cvpysdk_object
        self._services = commcell_object._services
        self._update_response_ = commcell_object._update_response_

        self._PLANS = self._services['PLANS']
        self._V4_DC_PLANS = self._services['V4_DC_PLANS']
        self._V4_PLANS = self._services['V4_SERVER_PLANS']
        self._V4_GLOBAL_PLANS = self._services['V4_GLOBAL_SERVER_PLANS']
        self._V4_ARCHIVER_PLAN = self._services['V4_ARCHIVER_PLAN']
        self._V4_LAPTOP_PLANS = self._services['V4_LAPTOP_PLANS']
        self._plans = None
        self._plans_cache = None
        self.filter_query_count = 0
        self.refresh()


    def __str__(self) -> str:
        """Representation string consisting of all plans of the Commcell.

        Returns:
            str: String of all the plans for a commcell.
        """
        representation_string = "{:^5}\t{:^50}\n\n".format('S. No.', 'Plan')

        for index, plan in enumerate(self._plans):
            sub_str = '{:^5}\t{:30}\n'.format(index + 1, plan)
            representation_string += sub_str

        return representation_string.strip()


    def __repr__(self) -> str:
        """Representation string for the instance of the Plans class.

        Returns:
            str: A string representation of the Plans class instance.
        """
        return "Plans class instance for Commcell"


    def __len__(self) -> int:
        """Returns the number of the plans added to the Commcell.

        Returns:
            int: The number of plans in the Commcell.
        """
        return len(self.all_plans)


    def __getitem__(self, value: str) -> str:
        """Returns the name of the plan for the given plan ID or
            the details of the plan for given plan Name.

        Args:
            value (str): Name or ID of the plan.

        Returns:
            str: Name of the plan, if the plan id was given.
            dict: Dict of details of the plan, if plan name was given.

        Raises:
            IndexError: No plan exists with the given Name / Id.

        Usage:
            >>> plan_name = plans["plan_id"]
            >>> plan_details = plans["plan_name"]
        """
        value = str(value)

        if value in self.all_plans:
            return self.all_plans[value]
        else:
            try:
                return list(filter(lambda x: x[1]['id'] == value, self.all_plans.items()))[0][0]
            except IndexError:
                raise IndexError('No plan exists with the given Name / Id')


    def _get_plans(self, full_response: bool = False) -> dict:
        """Gets all the plans associated with the commcell.

        Args:
            full_response (bool): Flag to return complete response. Defaults to False.

        Returns:
            dict: Consists of all plans in the commcell.

                {
                    "plan1_name": plan1_id,
                    "plan2_name": plan2_id
                }

        Raises:
            SDKException:
                if response is empty.
                if response is not success.

        Usage:
            >>> plans = self._get_plans()
            >>> full_plans = self._get_plans(full_response=True)
        """
        flag, response = self._cvpysdk_object.make_request('GET', self._PLANS)

        if flag:
            plans = {}

            if response.json() and 'plans' in response.json():
                if full_response:
                    return response.json()

                name_count = {}

                for temp in response.json()['plans']:
                    temp_name = temp.get('plan', {}).get('planName', '').lower()
                    temp_company = temp.get('plan', {}).get('entityInfo', {}).get('companyName', '').lower()

                    if temp_name in name_count:
                        name_count[temp_name].add(temp_company)
                    else:
                        name_count[temp_name] = {temp_company}

                for temp in response.json()['plans']:
                    temp_name = temp.get('plan', {}).get('planName', '').lower()
                    temp_id = str(temp['plan']['planId']).lower()
                    temp_company = temp.get('plan', {}).get('entityInfo', {}).get('companyName', '').lower()

                    if len(name_count[temp_name]) > 1:
                        unique_key = f"{temp_name}_({temp_company})"
                    else:
                        unique_key = temp_name

                    plans[unique_key] = temp_id

            return plans
        else:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)


    def _get_plan_template(self, plan_sub_type: str, plan_type: str = "MSP") -> dict:
        """Gets the Plan subtype's JSON template.

        Args:
            plan_sub_type (str): Sub-type of plan to add.

                "Server"    -   Server Plans

                "FSServer"  -   File System Plans

                "Laptop"    -   Laptop Plans

            plan_type (str): Type of plan to add. Defaults to "MSP".

                default: "MSP"

        Returns:
            dict: JSON string of the Plan's template.

        Raises:
            SDKException:
                if type or subtype of the plan does not exist.
                if there is a failure in getting the template.

        Usage:
            >>> server_template = self._get_plan_template("Server")
            >>> laptop_template = self._get_plan_template("Laptop", plan_type="MSP")
        """
        if not (isinstance(plan_sub_type, str) and
                isinstance(plan_type, str)):
            raise SDKException('Plan', '101')
        else:
            template_url = self._services['GET_PLAN_TEMPLATE'] % (plan_type, plan_sub_type)

            flag, response = self._cvpysdk_object.make_request('GET', template_url)

            if flag:
                if response.json() and 'plan' in response.json():
                    return response.json()
                else:
                    raise SDKException('Plan', '102', 'Failed to get Plan template')
            else:
                response_string = self._update_response_(response.text)
                raise SDKException('Response', '101', response_string)


    def _get_fl_parameters(self, fl: list = None) -> str:
        """
        Returns the fl parameters to be passed in the mongodb caching api call

        Args:
            fl (list): List of columns to be passed in API request. Defaults to None.

        Returns:
            str: fl parameter string.

        Raises:
            SDKException: If an invalid column name is passed.

        Usage:
            >>> fl_params = self._get_fl_parameters(fl=['planName', 'planId'])
        """
        self.valid_columns = {
            'planName': 'plans.plan.planName',
            'planId': 'plans.plan.planId',
            'planType': 'plans.subtype',
            'description': 'plans.description',
            'numAssocEntities': 'plans.numAssocEntities',
            'rpoInMinutes': 'plans.rpoInMinutes',
            'numCopies': 'plans.numCopies',
            'planStatusFlag': 'plans.planStatusFlag',
            'storage': 'plans.storageResourcePoolMaps.resources.resourcePool',
            'companyName': 'plans.plan.entityInfo.companyName',
            'tags': 'tags'
        }
        default_columns = 'plans.plan.planName,plans.plan.planId'

        if fl:
            if all(col in self.valid_columns for col in fl):
                fl_parameters = f"&fl={default_columns},{','.join(self.valid_columns[column] for column in fl)}"
            else:
                raise SDKException('Plan', '102', 'Invalid column name passed')
        else:
            fl_parameters = f"&fl={default_columns},{','.join(column for column in self.valid_columns.values())}"

        return fl_parameters


    def _get_sort_parameters(self, sort: list = None) -> str:
        """
        Returns the sort parameters to be passed in the mongodb caching api call

        Args:
            sort (list): Contains the name of the column on which sorting will be performed and type of sort.
                           Valid sort type -- 1 for ascending and -1 for descending
                           e.g. sort = ['connectName','1']

        Returns:
            str: sort parameter string

        Raises:
            SDKException: If an invalid column name is passed.

        Usage:
            >>> sort_params = self._get_sort_parameters(sort=['planName', '1'])
        """
        sort_type = str(sort[1])
        col = sort[0]
        if col in self.valid_columns.keys() and sort_type in ['1', '-1']:
            sort_parameter = '&sort=' + self.valid_columns[col] + ':' + sort_type
        else:
            raise SDKException('Plan', '102', 'Invalid column name passed')
        return sort_parameter


    def _get_fq_parameters(self, fq: list = None) -> str:
        """
        Returns the fq parameters based on the fq list passed
        Args:
             fq (list): Contains the columnName, condition and value
                    e.g. fq = [['planName','contains', test'],['numAssocEntities','between', '0-1']]

        Returns:
            str: fq parameter string

        Raises:
            SDKException: If an invalid column name is passed or an invalid condition is passed.

        Usage:
            >>> fq_params = self._get_fq_parameters(fq=[['planName', 'contains', 'test']])
            >>> fq_params_between = self._get_fq_parameters(fq=[['numAssocEntities', 'between', '0-1']])
        """
        conditions = {"contains", "notContain", "eq", "neq", "gt", "lt"}
        params = []

        for column, condition, *value in fq or []:
            if column not in self.valid_columns:
                raise SDKException('Plan', '102', 'Invalid column name passed')

            # Handle 'tags' column separately
            if column == "tags" and condition == "contains":
                params.append(f"&tags={value[0]}")
            elif condition in conditions:
                params.append(f"&fq={self.valid_columns[column]}:{condition.lower()}:{value[0]}")
            elif condition == "isEmpty" and not value:
                params.append(f"&fq={self.valid_columns[column]}:in:null,")
            elif condition == "between" and value and "-" in value[0]:
                start, end = value[0].split("-", 1)
                params.append(f"&fq={self.valid_columns[column]}:gteq:{start}")
                params.append(f"&fq={self.valid_columns[column]}:lteq:{end}")
            else:
                raise SDKException('Plan', '102', 'Invalid condition passed')

        return "".join(params)


    def get_plans_cache(self, hard: bool = False, **kwargs) -> dict:
        """
        Returns plan cache in response.

        Args:
            hard (bool): Flag to perform hard refresh on plans cache. Defaults to False.
            **kwargs (dict):
                fl (list): List of columns to return in response (default: None).
                sort (list): Contains the name of the column on which sorting will be performed and type of sort.
                               Valid sort type: 1 for ascending and -1 for descending
                               e.g. sort = ['columnName', '1'] (default: None).
                limit (list): Contains the start and limit parameter value.
                                Default ['0', '100'].
                search (str): Contains the string to search in the commcell entity cache (default: None).
                fq (list): Contains the columnName, condition, and value.
                                e.g. fq = [['planName', 'contains', 'test'],
                                ['numAssocEntities', 'between', '0-1']] (default: None).

        Returns:
            dict: Dictionary of all the properties present in response.

        Raises:
            SDKException: If the response is not successful or if it fails to get the plans summary.

        Usage:
            >>> plans_cache = self.get_plans_cache()
            >>> plans_cache_hard = self.get_plans_cache(hard=True)
            >>> plans_cache_filtered = self.get_plans_cache(fl=['planName', 'planId'], sort=['planName', '1'], limit=['0', '50'], search='test', fq=[['planName', 'contains', 'test']])
        """
        # computing parameters
        fl_parameters = self._get_fl_parameters(kwargs.get('fl', None))
        fq_parameters = self._get_fq_parameters(kwargs.get('fq', None))
        limit = kwargs.get('limit', None)
        limit_parameters = f'start={limit[0]}&limit={limit[1]}' if limit else ''
        hard_refresh = '&hardRefresh=true' if hard else ''
        sort_parameters = self._get_sort_parameters(kwargs.get('sort', None)) if kwargs.get('sort', None) else ''

        # Search operation can only be performed on limited columns, so filtering out the columns on which search works
        searchable_columns = ["planName","planType","planStatusFlag","companyName","description"]
        search_parameter = (f'&search=tagName,tagValue,{",".join(self.valid_columns[col] for col in searchable_columns)}'
                            f':contains:{kwargs.get("search", None)}') if kwargs.get('search', None) else ''

        params = [
            limit_parameters,
            sort_parameters,
            fl_parameters,
            hard_refresh,
            search_parameter,
            fq_parameters
        ]
        request_url = f"{self._PLANS}?" + "".join(params)
        flag, response = self._cvpysdk_object.make_request("GET", request_url)

        if not flag:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

        plans_summary = {}
        if response.json() and 'plans' in response.json():
            self.filter_query_count = response.json().get('filterQueryCount',0)
            for plan in response.json()['plans']:
                name = plan.get("plan", {}).get("planName", None)
                company = plan.get('plan', {}).get('entityInfo', {}).get('companyName', None)

                plan_config = {
                    'planName':name,
                    'planId': plan.get('plan', {}).get('planId', None),
                    'planType': plan.get('subtype'),
                    'description': plan.get('description'),
                    'numCopies': plan.get('numCopies'),
                    'numAssocEntities': plan.get('numAssocEntities'),
                    'rpoInMinutes': plan.get('rpoInMinutes',0),
                    'planStatusFlag': plan.get('planStatusFlag'),
                    'companyName': company,
                    'tags': (plan.get('plan') or {}).get('tags') or []
                }
                if 'storageResourcePoolMaps' in plan and 'resources' in plan.get('storageResourcePoolMaps', {})[0]:
                    plan_config['resourcePool'] = [
                        resource.get('resourcePool', {}).get('resourcePoolName')
                        for resource in plan.get('storageResourcePoolMaps', {})[0].get('resources')
                    ]
                # Check if plan name already exists for a different company
                unique_name = name
                if name in plans_summary and plans_summary[name].get('companyName') != company:
                    unique_name = f"{name}_({company})"
                plans_summary[unique_name] = plan_config

            return plans_summary
        else:
            raise SDKException("Plan", "102", "Failed to get plans summary")


    @property
    def all_plans(self) -> dict:
        """Returns the dictionary consisting of all the plans added to the Commcell.

        Returns:
            dict: Consists of all the plans configured on the commcell.

                {
                    "plan1_name": plan1_id,

                    "plan2_name": plan2_id
                }

        Usage:
            >>> all_plans = plans.all_plans
        """
        return self._plans


    @property
    def all_plans_cache(self) -> dict:
        """Returns the dictionary consisting of all the plans cache present in mongoDB

        Returns:
            dict: Consists of all the plans configured on the commcell.

                {
                    "plan1_name":
                     {
                     id : <plan's id>,
                     Type : <type of plan>,
                     subtype : <sub type of plan>,
                     status: <status of the plan>,
                     numCopies: <number of copies>,
                     numAssocEntities: <associated Entities Count>,
                     RPO: <rpo in minutes>,
                     planStatusFlag: <status of plan>,
                     company: <name of the company plan belongs to>
                     },

                    "plan2_name":
                     {
                     id : <plan's id>,
                     Type : <type of plan>,
                     subtype : <sub type of plan>,
                     status: <status of the plan>,
                     numCopies: <number of copies>,
                     numAssocEntities: <associated Entities Count>,
                     RPO: <rpo in minutes>,
                     planStatusFlag: <status of plan>,
                     company: <name of the company plan belongs to>
                     },
                }

        Usage:
            >>> all_plans_cache = plans.all_plans_cache
        """
        if not self._plans_cache:
            self._plans_cache = self.get_plans_cache()
        return self._plans_cache


    def filter_plans(self, plan_type: str, company_name: str = None) -> dict:
        """
        Returns the dictionary consisting of specified type and company plans.

        Args:
            plan_type (str): Type of plan ['DLO', 'Server', 'Laptop', 'Database', 'FSServer', 'FSIBMiVTL', 'Snap', 'VSAServer', 'VSAReplication',
                                            'ExchangeUser', 'ExchangeJournal', 'Office365', 'Dynamics365', 'DataClassification', 'DataSecurity', 'Archiver']
            company_name (str): To filter plans based on the company. For Commcell, company_name = 'Commcell'. Default will return all plans

        Returns:
            dict: Consists of all the plans with specified types configured on the commcell.

                {
                    "plan1_name": plan1_id,
                    "plan2_name": plan2_id
                }

        Raises:
            SDKException:
                if input data type is not valid.
                if an invalid plan type is passed as a parameter.
                if failed to get the response.

        Usage:
            >>> server_plans = self.filter_plans("Server")
            >>> commcell_plans = self.filter_plans("Server", company_name="Commcell")
        """
        if not isinstance(plan_type, str):
            raise SDKException('Plan', '101')

        plan_type_lower = plan_type.lower()

        if plan_type_lower not in ["dlo", "server", "laptop", "database", "fsserver", "fsibmivtl", "snap",
                                   "vsaserver", "vsareplication", "exchangeuser", "exchangejournal",
                                   "office365", "dynamics365", "dataclassification", "datasecurity", "archiver"]:
            raise SDKException('Plan', '102', 'Invalid Plan Type Passed as Parameter')

        params = f"fq=plans.subtype%3Ain%3A{plan_type}&fl=plans.plan.planId%2Cplans.plan.planName%2Cplans.subtype%2Cplans.type"

        if company_name:
            company_id = (
                self._commcell_object.organizations.get(company_name).organization_id
                if company_name != 'Commcell' else 0
            )
            params += f"&fq=companyId%3Aeq%3A{company_id}"

        template_url = self._services['PLAN_SUMMARY'] % params

        flag, response = self._cvpysdk_object.make_request('GET', template_url)

        if flag:
            result = dict()
            if 'plans' in response.json():
                for plan in response.json()['plans']:
                    result[plan['plan']['name']] = plan['plan']['id']
            return result
        else:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)


    def has_plan(self, plan_name: str) -> bool:
        """Checks if a plan exists in the commcell with the input plan name.

        Args:
            plan_name (str): Name of the plan.

        Returns:
            bool: Boolean output whether the plan exists in the commcell or not.

        Raises:
            SDKException: If type of the plan name argument is not string.

        Usage:
            >>> has_plan = plans.has_plan("MyPlan")
        """
        if not isinstance(plan_name, str):
            raise SDKException('Plan', '101')

        return self._plans and plan_name.lower() in self._plans

    def get(self, plan_name: str) -> 'Plan':
        """Returns a plan object of the specified plan name.

        Args:
            plan_name (str): name of the plan

        Returns:
            object: instance of the Plan class for the the given plan name

        Raises:
            SDKException:
                if type of the plan name argument is not string

                if no plan exists with the given name

        Usage:
            plan = plans.get('MyPlan')
        """
        if not isinstance(plan_name, str):
            raise SDKException('Plan', '101')
        else:
            plan_name = plan_name.lower()

            if self.has_plan(plan_name):
                return Plan(
                    self._commcell_object,
                    plan_name,
                    self._plans[plan_name]
                )

            raise SDKException(
                'Plan', '102', 'No plan exists with name: {0}'.format(
                    plan_name)
            )


    def delete(self, plan_name: str) -> None:
        """Deletes the plan from the commcell.

        Args:
            plan_name (str): name of the plan to remove from the commcell

        Raises:
            SDKException:
                if type of the plan name argument is not string

                if failed to delete plan

                if response is empty

                if response is not success

                if no plan exists with the given name

        Usage:
            plans.delete('MyPlan')
        """
        if not isinstance(plan_name, str):
            raise SDKException('Plan', '101')
        else:
            plan_name = plan_name.lower()

            if self.has_plan(plan_name):
                plan_id = self._plans[plan_name]

                delete_plan = self._services['DELETE_PLAN'] % (plan_id)

                flag, response = self._cvpysdk_object.make_request('DELETE', delete_plan)

                if flag:
                    response_json = response.json()
                    if response_json is None or not isinstance(response_json, dict):
                        raise SDKException('Response', '102')
                    error_info = response_json
                    if isinstance(response_json.get('error'), list):
                        error_info = response_json['error'][0]['status']
                    elif isinstance(response_json.get('error'), dict):
                        error_info = response_json['error']
                    error_code = error_info.get('errorCode', 0)

                    if error_code != 0:
                        o_str = 'Failed to delete plan'
                        error_message = error_info.get('errorMessage', '')
                        o_str += '\nError: "{0}"'.format(error_message)
                        raise SDKException('Plan', '102', o_str)
                    else:
                        # initialize the plan again
                        # so the plan object has all the plan
                        self.refresh()
                        self._commcell_object.storage_policies.refresh()
                else:
                    response_string = self._update_response_(response.text)
                    raise SDKException('Response', '101', response_string)
            else:
                raise SDKException(
                    'Plan',
                    '102',
                    'No plan exists with name: {0}'.format(plan_name)
                )

    def add_archiver_plan(self, plan_name: str, copy_dict: list[dict], archiving_rules: dict, plan_sub_type: str = 'Archiver',
                          override_restrictions: dict = None, schedule_policy: dict = None):
        """
        Adds a new archiver plan to the commcell.
        Args:
            plan_name (str) -- name of the new plan to add
            plan_sub_type (str) -- Type of plan to add - Archiver
                Default: Archiver
            copy_dict (list<dict>) -- List of Dictionaries containing the copy details
                Example:
                [
                    {
                        "copyName": "Primary",
                        "retention": 6 (IN YEARS), (if not provided, Infinite is taken as default)
                        "storagePool": storage_pool_name,
                    }
                ]

            archiving_rules (dict) -- Dictionary containing archiving rules
                Example:
                {
                    "Method": "LAST_MODIFIED" / "LAST_ACCESSED,
                    "Duration": 91, (Last modified or last accessed duration)
                    "DurationUnit": "DAYS" / "MONTHS" / "YEARS",
                    "FileSize": 1024,
                    "FileSizeUnit": "KB" / "MB" / "GB",
                    "afterArchiving": "REPLACE_FILE_WITH_STUB" / "DELETE_THE_FILE"
                }
            override_restrictions (dict) <OPTIONAL> -- Dictionary containing override restrictions
            Example:
            {
                "storagePool": "OPTIONAL" / "MUST" / "NOT_ALLOWED",
                "RPO": "OPTIONAL" / "MUST" / "NOT_ALLOWED",
                "archivingRules": "OPTIONAL" / "MUST" / "NOT_ALLOWED",
            }

            schedule_policy (dict) <OPTIONAL> -- Dictionary containing schedule policy details
            Example:
            {
                "frequency": "MINUTES" / "HOURS" / "DAYS",
                "interval": 60, (Interval in minutes/hours/days) (if frequency is Minutes, it should be greater than 5)
                "starttime": HH:MM:SS (optional, default is 21:00:00) NOTE: Applicable only for DAYS frequency
            }
        NOTE: The schedule Policy support is only given for Minutes/Hours/Days frequency. Weeks/Months/Years frequency is not supported.
        Please use add_schedule function for the rest of the schedule configurations. Archive Window is also not supported.

        Returns:
            Plan object of the created plan
        Raises:
            SDKException:
                if input parameters are incorrect

                if Plan already exists

                if error in creating the plan
        """
        if plan_sub_type.lower() != 'archiver':
            raise SDKException('Plan', '101', "Plan subtype should be Archiver.")
        if self.has_plan(plan_name):
            raise SDKException('Plan', '102', 'Plan "{0}" already exists'.format(plan_name))
        request_copy_dict = []
        for copy in copy_dict:
            if not isinstance(copy, dict):
                raise SDKException('Plan', '101', 'Each copy should be a dictionary.')
            if 'copyName' not in copy or 'storagePool' not in copy:
                raise SDKException('Plan', '101', 'Each copy should contain copyName and storagePool.')
            if not isinstance(copy['copyName'], str) or not isinstance(copy['storagePool'], str):
                raise SDKException('Plan', '101', 'copyName and storagePool should be a string.')
            if 'retention' in copy and not isinstance(copy['retention'], int):
                raise SDKException('Plan', '101', 'retention should be an integer.')
            if not self._commcell_object.storage_pools.has_storage_pool(copy['storagePool']):
                raise SDKException('Plan', '102', 'Storage Pool does not exist in commcell.')
            if 'retention' not in copy:
                copy['retention'] = -1  # Infinite retention by default
            else:
                copy['retention'] = int(copy['retention'])*365
            if copy['retention']!= -1 and (copy['retention'] < ARCHIVER_PLAN_MIN_RETENTION):
                raise SDKException('Plan', '101', f'Retention period should be greater than 5 years.')

            storage_pool_obj = self._commcell_object.storage_pools.get(copy['storagePool'])
            storage_pool_id = int(storage_pool_obj.storage_pool_id)
            # Build new dictionary
            new_copy = {
                "backupDestinationName": copy["copyName"],
                "retentionPeriodDays": copy["retention"],
                "useExtendedRetentionRules": False,
                "overrideRetentionSettings": True,
                "backupStartTime": -1,
                "storagePool": {
                    "id": storage_pool_id,
                    "name": copy["storagePool"]
                }
            }

            request_copy_dict.append(new_copy)
        if not isinstance(archiving_rules['Method'], str) or archiving_rules['Method'].upper() not in ['LAST_MODIFIED', 'LAST_ACCESSED']:
            raise SDKException('Plan', '101', 'Method should be LAST_MODIFIED or LAST_ACCESSED.')
        if not isinstance(archiving_rules['DurationUnit'], str) or archiving_rules['DurationUnit'].upper() not in ['DAYS', 'MONTHS', 'YEARS']:
            raise SDKException('Plan', '101', 'DurationUnit should be DAYS, MONTHS or YEARS.')
        if not isinstance(archiving_rules['FileSizeUnit'], str) or archiving_rules['FileSizeUnit'].upper() not in ['KB', 'MB', 'GB']:
            raise SDKException('Plan', '101', 'FileSizeUnit should be KB, MB or GB.')
        if not isinstance(archiving_rules['afterArchiving'], str) or archiving_rules['afterArchiving'].upper() not in ['REPLACE_FILE_WITH_STUB', 'DELETE_THE_FILE']:
            raise SDKException('Plan', '101', 'afterArchiving should be REPLACE_FILE_WITH_STUB or DELETE_THE_FILE.')
        if not isinstance(archiving_rules['Duration'], int) or archiving_rules['Duration'] < 0:
            raise SDKException('Plan', '101', 'Duration should be a positive integer.')
        if not isinstance(archiving_rules['FileSize'], int) or archiving_rules['FileSize'] < 0:
            raise SDKException('Plan', '101', 'FileSize should be a positive integer.')

        if archiving_rules['DurationUnit'].upper() == 'YEARS':
            duration = int(archiving_rules['Duration']) * 365
        elif archiving_rules['DurationUnit'].upper() == 'MONTHS':
            duration = math.floor(int(archiving_rules['Duration']) * 30.41)
        else:
            duration = int(archiving_rules['Duration'])
        if archiving_rules['FileSizeUnit'].upper() == 'MB':
            file_size = int(archiving_rules['FileSize']) * 1024
        elif archiving_rules['FileSizeUnit'].upper() == 'GB':
            file_size = int(archiving_rules['FileSize']) * 1024 * 1024
        else:
            file_size = int(archiving_rules['FileSize'])

        request_archiving_rules = {
            "fileTimestampMethod": archiving_rules['Method'].upper(),
            "fileTimestamp": duration,
            "fileSize": file_size,
            "afterArchiving": archiving_rules['afterArchiving'].upper()
        }

        if override_restrictions:
            if not isinstance(override_restrictions, dict):
                raise SDKException('Plan', '101', 'override_restrictions should be a dictionary.')
            if not all(key in ['storagePool', 'RPO', 'archivingRules'] for key in override_restrictions.keys()):
                raise SDKException('Plan', '101', 'Invalid keys in override_restrictions.')
            if not all(value in ['OPTIONAL', 'MUST', 'NOT_ALLOWED'] for value in override_restrictions.values()):
                raise SDKException('Plan', '101', 'Invalid values in override_restrictions.')
            override_restrictions['backupContent'] = override_restrictions.get('backupContent', 'OPTIONAL')

        schedules = {
                "backupType": "INCREMENTAL",
                "forDatabasesOnly": False,
                "scheduleOperation": "ADD",
                "scheduleOption": {
                        "daysBetweenAutoConvert": 7
                }
        }
        if schedule_policy:
            if not isinstance(schedule_policy, dict):
                raise SDKException('Plan', '101', 'schedule_policy should be a dictionary.')
            if 'frequency' not in schedule_policy or 'interval' not in schedule_policy:
                raise SDKException('Plan', '101', 'schedule_policy should contain frequency and interval.')
            if not isinstance(schedule_policy['frequency'], str) or schedule_policy['frequency'].upper() not in ['MINUTES', 'HOURS', 'DAYS']:
                raise SDKException('Plan', '101', 'frequency should be MINUTES, HOURS or DAYS.')
            if not isinstance(schedule_policy['interval'], int) or schedule_policy['interval'] <= 0:
                raise SDKException('Plan', '101', 'interval should be a positive integer.')
            if schedule_policy['frequency'].upper() == 'MINUTES' and schedule_policy['interval'] < 5:
                raise SDKException('Plan', '101', 'Interval should be greater than 5 minutes for frequency MINUTES.')

            start_time = 75600  # 21:00:00 in seconds
            if schedule_policy['frequency'].upper() == 'MINUTES':
                schedule_frequency_type = 'MINUTES'
                interval = schedule_policy['interval']
            elif schedule_policy['frequency'].upper() == 'HOURS':
                schedule_frequency_type = 'MINUTES'
                interval = schedule_policy['interval'] * 60
            else:  # DAYS
                schedule_frequency_type = 'DAILY'
                if schedule_policy.get('starttime'):
                    h, m, s = map(int, schedule_policy['starttime'].split(':'))
                    start_time = h * 3600 + m * 60 + s
                interval = schedule_policy['interval']

            rpo = {
                "archiveFrequency": {
                    "scheduleFrequencyType": schedule_frequency_type,
                    "startTime": start_time,  # 21:00:00 in seconds
                    "frequency": interval
                },
                "archiveWindow": []
            }
            schedules['schedulePattern'] = {
                "scheduleFrequencyType": schedule_policy['frequency'] if schedule_policy['frequency'] == 'HOURS' else schedule_frequency_type,
                "startTime": start_time,  # 21:00:00 in seconds
                "frequency": interval
            }

        else:
            rpo = {
                "archiveFrequency": {
                "scheduleFrequencyType": "DAILY",
                "startTime": 75600,
                "frequency": 1
                },
                "archiveWindow": []
            }
            schedules['schedulePattern'] = {
                "scheduleFrequencyType": "DAILY",
                "startTime": 75600,  # 21:00:00 in seconds
                "frequency": 1
            }

        request_json = {
                "planName": plan_name,
                "backupDestinations": request_copy_dict,
                "rpo":  rpo,
                "backupFrequency": {
                    "schedules": [schedules]
                },
                "archivingRules": request_archiving_rules,
                "allowPlanOverride": True if override_restrictions else False,
            }
        if override_restrictions:
            request_json['overrideRestrictions'] = override_restrictions

        flag, response = self._cvpysdk_object.make_request('POST', self._V4_ARCHIVER_PLAN, request_json)
        if flag:
            if response.json():
                response_value = response.json()
                error_message = None
                error_code = None

                if 'errors' in response_value:
                    error_code = response_value['errors'][0]['status']['errorCode']
                    error_message = response_value['errors'][0]['status']['errorMessage']

                if error_code and error_code > 1:
                    o_str = 'Failed to create new Plan\nError: "{0}"'.format(
                        error_message
                    )
                    raise SDKException('Plan', '102', o_str)

                if 'plan' in response_value:
                    plan_name = response_value['plan']['name']
                    # initialize the plans again
                    self.refresh()

                    return self.get(plan_name)
                else:
                    o_str = ('Failed to create new plan due to error code: "{0}"\n'
                                'Please check the documentation for '
                                'more details on the error').format(error_code)

                    raise SDKException('Plan', '102', o_str)
            else:
                raise SDKException('Response', 102)
        else:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def add_exchange_plan(self, plan_name: str, plan_sub_type: str = 'ExchangeUser', **kwargs) -> 'Plan':
        """Adds a new exchange plan to the commcell.

        Args:
            plan_name           (str): name of the new plan to add
            plan_sub_type       (str): Type of plan to add - ExchangeUser or ExchangeJournal
                                         Default: ExchangeUser
            kwargs              (dict): Optional parameters for creating a plan
                Accepted Values:
                    retain_msgs_received_time           (int): Retain messages based on received time
                    retain_msgs_deletion_time           (int): Retain messages based on deletion time
                    enable_cleanup_archive_mailbox      (bool): Enable cleanup on archive mailbox
                    cleanup_msg_older_than              (int): Cleanup messages older than
                    cleanup_msg_larger_than             (int): Cleanup messages larger than
                    enable_content_search               (bool): Enable content indexing
                    enable_archive_on_archive_mailbox   (bool): Enable archive on archived mailbox
                    create_stubs                        (bool): Create stubs during cleanup
                    prune_stubs                         (bool): Prune stubs during cleanup
                    prune_msgs                          (bool): Prune messages during cleanup
                    number_of_days_src_pruning          (int): Number of days for source pruning
                    include_msgs_older_than             (int): Include messages older than for archiving
                    include_msgs_larger_than            (int): Inlcude messages larger than for archiving
                    exclude_folder_filter               (list): Exclude folder filter
                    include_folder_filter               (list): Include folder filter
                    enable_message_rules                (bool): Enable message rules
                    truncate_body                       (bool): Truncate body
                    truncate_body_to_size               (int): Size to which body should be truncated
                                                                 (default: 1024)
                    num_days_backup_version             (int): Number of days to retain backup versions
                                                                 (default:365)

        Returns:
            object: Plan object of the created plan

        Raises:
            SDKException:
                if input parameters are incorrect

                if Plan already exists

                if error in creating the plan

        Usage:
            plans.add_exchange_plan('MyExchangePlan')
            plans.add_exchange_plan('MyExchangePlan', plan_sub_type='ExchangeJournal')
            plans.add_exchange_plan('MyExchangePlan', retain_msgs_deletion_time=30)
            plans.add_exchange_plan('MyExchangePlan', enable_content_search=True, num_days_backup_version=730)
        """
        if plan_sub_type not in ['ExchangeUser', 'ExchangeJournal']:
            raise SDKException('Plan', '101', "Plan subtype should be ExchangeUser or ExchangeJournal.")
        elif self.has_plan(plan_name):
                raise SDKException('Plan', '102', 'Plan "{0}" already exists'.format(plan_name))
        request_json = self._get_plan_template(plan_sub_type)
        request_json['plan']['summary']['plan']['planName'] = plan_name
        exch_retention = request_json['plan']['exchange']['mbRetention']['detail']['emailPolicy']['retentionPolicy']
        exch_retention['numOfDaysForMediaPruning'] = kwargs.get('retain_msgs_deletion_time', -1)
        exch_retention['type'] = 1
        exch_retention['numOfDaysForMediaPruningForDeletedMb'] = -1
        if plan_sub_type == 'ExchangeUser':
            exch_arch = request_json['plan']['exchange']['mbArchiving']['detail']['emailPolicy']['archivePolicy']
            exch_cleanup = request_json['plan']['exchange']['mbCleanup']['detail']['emailPolicy']['cleanupPolicy']
            exch_cleanup['excludeFolderFilter']['folderPatternsSelected'].remove('Drafts')
            exch_cleanup['excludeFolderFilter']['folderPatternsAvailable'].append('Drafts')
            if kwargs.get('enable_message_rules'):
                exch_cleanup['enableMessageRules'] = True
            exclude_folders = kwargs.get('exclude_folder_filter', [])
            for folder in exclude_folders:
                if folder in exch_cleanup['excludeFolderFilter']['folderPatternsAvailable']:
                    exch_cleanup['excludeFolderFilter']['folderPatternsAvailable'].remove(folder)
                exch_cleanup['excludeFolderFilter']['folderPatternsSelected'].append(folder)
            include_folders = kwargs.get('include_folder_filter', [])
            exch_cleanup['includeFolderFilter']['folderPatternsSelected'] = []
            for folder in include_folders:
                if folder in exch_cleanup['includeFolderFilter']['folderPatternsAvailable']:
                    exch_cleanup['includeFolderFilter']['folderPatternsAvailable'].remove(folder)
                exch_cleanup['includeFolderFilter']['folderPatternsSelected'].append(folder)
            if kwargs.get('truncate_body'):
                exch_cleanup['truncateBody'] = True
                exch_cleanup['truncateBodyToSize'] = kwargs.get('truncate_body_to_size', 1024)
            exch_cleanup['archiveMailbox'] = kwargs.get('enable_cleanup_archive_mailbox', False)
            exch_cleanup['collectMsgsDaysAfter'] = kwargs.get('cleanup_msg_older_than', 0)
            exch_cleanup['collectMsgsLargerThan'] = kwargs.get('cleanup_msg_larger_than', 0)
            exch_cleanup['skipUnreadMsgs'] = kwargs.get('skip_unread_msgs', False)
            exch_cleanup['collectMsgWithAttach'] = kwargs.get('collect_msg_with_attach', False)
            exch_cleanup['createStubs'] = kwargs.get('create_stubs', True)
            exch_cleanup['pruneStubs'] = kwargs.get('prune_stubs', False)
            exch_cleanup['pruneMsgs'] = kwargs.get('prune_msgs', False)
            exch_cleanup['numOfDaysForSourcePruning'] = kwargs.get('number_of_days_src_pruning', 0)
            exch_arch['backupDeletedItemRetention'] = kwargs.get('backup_deleted_item_retention', False)
            if 'includeDiscoveryHoldsFolder' in kwargs:
                exch_arch['includeDiscoveryHoldsFolder'] = kwargs.get('include_discovery_holds_folder')
            if 'includePurgesFolder' in kwargs:
                exch_arch['includePurgesFolder'] = kwargs.get('include_purges_folder')
            if 'includeVersionsFolder' in kwargs:
                exch_arch['includeVersionsFolder'] = kwargs.get('include_versions_folder')
            exch_arch['includeOnlyMsgsWithAttachemts'] = kwargs.get('include_only_msgs_with_attachemts', False)
            exch_arch['includeMsgsOlderThan'] = kwargs.get('include_msgs_older_than', 0)
            exch_arch['includeMsgsLargerThan'] = kwargs.get('include_msgs_larger_than', 0)
            exch_arch['archiveMailbox'] = kwargs.get('enable_archive_on_archive_mailbox', False)
            exch_retention['numOfDaysForRetainingBackupVersions'] = kwargs.get('num_days_backup_version', 365)

            if 'retain_msgs_received_time' in kwargs and kwargs.get('retain_msgs_received_time') > 0:
                exch_retention['type'] = 0
                exch_retention['numOfDaysForMediaPruning'] = kwargs.get('retain_msgs_received_time')
        else:
            exch_arch = request_json['plan']['exchange']['mbJournal']['detail']['emailPolicy']['journalPolicy']
        exch_arch['contentIndexProps']['enableContentIndex'] = kwargs.get('enable_content_search', False)

        headers = self._commcell_object._headers.copy()
        headers['LookupNames'] = 'False'

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._PLANS, request_json, headers=headers
        )

        if flag:
            if response.json():
                response_value = response.json()
                error_message = None
                error_code = None

                if 'errors' in response_value:
                    error_code = response_value['errors'][0]['status']['errorCode']
                    error_message = response_value['errors'][0]['status']['errorMessage']

                if error_code > 1:
                    o_str = 'Failed to create new Plan\nError: "{0}"'.format(
                        error_message
                    )
                    raise SDKException('Plan', '102', o_str)

                if 'plan' in response_value:
                    plan_name = response_value['plan']['summary']['plan']['planName']

                    self.refresh()
                    self._commcell_object.storage_policies.refresh()
                    return self.get(plan_name)
                else:
                    o_str = ('Failed to create new plan due to error code: "{0}"\n'
                             'Please check the documentation for '
                             'more details on the error').format(error_code)

                    raise SDKException('Plan', '102', o_str)
            else:
                raise SDKException('Response', 102)
        else:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def create_server_plan(
        self, plan_name: str, backup_destinations: Union[List[dict], dict], schedules: Union[List[dict], dict]=None, **additional_params: Any
    ) -> 'Plan':
        """Method to create a server plan using V4 API

        Args:
            plan_name           (str): Name of the plan to create.
            backup_destinations (list/dict): List of dictionaries representing backup destinations.
            schedules           (list or dict, optional): List of dictionaries representing backup schedules. Defaults to None.
            additional_params   (dict): Additional parameters for creating a plan.

        Returns:
            object: The created plan object.

        Raises:
            SDKException: If failed to create new V4 Server Plan.

        Usage:
            # specify just storage and rest use default values
            Plans.create_server_plan(plan_name='test_plan', backup_destinations={"storage_name": "Backup Storage"})

            # specify storage name and retention period
            Plans.create_server_plan(plan_name='test_plan', backup_destinations={"storage_name": "Backup Storage", "retentionPeriodDays": 30})

            # create plan with aux copies
            Plans.create_server_plan(plan_name='test_plan', backup_destinations=[
                {"storage_name": "Backup Storage 1"},
                {"storage_name": "Backup Storage 2", "backupDestinationName": "Aux Copy 1"},
            ])

            # create elastic plan
            Plans.create_server_plan(plan_name='test_plan', backup_destinations={"storage_name": "Backup Storage", "region_name": "asia"})

            # create elastic plan with multiple regions and multiple copies in each region
            Plans.create_server_plan(plan_name='test_plan', backup_destinations=[
                {"storage_name": "Backup Storage 1", "region_name": "asia"},
                {"storage_name": "Backup Storage 2", "region_name": "asia", "backupDestinationName": "Aux Copy Name"},
                {"storage_name": "Backup Storage 3", "region_name": "africa"},
                {"storage_name": "Backup Storage 4", "region_name": "africa", "backupDestinationName": "Aux Copy Name"}
            ])

            # create plan with default schedules
            Plans.create_server_plan(plan_name='test_plan', backup_destinations={"storage_name": "Backup Storage"})

            # create plan with no schedules
            Plans.create_server_plan(plan_name='test_plan', backup_destinations={"storage_name": "Backup Storage"}, schedules=[])

            # create plan with schedules based on backup type and rest use default values
            Plans.create_server_plan(plan_name='test_plan', backup_destinations={"storage_name": "Backup Storage"}, schedules={"backupType": "INCREMENTAL"})
            Plans.create_server_plan(plan_name='test_plan', backup_destinations={"storage_name": "Backup Storage"}, schedules={"backupType": "FULL"})
            Plans.create_server_plan(plan_name='test_plan', backup_destinations={"storage_name": "Backup Storage"}, schedules={"backupType": "TRANSACTIONLOG"})

            # specify agents for schedules
            Plans.create_server_plan(plan_name='test_plan', backup_destinations={"storage_name": "Backup Storage"}, schedules={"backupType": "INCREMENTAL", "forDatabasesOnly": False})
            Plans.create_server_plan(plan_name='test_plan', backup_destinations={"storage_name": "Backup Storage"}, schedules={"backupType": "FULL", "forDatabasesOnly": True})

            # create plan with multiple schedules
            Plans.create_server_plan(plan_name='test_plan', backup_destinations={"storage_name": "Backup Storage"}, schedules=[
                {"backupType": "INCREMENTAL"},
                {"backupType": "FULL", "forDatabasesOnly": True},
                {"backupType": "TRANSACTIONLOG"}
            ])

            # advance properties for schedules
            Plans.create_server_plan(plan_name='test_plan', backup_destinations={"storage_name": "Backup Storage"}, schedules={"backupType": "TRANSACTIONLOG", "scheduleOption": {"useDiskCacheForLogBackups": True}})

            # specify pattern and start time for schedule
            Plans.create_server_plan(plan_name='test_plan', backup_destinations={"storage_name": "Backup Storage"}, schedules={
                "backupType": "INCREMENTAL",
                "schedulePattern": {
                    "scheduleFrequencyType": "DAILY",
                    "startTime": 75600,
                    "frequency": 1
                }
            })

            # For Global Plans, backup_destinations input should be in the following format:
            # Example #1: For Single Copy
            backup_destinations = {
                "storageTemplateTags": [
                    {
                        "name": "Tag Name",
                        "value": "Tag Value"
                    }
                ]
            }
            Plans.create_server_plan(plan_name='test_plan', backup_destinations=backup_destinations, gcm_options={"commcells": [{"id": 1}]})

            # Example #2: For Multiple Copies
            backup_destinations = [
                {
                    'storageTemplateTags': [
                        {
                            'name': 'Tag Name 1',
                            'value': 'Tag Value 1'
                        }
                    ]
                },
                {
                    'backupDestinationName': 'Aux Copy Name',
                    'storageTemplateTags': [
                        {
                            'name': 'Tag Name 2',
                            'value': 'Tag Value 2'
                        }
                    ]
                }
            ]
            Plans.create_server_plan(plan_name='test_plan', backup_destinations=backup_destinations, gcm_options={"commcells": [{"id": 1}]})
        """
        if schedules is None:
            schedules = [
                {'backupType': 'INCREMENTAL'},
                {'backupType': 'TRANSACTIONLOG'},
            ]  # default schedules

        if isinstance(backup_destinations, dict):
            backup_destinations = [backup_destinations]

        if isinstance(schedules, dict):
            schedules = [schedules]

        request_json = _PayloadGeneratorPlanV4(self._commcell_object).get_create_server_plan_payload(
            plan_name, backup_destinations, schedules, **additional_params
        )

        if gcm_options := additional_params.get('gcm_options'):
            service_commcell_ids = gcm_options.get('commcells', [])  # [{'id': 1}, {'id': 2}]
            apply_on_all_commcells = False if service_commcell_ids else True
            request_json = {
                "globalConfigInfo": {
                    "commcells": service_commcell_ids,
                    "scope": "",
                    "scopeFilterQuery": "",
                    "applyOnAllCommCells": apply_on_all_commcells
                },
                "plan": request_json
            }

        endpoint = self._V4_GLOBAL_PLANS if gcm_options else self._V4_PLANS
        flag, response = self._cvpysdk_object.make_request('POST', endpoint, request_json)

        if flag:
            if response.json():
                response_value = response.json()
                if 'errors' in response_value:
                    error_message = response_value.get('errors', [{}])[0].get('errorMessage')
                    error_code = response_value.get('errors', [{}])[0].get('errorCode', 0)
                else:
                    error_message = response_value.get('errorMessage')
                    error_code = response_value.get('errorCode', 0)

                # corner case condition
                if error_code == 587207454:
                    raise SDKException('Plan', '102', f'Successfully created plan {response_value["plan"]["name"]} '
                                                      f'with error: {error_message}')
                if error_code != 0:
                    raise SDKException('Plan', '102', f'Failed to create new V4 Server Plan\nError: "{error_message}"')

                plan_name = response_value['plan']['name']

                self.refresh()
                self._commcell_object.policies.refresh()

                # refresh storage policies and schedule policies, if refreshing policies is not enough
                # self._commcell_object.storage_policies.refresh()
                # self._commcell_object.schedule_policies.refresh()

                return self.get(plan_name)
            else:
                raise SDKException('Response', '102')
        else:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def create_laptop_plan(
        self,
        plan_name: str,
        storage_pool_name: str,
        backup_frequency: int = 480,
        allowed_features: Optional[Dict[str, Any]] = None,
        backup_content: Optional[Dict[str, Any]] = None,
        retention: Optional[Dict[str, Any]] = None,
        network_resources: Optional[Dict[str, Any]] = None,
        alerts: Optional[List[Dict[str, Any]]] = None,
        allow_plan_override: bool = False,
        override_restrictions: Optional[Dict[str, Any]] = None,
    ) -> 'Plan':
        """Create a Laptop plan using the V4 LaptopPlan API.

        Args:
            plan_name: Name of the Laptop plan.
            storage_pool_name: Existing storage pool for the primary destination.
            backup_frequency: Backup frequency in minutes; defaults to 480.
            allowed_features: Optional V4 ``allowedFeatures`` properties.
            backup_content: Optional V4 ``backupContent`` properties.
            retention: Optional V4 ``retention`` properties.
            network_resources: Optional V4 ``networkResources`` properties.
            alerts: Optional list of V4 alert identifiers and names.
            allow_plan_override: Whether derived plans may override this plan.
            override_restrictions: Optional V4 ``overrideRestrictions`` properties.

        Returns:
            The created Laptop plan.

        Raises:
            SDKException: If input is invalid or the V4 API rejects the request.
        """
        if not isinstance(plan_name, str) or not plan_name:
            raise SDKException('Plan', '101', 'plan_name must be a non-empty string.')
        if not isinstance(storage_pool_name, str) or not storage_pool_name:
            raise SDKException('Plan', '101', 'storage_pool_name must be a non-empty string.')
        if not isinstance(backup_frequency, int) or backup_frequency < 0:
            raise SDKException('Plan', '101', 'backup_frequency must be a non-negative integer.')

        storage_pool = self._commcell_object.storage_pools.get(storage_pool_name)
        request_json = {
            'planName': plan_name,
            'storageAndSchedule': {
                'primaryStorage': {
                    'id': int(storage_pool.storage_pool_id),
                    'name': storage_pool.storage_pool_name,
                },
                'backupFrequency': backup_frequency,
            },
            'allowPlanOverride': allow_plan_override,
        }
        optional_fields = {
            'allowedFeatures': allowed_features,
            'backupContent': backup_content,
            'retention': retention,
            'networkResources': network_resources,
            'alerts': alerts,
            'overrideRestrictions': override_restrictions,
        }
        request_json.update({key: value for key, value in optional_fields.items() if value is not None})

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._V4_LAPTOP_PLANS, request_json
        )
        if not flag:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)
        if not response.json():
            raise SDKException('Response', '102')

        response_value = response.json()
        errors = response_value.get('errors') or []
        if errors:
            error = errors[0]
            error_code = error.get('errorCode', error.get('status', {}).get('errorCode', 0))
            error_message = error.get('errorMessage', error.get('status', {}).get('errorMessage', ''))
            if error_code:
                raise SDKException(
                    'Plan', '102', f'Failed to create V4 Laptop Plan: {error_message}'
                )

        created_plan = response_value.get('plan') or response_value.get('data') or {}
        created_plan_name = created_plan.get('name') or created_plan.get('planName') or plan_name
        self.refresh()
        self._commcell_object.policies.refresh()
        return self.get(created_plan_name)

    def add(self,
            plan_name: str,
            plan_sub_type: str,
            storage_pool_name: str=None,
            sla_in_minutes: int=1440,
            override_entities: dict=None) -> 'Plan':
        """Adds a new Plan to the CommCell.

        Args:
            plan_name           (str): name of the new plan to add.
            plan_sub_type       (str): Type of plan to add.
            storage_pool_name   (str): name of the storage pool to be used for the plan. Defaults to None.
            sla_in_minutes      (int): Backup SLA in hours. Defaults to 1440.
            override_entities   (dict): Specify the entities with respective inheritance values. Defaults to None.

        Returns:
            object: instance of the Plan class created by this method.

        Raises:
            SDKException:
                if input parameters are incorrect.
                if Plan already exists.

        Usage:
            # Adds a new Server Plan to the CommCell
            Plans.add(plan_name='test_plan', plan_sub_type='Server', storage_pool_name='test_storage_pool')

            # Adds a new File System Plan to the CommCell
            Plans.add(plan_name='test_plan', plan_sub_type='FSServer', storage_pool_name='test_storage_pool')

            # Adds a new Laptop Plan to the CommCell
            Plans.add(plan_name='test_plan', plan_sub_type='Laptop', storage_pool_name='test_storage_pool')

            # Adds a new Exchange Mailbox Plan to the CommCell
            Plans.add(plan_name='test_plan', plan_sub_type='ExchangeUser', storage_pool_name='test_storage_pool')

            # Adds a new Plan to the CommCell with override entities
            override_entities = {
                'privateEntities': [1, 4],
                'enforcedEntities': [256, 512, 1024]
            }
            Plans.add(plan_name='test_plan', plan_sub_type='Server', storage_pool_name='test_storage_pool', override_entities=override_entities)
        """
        if not (isinstance(plan_name, str) and
                isinstance(plan_sub_type, str)):
            raise SDKException('Plan', '101')
        else:
            if self.has_plan(plan_name):
                raise SDKException(
                    'Plan', '102', 'Plan "{0}" already exists'.format(plan_name)
                )
        storage_pool_obj = self._commcell_object.storage_pools.get(
            storage_pool_name)
        is_dedupe = True
        if 'dedupDBDetailsList' not in storage_pool_obj._storage_pool_properties['storagePoolDetails']:
            is_dedupe = False

        request_json = self._get_plan_template(plan_sub_type, "MSP")
        if plan_sub_type == "Laptop" and 'accessPolicies' in request_json['plan']['laptop']:
            del request_json['plan']['laptop']['accessPolicies']

        request_json['plan']['summary']['rpoInMinutes'] = sla_in_minutes
        request_json['plan']['summary']['description'] = "Created from CvPySDK."
        request_json['plan']['summary']['plan']['planName'] = plan_name

        template_schedules = [schedule['subTask']['subTaskName'] for schedule in request_json['plan']['schedule']['subTasks']]
        if 'Synthetic Fulls' in template_schedules:
            synth_full_index = template_schedules.index('Synthetic Fulls')
            request_json['plan']['schedule']['subTasks'][synth_full_index]['options']['commonOpts'][
                'automaticSchedulePattern'].update({
                    'minBackupInterval': 0,
                    'maxBackupIntervalMinutes': 0,
                    'minSyncInterval': 0,
                    'minSyncIntervalMinutes': 0
                })
            request_json['plan']['schedule']['subTasks'][synth_full_index]['options']['commonOpts'][
                'automaticSchedulePattern']['ignoreOpWindowPastMaxInterval'] = True
        del request_json['plan']['schedule']['task']['taskName']
        request_json['plan']['storage']['copy'][0]['useGlobalPolicy'] = {
            "storagePolicyId": int(storage_pool_obj.storage_pool_id)
        }
        if is_dedupe:
            request_json['plan']['storage']['copy'][0]['dedupeFlags'][
                'useGlobalDedupStore'] = 1
        else:
            del request_json['plan']['storage']['copy'][0]['storagePolicyFlags']
            del request_json['plan']['storage']['copy'][0]['dedupeFlags'][
                'enableDeduplication']
            del request_json['plan']['storage']['copy'][0]['dedupeFlags'][
                'enableClientSideDedup']
            del request_json['plan']['storage']['copy'][0]['DDBPartitionInfo']
            request_json['plan']['storage']['copy'][0]['extendedFlags'] = {
                'useGlobalStoragePolicy': 1
                }

        # Configurations for database and snap addons
        if plan_sub_type == "Server" and 'database' in request_json['plan']:
            request_json['plan']['database']['storageLog']['copy'][0]['dedupeFlags'][
                'useGlobalDedupStore'] = 1
            request_json['plan']['database']['storageLog']['copy'][0].pop(
                'DDBPartitionInfo', None
            )
            request_json['plan']['database']['storageLog']['copy'][0]['dedupeFlags'][
                'useGlobalPolicy'] = {
                    "storagePolicyId": int(storage_pool_obj.storage_pool_id)
                }

            # From SP36, snap copy wont be created by default during plan creation or present in the template
            if len(request_json['plan']['storage']['copy']) > 1:
                request_json['plan']['storage']['copy'][1]['extendedFlags'] = {
                    'useGlobalStoragePolicy': 1
                }
                request_json['plan']['storage']['copy'][1]['useGlobalPolicy'] = {
                    "storagePolicyId": int(storage_pool_obj.storage_pool_id)
                }

        # Enable full backup schedule
        if plan_sub_type != "Laptop":
            for subtask in request_json['plan']['schedule']['subTasks']:
                if 'flags' in subtask['subTask'] and subtask['subTask']['flags'] == 65536:
                    import copy
                    full_schedule = copy.deepcopy(subtask)
                    del copy
                    full_schedule['subTask'].update({
                        'subTaskName': 'Full backup schedule',
                        'flags': 4194304
                    })
                    full_schedule['pattern'].update({
                        'freq_type': 4,
                        'freq_interval': 1,
                        'name': 'Full backup schedule',
                        'active_end_time': 0
                    })
                    full_schedule['options']['backupOpts']['backupLevel'] = 'FULL'
                    request_json['plan']['schedule']['subTasks'].append(full_schedule)
                    break

        if isinstance(override_entities, dict):
            request_json['plan']['summary']['restrictions'] = 0
            request_json['plan']['inheritance'] = {
                'isSealed': False
            }

            if 'enforcedEntities' in override_entities:
                request_json['plan']['inheritance']['enforcedEntities'] = override_entities[
                    'enforcedEntities']

            if 'privateEntities' in override_entities:
                request_json['plan']['inheritance']['privateEntities'] = override_entities[
                    'privateEntities']
        else:
            request_json['plan']['summary']['restrictions'] = 1
            request_json['plan']['inheritance'] = {
                'isSealed': True
            }

        headers = self._commcell_object._headers.copy()
        headers['LookupNames'] = 'False'

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._PLANS, request_json, headers=headers
        )

        if flag:
            if response.json():
                response_value = response.json()
                error_message = None
                error_code = None

                if 'errors' in response_value:
                    error_code = response_value['errors'][0]['status']['errorCode']
                    error_message = response_value['errors'][0]['status']['errorMessage']

                if error_code > 1:
                    o_str = 'Failed to create new Plan\nError: "{0}"'.format(
                        error_message
                    )
                    raise SDKException('Plan', '102', o_str)

                if 'plan' in response_value:
                    plan_name = response_value['plan']['summary']['plan']['planName']

                    # initialize the plans again
                    # so that the plans object has all the plans
                    self.refresh()
                    # with plan delete storage policy associated might be deleted
                    # initialize storage policy again
                    self._commcell_object.storage_policies.refresh()

                    return self.get(plan_name)
                else:
                    o_str = ('Failed to create new plan due to error code: "{0}"\n'
                             'Please check the documentation for '
                             'more details on the error').format(error_code)

                    raise SDKException('Plan', '102', o_str)
            else:
                raise SDKException('Response', 102)
        else:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def get_eligible_plans(self, entities: dict) -> dict:
        """Returns dict of plans that are eligible for the specified entities

        Args:
            entities (dict): dictionary containing entities as keys and
                             their respective IDs as values
                             {
                                 'clientId': id,
                                 'appId': id,
                                 'backupsetId': id
                             }

        Returns:
            dict: dict of eligible plans

        Raises:
            SDKException:
                if there is an error in the response

        Usage:
            >>> entities = {'clientId': 1, 'appId': 2, 'backupsetId': 3}
            >>> plans = commcell_object.plans.get_eligible_plans(entities)
        """
        query = ''
        for i in entities:
            query += '{0}={1}&'.format(i, entities[i])
        requset_url = self._services['ELIGIBLE_PLANS'] % query[0:-1]
        flag, response = self._cvpysdk_object.make_request('GET', requset_url)
        del query

        if flag:
            plans = {}

            if response.json() and 'plans' in response.json():
                response_value = response.json()['plans']

                for temp in response_value:
                    temp_name = temp['plan']['planName'].lower()
                    temp_id = str(temp['plan']['planId']).lower()
                    plans[temp_name] = temp_id

            return plans
        else:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def get_supported_solutions(self) -> dict:
        """Method to get supported solutions for plans

        Returns:
            dict: Dictionary of supported solutions.

        Raises:
            SDKException:
                if there is an error in the response

        Usage:
            >>> solutions = commcell_object.plans.get_supported_solutions()
        """
        flag, response = self._cvpysdk_object.make_request(
            'GET',
            self._services['PLAN_SUPPORTED_SOLUTIONS']
        )

        if not flag:
            raise SDKException('Response', '101', self._update_response_(response.text))

        if response.json() and 'id' in response.json():
            return {solution['name']: solution['id'] for solution in response.json()['id']}
        else:
            raise SDKException('Response', '102')

    def refresh(self, **kwargs: Any) -> None:
        """
        Refresh the list of plans on this commcell.

        Args:
            **kwargs (dict):
                mongodb (bool): Flag to fetch plans cache from MongoDB (default: False).
                hard (bool): Flag to hard refresh MongoDB cache for this entity (default: False).

        Usage:
            >>> commcell_object.plans.refresh()
            >>> commcell_object.plans.refresh(mongodb=True, hard=True)
        """
        mongodb = kwargs.get('mongodb', False)
        hard = kwargs.get('hard', False)

        self._plans = self._get_plans()
        if mongodb:
            self._plans_cache = self.get_plans_cache(hard=hard)

    def add_data_classification_plan(self, plan_name: str, index_server: str, target_app: TargetApps = TargetApps.FSO, **kwargs: Any) -> 'Plan':
        """Adds data classification plan to the commcell

        Args:
            plan_name (str): Name of plan
            index_server (str): Index server name
            target_app (TargetApps): Target app for this plan
                                     cvpysdk.activateapps.constants.TargetApps
            **kwargs:
                index_content (bool): Specifies whether to index content or not to index server
                content_analyzer (list): list of Content analyzer client name
                entity_list (list): list of entities which needs to be extracted
                classifier_list (list): list of classifier which needs to be classified
                enable_ocr (bool): specifies whether OCR is enabled or not
                ocr_language (int): Language to be used when doing OCR
                                        Default : English (Value-1)

                 Supported Languages:

                            ENGLISH = 1,
                            HEBREW = 2,
                            SPANISH = 3,
                            FRENCH = 4,
                            ITALIAN = 5,
                            DANISH = 6

                include_docs (str): Include documents type separated by comma
                exclude_path (list): List of paths which needs to be excluded
                min_doc_size (int): Minimum document size in MB
                max_doc_size (int): Maximum document size in MB

        Returns:
            object: Plan object

        Raises:
            SDKException:
                if input is not valid
                if failed to create plan
                if failed to find entities/classifier details

        Usage:
            >>> plan = commcell_object.plans.add_data_classification_plan(
            ...     plan_name='My Data Classification Plan',
            ...     index_server='index_server_name',
            ...     target_app=TargetApps.FSO,
            ...     index_content=True,
            ...     content_analyzer=['content_analyzer_client'],
            ...     entity_list=['entity1', 'entity2'],
            ...     classifier_list=['classifier1', 'classifier2'],
            ...     enable_ocr=True,
            ...     ocr_language=1,
            ...     include_docs='pdf,doc',
            ...     exclude_path=['/path/to/exclude'],
            ...     min_doc_size=1,
            ...     max_doc_size=10
            ... )
        """
        extraction_policy_list = []
        if not (isinstance(plan_name, str)):
            raise SDKException('Plan', '101')
        request_json = self._get_plan_template("DataClassification", "MSP")
        request_json['plan']['summary']['description'] = "DC Plan Created from CvPySDK."
        request_json['plan']['summary']['plan']['planName'] = plan_name
        request_json['plan']['options'] = {
            "enableThreatAnalysis": False,
            "targetApps": [
                target_app.value
            ]
        }
        if index_server is not None:
            # change to support SaaS and unification project
            index_server_client_id = self._commcell_object.index_servers.get(index_server).index_server_client_id
            request_json['plan']['eDiscoveryInfo']['analyticsIndexServer'] = {
                'clientId': index_server_client_id
            }
        if target_app.value == TargetApps.FSO.value:
            del request_json['plan']['ciPolicy']['detail']['ciPolicy']['filters']
            request_json['plan']['ciPolicy']['detail']['ciPolicy']['opType'] = PlanConstants.INDEXING_ONLY_METADATA
        elif target_app.value == TargetApps.SDG.value:
            if 'content_analyzer' in kwargs:
                # change to support SaaS and unification project
                ca_list = []
                for ca in kwargs.get('content_analyzer', []):
                    ca_client_id = self._commcell_object.content_analyzers.get(ca).client_id
                    ca_list.append({
                        'clientId': ca_client_id
                    })
                request_json['plan']['eDiscoveryInfo']['contentAnalyzerClient'] = ca_list
            if 'entity_list' not in kwargs and 'classifier_list' not in kwargs:
                raise SDKException('Plan', '104')
            activate_obj = self._commcell_object.activate
            if 'entity_list' in kwargs or 'classifier_list' in kwargs:
                entity_mgr_obj = activate_obj.entity_manager()
                if 'classifier_list' in kwargs:
                    entity_mgr_obj.refresh() # to get the latest classifiers
                # classifier is also an activate entity with type alone different so append this to entity list itself
                entity_list = []
                for entity in kwargs.get('entity_list', []):
                    entity_list.append(entity)
                for entity in kwargs.get('classifier_list', []):
                    entity_list.append(entity)
                for entity in entity_list:
                    entity_obj = entity_mgr_obj.get(entity)
                    extraction_policy_list.append(entity_obj.container_details)

            request_json['plan']['eePolicy']['policyType'] = 3
            request_json['plan']['eePolicy']['flags'] = 8
            request_json['plan']['eePolicy']['detail'] = {
                "eePolicy": {
                    "copyPrecedence": 0,
                    "extractionPolicyType": 6,  # container entities
                    "extractionPolicy": {
                        "extractionPolicyList": extraction_policy_list
                    }

                }
            }
            request_json['plan']['ciPolicy']['detail']['ciPolicy']['opType'] = kwargs.get(
                'index_content', PlanConstants.INDEXING_ONLY_METADATA)
            if 'enable_ocr' in kwargs:
                request_json['plan']['ciPolicy']['detail']['ciPolicy']['enableImageExtraction'] = kwargs.get(
                    'enable_ocr', False)
                request_json['plan']['ciPolicy']['detail']['ciPolicy']['ocrLanguages'] = [kwargs.get('ocr_language', 1)]
            if 'include_docs' in kwargs:
                request_json['plan']['ciPolicy']['detail']['ciPolicy']['filters']['fileFilters']['includeDocTypes'] = kwargs.get(
                    'include_docs', PlanConstants.DEFAULT_INCLUDE_DOC_TYPES)
            if 'min_doc_size' in kwargs:
                request_json['plan']['ciPolicy']['detail']['ciPolicy']['filters']['fileFilters']['minDocSize'] = kwargs.get(
                    'min_doc_size', PlanConstants.DEFAULT_MIN_DOC_SIZE)
            if 'max_doc_size' in kwargs:
                request_json['plan']['ciPolicy']['detail']['ciPolicy']['filters']['fileFilters'][
                    'maxDocSize'] = kwargs.get('max_doc_size', PlanConstants.DEFAULT_MAX_DOC_SIZE)
            if 'exclude_path' in kwargs:
                request_json['plan']['ciPolicy']['detail']['ciPolicy']['filters']['fileFilters'][
                    'excludePaths'] = kwargs.get('exclude_path', PlanConstants.DEFAULT_EXCLUDE_LIST)

        headers = self._commcell_object._headers.copy()
        headers['LookupNames'] = 'False'

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._PLANS, request_json, headers=headers
        )

        if flag:
            if response.json():
                response_value = response.json()
                error_message = None
                error_code = None

                if 'errors' in response_value:
                    error_code = response_value['errors'][0]['status']['errorCode']
                    error_message = response_value['errors'][0]['status']['errorMessage']

                if error_code > 1:
                    o_str = 'Failed to create new Plan\nError: "{0}"'.format(
                        error_message
                    )
                    raise SDKException('Plan', '102', o_str)

                if 'plan' in response_value:
                    plan_name = response_value['plan']['summary']['plan']['planName']
                    # initialize the plans again
                    self.refresh()

                    return self.get(plan_name)
                else:
                    o_str = ('Failed to create new plan due to error code: "{0}"\n'
                             'Please check the documentation for '
                             'more details on the error').format(error_code)

                    raise SDKException('Plan', '102', o_str)
            else:
                raise SDKException('Response', 102)
        else:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def add_data_posture_plan(
            self, plan_name: str, entity_list: Optional[List[str]] = None, **kwargs: Any) -> 'Plan':
        """Create a Data Posture 360 plan.

        Args:
            plan_name: Unique plan name.
            entity_list: Names of the entities to detect. Alternatively pass ``entity_ids``.
            **kwargs: Optional DC-plan settings: ``entity_ids`` (list of positive ints),
                ``classifier_list`` or ``classifier_ids``, ``schedule`` (V4 schedule dict),
                ``include_docs``, ``exclude_path``, ``min_doc_size``, ``max_doc_size`` (MB),
                ``enable_ocr`` and ``ocr_language``. Defaults match Command Center: daily at
                21:00 in the client time zone, metadata/entity extraction, 0-50 MB, no OCR.

        Returns:
            The created Plan; use the existing ``get``, ``filter_plans`` and ``delete``
            methods to read, list and delete Data Posture plans.

        Raises:
            SDKException: If input is invalid, the name exists, no entity/classifier is
                selected, entity resolution fails, or the create request fails.

        Example:
            >>> plan = commcell.plans.add_data_posture_plan(
            ...     'DataPosturePlan', entity_list=['Email', 'Phone'])
            >>> plan.update_data_posture_plan(entity_ids=[23, 24, 71])
        """
        if not isinstance(plan_name, str):
            raise SDKException('Plan', '101')
        if not plan_name.strip():
            raise SDKException('Plan', '102', 'Plan name cannot be empty')
        if entity_list is not None:
            kwargs['entity_list'] = entity_list
        kwargs.setdefault('min_doc_size', PlanConstants.DEFAULT_MIN_DOC_SIZE)
        kwargs.setdefault('max_doc_size', PlanConstants.DEFAULT_MAX_DOC_SIZE)
        _validate_data_posture_options(kwargs)
        if self.has_plan(plan_name):
            raise SDKException('Plan', '102', f'Plan [{plan_name}] already exists')
        detection = _get_data_posture_entity_detection(self._commcell_object, kwargs)
        if not any(detection.values()):
            raise SDKException('Plan', '102', 'Select at least one entity or classifier')
        request_json = {
            'name': plan_name,
            'application': PlanConstants.DATA_POSTURE_APPLICATION,
            'entityDetection': {
                'entities': detection.get('entities', []),
                'classifiers': detection.get('classifiers', []),
            },
            'contentIndexing': {
                'searchType': PlanConstants.DATA_POSTURE_SEARCH_TYPE,
                'extractTextFromImage': kwargs.get('enable_ocr', False),
                'fileFilters': {
                    'includeDocTypes': kwargs.get('include_docs', PlanConstants.DEFAULT_INCLUDE_DOC_TYPES),
                    'excludePaths': kwargs.get('exclude_path', []),
                    'minDocSize': kwargs['min_doc_size'],
                    'maxDocSize': kwargs['max_doc_size'],
                },
            },
            'schedule': copy.deepcopy(kwargs.get('schedule', PlanConstants.DEFAULT_DATA_POSTURE_SCHEDULE)),
        }
        if kwargs.get('enable_ocr', False):
            request_json['contentIndexing']['contentLanguage'] = kwargs.get('ocr_language', 1)
        flag, response = self._cvpysdk_object.make_request(
            'POST', self._V4_DC_PLANS, request_json, headers=self._commcell_object._headers.copy()
        )
        if not flag:
            raise SDKException('Response', '101', self._update_response_(response.text))
        response_value = response.json()
        if not response_value:
            raise SDKException('Response', '102')
        error = response_value
        if response_value.get('errors'):
            error = response_value['errors'][0]
        if error.get('errorCode', 0) != 0:
            raise SDKException('Plan', '102', 'Failed to create new Plan\nError: "{0}"'.format(
                error.get('errorMessage', '')
            ))
        if 'plan' not in response_value or not response_value['plan'].get('name'):
            raise SDKException('Plan', '102', 'Failed to create new plan: missing plan name in response')
        self.refresh()
        return self.get(response_value['plan']['name'])

    def add_risk_analysis_dc_plan(self, plan_name: str, app_type: PlanConstants.RAPlanAppType = PlanConstants.RAPlanAppType.CLASSIFIED,
                                  content_analyzer: Optional[List[str]] = None, index_server: Optional[str] = None, **kwargs: Any) -> 'Plan':
        """Adds Risk Analysis data classification plan to the commcell
            Args:
                plan_name         (str)             --  Name of plan
                app_type          (RAPlanAppType)   --  Application Type of the plan
                content_analyzer  (list)            --  list of Content analyzer client name
                index_server      (str)             --  Index server name
                **kwargs
                    entity_list     (list)          --  list of entities which needs to be extracted
                    classifier_list (list)          --  list of classifier which needs to be classified
                    index_content   (RAPlanType)    --  Specifies whether to index content or not to index server
                    enable_ocr      (bool)          --  specifies whether OCR is enabled or not
                    ocr_language    (int)           --  Language to be used when doing OCR
                                                                Default : English (Value-1)
                        Supported Languages:
                                    ENGLISH = 1,
                                    HEBREW = 2,
                                    SPANISH = 3,
                                    FRENCH = 4,
                                    ITALIAN = 5,
                                    DANISH = 6
                    include_docs        (str)       --  Include documents type separated by comma
                    exclude_path        (list)      --  List of paths which needs to be excluded
                    min_doc_size        (int)       --  Minimum document size in MB
                    max_doc_size        (int)       --  Maximum document size in MB
            Returns:
                object  - Plan object
            Raises:
                SDKException:
                        if input is not valid
                        if failed to create plan
                        if failed to find entities/classifier details
        """
        if not (isinstance(plan_name, str)):
            raise SDKException('Plan', '101')
        request_json = copy.deepcopy(PlanConstants.CREATE_V4_DC_PLAN_REQ)

        request_json['name'] = plan_name
        request_json['application'] = app_type.value
        request_json['threatAnalysis'] = False
        if index_server is not None:
            # change to support SaaS and unification project
            index_server_client_id = self._commcell_object.index_servers.get(index_server).index_server_client_id
            request_json['indexServer'] = {
                'id': index_server_client_id
            }
        if content_analyzer is not None:
            # change to support SaaS and unification project
            ca_list = []
            for ca in content_analyzer:
                ca_client_id = self._commcell_object.content_analyzers.get(ca).client_id
                ca_list.append({
                    'id': ca_client_id
                })
            request_json['contentAnalyzer'] = ca_list
        if 'entity_list' not in kwargs and 'classifier_list' not in kwargs:
            raise SDKException('Plan', '104')
        activate_obj = self._commcell_object.activate
        if 'entity_list' in kwargs or 'classifier_list' in kwargs:
            entity_mgr_obj = activate_obj.entity_manager()
            entity_list = []
            classifier_list = []
            entity_ids = entity_mgr_obj.get_entity_ids(kwargs.get('entity_list', []))
            for entity_id in entity_ids:
                entity_list.append({"id": entity_id})
            request_json['entityDetection']["entities"] = entity_list

            classifier_ids = entity_mgr_obj.get_entity_ids(kwargs.get('classifier_list', []))
            for classifier_id in classifier_ids:
                classifier_list.append({"id": classifier_id})
            request_json['entityDetection']["classifiers"] = classifier_list
        request_json['contentIndexing']["searchType"] = kwargs.get(
            'index_content', PlanConstants.RAPlanSearchType.SEARCH_TYPE_ONLY_METADATA).value
        request_json['contentIndexing']["extractTextFromImage"] = kwargs.get('enable_ocr', False)
        if 'enable_ocr' in kwargs:
            request_json['contentIndexing']["contentLanguage"] = kwargs.get('ocr_language', 1)
        request_json['contentIndexing']['fileFilters']['includeDocTypes'] = kwargs.get(
            'include_docs', PlanConstants.DEFAULT_INCLUDE_DOC_TYPES)
        request_json['contentIndexing']['fileFilters']['minDocSize'] = kwargs.get(
            'min_doc_size', PlanConstants.DEFAULT_MIN_DOC_SIZE)
        request_json['contentIndexing']['fileFilters']['maxDocSize'] = kwargs.get(
            'max_doc_size', PlanConstants.DEFAULT_MAX_DOC_SIZE)
        request_json['contentIndexing']['fileFilters']['excludePaths'] = kwargs.get('exclude_path', [])

        headers = self._commcell_object._headers.copy()

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._V4_DC_PLANS, request_json, headers=headers
        )

        if flag:
            if response.json():
                response_value = response.json()
                error_message = None
                error_code = 0

                if 'errors' in response_value:
                    error_code = response_value.get('errors', [{}])[0].get('errorCode', 0)
                    error_message = response_value.get('errors', [{}])[0].get('errorMessage')
                if error_code > 1:
                    o_str = 'Failed to create new Plan\nError: "{0}"'.format(
                        error_message
                    )
                    raise SDKException('Plan', '102', o_str)

                if 'plan' in response_value:
                    plan_name = response_value['plan']['name']
                    # initialize the plans again
                    self.refresh()

                    return self.get(plan_name)
                else:
                    o_str = ('Failed to create new plan due to error code: "{0}"\n'
                             'Please check the documentation for '
                             'more details on the error').format(error_code)

                    raise SDKException('Plan', '102', o_str)
            else:
                raise SDKException('Response', 102)
        else:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def get_plans_summary(self) -> dict:
        """Returns plan summary in response

        Returns:
            dict: plans summary

        Raises:
            SDKException:
                if there is an error in the response

        Usage:
            >>> plans_summary = commcell_object.plans.get_plans_summary()

        **NOTE - THE FUNCTION WOULD BE DEPRECATED IN SP40 AS GET_PLANS_CACHE() WILL RETURN THE SIMILAR RESPONSE**
        """
        params = "fl=plans.missingEntities%2Cplans.numAssocEntities%2Cplans.numCopies%2Cplans.parent" \
                 "%2Cplans.permissions%2Cplans.plan.planId%2Cplans.plan.planName%2Cplans.planStatusFlag%2Cplans.restrictions%2C" \
                 "plans.rpoInMinutes%2Cplans.subtype%2Cplans.type%2Cplans.targetApps%2Cplans.storageResourcePoolMaps.resources.resourcePool" \
                 "&hardRefresh=true"
        request_url = self._services['PLAN_SUMMARY'] % params

        flags,response = self._cvpysdk_object.make_request('GET',request_url)

        if flags:
            if response.json():
                plans_summary = {entry.get("plan", {}).get("name", None): entry.get("associatedEntities", None)
                                 for entry in response.json()["plans"]}
                return plans_summary
            else:
                raise SDKException("Plan", "102", "Failed to get plans summary")
        else:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def add_office365_plan(self, plan_name: str) -> None:
        """
        Creates Office 365 plan

        Args:
            plan_name (str): name of the plan to be created

        Raises:
            SDKException:
                if plan_name is not a string
                if the API request fails
                if the response status code is not 200
                if the response received is empty

        Usage:
            plans.add_office365_plan('MyOffice365Plan')
        """
        if not isinstance(plan_name, str):
            raise SDKException('Plan','102','Plan name should be passed as String')
        plan_sub_type = "Office365"
        plan_type = "EXCHANGE"
        office365_plan_template = self._get_plan_template(plan_type=plan_type,plan_sub_type=plan_sub_type)
        office365_plan_template["plan"]["summary"]["plan"]["planName"] = plan_name
        flag, response = self._cvpysdk_object.make_request("POST", self._PLANS ,office365_plan_template)
        if flag:
            if response:
                if response.status_code == 200:
                    self.refresh()
                elif response.status_code == 400:
                    raise SDKException("Plan","102","Bad request")
                elif response.status_code == 401:
                    raise SDKException("Plan", "102", "User is unauthorized to perform create operation")
            else:
                raise SDKException("Plan","102","Response received is empty")
        else:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)


    @property
    def all_plans_prop(self) -> list[dict]:
        """
        Returns complete GET API response

        Returns:
            list[dict]: List of all plans properties.

        Usage:
            all_plans = plans.all_plans_prop
        """
        self._all_plans_props = self._get_plans(full_response=True).get("plans",[])
        return self._all_plans_props

    def create_threat_detection_plan(self, plan_name, access_nodes, storage_policy=None,
                                     anomaly_detection_flag=True, FDA_flag=True, TA_flag=True, yara_rules=None,
                                     **kwargs):
        """Creates a Threat Detection Plan for Indexing

        Args:
            plan_name (str) : Name of the plan to be created
            access_nodes (list) : List of access nodes to be added to the plan
            storage_policy (str) : Storage policy name for the plan
            anomaly_detection_flag (bool) : Flag to enable anomaly detection
            FDA_flag (bool) : Flag to enable file data analysis(encryption detection)
            TA_flag (bool) : Flag to enable threat analysis(malware detection)
            yara_rules (list) : List of YARA rules to be added to the plan

        Raises:
            SDKException: If any of the input parameters are incorrect or if the plan creation fails
            SDKException: If the index server does not exist
            SDKException: If at least none of anomaly detection, FDA or TA is enabled

        """
        if not isinstance(plan_name, str):
            raise SDKException('Plan', '102', 'Plan name should be passed as String')

        if not isinstance(access_nodes, list) and access_nodes is not None:
            raise SDKException('Plan', '102', 'Access nodes should be passed as list of strings')

        if not anomaly_detection_flag and not FDA_flag and not TA_flag:
            raise SDKException('Plan', '102', 'At least one of the anomaly detection, FDA or TA must be enabled')

        request_json = copy.deepcopy(threat_detection_plan_json)
        request_json["application"] = PlanTypes.DC.value
        request_json["name"] = plan_name

        if anomaly_detection_flag:
            request_json["threatIndicator"]["threatDetection"]["backupSize"] = anomaly_detection_flag
            request_json["threatIndicator"]["threatDetection"]["canaryFile"] = anomaly_detection_flag
            request_json["threatIndicator"]["threatDetection"]["fileActivity"] = anomaly_detection_flag
            request_json["threatIndicator"]["threatDetection"]["fileExtension"] = anomaly_detection_flag
            request_json["threatIndicator"]["threatDetection"]["fileType"] = anomaly_detection_flag

        if FDA_flag:
            request_json["threatIndicator"]["threatScan"]["fileDataAnalysis"] = FDA_flag

        if TA_flag:
            request_json["threatIndicator"]["threatScan"]["threatAnalysis"] = TA_flag

        request_json['contentIndexing']['fileFilters']['includeDocTypes'] = kwargs.get(
            'include_docs', "*")
        request_json['contentIndexing']['fileFilters']['minDocSize'] = kwargs.get(
            'min_doc_size', PlanConstants.DEFAULT_MIN_DOC_SIZE)
        request_json['contentIndexing']['fileFilters']['maxDocSize'] = kwargs.get(
            'max_doc_size', PlanConstants.DEFAULT_MAX_DOC_SIZE)
        request_json['contentIndexing']['fileFilters']['excludePaths'] = kwargs.get('exclude_path', [])

        if access_nodes:
            access_nodes_list = []
            for access_node in access_nodes:
                access_node_id = int(self._commcell_object.clients.get(access_node).client_id)
                access_nodes_list.append({
                    "id": access_node_id,
                    "name": access_node,
                    "selected": True
                })
            request_json["threatIndicator"]["accessNodesInfo"]["accessNodes"] = access_nodes_list

        if storage_policy:
            backup_copy_list = []
            storage_policy_id = int(self._commcell_object.storage_policies.get(storage_policy).storage_policy_id)

            backup_copy_list.append({
                "storagePolicyId": storage_policy_id
            })
            request_json["contentIndexing"]["backupCopy"] = backup_copy_list

        if yara_rules:
            request_json["threatIndicator"]["threatScan"]["yaraRules"] = yara_rules

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._V4_DC_PLANS, request_json
        )

        if flag:
            if response.json():
                response_value = response.json()
                error_message = None
                error_code = 0

                if 'errors' in response_value:
                    error_code = response_value.get('errors', [{}])[0].get('errorCode', 0)
                    error_message = response_value.get('errors', [{}])[0].get('errorMessage')

                if error_code > 1:
                    o_str = 'Failed to create new Plan\nError: "{0}"'.format(
                        error_message
                    )
                    raise SDKException('Plan', '102', o_str)

                if 'plan' in response_value:
                    plan_name = response_value['plan']['name']
                    # initialize the plans again
                    self.refresh()

                    return self.get(plan_name)
                else:
                    o_str = ('Failed to create new plan due to error code: "{0}"\n'
                             'Please check the documentation for '
                             'more details on the error').format(error_code)

                    raise SDKException('Plan', '102', o_str)
            else:
                raise SDKException('Response', 102)
        else:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)


class Plan(object):
    """Class for performing operations for a specific Plan.

    Attributes:
        _commcell_object (object): Instance of the Commcell class.
        _cvpysdk_object (object): Instance of the CVPYSDK class.
        _services (dict): Dictionary of service URLs.
        _update_response_ (callable): Method to update response.
        _plan_name (str): Name of the plan (lowercase).
        _plan_properties (dict): Properties of the plan.
        _plan_id (str): ID of the plan.
        _PLAN (str): URL for the plan.
        _V4_PLAN (str): V4 URL for the plan.
        _V4_DC_PLAN (str): V4 DC URL for the plan.
        _PLAN_RPO (str): URL for the plan RPO.
        _PLAN_RPO_RUN (str): URL for the plan RPO run.
        _ADD_USERS_TO_PLAN (str): URL to add users to the plan.
        _API_SECURITY (str): URL for security association.
        _API_SECURITY_ENTITY (str): URL for entity security association.
        _SERVER_PLAN_BACKUP_DESTINATION (str): URL for server plan backup destination.
        _properties (None): Placeholder for properties.
        _sla_in_minutes (None): Placeholder for SLA in minutes.
        _operation_window (None): Placeholder for operation window.
        _full_operation_window (None): Placeholder for full operation window.
        _plan_type (None): Placeholder for plan type.
        _subtype (None): Placeholder for subtype.
        _security_associations (dict): Dictionary of security associations.
        _provider_domain_name (None): Placeholder for provider domain name.
        _resources (None): Placeholder for resources.
        _storage_pool (None): Placeholder for storage pool.
        _child_policies (dict): Dictionary of child policies.
        _storage_copies (dict): Dictionary of storage copies.
        storage_policies (List[StoragePolicy]): Plan-scoped StoragePolicy objects.
        _all_copies (None): Placeholder for all copies.
        _user_group (None): Placeholder for user group.
        _client_group (None): Placeholder for client group.
        _override_entities (None): Placeholder for override entities.
        _parent_plan_name (None): Placeholder for parent plan name.
        _addons (list): List of addons.
        _associated_entities (dict): Dictionary of associated entities.
        _dc_plan_props (dict): Dictionary of DC plan properties.
        _plan_entity_type (int): Plan entity type.
        _region_id (list): List of region IDs.
        _applicable_solutions (list): List of applicable solutions.
        _v4_plan_properties (dict): Dictionary of V4 plan properties.
        plan_v4_helper (object): Instance of PayloadGeneratorPlanV4.
        _data_schedule_policy (None): Placeholder for data schedule policy.
        _log_schedule_policy (None): Placeholder for log schedule policy.
        _snap_schedule_policy (None): Placeholder for snap schedule policy.
    """

    def __init__(self, commcell_object: 'Commcell', plan_name: str, plan_id: Optional[str] = None) -> None:
        """Initialize the Plan class instance.

        Args:
            commcell_object (object): Instance of the Commcell class.
            plan_name (str): Name of the plan.
            plan_id (str, optional): ID of the plan. Defaults to None.

        Raises:
            SDKException:
                if plan_id is not provided and plan does not exist

        Usage:
            >>> plan = Plan(commcell_object, 'MyPlan')
            >>> plan = Plan(commcell_object, 'MyPlan', plan_id='23')
        """
        self._commcell_object = commcell_object

        self._cvpysdk_object = commcell_object._cvpysdk_object
        self._services = commcell_object._services
        self._update_response_ = commcell_object._update_response_

        self._plan_name = plan_name.lower()
        self._plan_properties = None

        if plan_id:
            self._plan_id = str(plan_id)
        else:
            self._plan_id = self._get_plan_id()

        self._PLAN = self._services['PLAN'] % (self.plan_id)
        self._V4_PLAN = self._services['V4_SERVER_PLAN'] % (self.plan_id)
        self._V4_DC_PLAN = self._services['V4_DC_PLAN'] % (self.plan_id)
        self._V5_SERVER_PLAN_COPY_CLONE = self._services['V5_SERVER_PLAN_COPY_CLONE']
        self._V5_LAPTOP_PLAN_COPY_CLONE = self._services['V5_LAPTOP_PLAN_COPY_CLONE']
        self._V5_ARCHIVER_PLAN_COPY_CLONE = self._services['V5_ARCHIVER_PLAN_COPY_CLONE']
        self._COMPANY_ASSOCIATION = self._services['COMPANY_ENTITY_ASSOCIATION'] % (PLAN_ENTITY_TYPE, self.plan_id)
        self._PLAN_RPO = self._services['SERVER_PLAN_RPO'] % (self.plan_id)
        self._PLAN_RPO_RUN = self._services['SERVER_PLAN_RPO_RUN'] % (self.plan_id)
        self._ADD_USERS_TO_PLAN = self._services['ADD_USERS_TO_PLAN'] % (self.plan_id)
        self._API_SECURITY = self._services['SECURITY_ASSOCIATION']
        self._API_SECURITY_ENTITY = self._services['ENTITY_SECURITY_ASSOCIATION']
        self._SERVER_PLAN_BACKUP_DESTINATION = self._services['V4_SERVER_PLAN_BACKUP_DESTINATION'] % (self.plan_id)

        self._properties = None
        self._sla_in_minutes = None
        self._operation_window = None
        self._full_operation_window = None
        self._plan_type = None
        self._subtype = None
        self._security_associations = {}
        self._provider_domain_name = None
        self._resources = None
        self._storage_pool = None
        self._child_policies = {
            'storagePolicy': None,
            'schedulePolicy': {},
            'subclientPolicyIds': []
        }
        self._storage_copies = {}
        self._all_copies = None
        self._user_group = None
        self._client_group = None
        self._override_entities = None
        self._parent_plan_name = None
        self._addons = []
        self._associated_entities = {}
        self._dc_plan_props = {}
        self._plan_entity_type = 158
        self._region_id = []
        self._applicable_solutions = []
        self._v4_plan_properties = {}
        self.refresh()
        self.plan_v4_helper = _PayloadGeneratorPlanV4(commcell=self._commcell_object)
        self._data_schedule_policy = None
        self._log_schedule_policy = None
        self._snap_schedule_policy = None

    def __repr__(self) -> str:
        """String representation of the instance of this class.

        Returns:
            str: String representation of the plan.

        Usage:
            >>> str(plan_object)
        """
        representation_string = 'Plan class instance for plan: "{0}", of Commcell: "{1}"'

        return representation_string.format(
            self._plan_name, self._commcell_object.commserv_name
        )

    def _get_plan_id(self) -> str:
        """Gets the plan id associated with this plan.

        Returns:
            str: ID associated with this plan.

        Usage:
            >>> plan_id = plan_object._get_plan_id()
        """
        plans = Plans(self._commcell_object)
        return plans.get(self.plan_name).plan_id

    def _get_v4_plan_properties(self) -> Dict:
        """Gets the properties of this plan from V4 API.

        Returns:
            dict: Dictionary consisting of the properties of this plan.

        Raises:
            SDKException:
                if response is empty

                if response is not success

        Usage:
            >>> properties = plan_object._get_v4_plan_properties()
        """
        flag, response = self._cvpysdk_object.make_request('GET', self._V4_PLAN)

        if flag:
            if response.json():
                self._v4_plan_properties = response.json()
                return self._v4_plan_properties
            else:
                raise SDKException('Response', '102')
        else:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def _get_plan_properties(self) -> Dict:
        """Gets the plan properties of this plan.

        Returns:
            dict: Dictionary consisting of the properties of this plan.

        Raises:
            SDKException:
                if response is empty

                if response is not success

        Usage:
            >>> properties = plan_object._get_plan_properties()
        """
        plan_properties_url = '{0}?propertyLevel=30'.format(self._PLAN)
        flag, response = self._cvpysdk_object.make_request('GET', plan_properties_url)

        if flag:
            if response.json() and 'plan' in response.json():
                self._plan_properties = response.json()['plan']

                if 'planName' in self._plan_properties['summary']['plan']:
                    self._plan_name = self._plan_properties['summary']['plan']['planName'].lower()

                if 'slaInMinutes' in self._plan_properties['summary']:
                    self._sla_in_minutes = self._plan_properties['summary']['slaInMinutes']

                if 'type' in self._plan_properties['summary']:
                    self._plan_type = self._plan_properties['summary']['type']

                if 'subtype' in self._plan_properties['summary']:
                    self._subtype = self._plan_properties['summary']['subtype']

                if 'storage' in self._plan_properties:
                    if 'copy' in self._plan_properties['storage']:
                        self._all_copies = self._plan_properties.get('storage',{}).get('copy',[])
                        for copy in self._plan_properties['storage']['copy']:
                            if 'useGlobalPolicy' in copy:
                                storage_pool_name = copy['useGlobalPolicy']['storagePolicyName'].lower()
                            else:
                                storage_pool_name = copy['library']['libraryName'].lower()
                            self._storage_copies[copy['StoragePolicyCopy']['copyName']] = {
                                'storagePool': storage_pool_name,
                                'retainBackupDataForDays': copy[
                                    'retentionRules']['retainBackupDataForDays'],
                                'isDefault': False,
                                'isSnapCopy': False,
                            }
                            if 'extendedRetentionRuleOne' in copy['retentionRules']:
                                self._storage_copies[
                                    copy['StoragePolicyCopy']['copyName']]['extendedRetention'] = (
                                        1,
                                        True,
                                        copy['retentionRules']['extendedRetentionRuleOne']['rule'],
                                        copy['retentionRules']['extendedRetentionRuleOne']['endDays'],
                                        copy['retentionRules']['extendedRetentionRuleOne']['graceDays']
                                    )
                            if copy['isDefault'] == 1:
                                self._storage_copies[
                                    copy['StoragePolicyCopy']['copyName']]['isDefault'] = True

                            if copy['isSnapCopy'] == 1:
                                self._storage_copies[
                                    copy['StoragePolicyCopy']['copyName']]['isSnapCopy'] = True

                if self._subtype == PlanSubTypes.LAPTOP.value:
                    if 'clientGroup' in self._plan_properties['autoCreatedEntities']:
                        self._commcell_object.client_groups.refresh()
                        self._client_group = self._commcell_object.client_groups.get(
                            self._plan_properties['autoCreatedEntities']['clientGroup'][
                                'clientGroupName']
                        )

                    if 'localUserGroup' in self._plan_properties['autoCreatedEntities']:
                        self._user_group = self._plan_properties['autoCreatedEntities'][
                            'localUserGroup']['userGroupName']

                if self._plan_properties['operationWindow']['ruleId'] != 0:
                    self._operation_window = self._plan_properties['operationWindow']
                else:
                    self._operation_window = None

                if self._plan_properties['fullOperationWindow']['ruleId'] != 0:
                    self._full_operation_window = self._plan_properties['fullOperationWindow']
                else:
                    self._full_operation_window = None

                if 'laptop' in self._plan_properties:
                    if 'backupContent' in self._plan_properties['laptop']['content']:
                        self._child_policies['subclientPolicyIds'].clear()
                        for ida in self._plan_properties['laptop']['content']['backupContent']:
                            if ida['subClientPolicy'].get('backupSetEntity'):
                                self._child_policies['subclientPolicyIds'].append(
                                    ida['subClientPolicy']['backupSetEntity']['backupsetId']
                                )

                if ('inheritance' in self._plan_properties and
                        not self._plan_properties['inheritance']['isSealed']):
                    temp_dict = self._plan_properties['inheritance']
                    del temp_dict['isSealed']
                    if 'enforcedEntities' not in temp_dict:
                        temp_dict['enforcedEntities'] = []
                    if 'privateEntities' not in temp_dict:
                        temp_dict['privateEntities'] = []
                    self._override_entities = temp_dict

                if 'parent' in self._plan_properties['summary']:
                    self._parent_plan_name = self._plan_properties['summary']['parent']['planName']

                if 'eePolicy' in self._plan_properties:
                    extraction_policy = self._plan_properties['eePolicy']
                    if 'policyEntity' in extraction_policy:
                        self._dc_plan_props['eePolicyId'] = extraction_policy['policyEntity']['policyId']
                    if 'detail' in extraction_policy:
                        self._dc_plan_props['eePolicy'] = extraction_policy['detail']['eePolicy']

                if 'ciPolicy' in self._plan_properties:
                    ci_policy = self._plan_properties['ciPolicy']
                    if 'policyEntity' in ci_policy:
                        self._dc_plan_props['ciPolicyId'] = ci_policy['policyEntity']['policyId']
                    if 'detail' in ci_policy:
                        self._dc_plan_props['ciPolicy'] = ci_policy['detail']['ciPolicy']

                if 'eDiscoveryInfo' in self._plan_properties:
                    if 'analyticsIndexServer' in self._plan_properties['eDiscoveryInfo']:
                        self._dc_plan_props['analyticsIndexServer'] = self._plan_properties['eDiscoveryInfo']['analyticsIndexServer']

                if 'options' in self._plan_properties:
                    plan_options = self._plan_properties['options']
                    if 'targetApps' in plan_options:
                        self._dc_plan_props['targetApps'] = plan_options['targetApps']

                    if 'supportedWorkloads' in plan_options:
                        self._applicable_solutions = [soln['solutionName'] for soln in plan_options['supportedWorkloads'].get('solutions', [])]

                if 'securityAssociations' in self._plan_properties:
                    self._security_associations = {}
                    for association in self._plan_properties['securityAssociations'].get('associations', []):
                        temp_key = None
                        if 'externalGroupName' in association['userOrGroup'][0]:
                            temp_key = '{0}\\{1}'.format(
                                    association['userOrGroup'][0]['providerDomainName'],
                                    association['userOrGroup'][0]['externalGroupName']
                                )
                        elif 'userGroupName' in association['userOrGroup'][0]:
                            temp_key = association['userOrGroup'][0]['userGroupName']
                        else:
                            temp_key = association['userOrGroup'][0]['userName']
                        if 'role' in association['properties']:
                            if temp_key in self._security_associations:
                                self._security_associations[temp_key].append(
                                    association['properties']['role']['roleName']
                                )
                            else:
                                self._security_associations[temp_key] = [association['properties']['role']['roleName']]
                    if 'tagWithCompany' in self._plan_properties.get('securityAssociations'):
                        self._provider_domain_name = self._plan_properties.get('securityAssociations', {}).\
                            get('tagWithCompany', {}).get('providerDomainName')

                if "storageRules" in self._plan_properties:
                    # ToDo: This line was changed for backward compatibility. However, its use case was unclear to me.
                    self._region_id = [
                        rule_regions[0].get("regionId", 0) if rule_regions else 0
                        for rule in self._plan_properties["storageRules"].get("rules", [])
                        for rule_regions in [rule.get("regions", {}).get("region", [])]
                    ]

                if 'storageResourcePoolMap' in self._plan_properties:
                    self._resources = self._plan_properties.get('storageResourcePoolMap', {})[0].get('resources')

                self._get_associated_entities()

                return self._plan_properties
            else:
                raise SDKException('Response', '102')
        else:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)

    def derive_and_add(self,
                       plan_name: str,
                       storage_pool_name: Optional[str] = None,
                       sla_in_minutes: Optional[int] = None,
                       override_entities: Optional[dict] = None) -> 'Plan':
        """Derives the base plan based on the the inheritance properties to created a derived plan

            Args:
                plan_name           (str)        :  name of the new plan to add
                storage_pool_name   (str)   :  name of the storage pool to be used for the plan
                                                    default: None   :   when the name is left to default, it inherits the base plan
                                                                        storage pool if overriding is optional/not allowed
                sla_in_minutes        (int)        :  Backup SLA in hours
                                                    default: None   :   when the SLA is left to default, it inherits the base plan
                                                                        SLA if overriding is optional/not allowed
                override_entities   (dict)  :  Specify the entities with respective overriding.
                                                    default: None
                                                        {
                                                            'privateEntities': [1, 4],
                                                            'enforcedEntities': [256, 512, 1024]
                                                        }
                                                        - where,
                                                                privateEntities are set when respective entity overriding is must
                                                                enforcedEntities are set when respective entity overriding is
                                                                not allowed
                                                                left blank if overriding is optional

                                                        - entity IDs,
                                                                1    - Storage
                                                                4    - SLA/Schedules
                                                                256  - Windows content
                                                                512  - Unix content
                                                                1024 - Mac content


            Returns:
                object: instance of the Plan class created by this method

            Raises:
                SDKException:
                    if plan name is in incorrect format

                    if plan already exists

                    if neccessary arguments are not passed

                    if inheritance rules are not followed

            Usage:
                # Example 1: Derive a plan with a new name, inheriting storage pool and SLA
                # new_plan = plan_object.derive_and_add('new_derived_plan')

                # Example 2: Derive a plan with a specific storage pool and SLA
                # new_plan = plan_object.derive_and_add('new_derived_plan', storage_pool_name='new_sp', sla_in_minutes=60)

                # Example 3: Derive a plan with override entities
                # override_config = {'privateEntities': [1, 4], 'enforcedEntities': [256, 512, 1024]}
                # new_plan = plan_object.derive_and_add('new_derived_plan', override_entities=override_config)
                pass
        """
        if not isinstance(plan_name, str):
            raise SDKException('Plan', '101', 'Plan name must be string value')
        else:
            if self._commcell_object.plans.has_plan(plan_name):
                raise SDKException(
                    'Plan', '102', 'Plan "{0}" already exists'.format(
                        plan_name)
                )
        if self._override_entities is not None:
            request_json = self._commcell_object.plans._get_plan_template(
                str(self._subtype), "MSP")

            request_json['plan']['summary']['description'] = "Created from CvPySDK."
            request_json['plan']['summary']['plan']['planName'] = plan_name
            request_json['plan']['summary']['parent'] = {
                'planId': int(self._plan_id)
            }

            is_dedupe = True
            if storage_pool_name is not None:
                storage_pool_obj = self._commcell_object.storage_pools.get(
                    storage_pool_name
                )
                if 'dedupDBDetailsList' \
                        not in storage_pool_obj._storage_pool_properties['storagePoolDetails']:
                    is_dedupe = False
                storage_pool_id = int(storage_pool_obj.storage_pool_id)
                if is_dedupe:
                    request_json['plan']['storage']['copy'][0]['dedupeFlags'][
                        'useGlobalDedupStore'] = 1
                else:
                    del request_json['plan']['storage']['copy'][0]['storagePolicyFlags']
                    del request_json['plan']['storage']['copy'][0]['dedupeFlags'][
                        'enableDeduplication']
                    del request_json['plan']['storage']['copy'][0]['dedupeFlags'][
                        'enableClientSideDedup']
                    del request_json['plan']['storage']['copy'][0]['DDBPartitionInfo']
                    request_json['plan']['storage']['copy'][0]['extendedFlags'] = {
                        'useGlobalStoragePolicy': 1
                    }
            else:
                storage_pool_id = None

            if 1 in self._override_entities['enforcedEntities']:
                if storage_pool_id is None:
                    request_json['plan']['storage'] = {
                        "storagePolicyId": self.storage_policy.storage_policy_id
                    }
                    snap_copy_id = self.storage_policy.storage_policy_id
                else:
                    raise SDKException(
                        'Plan', '102', 'Storage is enforced by base plan, cannot be overridden')
            elif 1 in self._override_entities['privateEntities']:
                if storage_pool_id is not None:
                    request_json['plan']['storage']['copy'][0]['useGlobalPolicy'] = {
                        "storagePolicyId": storage_pool_id
                    }
                    snap_copy_id = storage_pool_id
                else:
                    raise SDKException('Plan', '102', 'Storage must be input')
            else:
                if storage_pool_id is not None:
                    request_json['plan']['storage']['copy'][0]['useGlobalPolicy'] = {
                        "storagePolicyId": storage_pool_id
                    }
                    snap_copy_id = storage_pool_id
                else:
                    request_json['plan']['storage'] = {
                        "storagePolicyId": self.storage_policy.storage_policy_id
                    }
                    snap_copy_id = self.storage_policy.storage_policy_id

            if 4 in self._override_entities['enforcedEntities']:
                if sla_in_minutes is None:
                    request_json['plan']['summary']['slaInMinutes'] = self._sla_in_minutes
                else:
                    raise SDKException(
                        'Plan', '102', 'SLA is enforced by base plan, cannot be overridden')
            elif 4 in self._override_entities['privateEntities']:
                if sla_in_minutes is not None:
                    request_json['plan']['summary']['slaInMinutes'] = sla_in_minutes
                else:
                    raise SDKException('Plan', '102', 'SLA must be input')
            else:
                if sla_in_minutes is not None:
                    request_json['plan']['summary']['slaInMinutes'] = sla_in_minutes
                else:
                    request_json['plan']['summary']['slaInMinutes'] = self._sla_in_minutes

            if isinstance(override_entities, dict):
                request_json['plan']['summary']['restrictions'] = 0
                request_json['plan']['inheritance'] = {
                    'isSealed': False
                }
                for entity in self._override_entities['enforcedEntities']:
                    from functools import reduce
                    if override_entities and entity in reduce(
                            lambda i, j: i + j, override_entities.values()):
                        raise SDKException(
                            'Plan', '102', 'Override not allowed')
                if 'enforcedEntities' in override_entities:
                    request_json['plan']['inheritance']['enforcedEntities'] = (
                        override_entities['enforcedEntities']
                    )
                if 'privateEntities' in override_entities:
                    request_json['plan']['inheritance']['privateEntities'] = (
                        override_entities['privateEntities']
                    )
            else:
                request_json['plan']['summary']['restrictions'] = 1
                request_json['plan']['inheritance'] = {
                    'isSealed': True
                }

            if sla_in_minutes is not None:
                request_json['plan']['definesSchedule'] = {
                    'definesEntity': True
                }
            else:
                request_json['plan']['definesSchedule'] = {
                    'definesEntity': False
                }

            if isinstance(self._override_entities, dict):
                if (4 not in
                        self._override_entities['enforcedEntities'] +
                        self._override_entities['privateEntities']):
                    request_json['plan']['definesSchedule']['overrideEntity'] = 0
                elif 4 in self._override_entities['enforcedEntities']:
                    request_json['plan']['definesSchedule']['overrideEntity'] = 2
                elif 4 in self._override_entities['privateEntities']:
                    request_json['plan']['definesSchedule']['overrideEntity'] = 1

            if storage_pool_id is not None:
                request_json['plan']['definesStorage'] = {
                    'definesEntity': True
                }
            else:
                request_json['plan']['definesStorage'] = {
                    'definesEntity': False
                }

            if isinstance(self._override_entities, dict):
                if (1 not in
                        self._override_entities['enforcedEntities'] +
                        self._override_entities['privateEntities']):
                    request_json['plan']['definesStorage']['overrideEntity'] = 0
                elif 1 in self._override_entities['enforcedEntities']:
                    request_json['plan']['definesStorage']['overrideEntity'] = 2
                elif 1 in self._override_entities['privateEntities']:
                    request_json['plan']['definesStorage']['overrideEntity'] = 1

            if self._subtype != PlanSubTypes.SERVER.value:
                temp_defines_key = {
                    'definesEntity': False
                }
                if isinstance(self._override_entities, dict):
                    if (not all(entity in
                                self._override_entities['enforcedEntities'] +
                                self._override_entities['privateEntities']
                                for entity in [256, 512, 1024])):
                        temp_defines_key['overrideEntity'] = 0
                    elif all(entity in self._override_entities['enforcedEntities']
                             for entity in [256, 512, 1024]):
                        temp_defines_key['overrideEntity'] = 2
                    elif all(entity in self._override_entities['privateEntities']
                             for entity in [256, 512, 1024]):
                        temp_defines_key['overrideEntity'] = 1
                request_json['plan']['laptop']['content']['definesSubclientLin'] = temp_defines_key
                request_json['plan']['laptop']['content']['definesSubclientMac'] = temp_defines_key
                request_json['plan']['laptop']['content']['definesSubclientWin'] = temp_defines_key

            if self._subtype == PlanSubTypes.SERVER.value and 'snap' in self.addons and 'copy' \
                    in request_json['plan']['storage']:
                request_json['plan']['storage']['copy'][1]['useGlobalPolicy'] = {
                    'storagePolicyId': snap_copy_id
                }
                request_json['plan']['storage']['copy'][1]['extendedFlags'] = {
                    'useGlobalStoragePolicy': 1
                }

            add_plan_service = self._commcell_object.plans._PLANS
            headers = self._commcell_object._headers.copy()
            headers['LookupNames'] = 'False'

            flag, response = self._cvpysdk_object.make_request(
                'POST', add_plan_service, request_json, headers=headers
            )

            if flag:
                if response.json():
                    response_value = response.json()
                    error_message = None
                    error_code = None

                    if 'errors' in response_value:
                        error_code = response_value['errors'][0]['status']['errorCode']
                        error_message = response_value['errors'][0]['status']['errorMessage']

                    # error_codes 0 - OK, 1 - plan without storage, 84 - restricted plan
                    if error_code not in [0, 1, 84]:
                        o_str = 'Failed to create new Plan\nError: "{0}"'.format(
                            error_message
                        )
                        raise SDKException('Plan', '102', o_str)

                    if 'plan' in response_value:
                        plan_name = response_value['plan']['summary']['plan']['planName']

                        # initialize the plans again
                        # so that the plans object has all the plans
                        self._commcell_object.plans.refresh()

                        return self._commcell_object.plans.get(plan_name)
                    else:
                        o_str = ('Failed to create new plan due to error code: "{0}"\n'
                                 'Please check the documentation for '
                                 'more details on the error').format(error_code)

                        raise SDKException('Plan', '102', o_str)
                else:
                    raise SDKException('Response', 102)
            else:
                response_string = self._update_response_(response.text)
                raise SDKException('Response', '101', response_string)
        else:
            raise SDKException('Plan', '102', 'Inheritance disabled for plan')


    def modify_schedule(self, schedule_json: dict, is_full_schedule: bool = False) -> None:
        """Modifies the incremental RPO schedule pattern of the plan with the given schedule json

            Args:
                schedule_json    (dict) :  {
                                                pattern : {}, -- Please refer SchedulePattern.create_schedule in schedules.py for the types of
                                                                 pattern to be sent

                                                                 eg: {
                                                                        "freq_type": 'daily',
                                                                        "active_start_time": time_in_%H/%S (str),
                                                                        "repeat_days": days_to_repeat (int)
                                                                     }

                                                options: {} -- Please refer ScheduleOptions.py classes for respective schedule options

                                                                eg:  {
                                                                    "maxNumberOfStreams": 0,
                                                                    "useMaximumStreams": True,
                                                                    "useScallableResourceManagement": True,
                                                                    "totalJobsToProcess": 1000,
                                                                    "allCopies": True,
                                                                    "mediaAgent": {
                                                                        "mediaAgentName": "<ANY MEDIAAGENT>"
                                                                    }
                                                                }
                                            }
                is_full_schedule (bool) :  Pass True if he schedule to be modified is the full backup schedule

            Raises:
                IndexError: If full backup schedule is not enabled and is_full_schedule is True.

            Usage:
                # Example 1: Modify the incremental schedule
                # schedule_json = {
                #     'pattern': {'freq_type': 'daily', 'active_start_time': '00/00', 'repeat_days': 1},
                #     'options': {'maxNumberOfStreams': 0, 'useMaximumStreams': True}
                # }
                # plan_object.modify_schedule(schedule_json)

                # Example 2: Modify the full backup schedule
                # schedule_json = {
                #     'pattern': {'freq_type': 'weekly', 'active_start_time': '00/00', 'repeat_weeks': 1, 'week_days': ['Sunday']},
                #     'options': {'maxNumberOfStreams': 0, 'useMaximumStreams': True}
                # }
                # plan_object.modify_schedule(schedule_json, is_full_schedule=True)
                pass
        """
        if is_full_schedule:
            try:
                schedule_id = list(filter(
                    lambda st: st['subTask']['flags'] == 4194304, self.schedule_policies['data']._subtasks
                ))[0]['subTask']['subTaskId']
            except IndexError:
                raise IndexError('Full backup schedule not enabled')
        else:
            schedule_id = list(filter(
                lambda st: st['subTask']['subTaskName'] != 'Synthetic Fulls', self.schedule_policies['data']._subtasks
            ))[0]['subTask']['subTaskId']
        self.schedule_policies['data'].modify_schedule(
            schedule_json,
            schedule_id=schedule_id
        )
        self.refresh()


    def __handle_response(self, flag: bool, response: object, custom_error_message: str=None) -> None:
        """Handles the response received from the server

        Args:
            flag                 (bool) :  boolean specifying whether the request was successful or not
            response             (object) :  response received from the server
            custom_error_message (str) :  custom error message to be used in case of failure

        Raises:
            SDKException:
                if response is empty

                if response is not success

        Usage:
            # Example: Handle a response with a custom error message
            # plan_object.__handle_response(flag, response, "Custom error occurred")
            pass
        """
        if flag:
            if response.json():
                response_value = response.json()
                error_info = response_value.get('error', response_value)
                error_message = error_info.get('errorMessage', '')
                error_code = error_info.get('errorCode', 0)

                if error_code != 0:
                    if custom_error_message:
                        error_message = custom_error_message + '\nError: "{0}"'.format(error_message)
                    raise SDKException('Plan', '102', error_message)

                self.refresh()

            else:
                raise SDKException('Response', '102')
        else:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)


    def get_plan_properties(self) -> Dict:
        """
        Method to get the properties of this plan fetched from v4 API.

        Returns:
            Dict: A dictionary containing the properties of the plan fetched from the v4 API.

        Usage:
            # Example: Get the plan properties
            # properties = plan_object.get_plan_properties()
            pass
        """
        return self._v4_plan_properties


    def get_storage_copy_details(self, copy_name: str, region_name: Optional[str] = None) -> Dict:
        """Method to get the storage copy details of the given copy name and region name

        Args:
            copy_name   (str): Name of the copy
            region_name (str, optional): Name of the region

        Returns:
            dict: Dictionary consisting of the properties of the given copy name

        Raises:
            SDKException:
                if no copy is found with the given name and region.
                if multiple copies are found with the given name and region.

        Usage:
            # Example 1: Get storage copy details by copy name
            # copy_details = plan_object.get_storage_copy_details('copy1')

            # Example 2: Get storage copy details by copy name and region name
            # copy_details = plan_object.get_storage_copy_details('copy1', 'region1')
            pass
        """
        if self.subtype == PlanSubTypes.SERVER.value: #Server Plan subtype, V4 Plan properties only work for Server plans. Other plans need to use default plan properties
            backup_destinations = self._v4_plan_properties.get('backupDestinations', [])

            # Filter by region name
            if region_name:
                backup_destinations = list(filter(lambda item: item.get('region', {}).get("name") == region_name, backup_destinations))

            # Filter by copy name
            if copy_name:
                backup_destinations = list(filter(lambda item: item.get('planBackupDestination', {}).get("name") == copy_name, backup_destinations))

            if not backup_destinations:
                raise SDKException('Plan', '102', f'No copy found with name: [{copy_name}] and region: [{region_name}]')

            if len(backup_destinations) > 1:
                raise SDKException('Plan', '102', f'Multiple copies found with name: [{copy_name}] and region: [{region_name}]')

            copy_details = next(iter(backup_destinations), None)

        else: #Any other subtype like Laptop and Archiver Plan
            backup_destinations = self._properties.get('storage', {}).get('copy', [])
            if copy_name:
                backup_destinations = list(filter(lambda item: item.get('StoragePolicyCopy', {}).get("copyName") == copy_name, backup_destinations))
            if not backup_destinations:
                raise SDKException('Plan', '102', f'No copy found with name: [{copy_name}]')
            if len(backup_destinations) > 1:
                raise SDKException('Plan', '102', f'Multiple copies found with name: [{copy_name}]')
            copy_details = next(iter(backup_destinations), None)

        return copy.deepcopy(copy_details) # return a deep copy to avoid modifying the original properties

    def get_storage_copy_id(self, copy_name: str, region_name: Optional[str] = None) -> int:
        """Gets the storage copy id of the given copy name

        Args:
            copy_name   (str): Name of the copy
            region_name (str, optional): Name of the region

        Returns:
            int: Storage copy id of the given copy name

        Usage:
            # Example 1: Get storage copy ID by copy name
            # copy_id = plan_object.get_storage_copy_id('copy1')

            # Example 2: Get storage copy ID by copy name and region name
            # copy_id = plan_object.get_storage_copy_id('copy1', 'region1')
            pass
        """
        copy_details = self.get_storage_copy_details(copy_name, region_name)
        if self.subtype != PlanSubTypes.SERVER.value: #For non-server plans
            return copy_details.get('StoragePolicyCopy', {}).get('copyId', 0) if copy_details else 0
        return copy_details.get('planBackupDestination', {}).get('id', 0) if copy_details else 0

    def add_copy(self, copy_name: str, storage_pool: str, retention: int=0, extended_retention: dict=None, region: str=None) -> None:
        """Method to add an aux copy to the plan

        Args:
            copy_name    (str): name of the copy that is being added
            storage_pool (str): name of the storage pool that is to be used for the copy
            retention    (int): retention period in days for the copy
            extended_retention (dict): extended retention rules of a copy
            region       (str): region name to which copy needs to be added

        Raises:
            SDKException:
                -   if failed to add new copy to the plan

        Usage:
            plan.add_copy(copy_name='copy1', storage_pool='pool1', retention=60)
            plan.add_copy(copy_name='copy2', storage_pool='pool2', retention=90, extended_retention={'rule': 'value'})
            plan.add_copy(copy_name='copy3', storage_pool='pool3', region='region1')
        """
        copy_details = {
            "backupDestinationName": copy_name,
            "storage_name": storage_pool,
        }
        #Make changes for defaults if its Tape pool
        storage_pool_obj = self._commcell_object.storage_pools.get(storage_pool)
        gacp = False; worm = False
        if storage_pool_obj.storage_type == StorageType.TAPE.value:
            gacp = True
            if retention: # If retention is provided, use it
                copy_details['retentionPeriodDays'] = retention
            else:
                copy_details['retentionPeriodDays'] = None  # Default retention -> inherit from tape pools
            copy_details['backupsToCopy'] = "MONTHLY_FULLS" # Default backups to copy for tape pools
            copy_details['fullBackupTypesToCopy'] = "LAST"  # Default full backup types to copy for tape pools
        else:
            if retention:
                copy_details['retentionPeriodDays'] = retention
            else:
                copy_details['retentionPeriodDays'] = 30  # Default retention for non-tape pools
        if storage_pool_obj.is_worm_storage_lock_enabled: #copies inhering worm pools should not be overriding pool retention
            worm= True
            copy_details['retentionPeriodDays'] = None
        if extended_retention:
            if (storage_pool_obj.storage_type == StorageType.TAPE.value or storage_pool_obj.is_worm_storage_lock_enabled) and retention is None:
                raise SDKException('Plan', '102', 'Retention period days must be specified when adding extended retention rules for Tape storage pool')
            copy_details['useExtendedRetentionRules'] = True
            copy_details["extendedRetentionRules"] = extended_retention

        request_json = {
            'destinations': [self.plan_v4_helper.get_copy_payload(copy_details, is_aux_copy=True, gacp=gacp, worm=worm)]
        }
        for key in list(request_json['destinations'][0].keys()):
            if request_json['destinations'][0][key] is None:
                del request_json['destinations'][0][key]
        # during add copy, region should be specified as the separate blob
        if region:
            request_json['region'] = {"id": int(self._commcell_object.regions.get(region).region_id)}

        flag, response = self._cvpysdk_object.make_request('POST', self._SERVER_PLAN_BACKUP_DESTINATION, request_json)

        self.__handle_response(flag, response, custom_error_message=f'Failed to add new copy to the plan : [{self.plan_name}]')


    def edit_copy(self, copy_name: str, new_retention_days: int = None, new_recovery_points: int = None, new_extended_retention: dict = None, current_region_name: str = None) -> None:
        """Method to edit a copy settings

        Args:
            copy_name           (str): name of the copy that is being edited
            new_retention_days  (int): new retention period in days for the copy
            new_recovery_points (int): new recovery points for the snap copy
            new_extended_retention (dict): new extended retention rules of a copy
            current_region_name (str): name of the region from which the copy needs to be edited

        Raises:
            SDKException:
                - if both retention days and recovery points are set at the same time
                - if recovery points are set for a non-snap copy
                - if failed to edit copy settings for the plan

        Usage:
            plan.edit_copy(copy_name='copy1', new_retention_days=60)
            plan.edit_copy(copy_name='copy2', new_recovery_points=10)
            plan.edit_copy(copy_name='copy3', new_extended_retention={
                "firstExtendedRetentionRule": {
                    "isInfiniteRetention": False,
                    "type": "WEEKLY_FULLS",
                    "retentionPeriodDays": 90
                }
            })
            plan.edit_copy(copy_name='copy4', current_region_name='region1')
        """
        copy_details = self.get_storage_copy_details(copy_name, current_region_name)
        copy_id = self.get_storage_copy_id(copy_name, current_region_name)
        is_snap_copy = copy_details.get('isSnapCopy', False)

        # input validation
        if new_retention_days is not None and new_recovery_points is not None:
            raise SDKException('Plan', '102', 'Both retention days and recovery points cannot be set at the same time')

        if new_recovery_points and not is_snap_copy:
            raise SDKException('Plan', '102', 'Recovery points can be set only for snap copy')

        # copy the old details to the required payload first
        required_props = ['retentionPeriodDays', 'retentionRuleType', 'useExtendedRetentionRules', 'extendedRetentionRules']
        new_retention_rules = {key: copy_details[key] for key in required_props if key in copy_details}

        # update the payload based on the input
        if new_retention_days is not None:
            new_retention_rules.update({'retentionPeriodDays': new_retention_days, 'retentionRuleType': "RETENTION_PERIOD"})

        if new_recovery_points is not None:
            new_retention_rules.update({'retentionPeriodDays': new_recovery_points, 'retentionRuleType': "SNAP_RECOVERY_POINTS"})

        if new_extended_retention:
            new_retention_rules.update({'useExtendedRetentionRules': True, 'extendedRetentionRules': new_extended_retention})

        # special property that needs to be sent during edit
        new_retention_rules['fullBackupTypesToBeRetained'] = 'FIRST'

        request_json = {'retentionRules': new_retention_rules}

        flag, response = self._cvpysdk_object.make_request('PUT', self._services['V5_SERVER_PLAN_COPY'] % (self.plan_id, copy_id), request_json)

        self.__handle_response(flag, response, custom_error_message=f'Failed to edit copy settings for the plan : [{self.plan_name}] Copy: [{copy_name}] Region: [{current_region_name}]')

    def clone_copy(self, source_copy_name: str,  new_copy_name: str, storage_pool_name: str, source_region: str=None) -> 'StoragePolicyCopy':
        """
        Method to clone an existing copy in the plan

        Args:
            source_copy_name (str)   -   name of the copy that is being cloned
            new_copy_name (str)      -   name of the new copy that is being created
            storage_pool_name (str)  -   name of the storage pool that is to be used for the new copy
            source_region (str)      -   name of the region from which the copy needs to be cloned
        """
        source_copy_id = self.get_storage_copy_id(source_copy_name, source_region)
        storage_pool_id = self._commcell_object.storage_pools.get(storage_pool_name).storage_pool_id
        api_storage_pool_name = self._commcell_object.storage_pools.get(storage_pool_name).storage_pool_name
        request_json = {
                "backupDestinationName": new_copy_name,
                "storage": {
                    "id": int(storage_pool_id),
                    "name": api_storage_pool_name
            },
                "cloneFromBackupDestination": {
                    "id": source_copy_id,
                    "name": source_copy_name
            }
        }
        if self.plan_type == int(PlanTypes.ARCHIVER.value):
            flag, response = self._cvpysdk_object.make_request('POST', self._V5_ARCHIVER_PLAN_COPY_CLONE % (self.plan_id, source_copy_id), request_json)
        elif self.plan_type == int(PlanTypes.MSP.value):
            if self.subtype in (PlanSubTypes.SERVER_VSA.value, PlanSubTypes.SERVER.value): #Server Plan subtypes
                flag, response = self._cvpysdk_object.make_request('POST', self._V5_SERVER_PLAN_COPY_CLONE % (self.plan_id, source_copy_id), request_json)
            elif self.subtype == PlanSubTypes.LAPTOP.value: #Laptop Plan subtype
                flag, response = self._cvpysdk_object.make_request('POST', self._V5_LAPTOP_PLAN_COPY_CLONE % (self.plan_id, source_copy_id), request_json)
            else:
                raise SDKException('Plan', '102', f'Clone copy not supported for the plan subtype: [{PlanSubTypes(self.subtype).name}]')
        else:
            raise SDKException('Plan', '102', f'Clone copy not supported for the plan type: [{PlanTypes(self.plan_type).name}]')

        self.__handle_response(flag, response, custom_error_message=f'Failed to clone copy for the plan : [{self.plan_name}] Source Copy: [{source_copy_name}]')
        self.refresh()
        return self.storage_policy.get_copy(new_copy_name)

    def delete_copy(self, copy_name: str, region_name: str=None) -> None:
        """Method to remove a copy from the plan

        Args:
            copy_name   (str): name of the copy to be removed
            region_name (str): name of the region from which the copy needs to be removed

        Raises:
            SDKException:
                -   if failed to remove the copy from the plan

        Usage:
            plan.delete_copy(copy_name='copy1')
            plan.delete_copy(copy_name='copy2', region_name='region1')
        """
        copy_id = self.get_storage_copy_id(copy_name, region_name)

        flag, response = self._cvpysdk_object.make_request('DELETE', self._services['V4_SERVER_PLAN_COPY'] % (self.plan_id, copy_id))

        self.__handle_response(flag, response, custom_error_message=f'Failed to remove copy from the plan: [{self.plan_name}]')


    def add_region(self, region_name: str) -> None:
        """Method to add a region to the plan

        Args:
            region_name (str): name of the region that is being added

        Raises:
            SDKException:
                -   if failed to add new region to the plan

        Usage:
            plan.add_region(region_name='region1')
        """
        region_id = self._commcell_object.regions.get(region_name).region_id

        request_json = {
            "regionToConfigure": {
                "id": int(region_id)
            }
        }

        flag, response = self._cvpysdk_object.make_request('PUT', self._V4_PLAN, request_json)

        self.__handle_response(flag, response, custom_error_message=f'Failed to add new region to the plan : [{self.plan_name}]')


    def remove_region(self, region_name: str) -> None:
        """Method to remove a region from the plan

        Args:
            region_name (str): name of the region that is being removed

        Raises:
            SDKException:
                -   if failed to remove the region from the plan

        Usage:
            plan.remove_region(region_name='region1')
        """
        region_id = self._commcell_object.regions.get(region_name).region_id

        flag, response = self._cvpysdk_object.make_request('DELETE', self._services['SERVER_PLAN_REGIONS'] % (self.plan_id, region_id))

        self.__handle_response(flag, response, custom_error_message=f'Failed to remove region from the plan: [{self.plan_name}]')

    def associate_company(self, company_name: str | list[str]) -> None:
        """Method to associate a company to the plan

        Args:
            company_name (str) | List<str>: name of the company that is being associated

        Raises:
            SDKException:
                -   if failed to associate the company to the plan

        Usage:
            plan.associate_company(company_name='company1')
        """
        if isinstance(company_name, str):
            company_id = self._commcell_object.organizations.get(company_name).organization_id
            companies = [{"providerId": company_id}]
        elif isinstance(company_name, list):
            companies = [{"providerId": self._commcell_object.organizations.get(name).organization_id} for name in company_name]
        else:
            raise SDKException('Plan', '102', f'Invalid type for company_name: {type(company_name)}')

        request_json = {
            "associationsOperationType": "OVERWRITE",
            "companies": companies
            }

        flag, response = self._cvpysdk_object.make_request('PUT', self._COMPANY_ASSOCIATION, request_json)

        self.__handle_response(flag, response, custom_error_message=f'Failed to associate company to the plan : [{self.plan_name}]')


    def get_schedule_properties(self, schedule_filter: dict) -> dict:
        """Method to get the schedule properties of the plan

        Args:
            schedule_filter (dict): dictionary containing the filter criteria for the schedule

        Returns:
            dict: schedule properties of the plan

        Raises:
            SDKException:
                - if no schedule is found with the provided filter
                - if multiple schedules are found with the provided filter

        Usage:
            # select the full backup schedule
            schedule_filter = {"backupType": "FULL"}
            properties = plan.get_schedule_properties(schedule_filter)

            # select the schedule where backup type is incremental and schedule is applicable to all agents
            schedule_filter = {"backupType": "INCREMENTAL", "forDatabasesOnly": False}
            properties = plan.get_schedule_properties(schedule_filter)
        """
        schedules = self._v4_plan_properties['rpo']['backupFrequency']['schedules']
        filtered_schedules = [schedule for schedule in schedules if all(schedule.get(key) == value for key, value in schedule_filter.items())]

        if not filtered_schedules:
            raise SDKException('Plan', '102', f'No schedule found with the provided filter: {schedule_filter} for plan: [{self.plan_name}]')

        if len(filtered_schedules) > 1:
            raise SDKException('Plan', '102', f'Multiple schedules found with the provided filter: {schedule_filter} for plan: [{self.plan_name}]')

        return copy.deepcopy(filtered_schedules[0]) # return a deep copy to avoid modifying the original schedule properties


    def add_schedule(self, schedule_options: dict) -> dict:
        """Method to add a new schedule to the plan

        Args:
            schedule_options (dict): schedule options to be added (backupType is mandatory)
                                    Can include 'schedulePattern' with 'jobStaggerDurationInMins' for staggering

        Returns:
            dict: Dictionary containing the newly created schedule's IDs
                  {'scheduleId': int, 'policyId': int}

        Raises:
            SDKException:
                - if failed to add the schedule to the plan

        Usage:
            # create schedule and get its IDs
            result = plan.add_schedule({"backupType": "INCREMENTAL"})
            schedule_id = result['scheduleId']
            policy_id = result['policyId']

            # create schedule with job staggering enabled (60 minutes)
            result = plan.add_schedule({
                "backupType": "INCREMENTAL",
                "schedulePattern": {"jobStaggerDurationInMins": 60}
            })

            # create schedule with advanced properties
            result = plan.add_schedule({
                "backupType": "FULL",
                "schedulePattern": {
                    "scheduleFrequencyType": "DAILY",
                    "startTime": 75600,
                    "frequency": 1
                }
            })

            # specify agents for schedules
            plan.add_schedule({"backupType": "INCREMENTAL", "forDatabasesOnly": False})
            plan.add_schedule({"backupType": "FULL", "forDatabasesOnly": True})

            # advance properties for schedules
            plan.add_schedule({"backupType": "TRANSACTIONLOG", "scheduleOption": {"useDiskCacheForLogBackups": True}})
        """
        # Capture existing schedule IDs before adding
        existing_ids = {(s.get('scheduleId'), s.get('policyId'))
                        for s in self._v4_plan_properties['rpo']['backupFrequency']['schedules']}

        schedule_payload = self.plan_v4_helper.get_schedule_payload(schedule_options)

        payload = {
            "backupFrequency": {
                "schedules": [schedule_payload]
            }
        }
        flag, response = self._cvpysdk_object.make_request('PUT', self._PLAN_RPO, payload)

        self.__handle_response(flag, response, custom_error_message=f'Failed to add new schedule to the plan: [{self.plan_name}]')

        # Refresh and find the newly added schedule using set difference
        self.refresh()

        current_ids = {(s.get('scheduleId'), s.get('policyId'))
                       for s in self._v4_plan_properties['rpo']['backupFrequency']['schedules']}
        new_ids = current_ids - existing_ids

        if not new_ids:
            raise SDKException('Plan', '102', 'Failed to retrieve the newly added schedule IDs')

        schedule_id, policy_id = new_ids.pop()
        return {'scheduleId': schedule_id, 'policyId': policy_id}


    def edit_schedule(self, schedule_options: dict, schedule_filter: dict) -> None:
        """Method to edit the schedule options of the plan

        Args:
            schedule_options (dict): schedule options to be edited
            schedule_filter  (dict): schedule for which the options are to be edited

        Raises:
            SDKException:
                - if failed to edit the schedule options of the plan

        Usage:
            # Define schedule filter
            schedule_filter = {"backupType": "FULL"}

            # Edit schedule options
            schedule_options = {
                "schedulePattern": {
                    "scheduleFrequencyType": "DAILY",
                    "startTime": 36000,
                    "frequency": 2
                }
            }
            plan.edit_schedule(schedule_options, schedule_filter)
        """
        schedule_payload = self.get_schedule_properties(schedule_filter)

        schedule_payload['scheduleOperation'] = 'MODIFY'
        # update the payload with the new provided options
        schedule_payload = self.plan_v4_helper.update_payload(schedule_payload, schedule_options)

        payload = {
            "backupFrequency": {
                "schedules": [schedule_payload]
            }
        }

        flag, response = self._cvpysdk_object.make_request('PUT', self._PLAN_RPO, payload)

        self.__handle_response(flag, response, custom_error_message=f'Failed to edit schedule options for the plan: [{self.plan_name}]')


    def delete_schedule(self, schedule_filter: dict) -> None:
        """Method to delete the schedule from the plan

        Args:
            schedule_filter (dict): schedule to be deleted

        Raises:
            SDKException:
                - if failed to edit the schedule options of the plan

        Usage:
            # Define schedule filter
            schedule_filter = {"backupType": "FULL"}
            plan.delete_schedule(schedule_filter)
        """
        schedule_payload = self.get_schedule_properties(schedule_filter)
        schedule_payload['scheduleOperation'] = 'DELETE'

        payload = {
            "backupFrequency": {
                "schedules": [schedule_payload]
            }
        }

        flag, response = self._cvpysdk_object.make_request('PUT', self._PLAN_RPO, payload)

        self.__handle_response(flag, response, custom_error_message=f'Failed to delete schedule from the plan: [{self.plan_name}]')


    def get_job_stagger_duration(self, schedule_id: int) -> int:
        """Returns the job stagger duration in minutes for the given schedule ID.

        Args:
            schedule_id (int): ID of the schedule

        Returns:
            int: stagger duration in minutes; 0 if staggering is not configured

        Raises:
            SDKException:
                - if no schedule is found with the provided ID

        Usage:
            duration = plan.get_job_stagger_duration(123)
        """
        props = self.get_schedule_properties({'scheduleId': schedule_id})
        return props.get('schedulePattern', {}).get('jobStaggerDurationInMins', 0)


    def set_job_stagger_duration(self, schedule_id: int, duration_mins: int) -> None:
        """Sets the job stagger duration in minutes for the given schedule ID.

        Args:
            schedule_id   (int): ID of the schedule
            duration_mins (int): stagger window in minutes; pass 0 to disable staggering

        Raises:
            SDKException:
                - if no schedule is found with the provided ID
                - if the update request fails

        Usage:
            # Enable staggering with a 60-minute window
            plan.set_job_stagger_duration(123, 60)

            # Disable staggering
            plan.set_job_stagger_duration(123, 0)
        """
        self.edit_schedule(
            {'schedulePattern': {'jobStaggerDurationInMins': duration_mins}},
            {'scheduleId': schedule_id}
        )

    def is_job_staggering_enabled(self, schedule_id: int) -> bool:
        """Check if job staggering is enabled for the given schedule ID.

        Args:
            schedule_id (int): ID of the schedule

        Returns:
            bool: True if staggering is enabled (duration > 0), False otherwise

        Raises:
            SDKException:
                - if no schedule is found with the provided ID

        Usage:
            if plan.is_job_staggering_enabled(123):
                print("Staggering is enabled")
        """
        return self.get_job_stagger_duration(schedule_id) > 0

    def edit_snapshot_options(self, enable_backup_copy:bool=True, backup_copy_rpo: int=None) -> None:
        """Method to edit the snapshot options of the plan

        Args:
            enable_backup_copy (bool): enable backup copy for the plan
            backup_copy_rpo  (int): backup copy RPO for the plan

        Raises:
            SDKException:
                -   if failed to edit the snapshot options of the plan

        Usage:
            plan.edit_snapshot_options(enable_backup_copy=False, backup_copy_rpo=30)
            plan.edit_snapshot_options(enable_backup_copy=True)
            plan.edit_snapshot_options(backup_copy_rpo=60)
        """
        request_json = {
            "snapshotOptions": {
                "enableBackupCopy": enable_backup_copy
            }
        }

        if backup_copy_rpo:
            request_json["snapshotOptions"]["backupCopyRPOMins"] = backup_copy_rpo

        flag, response = self._cvpysdk_object.make_request('PUT', self._V4_PLAN, request_json)

        self.__handle_response(flag, response, custom_error_message=f'Failed to edit snapshot settings for the plan : [{self.plan_name}]')


    def add_storage_copy(self, copy_name: str, storage_pool: str, retention: int=30, extended_retention: tuple=None) -> dict:
        """Add a storage copy as backup destination to this plan
        Args:
            copy_name    (str): name of the copy that is being added
            storage_pool (str): name of the storage pool for the copy to be added
            retention    (int): retention period in days for the copy
            extended_retention (tuple): extended retention rules of a copy

        Returns:
            dict: dictionary of all copies of this plan

        Raises:
            SDKException:
                - if copy name or storage pool is not a string
                - if storage policy copy already exists

        Usage:
            plan.add_storage_copy(copy_name='copy1', storage_pool='pool1', retention=60)
            plan.add_storage_copy(copy_name='copy2', storage_pool='pool2', retention=90, extended_retention=(1, True, "EXTENDED_ALLFULL", 0, 0))
        """
        if isinstance(copy_name, str) and isinstance(storage_pool, str):
            if not self.storage_policy.has_copy(copy_name):
                self.storage_policy.create_secondary_copy(
                    copy_name,
                    global_policy=storage_pool
                )
                self.storage_policy.get_copy(copy_name).copy_retention = (retention, 0, 0)
                if extended_retention:
                    self.storage_policy.get_copy(
                        copy_name).extended_retention_rules = extended_retention
                self.refresh()
                return self.storage_copies
            else:
                err_msg = f'Storage Policy copy "{copy_name}" already exists.'
                raise SDKException('Storage', '102', err_msg)
        else:
            raise SDKException(
                'Plan', '102', 'Copy name and storage pool name must be a string.'
            )


    def disable_full_schedule(self) -> None:
        """Disable the full backup schedule of the plan

        Raises:
            IndexError:
                - if full backup schedule is not enabled

        Usage:
            plan.disable_full_schedule()
        """
        try:
            self.schedule_policies['data'].delete_schedule(schedule_id=list(filter(
                lambda st: st['subTask']['flags'] == 4194304, self.schedule_policies['data']._subtasks
            ))[0]['subTask']['subTaskId'])
        except IndexError:
            raise IndexError('Full backup schedule not enabled')


    def edit_association(self, entities: list, new_plan: str=None) -> None:
        """Reassociates or dissociates the entities from this plan
        Args:
            entities (list): list containing entity objects whose plan association must be edited
            new_plan (str): new plan to which the associated entities must be reassociated with

        Raises:
            SDKException:
                - if plan not found

        Usage:
            entities = [
                {
                    "clientName": "client",
                    "subclientName": "subclient",
                    "backupsetName": "backupset",
                    "appName": "app"
                }
            ]
            plan.edit_association(entities)
            plan.edit_association(entities, new_plan='new_plan_name')
        """
        req_json = {
            'plan': {
                'planName': self.plan_name
            },
            'entities': entities
        }
        if new_plan is not None:
            if self._commcell_object.plans.has_plan(new_plan):
                req_json.update({
                    'planOperationType': 'OVERWRITE',
                    'newPlan': {
                        'planName': new_plan
                    }
                })
            else:
                SDKException('Plan', '102', 'No plan exists with name: {0}'.format(
                    new_plan)
                )
        else:
            req_json.update({
                'planOperationType': 'DELETE'
            })
        req_url = self._services['ASSOCIATED_ENTITIES'] % (self._plan_id)
        flag, response = self._cvpysdk_object.make_request(
            'PUT', req_url, req_json
        )

        if flag:
            if 'response' in response.json():
                error_code = str(response.json()["response"][0]["errorCode"])

                if error_code == "0":
                    self.refresh()
                    return
            else:
                error_message = str(response.json()["errorMessage"])
                o_str = 'Failed to edit plan associated entities\nError: "{0}"'
                raise SDKException('Plan', '102', o_str.format(error_message))
        else:
            response_string = self._commcell_object._update_response_(response.text)
            raise SDKException('Response', '101', response_string)


    def run_plan_schedule(self, schedule_id: int, policy_id: int) -> None:
        """Method to run a schedule for all the subclients associated with this plan.
        Args:
            schedule_id (int): schedule id of the plan
            policy_id   (int): policy id of the plan

        Raises:
            SDKException:
                - if no associated sublicent found to run the schedule

        Usage:
            plan.run_plan_schedule(schedule_id=123, policy_id=456)
        """
        request_json = {
            "scheduleId": int(schedule_id),
            "policyId": int(policy_id)
        }
        flag, response = self._cvpysdk_object.make_request('POST', self._PLAN_RPO_RUN, request_json)

        self.__handle_response(flag, response, custom_error_message=f'Failed to run schedule for the plan: [{self.plan_name}]')

    def _update_plan_props(self, props: dict) -> tuple:
        """Updates the properties of the plan

            Args:
                props (dict): dictionary containing the properties to be updated
                                    {
                                        'planName': 'NewName'
                                    }

            Raises:
                SDKException:
                    if there is failure in updating the plan

            Returns:
                tuple: A tuple containing the status of the update and the error code.
                       If the update is successful, the tuple will contain (True, error_code).
                       If the update fails, the tuple will contain (False, error_code, error_message).

            Usage:
                plan._update_plan_props({'planName': 'NewName'})
        """
        flag, response = self._cvpysdk_object.make_request(
            'PUT', self._PLAN, props
        )
        if flag:
            if response.json():
                error_code = str(response.json()["errors"][0]["status"]["errorCode"])
                error_message = str(response.json()["errors"][0]["status"]["errorMessage"])

                if error_code == "0":
                    self.refresh()
                    return (True, error_code)
                else:
                    return (False, error_code, error_message)
            else:
                raise SDKException('Response', '102')
        else:
            response_string = self._commcell_object._update_response_(response.text)
            raise SDKException('Response', '101', response_string)


    def _get_associated_entities(self) -> dict:
        """Gets all the backup entities associated with the plan.

            Returns:
                dict: dictionary containing list of entities that are
                       associated with the plan.

            Raises:
                SDKException:
                    if response is empty

                    if response is not success

            Usage:
                entities = plan._get_associated_entities()
        """
        request_url = self._services['ASSOCIATED_ENTITIES'] % (self._plan_id)
        flag, response = self._cvpysdk_object.make_request(
            'GET', request_url
        )

        if flag:
            if response.json() and 'entities' in response.json():
                self._associated_entities = response.json()['entities']
        else:
            response_string = self._commcell_object._update_response_(response.text)
            raise SDKException('Response', '101', response_string)


    @property
    def plan_id(self) -> str:
        """Treats the plan id as a read-only attribute."""
        return self._plan_id


    @property
    def plan_name(self) -> str:
        """Treats the plan name as a read-only attribute."""
        return self._plan_name


    @plan_name.setter
    def plan_name(self, value: str) -> None:
        """modifies the plan name

        Args:
            value (str): The new name for the plan.

        Raises:
            SDKException:
                if the input is not a string

                if the plan name update fails

        Usage:
            plan.plan_name = "New Plan Name"
        """
        # use v4 API for server plans
        if self.subtype == PlanSubTypes.SERVER.value:
            req_json = {
                "newName": value
            }

            flag, response = self._cvpysdk_object.make_request('PUT', self._V4_PLAN, req_json)

            self.__handle_response(flag, response, custom_error_message=f'Failed to update the plan name: [{self._plan_name}]')
            return

        if isinstance(value, str):
            req_json = {
                'summary': {
                    'plan': {
                        'planName': value
                    }
                }
            }
            resp = self._update_plan_props(req_json)

            if resp[0]:
                return
            else:
                o_str = 'Failed to update the plan name\nError: "{0}"'
                raise SDKException('Plan', '102', o_str.format(resp[2]))
        else:
            raise SDKException(
                'Plan', '102', 'Plan name must be a string value'
            )


    @property
    def sla_in_minutes(self) -> int:
        """Treats the plan SLA/RPO as a read-only attribute."""
        return self._sla_in_minutes


    @sla_in_minutes.setter
    def sla_in_minutes(self, value: int) -> None:
        """Modifies the plan SLA/RPO

        Args:
            value (int): The new SLA/RPO value in minutes.

        Raises:
            SDKException:
                if the input is not an integer

                if the plan SLA update fails

        Usage:
            plan.sla_in_minutes = 60
        """
        if isinstance(value, int):
            req_json = {
                'summary': {
                    'slaInMinutes': value
                }
            }
            resp = self._update_plan_props(req_json)

            if resp[0]:
                return
            else:
                o_str = 'Failed to update the plan SLA\nError: "{0}"'
                raise SDKException('Plan', '102', o_str.format(resp[2]))
        else:
            raise SDKException(
                'Plan', '102', 'Plan SLA must be an int value'
            )


    @property
    def operation_window(self) -> dict:
        """Treats the plan incremental operation window as a read-only attribute"""
        return self._operation_window


    @operation_window.setter
    def operation_window(self, value: list) -> None:
        """Modifies the incremental operation window of the plan

            Args:
                value (list): list of time slots for setting the backup window

                value (None): set value to None to clear the operation window

            Raises:
                SDKException:
                    if the input is incorrect

                    if the operation window configuration fails

            Usage:
                plan.operation_window = [{'fromTime': '00:00', 'toTime': '23:59', 'days': ['Monday', 'Tuesday']}]
                plan.operation_window = None
        """
        if isinstance(value, list):
            req_json = {
                "operationWindow": {
                    "operations": [
                        2,
                        4
                    ],
                    "dayTime": value
                }
            }
            resp = self._update_plan_props(req_json)
            if resp[0]:
                self.refresh()
                return
            else:
                o_str = 'Failed to update the operation window\nError: "{0}"'
                raise SDKException('Plan', '102', o_str.format(resp[2]))
        elif value is None:
            self._commcell_object.operation_window.delete_operation_window(
                rule_id=self._operation_window['ruleId']
            )
            self.refresh()
            return
        else:
            raise SDKException(
                'Plan', '102', 'Plan operation window must be a list value or None'
            )


    @property
    def full_operation_window(self) -> dict:
        """Treats the plan full backup operation window as a read-only attribute"""
        return self._full_operation_window


    @full_operation_window.setter
    def full_operation_window(self, value: list) -> None:
        """Modifies the full backup operation window of the plan

            Args:
                value (list): list of time slots for setting the backup window

                value (None): set value to None to clear the operation window

            Raises:
                SDKException:
                    if the input is incorrect

                    if the operation window configuration fails

            Usage:
                plan.full_operation_window = [{'fromTime': '00:00', 'toTime': '23:59', 'days': ['Monday', 'Tuesday']}]
                plan.full_operation_window = None
        """
        if isinstance(value, list):
            req_json = {
                "operationWindow": {
                    "operations": [
                        1,
                    ],
                    "dayTime": value
                }
            }
            resp = self._update_plan_props(req_json)
            if resp[0]:
                self.refresh()
                return
            else:
                o_str = 'Failed to update the full operation window\nError: "{0}"'
                raise SDKException('Plan', '102', o_str.format(resp[2]))
        elif value is None:
            self._commcell_object.operation_window.delete_operation_window(
                rule_id=self._full_operation_window['ruleId']
            )
            self.refresh()
            return
        else:
            raise SDKException(
                'Plan', '102', 'Plan full operation window must be a list value or None'
            )


    @property
    def plan_type(self) -> int:
        """Treats the plan type as a read-only attribute."""
        return self._plan_type


    @property
    def subtype(self) -> int:
        """Treats the plan subtype as a read-only attribute."""
        return self._subtype


    @property
    def override_entities(self) -> dict:
        """Treats the plan override_entities as a read-only attribute."""
        return self._override_entities


    @override_entities.setter
    def override_entities(self, value: dict) -> None:
        """Sets the override restrictions for the plan

        Args:
            value (dict): Dictionary containing the override restrictions.

        Raises:
            SDKException:
                if the input is not a dictionary

                if the plan override restrictions update fails

        Usage:
            plan.override_entities = {
                "isSealed": False,
                "enforcedEntitiesOperationType": 1,
                "privateEntitiesOperationType": 1
            }
        """
        req_json = {
            "inheritance": {
                "isSealed": False,
                "enforcedEntitiesOperationType": 1,
                "privateEntitiesOperationType": 1
            }
        }
        if isinstance(value, dict):
            req_json['inheritance'].update(value)
            resp = self._update_plan_props(req_json)
            if resp[0]:
                return
            else:
                o_str = 'Failed to update the plan override restrictions\nError: "{0}"'
                raise SDKException('Plan', '102', o_str.format(resp[2]))
        else:
            raise SDKException(
                'Plan', '102', 'Override restrictions must be defined in a dict'
            )


    def __set_storage_policy(self) -> None:
        """Method to set the storage policy of the plan

        Raises:
            SDKException:
                if the storage policy is not found

        Usage:
            This method is called internally and not intended for direct use.
        """
        self._commcell_object.storage_policies.refresh()
        storage_policy_name = self._plan_properties.get('storage', {}).get('storagePolicy', {}).get('storagePolicyName')
        if storage_policy_name and self._commcell_object.storage_policies.has_policy(storage_policy_name):
            self._child_policies['storagePolicy'] = self._commcell_object.storage_policies.get(storage_policy_name)
        else:
            raise SDKException('Plan', '102', f'Failed to fetch storage policy: {storage_policy_name}')

    def _get_storage_policy_service_keys(self) -> tuple:
        """Return the collection and item service keys for this plan's policies.

        Returns
        -------
        tuple[str, str]
            Service registry keys for the policy collection and item.

        Raises
        ------
        SDKException
            If plan subtype does not support plan-scoped storage policies.
        """
        if self.plan_type == int(PlanTypes.ARCHIVER.value):
            return 'V5_ARCHIVE_PLAN_STORAGE_POLICIES', 'V5_ARCHIVE_PLAN_STORAGE_POLICY'
        if self.subtype == PlanSubTypes.LAPTOP.value:
            return 'V5_LAPTOP_PLAN_STORAGE_POLICIES', 'V5_LAPTOP_PLAN_STORAGE_POLICY'
        if self.plan_type == int(PlanTypes.MSP.value) and self.subtype in (
                PlanSubTypes.SERVER.value, PlanSubTypes.SERVER_FS.value, PlanSubTypes.SERVER_VSA.value):
            return 'V5_SERVER_PLAN_STORAGE_POLICIES', 'V5_SERVER_PLAN_STORAGE_POLICY'

        raise SDKException('Plan', '102', f'Storage policies are not supported for plan subtype: [{self.subtype}]')

    def _get_storage_policy_endpoint(
            self, storage_policy_id: Optional[Union[int, str]] = None) -> str:
        """Build the collection or item endpoint for this plan's policies.

        Parameters
        ----------
        storage_policy_id : int or str, optional
            Policy ID for an item endpoint. Omit for the collection endpoint.

        Returns
        -------
        str
            The formatted service URL.

        Raises
        ------
        SDKException
            If an item ID is not a positive integer or the plan subtype is unsupported.
        """
        collection_key, policy_key = self._get_storage_policy_service_keys()
        if storage_policy_id is None:
            return self._services[collection_key] % self.plan_id
        if isinstance(storage_policy_id, bool):
            raise SDKException('Plan', '101', 'storage_policy_id must be a positive integer')
        try:
            policy_id = int(storage_policy_id)
        except (TypeError, ValueError):
            raise SDKException('Plan', '101', 'storage_policy_id must be a positive integer')
        if policy_id <= 0:
            raise SDKException('Plan', '101', 'storage_policy_id must be a positive integer')
        return self._services[policy_key] % (self.plan_id, policy_id)

    def _make_plan_storage_policy_request(self,
                                         method: str,
                                         endpoint: str,
                                         payload: Optional[Dict[str, object]] = None,
                                         operation: str = 'plan storage policy operation') -> Dict[str, object]:
        """Send a plan storage-policy request and validate its response envelope.

        Parameters
        ----------
        method : str
            HTTP method for the request.
        endpoint : str
            Formatted SDK service endpoint.
        payload : dict[str, object], optional
            Request fields, when required by the endpoint.
        operation : str, default 'plan storage policy operation'
            Operation description included in SDK error messages.

        Returns
        -------
        dict[str, object]
            Validated response object.

        Raises
        ------
        SDKException
            If the HTTP request fails, the response is malformed, or the API reports an error.
        """
        return _make_storage_policy_request(
            self._commcell_object,
            method,
            endpoint,
            payload,
            operation,
            'Plan'
        )

    @staticmethod
    def _get_entity_identity(
            entity_properties: Dict[str, Any]) -> Tuple[Optional[int], Optional[str]]:
        """Extract the identifier and name from a Plan or policy response.

        Parameters
        ----------
        entity_properties : dict[str, Any]
            Plan or storage policy summary/detail object from the API.

        Returns
        -------
        tuple[int or None, str or None]
            Policy ID and name, when supplied by the response.

        Raises
        ------
        SDKException
            If the response value is not a mapping.
        """
        if not isinstance(entity_properties, dict):
            raise SDKException('Response', '102', 'Plan or storage policy response entry must be an object')
        if isinstance(entity_properties.get('storagePolicy'), dict):
            entity_properties = entity_properties['storagePolicy']
        policy_id = entity_properties.get('id')
        if policy_id is None:
            policy_id = entity_properties.get('storagePolicyId')
        policy_name = entity_properties.get('name') or entity_properties.get('storagePolicyName')
        try:
            policy_id = int(policy_id) if policy_id is not None else None
        except (TypeError, ValueError):
            raise SDKException('Response', '102', 'Storage policy response contains an invalid ID')
        if policy_name is not None and not isinstance(policy_name, str):
            raise SDKException('Response', '102', 'Storage policy response contains an invalid name')
        return policy_id, policy_name

    def get_storage_policies(self) -> List[StoragePolicy]:
        """Return storage policy objects associated with this plan.

        Returns
        -------
        list[StoragePolicy]
            Plan-scoped storage policy objects.

        Raises
        ------
        SDKException
            If the API request fails or returns malformed policy data.

        Examples
        --------
            policies = plan.get_storage_policies()
        """
        url = self._get_storage_policy_endpoint()
        response_value = self._make_plan_storage_policy_request(
            'GET', url, operation='get plan storage policies'
        )
        policies = response_value.get('storagePolicies')
        if policies is None:
            return []
        if not isinstance(policies, list):
            raise SDKException('Response', '102', 'storagePolicies must be a list')

        storage_policies = []
        for policy_properties in policies:
            if not isinstance(policy_properties, dict):
                raise SDKException('Response', '102')
            policy_id, _ = self._get_entity_identity(policy_properties)
            if policy_id is None:
                raise SDKException('Response', '102', 'Storage policy list entry is missing its ID')
            if policy_id <= 0:
                raise SDKException('Response', '102', 'Storage policy list entry has an invalid ID')
            normalized_properties = policy_properties.get('storagePolicy', policy_properties)
            policy_name = self._get_entity_identity(normalized_properties)[1]
            if not policy_name:
                raise SDKException('Response', '102', f'Storage policy {policy_id} is missing its name')
            storage_policies.append(StoragePolicy(
                self._commcell_object,
                policy_name,
                str(policy_id),
                elastic_plan_id=self.plan_id,
                elastic_plan=self
            ))
        return storage_policies

    @property
    def storage_policies(self) -> List[StoragePolicy]:
        """Return the storage policies associated with this plan.

        Returns
        -------
        list[StoragePolicy]
            Plan-scoped storage policy objects.

        Examples
        --------
            policies = plan.storage_policies
        """
        return self.get_storage_policies()

    def get_storage_policy(self, storage_policy_id_or_name: Union[int, str]) -> StoragePolicy:
        """Return a plan-scoped storage policy by ID or name.

        Parameters
        ----------
        storage_policy_id_or_name : int or str
            Positive policy ID or non-empty policy name.

        Returns
        -------
        StoragePolicy
            The requested policy with refreshed details.

        Raises
        ------
        SDKException
            If the identifier is invalid or the policy is not associated with this plan.

        Examples
        --------
            policy = plan.get_storage_policy('104')
        """
        if not isinstance(storage_policy_id_or_name, (int, str)):
            raise SDKException('Plan', '101', 'Policy lookup must be a positive ID or non-empty name')
        if isinstance(storage_policy_id_or_name, int) and storage_policy_id_or_name <= 0:
            raise SDKException('Plan', '101', 'Policy ID must be positive')
        if isinstance(storage_policy_id_or_name, str) and not storage_policy_id_or_name.strip():
            raise SDKException('Plan', '101', 'Policy name cannot be empty')

        lookup_value = str(storage_policy_id_or_name).casefold()
        for storage_policy in self.get_storage_policies():
            if (storage_policy.storage_policy_id.casefold() == lookup_value or
                    (storage_policy.name and storage_policy.name.casefold() == lookup_value)):
                return storage_policy

        raise SDKException('Plan', '102', f'Storage policy not found: [{storage_policy_id_or_name}]')

    def create_storage_policy(self,
                              name: str,
                              storage_pool: StoragePool,
                              primary_copy_name: str = 'Primary',
                              retention_period_days: int = 30) -> StoragePolicy:
        """Add a storage policy to this Plan with its primary copy.

        Parameters
        ----------
        name : str
            Name for the new storage policy.
        storage_pool : StoragePool
            Storage pool object for the primary copy.
        primary_copy_name : str, default 'Primary'
            Name for the primary copy.
        retention_period_days : int, default 30
            Retention in days for the primary copy; zero is sent unchanged.

        Returns
        -------
        StoragePolicy
            The newly created policy, owned by this Plan.

        Raises
        ------
        SDKException
            If arguments are invalid, the API fails, or the response omits the policy ID.

        Examples
        --------
        >>> policy = plan.create_storage_policy('PlanPolicy', storage_pool)
        """
        if not isinstance(name, str) or not name.strip():
            raise SDKException('Plan', '101', 'name must be a non-empty string')
        if not isinstance(storage_pool, StoragePool):
            raise SDKException('Plan', '101', 'storage_pool must be a StoragePool object')
        if storage_pool._commcell_object is not self._commcell_object:
            raise SDKException('Plan', '102', 'storage_pool must belong to this CommCell')
        if not isinstance(primary_copy_name, str) or not primary_copy_name.strip():
            raise SDKException('Plan', '101', 'primary_copy_name must be a non-empty string')
        if type(retention_period_days) is not int or retention_period_days < 0:
            raise SDKException('Plan', '101', 'retention_period_days must be a non-negative integer')
        try:
            storage_pool_id = int(storage_pool.storage_pool_id)
        except (TypeError, ValueError):
            raise SDKException('Plan', '102', 'storage_pool has an invalid ID')
        if storage_pool_id <= 0:
            raise SDKException('Plan', '102', 'storage_pool has an invalid ID')

        payload = {
            'name': name,
            'copies': [{
                'backupDestinationName': primary_copy_name,
                'storagePool': {
                    'id': storage_pool_id,
                    'name': storage_pool.storage_pool_name
                },
                'retentionPeriodDays': retention_period_days
            }]
        }
        response_value = self._make_plan_storage_policy_request(
            'POST', self._get_storage_policy_endpoint(), payload,
            operation=f'create storage policy {name}'
        )
        policy_id, policy_name = self._get_entity_identity(response_value)
        if policy_id is None or policy_id <= 0:
            raise SDKException('Response', '102', f'Create storage policy {name} response is missing its ID')
        return StoragePolicy(
            self._commcell_object,
            policy_name or name,
            str(policy_id),
            elastic_plan_id=self.plan_id,
            elastic_plan=self
        )

    def delete_storage_policy(self, storage_policy_id_or_name: Union[int, str]) -> None:
        """Delete a storage policy associated with this Plan.

        Parameters
        ----------
        storage_policy_id_or_name : int or str
            Positive policy ID or non-empty policy name.

        Returns
        -------
        None
            The policy is deleted on success.

        Raises
        ------
        SDKException
            If the identifier is invalid, the policy is not associated with this Plan, or the API request fails.

        Examples
        --------
        >>> plan.delete_storage_policy('PlanPolicy')
        """
        storage_policy = self.get_storage_policy(storage_policy_id_or_name)
        self._make_plan_storage_policy_request(
            'DELETE', self._get_storage_policy_endpoint(storage_policy.storage_policy_id),
            operation=f'delete storage policy {storage_policy.name}'
        )

    def _get_related_plan_choices(self, service_key: str, response_key: str) -> List['Plan']:
        """Return typed Plan choices from a log/incremental selector endpoint.

        Parameters
        ----------
        service_key : str
            Service registry key for the selector endpoint.
        response_key : str
            Response member containing the related Plan identities.

        Returns
        -------
        list[Plan]
            Available related Plan objects.

        Raises
        ------
        SDKException
            If the endpoint fails or returns malformed policy choices.
        """
        url = self._services[service_key] % self.plan_id
        response_value = self._make_plan_storage_policy_request(
            'GET', url, operation=f'get {response_key}'
        )
        choices = response_value.get(response_key)
        if not isinstance(choices, list):
            raise SDKException('Response', '102', f'{response_key} must be a list')

        related_plans = []
        for choice in choices:
            plan_id, plan_name = self._get_entity_identity(choice)
            if plan_id is None or plan_id <= 0 or not plan_name:
                raise SDKException('Response', '102', f'{response_key} contains an invalid Plan choice')
            related_plans.append(Plan(self._commcell_object, plan_name, str(plan_id)))
        return related_plans

    def get_log_plans(self) -> List['Plan']:
        """Return available related Plans for log backups.

        Returns
        -------
        list[Plan]
            Available log Plan objects.

        Examples
        --------
            log_plans = plan.get_log_plans()
        """
        return self._get_related_plan_choices('V5_PLAN_LOG_PLANS', 'logPlans')

    def get_incremental_plans(self) -> List['Plan']:
        """Return available related Plans for incremental backups.

        Returns
        -------
        list[Plan]
            Available incremental Plan objects.

        Examples
        --------
            incremental_plans = plan.get_incremental_plans()
        """
        return self._get_related_plan_choices('V5_PLAN_INCREMENTAL_PLANS', 'incrementalPlans')

    def _validate_plan_policy_object(self, policy: StoragePolicy, parameter_name: str) -> None:
        """Validate that a StoragePolicy object belongs to this plan and CommCell.

        Parameters
        ----------
        policy : StoragePolicy
            Policy object to validate.
        parameter_name : str
            Public parameter name for diagnostic messages.

        Raises
        ------
        SDKException
            If the object is not a StoragePolicy from this plan and CommCell.
        """
        if not isinstance(policy, StoragePolicy):
            raise SDKException('Plan', '101', f'{parameter_name} must be a StoragePolicy object or None')
        if policy._commcell_object is not self._commcell_object or policy.elastic_plan_id != str(self.plan_id):
            raise SDKException('Plan', '102', f'{parameter_name} must belong to this plan and CommCell')
        try:
            policy_id = int(policy.storage_policy_id)
        except (TypeError, ValueError):
            raise SDKException('Plan', '102', f'{parameter_name} has an invalid policy ID')
        if policy_id <= 0 or not isinstance(policy.name, str) or not policy.name.strip():
            raise SDKException('Plan', '102', f'{parameter_name} has an invalid policy identity')

    def update_storage_policy_association(self,
                                          current_storage_policy: StoragePolicy,
                                          new_storage_policy: StoragePolicy,
                                          subclients: List['Subclient']) -> None:
        """Move Subclient SDK objects from one plan-scoped storage policy to another.

        Parameters
        ----------
        current_storage_policy : StoragePolicy
            Policy currently associated with the selected subclients.
        new_storage_policy : StoragePolicy
            Destination policy in the same plan.
        subclients : list[Subclient]
            Subclient objects to reassociate. An empty list is passed through to the API.

        Raises
        ------
        SDKException
            If inputs are invalid or the API rejects the association update.

        Examples
        --------
            plan.update_storage_policy_association(old_policy, new_policy, subclients)
        """
        self._validate_plan_policy_object(current_storage_policy, 'current_storage_policy')
        self._validate_plan_policy_object(new_storage_policy, 'new_storage_policy')
        if current_storage_policy.storage_policy_id == new_storage_policy.storage_policy_id:
            raise SDKException('Plan', '102', 'Destination policy must differ from current policy')
        if not isinstance(subclients, list):
            raise SDKException('Plan', '101', 'subclients must be a list of Subclient objects')
        from .subclient import Subclient
        subclient_payload = []
        for subclient in subclients:
            if not isinstance(subclient, Subclient):
                raise SDKException('Plan', '101', 'Every subclients entry must be a Subclient object')
            if subclient._commcell_object is not self._commcell_object:
                raise SDKException('Plan', '102', 'All subclients must belong to this CommCell')
            try:
                subclient_id = int(subclient.subclient_id)
            except (TypeError, ValueError):
                raise SDKException('Plan', '102', f'{subclient.subclient_id} has an invalid policy ID')
            if subclient_id <= 0:
                raise SDKException('Plan', '102', 'A subclient has an invalid ID')
            if not isinstance(subclient.subclient_name, str) or not subclient.subclient_name.strip():
                raise SDKException('Plan', '102', 'A subclient has an invalid name')
            subclient_payload.append({'id': subclient.subclient_id, 'name': subclient.subclient_name})

        url = self._services['V4_PLAN_STORAGE_POLICY_ASSOCIATION'] % (
            self.plan_id, current_storage_policy.storage_policy_id
        )
        payload = {
            'newStoragePolicy': {
                'id': int(new_storage_policy.storage_policy_id),
                'name': new_storage_policy.name
            },
            'subClients': subclient_payload
        }
        self._make_plan_storage_policy_request(
            'PUT', url, payload, operation='update storage policy association'
        )

    @property
    def storage_policy(self) -> 'StoragePolicy':
        """Treats the plan storage policy as a read-only attribute

        Returns:
            object: The storage policy object.
        """
        if not self._child_policies.get('storagePolicy'):
            self.__set_storage_policy()

        return self._child_policies.get('storagePolicy')


    @property
    def all_copies(self) -> list:
        """
        Treats the plan's all storage copies as a read-only attribute

        Returns:
            list: list of all the copies
        """
        return self._all_copies


    @property
    def storage_copies(self) -> list:
        """Treats the plan storage policy as a read-only attribute"""
        return self._storage_copies


    def __set_schedule_policies(self) -> None:
        """Sets the schedule policies for the plan

        Usage:
            This method is called internally and not intended for direct use.
        """
        self._commcell_object.schedule_policies.refresh()
        data_schedule_policy_exists = self._plan_properties.get('schedule', {}).get('task', {}).get('taskName')
        log_schedule_policy_exists = self._plan_properties.get('database', {}).get('scheduleLog', {}).get('task', {}).get('taskName')
        snap_schedule_policy_exists = self._plan_properties.get('snapInfo', {}).get('snapTask', {}).get('task', {}).get('taskName')

        if data_schedule_policy_exists:
            self._child_policies['schedulePolicy']['data'] = self.data_schedule_policy

        if log_schedule_policy_exists:
            self._child_policies['schedulePolicy']['log'] = self.log_schedule_policy

        if snap_schedule_policy_exists:
            self._child_policies['schedulePolicy']['snap'] = self.snap_schedule_policy


    @property
    def schedule_policies(self) -> dict:
        """Treats the plan schedule policies as read-only attribute

        Returns:
            dict: A dictionary containing the schedule policies.
        """
        if not self._child_policies.get('schedulePolicy'):
            self.__set_schedule_policies()

        return self._child_policies.get('schedulePolicy')


    def __get_schedule_policy(self, policy_type: str) -> 'SchedulePolicy':
        """
        Returns the schedule policy object of the given policy type

        Args:
            policy_type (str): type of schedule policy to be fetched
                            Eg: 'data', 'log', 'snap'

        Returns:
            object: schedule policy object

        Raises:
            SDKException:
                if the schedule policy type is invalid

                if the schedule policy is not found

        Usage:
            data_policy = plan.__get_schedule_policy('data')
        """
        policy_name = ''
        policy_type = policy_type.lower()

        if policy_type == 'data':
            policy_name = self._plan_properties.get('schedule', {}).get('task', {}).get('taskName', '')
        elif policy_type == 'log':
            policy_name = self._plan_properties.get('database', {}).get('scheduleLog', {}).get('task', {}).get('taskName', '')
        elif policy_type == 'snap':
            policy_name = self._plan_properties.get('snapInfo', {}).get('snapTask', {}).get('task', {}).get('taskName', '')
        else:
            raise SDKException('Plan', '102', 'Invalid schedule policy type')

        schedule_policies = self._commcell_object.schedule_policies

        if not schedule_policies.has_policy(policy_name):
            raise SDKException('Plan', '102', 'Failed to fetch schedule policies')

        return schedule_policies.get(policy_name)


    @property
    def data_schedule_policy(self) -> 'SchedulePolicy':
        """
            Treats the plan data scheduler policy as read-only attribute

            Returns:
                object: data schedule policy object
        """
        if not self._data_schedule_policy:
            self._data_schedule_policy = self.__get_schedule_policy('data')
        return self._data_schedule_policy


    @property
    def log_schedule_policy(self) -> 'SchedulePolicy':
        """
            Treats the plan log schedule policy as read-only attribute

            Returns:
                object: log schedule policy object
        """
        if not self._log_schedule_policy:
            self._log_schedule_policy = self.__get_schedule_policy('log')
        return self._log_schedule_policy


    @property
    def snap_schedule_policy(self) -> 'SchedulePolicy':
        """
            Treats the plan snap schedule policy as read-only attribute

            Returns:
                object: snap schedule policy object
        """
        if not self._snap_schedule_policy:
            self._snap_schedule_policy = self.__get_schedule_policy('snap')
        return self._snap_schedule_policy


    @property
    def addons(self) -> list:
        """Treats the plan addons as read-only attribute"""
        for addon in self._plan_properties.get('summary', {}).get('addons', []):
            self._addons.append(
                addon
            )
        return self._addons


    def __set_subclient_policy_ids(self) -> None:
        """Sets the subclient policy ids for the plan

        Usage:
            This method is called internally and not intended for direct use.
        """
        backup_content = self._plan_properties.get('laptop', {}).get('content', {}).get('backupContent', [])

        self._child_policies['subclientPolicyIds'] = [
            ida['subClientPolicy']['backupSetEntity']['backupsetId']
            for ida in backup_content
            if ida.get('subClientPolicy', {}).get('backupSetEntity', {}).get('backupsetId')
        ]


    @property
    def subclient_policy(self) -> list:
        """Treats the plan subclient policy as a read-only attribute

        Returns:
            list: A list of subclient policy IDs.
        """
        if not self._child_policies.get('subclientPolicyIds'):
            self.__set_subclient_policy_ids()

        return self._child_policies.get('subclientPolicyIds')


    @property
    def associated_entities(self) -> list:
        """getter for the backup entities associated with the plan"""
        return self._associated_entities


    @property
    def parent_plan(self) -> 'Plan':
        """getter for the parent plan of a derived plan"""
        return self._commcell_object.plans.get(self._parent_plan_name)


    @property
    def security_associations(self) -> dict:
        """getter for the plan's security associations
            Eg:
                {
                    'sample_user_group_name': 'role_name'
                }
        """
        return self._security_associations


    def update_security_associations(self, associations_list: list, is_user: bool = True, request_type: str = None, external_group: bool = False) -> None:
        """
        Adds the security association on the plan object

        Args:
            associations_list (list): list of users to be associated
                Example:
                    associations_list = [
                        {
                            'user_name': user1,
                            'role_name': role1
                        },
                        {
                            'user_name': user2,
                            'role_name': role2
                        }
                    ]

            is_user (bool): True or False. set is_user = False, If associations_list made up of user groups
            request_type (str): eg : 'OVERWRITE' or 'UPDATE' or 'DELETE', Default will be OVERWRITE operation
            external_group (bool): True or False, set external_group = True. If Security associations is being done on External User Groups

        Raises:
            SDKException:
                if association is not of List type

        Usage:
            associations_list = [
                {
                    'user_name': 'user1',
                    'role_name': 'role1'
                },
                {
                    'user_name': 'user2',
                    'role_name': 'role2'
                }
            ]
            plan.update_security_associations(associations_list)
            plan.update_security_associations(associations_list, is_user=False, request_type='UPDATE', external_group=True)
        """
        if not isinstance(associations_list, list):
            raise SDKException('Plan', '102')

        SecurityAssociation(self._commcell_object, self)._add_security_association(associations_list,
                                        is_user, request_type, external_group)


    @property
    def content_indexing_props(self) -> dict:
        """returns the DC plan related CI properties from Plan"""
        return self._dc_plan_props


    @property
    def content_indexing(self) -> bool:
        """Returns the Content Indexing status of O365 plan"""
        try:
            ci_status = (self.properties.get("office365Info",{})
                         .get("o365Exchange",{})
                         .get("mbArchiving", {})
                         .get("detail", {})
                         .get("emailPolicy", {})
                         .get("archivePolicy", {})
                         .get("contentIndexProps", {})
                         .get("enableContentIndex", {}))
        except:
            ci_status= None
        return ci_status


    @content_indexing.setter
    def content_indexing(self, value: bool, **kwargs: Any) -> None:
        """Sets content indexing value for O365 plan

        Args:
            value (bool): The new content indexing value.

        Usage:
            plan.content_indexing = True
            plan.content_indexing = False
        """
        self._enable_content_indexing_o365_plan(value, **kwargs)


    @property
    def properties(self) -> dict:
        """Returns the configured properties for the Plan"""
        return self._plan_properties


    @property
    def region_id(self) -> str:
        """Returns the Backup destination region id"""
        return self._region_id


    @property
    def company(self) -> str:
        """
        Returns the company of the plan

        return:
            str: company's domain name
        """
        return self._provider_domain_name


    @property
    def resources(self) -> list:
        """
        Returns the resources stored in storage resource pool

        return:
            list: plan's resources
        """
        return self._resources


    def refresh(self) -> None:
        """Refresh the properties of the Plan."""
        self._properties = self._get_plan_properties()

        # fetch v4 properties for server plans
        if self.subtype == PlanSubTypes.SERVER.value:
            self._v4_plan_properties = self._get_v4_plan_properties()

        # lazy loading of properties
        self._data_schedule_policy = None
        self._log_schedule_policy = None
        self._snap_schedule_policy = None
        self._child_policies = {
            'storagePolicy': None,
            'schedulePolicy': {},
            'subclientPolicyIds': []
        } # reset to constructor state

    def associate_user(self, userlist: List[str], send_invite: bool = True) -> None:
        """Associates the users to the plan.

        Args:
            userlist (list): List of users to be associated to the plans.
            send_invite (bool): Whether to send an invitation to the users. Defaults to True.

        Raises:
            SDKException:
                if response is empty.
                if response is not success.

        Usage:
            plan.associate_user(['user1', 'user2'])
            plan.associate_user(['user1'], send_invite=False)
        """
        users_list = []

        for user in userlist:
            if self._commcell_object.users.has_user(user):
                temp = self._commcell_object.users.get(user)

                temp_dict = {
                    'sendInvite': send_invite,
                    'user': {
                        'userName': temp.user_name,
                        'userId': int(temp.user_id)
                    }
                }

                users_list.append(temp_dict)

        request_json = {
            "userOperationType": 1,
            "users": users_list
        }

        flag, response = self._cvpysdk_object.make_request(
            'PUT', self._ADD_USERS_TO_PLAN, request_json
        )

        if flag:
            if response.json() and 'errors' in response.json():
                for error in response.json()["errors"]:
                    error_code = error["status"]["errorCode"]

                    if error_code == 0:
                        pass
                    else:
                        o_str = 'Failed to add users with error code: "{0}"'
                        raise SDKException('Plan', '102', o_str.format(error_code))
            else:
                raise SDKException('Response', '102')
        else:
            response_string = self._update_response_(response.text)
            raise SDKException('Response', '101', response_string)


    def share(self, user_or_group_name: str, role_name: str, is_user: bool = True, ops_type: int = 1) -> None:
        """Shares plan with given user or group by associating with given role

        Args:
            user_or_group_name (str): User or Group name to which we are sharing.
            role_name          (str): Role name which needs to associated with.
            is_user            (bool): Whether the entity to share with is a user. Defaults to True.
            ops_type           (int): Operation type. Defaults to 1 (Add). Supported: 1 (Add), 3 (Delete).

        Raises:
            SDKException:
                if input is not valid.
                if failed to do sharing.
                if user/group/role not exists on commcell.
                if failed to get exisitng association details.

        Usage:
            plan.share('user1', 'Role1')
            plan.share('group1', 'Role2', is_user=False, ops_type=3)
        """
        if not isinstance(user_or_group_name, str) or not isinstance(role_name, str):
            raise SDKException('Plan', '101')
        if ops_type not in [1, 3]:
            raise SDKException('Plan', '102', "Sharing operation type provided is not supported")
        if is_user:
            if not self._commcell_object.users.has_user(user_or_group_name):
                raise SDKException('Plan', '102', "User doesn't exists in the commcell")
        if not self._commcell_object.roles.has_role(role_name=role_name):
            raise SDKException('Plan', '102', "Role doesn't exists in the commcell")
        request_json = copy.deepcopy(PlanConstants.PLAN_SHARE_REQUEST_JSON)
        association_response = None
        if ops_type == 1 and len(self.security_associations) > 1:
            association_request_json = copy.deepcopy(PlanConstants.PLAN_SHARE_REQUEST_JSON)
            del association_request_json['securityAssociations']
            association_request_json['entityAssociated']['entity'][0]['entityId'] = int(self._plan_id)
            flag, response = self._cvpysdk_object.make_request(
                'GET', self._API_SECURITY_ENTITY %
                (self._plan_entity_type, int(
                    self._plan_id)), association_request_json)
            if flag:
                if response.json() and 'securityAssociations' in response.json():
                    association_response = response.json(
                    )['securityAssociations'][0]['securityAssociations']['associations']
                else:
                    raise SDKException('Plan', '102', 'Failed to get existing security associations')
            else:
                response_string = self._commcell_object._update_response_(response.text)
                raise SDKException('Response', '101', response_string)

        external_user = False
        if '\\' in user_or_group_name:
            external_user = True
        if is_user:
            user_obj = self._commcell_object.users.get(user_or_group_name)
            user_id = user_obj.user_id
            request_json['securityAssociations']['associations'][0]['userOrGroup'][0]['userId'] = int(user_id)
            request_json['securityAssociations']['associations'][0]['userOrGroup'][0]['_type_'] = 13
            request_json['securityAssociations']['associations'][0]['userOrGroup'][0]['userName'] = user_or_group_name
        elif external_user:
            request_json['securityAssociations']['associations'][0]['userOrGroup'][0]['groupId'] = 0
            request_json['securityAssociations']['associations'][0]['userOrGroup'][0]['_type_'] = 62
            request_json['securityAssociations']['associations'][0]['userOrGroup'][0][
                'externalGroupName'] = user_or_group_name
        else:
            grp_obj = self._commcell_object.user_groups.get(user_or_group_name)
            grp_id = grp_obj.user_group_id
            request_json['securityAssociations']['associations'][0]['userOrGroup'][0]['userGroupId'] = int(grp_id)
            request_json['securityAssociations']['associations'][0]['userOrGroup'][0]['_type_'] = 15
            request_json['securityAssociations']['associations'][0]['userOrGroup'][0][
                'userGroupName'] = user_or_group_name

        request_json['entityAssociated']['entity'][0]['entityId'] = int(self._plan_id)
        request_json['securityAssociations']['associationsOperationType'] = ops_type
        role_obj = self._commcell_object.roles.get(role_name)
        request_json['securityAssociations']['associations'][0]['properties']['role']['roleId'] = role_obj.role_id
        request_json['securityAssociations']['associations'][0]['properties']['role']['roleName'] = role_obj.role_name

        # Associate existing associations to the request
        if ops_type == 1 and len(self.security_associations) > 1:
            request_json['securityAssociations']['associations'].extend(association_response)

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._API_SECURITY, request_json
        )
        if flag:
            if response.json() and 'response' in response.json():
                response_json = response.json()['response'][0]
                error_code = response_json['errorCode']
                if error_code != 0:
                    error_message = response_json['errorString']
                    raise SDKException(
                        'Plan',
                        '102', error_message)
                self.refresh()
            else:
                raise SDKException('Plan', '105')
        else:
            response_string = self._commcell_object._update_response_(response.text)
            raise SDKException('Response', '101', response_string)


    def schedule(self, schedule_name: str, pattern_json: Dict, ops_type: int = 2) -> None:
        """Creates or modifies the schedule associated with plan

        Args:
            schedule_name (str): Schedule name.
            pattern_json  (dict): Schedule pattern dict (Refer to Create_schedule_pattern in schedule.py).
            ops_type      (int): Operation type. Defaults to 2 (Add/Modify). Supported: 2 (Add/Modify).

        Raises:
            SDKException:
                if input is not valid.
                if failed to create/modify schedule.
                if plan is not of type Data classification plan.

        Usage:
            plan.schedule('MySchedule', {'frequency': 'daily', 'startTime': '08:00'})
        """
        if not isinstance(schedule_name, str) or not isinstance(pattern_json, dict):
            raise SDKException('Plan', '101')
        if self.plan_type not in [PlanTypes.DC.value]:
            raise SDKException('Plan', '102', "Add/Modify Schedule is supported only for DC Plan via CvpySDK")
        if ops_type not in [2]:
            raise SDKException('Plan', '102', "Schedule operation type provided is not supported")
        request_json = copy.deepcopy(PlanConstants.PLAN_SCHEDULE_REQUEST_JSON[self.plan_type])
        request_json['summary']['plan']['planId'] = int(self.plan_id)
        request_json['schedule']['associations'][0]['entityId'] = int(self.plan_id)
        request_json['schedule']['task']['taskName'] = f"Cvpysdk created Schedule policy for plan - {self.plan_name}"
        request_json['schedule']['subTasks'][0]['subTask'][
            'subTaskName'] = schedule_name
        request_json['schedule']['subTasks'][0]['pattern'] = pattern_json
        request_json['schedule']['subTasks'][0]['options']['adminOpts']['contentIndexingOption']['operationType'] = ops_type
        if self._dc_plan_props['targetApps'][0] == TargetApps.FS.value:
            request_json['schedule']['subTasks'][0]['subTask']['operationType'] = 5022
        self._update_plan_props(request_json)


    def edit_plan(self, **kwargs: Dict) -> None:
        """Edit plan options

        Args:
            **kwargs: Keyword arguments for Data Classification Plan

                index_content   (bool): Specifies whether to index content or not to index server.
                content_analyzer(list): List of Content analyzer client name.
                entity_list     (list): List of entities which needs to be extracted.
                classifier_list (list): List of classifier which needs to be classified.
                enable_ocr      (bool): Specifies whether OCR is enabled or not.
                ocr_language    (int): Language to be used when doing OCR. Default : English (Value-1).
                                         Supported Languages: ENGLISH = 1, HEBREW = 2, SPANISH = 3, FRENCH = 4, ITALIAN = 5, DANISH = 6.
                include_docs    (str): Include documents type separated by comma.
                exclude_path    (list): List of paths which needs to be excluded.
                min_doc_size    (int): Minimum document size in MB.
                max_doc_size    (int): Maximum document size in MB.

        Raises:
            SDKException:
                if Function Not supported for this plan type.
                if No attributes to Edit for DC Plan with TargetApps as : FSO.

        Usage:
            plan.edit_plan(index_content=True, content_analyzer=['CA1'], entity_list=['Entity1'])
            plan.edit_plan(enable_ocr=True, ocr_language=3, include_docs='pdf,docx')
        """
        if self.plan_type != PlanTypes.DC.value:
            raise SDKException('Plan', '102', "Function Not supported for this plan type")
        extraction_policy_list = []
        request_json = None
        if self.plan_type == PlanTypes.DC.value:
            request_json = copy.deepcopy(PlanConstants.PLAN_UPDATE_REQUEST_JSON[self.plan_type])
            request_json['summary']['plan']['planId'] = int(self.plan_id)
            if TargetApps.SDG.value in self.content_indexing_props['targetApps']:
                request_json['eePolicyInfo']['eePolicy']['detail']['eePolicy'] = self.content_indexing_props['eePolicy']
                request_json['ciPolicyInfo']['ciPolicy']['detail']['ciPolicy'] = self.content_indexing_props['ciPolicy']
                activate_obj = self._commcell_object.activate
                if 'content_analyzer' in kwargs:
                    ca_list = []
                    for ca in kwargs.get('content_analyzer', []):
                        ca_client_id = self._commcell_object.content_analyzers.get(ca).client_id
                        ca_list.append({
                            'clientId': ca_client_id
                        })
                    request_json['eDiscoveryInfo'] = {
                        'contentAnalyzerClient': ca_list}
                if 'entity_list' in kwargs or 'classifier_list' in kwargs:
                    entity_mgr_obj = activate_obj.entity_manager()
                    # classifier is also an activate entity with type alone different so
                    # append this to entity list itself
                    entity_list = []
                    for entity in kwargs.get('entity_list', []):
                        entity_list.append(entity)
                    for entity in kwargs.get('classifier_list', []):
                        entity_list.append(entity)
                    for entity in entity_list:
                        entity_obj = entity_mgr_obj.get(entity)
                        extraction_policy_list.append(entity_obj.container_details)
                    request_json['eePolicyInfo']['eePolicy']['detail']['eePolicy']['extractionPolicy']['extractionPolicyList'] = extraction_policy_list

                if 'enable_ocr' in kwargs:
                    request_json['ciPolicyInfo']['ciPolicy']['detail']['ciPolicy']['enableImageExtraction'] = kwargs.get(
                        'enable_ocr', False)
                    request_json['ciPolicyInfo']['ciPolicy']['detail']['ciPolicy']['ocrLanguages'] = [
                        kwargs.get('ocr_language', 1)]
                if 'include_docs' in kwargs:
                    request_json['ciPolicyInfo']['ciPolicy']['detail']['ciPolicy']['filters']['fileFilters']['includeDocTypes'] = kwargs.get(
                        'include_docs', PlanConstants.DEFAULT_INCLUDE_DOC_TYPES)
                if 'min_doc_size' in kwargs:
                    request_json['ciPolicyInfo']['ciPolicy']['detail']['ciPolicy']['filters']['fileFilters']['minDocSize'] = kwargs.get(
                        'min_doc_size', PlanConstants.DEFAULT_MIN_DOC_SIZE)
                if 'max_doc_size' in kwargs:
                    request_json['ciPolicyInfo']['ciPolicy']['detail']['ciPolicy']['filters']['fileFilters'][
                        'maxDocSize'] = kwargs.get('max_doc_size', PlanConstants.DEFAULT_MAX_DOC_SIZE)
                if 'exclude_path' in kwargs:
                    request_json['ciPolicyInfo']['ciPolicy']['detail']['ciPolicy']['filters']['fileFilters'][
                        'excludePaths'] = kwargs.get('exclude_path', PlanConstants.DEFAULT_EXCLUDE_LIST)
                if 'index_content' in kwargs:
                    request_json['ciPolicyInfo']['ciPolicy']['detail']['ciPolicy']['opType'] = kwargs.get(
                        'index_content', PlanConstants.INDEXING_ONLY_METADATA)
            elif TargetApps.FSO.value in self.content_indexing_props['targetApps']:
                # currently we dont have any thing to update in DC plan for FSO app so throw exception
                raise SDKException('Plan', '102', 'No attributes to Edit for DC Plan with TargetApps as : FSO')
        self._update_plan_props(request_json)

    def get_data_posture_plan_properties(self) -> Dict:
        """Get the current properties of a Data Posture 360 plan.

        Returns:
            dict: Properties returned by the V4 DC-plan endpoint.

        Raises:
            SDKException: If this is not a DataSecurity plan or the request fails.

        Example:
            >>> properties = plan.get_data_posture_plan_properties()
        """
        data_posture_plans = self._commcell_object.plans.filter_plans('DataSecurity')
        if self.plan_id not in {str(plan_id) for plan_id in data_posture_plans.values()}:
            raise SDKException('Plan', '102', 'Function is only supported for Data Posture 360 plans')
        flag, response = self._cvpysdk_object.make_request('GET', self._V4_DC_PLAN)
        if not flag:
            raise SDKException('Response', '101', self._update_response_(response.text))
        properties = response.json()
        if not properties:
            raise SDKException('Response', '102')
        if properties.get('errorCode', 0) != 0:
            raise SDKException('Plan', '102', properties.get('errorMessage', 'Failed to read Data Posture plan'))
        return properties

    def update_data_posture_plan(self, **kwargs: Any) -> None:
        """Update a Data Posture 360 plan.

        Args:
            **kwargs: Settings to change: ``entity_list`` or ``entity_ids``,
                ``classifier_list`` or ``classifier_ids``, ``include_docs``, ``exclude_path``,
                ``min_doc_size``, ``max_doc_size`` (MB), ``enable_ocr`` and ``ocr_language``.
                Entity/classifier lists replace their current list. Unspecified settings
                are preserved. Schedule changes use the existing ``schedule`` method.

        Returns:
            None.

        Raises:
            SDKException: If input is invalid, no settings are supplied, this is not a
                DataSecurity plan, entity resolution fails, or the update request fails.

        Example:
            >>> plan = commcell.plans.get('DataPosturePlan')
            >>> plan.update_data_posture_plan(entity_list=['Email', 'Phone'])
            >>> plan.update_data_posture_plan(max_doc_size=100, enable_ocr=False)
        """
        if not kwargs:
            raise SDKException('Plan', '102', 'Pass at least one setting to update')
        _validate_data_posture_options(kwargs)
        if 'schedule' in kwargs:
            raise SDKException('Plan', '102', 'Use Plan.schedule to change the scan schedule')
        details = self.get_data_posture_plan_properties()
        file_filters = (details.get('contentIndexing') or {}).get('fileFilters') or {}
        minimum = kwargs.get('min_doc_size', file_filters.get('minDocSize'))
        maximum = kwargs.get('max_doc_size', file_filters.get('maxDocSize'))
        if minimum is not None and maximum is not None and minimum > maximum:
            raise SDKException('Plan', '102', 'Minimum document size is larger than the maximum')
        if ('entity_list' in kwargs or 'entity_ids' in kwargs) and not (
                'classifier_list' in kwargs or 'classifier_ids' in kwargs):
            kwargs['classifier_ids'] = [
                classifier['id'] for classifier in (details.get('entityDetection') or {}).get('classifiers') or []
            ]
        changes = _get_data_posture_entity_detection(self._commcell_object, kwargs)
        current = details.get('entityDetection') or {}
        if changes and not (
                changes.get('entities', current.get('entities')) or
                changes.get('classifiers', current.get('classifiers'))):
            raise SDKException('Plan', '102', 'Select at least one entity or classifier')
        request_json = {}
        if changes:
            request_json['entityDetection'] = changes
        content_indexing = {}
        if 'enable_ocr' in kwargs:
            content_indexing['extractTextFromImage'] = kwargs['enable_ocr']
            content_indexing['contentLanguage'] = kwargs.get('ocr_language', 1)
        elif 'ocr_language' in kwargs:
            content_indexing['contentLanguage'] = kwargs['ocr_language']
        file_filters = {}
        for option, field in (
                ('include_docs', 'includeDocTypes'), ('exclude_path', 'excludePaths'),
                ('min_doc_size', 'minDocSize'), ('max_doc_size', 'maxDocSize')):
            if option in kwargs:
                file_filters[field] = kwargs[option]
        if file_filters:
            content_indexing['fileFilters'] = file_filters
        if content_indexing:
            request_json['contentIndexing'] = content_indexing
        flag, response = self._cvpysdk_object.make_request('PUT', self._V4_DC_PLAN, request_json)
        self.__handle_response(flag, response, custom_error_message='Failed to edit Data Posture plan : '
                                                                    f'[{self.plan_name}]')

    def edit_risk_analysis_dc_plan(self, **kwargs: Union[bool, list, int, str]) -> None:
        """Edit Risk Analysis Data Classification Plan options

        Args:
            **kwargs: Keyword arguments for risk analysis Data Classification Plan
                index_content   (bool): Specifies whether to index content or not to index server.
                content_analyzer (list): List of Content analyzer client name.
                entity_list     (list): List of entities which needs to be extracted.
                classifier_list (list): List of classifier which needs to be classified.
                enable_ocr      (bool): Specifies whether OCR is enabled or not.
                ocr_language    (int): Language to be used when doing OCR.
                include_docs    (str): Include documents type separated by comma.
                exclude_path    (list): List of paths which needs to be excluded.
                min_doc_size    (int): Minimum document size in MB.
                max_doc_size    (int): Maximum document size in MB.

        Raises:
            SDKException:
                - If the plan type is not DC.
                - If failed to edit risk analysis DC plan.

        Usage:
            plan.edit_risk_analysis_dc_plan(index_content=True, content_analyzer=['CA_Client'], entity_list=['entity1'], classifier_list=['classifier1'], enable_ocr=True, ocr_language=1, include_docs='txt,pdf', exclude_path=['/tmp'], min_doc_size=1, max_doc_size=10)
        """
        if self.plan_type != PlanTypes.DC.value:
            raise SDKException('Plan', '102', "Function Not supported for this plan type")
        request_json = {}
        if self.plan_type == PlanTypes.DC.value:
            if 'content_analyzer' in kwargs:
                # change to support SaaS and unification project
                ca_list = []
                for ca in kwargs.get('content_analyzer', []):
                    ca_client_id = self._commcell_object.content_analyzers.get(ca).client_id
                    ca_list.append({
                        'id': ca_client_id
                    })
                request_json['contentAnalyzer'] = ca_list

            request_json['entityDetection'] = {}
            activate_obj = self._commcell_object.activate
            entity_mgr_obj = activate_obj.entity_manager()
            if 'entity_list' in kwargs:
                entity_list = []
                entity_ids = entity_mgr_obj.get_entity_ids(kwargs.get('entity_list', []))
                for entity_id in entity_ids:
                    entity_list.append({"id": entity_id})
                request_json['entityDetection']["entities"] = entity_list
            if 'classifier_list' in kwargs:
                classifier_list = []
                classifier_ids = entity_mgr_obj.get_entity_ids(kwargs.get('classifier_list', []))
                for classifier_id in classifier_ids:
                    classifier_list.append({"id": classifier_id})
                request_json['entityDetection']["classifiers"] = classifier_list

            request_json['contentIndexing'] = {}
            if 'index_content' in kwargs:
                request_json['contentIndexing']["searchType"] = kwargs.get(
                    'index_content', PlanConstants.RAPlanSearchType.SEARCH_TYPE_ONLY_METADATA).value
            if 'enable_ocr' in kwargs:
                request_json['contentIndexing']["extractTextFromImage"] = kwargs.get('enable_ocr', False)
                request_json['contentIndexing']["contentLanguage"] = kwargs.get('ocr_language', 1)

            request_json['contentIndexing']['fileFilters'] = {}
            if 'include_docs' in kwargs:
                request_json['contentIndexing']['fileFilters']['includeDocTypes'] = kwargs.get(
                    'include_docs', PlanConstants.DEFAULT_INCLUDE_DOC_TYPES)
            if 'min_doc_size' in kwargs:
                request_json['contentIndexing']['fileFilters']['minDocSize'] = kwargs.get(
                    'min_doc_size', PlanConstants.DEFAULT_MIN_DOC_SIZE)
            if 'max_doc_size' in kwargs:
                request_json['contentIndexing']['fileFilters']['maxDocSize'] = kwargs.get(
                    'max_doc_size', PlanConstants.DEFAULT_MAX_DOC_SIZE)
            if 'exclude_path' in kwargs:
                request_json['contentIndexing']['fileFilters']['excludePaths'] = kwargs.get('exclude_path', [])

        flag, response = self._cvpysdk_object.make_request('PUT', self._V4_DC_PLAN, request_json)
        self.__handle_response(flag, response, custom_error_message='Failed to edit risk analysis DC plan : '
                                                                    f'[{self.plan_name}]')


    def _enable_content_indexing_o365_plan(self, value: bool, **kwargs: Any) -> None:
        """Enable CI for O365 plan

        Args:
            value (bool): Specifies whether to content index or not

        Returns:
            None

        Usage:
            plan._enable_content_indexing_o365_plan(True)
            plan._enable_content_indexing_o365_plan(False)
        """
        request_json = copy.deepcopy(PlanConstants.PLAN_UPDATE_REQUEST_JSON[self.plan_type])

        request_json['summary']['plan']['planName'] = self.plan_name
        request_json['summary']['plan']['planId'] = int(self.plan_id)
        o365_arch = request_json['office365Info']['o365Exchange']['mbArchiving']['detail']['emailPolicy']
        o365_arch['archivePolicy']['contentIndexProps']['enableContentIndex'] = value

        o365_cloud = request_json['office365Info']['o365CloudOffice']['caBackup']['detail']['cloudAppPolicy'][
            'backupPolicy']
        o365_cloud['onedrivebackupPolicy']['enableContentIndex'] = value
        o365_cloud['spbackupPolicy']['enableContentIndex'] = value
        o365_cloud['teamsbackupPolicy']['enableContentIndex'] = value

        request_json['ciPolicyInfo']['ciPolicy']['detail']['ciPolicy']['filters']['fileFilters'][
            'includeDocTypes'] = kwargs.get('IncludeDocs') if kwargs.get('IncludeDocs') else PlanConstants.DEFAULT_INCLUDE_DOC_TYPES
        request_json['ciPolicyInfo']['ciPolicy']['detail']['ciPolicy']['filters']['fileFilters'][
            'minDocSize'] = PlanConstants.DEFAULT_MIN_DOC_SIZE

        request_json['ciPolicyInfo']['ciPolicy']['detail']['ciPolicy']['filters']['fileFilters'][
            'maxDocSize'] = PlanConstants.DEFAULT_MAX_DOC_SIZE
        request_json['ciPolicyInfo']['ciPolicy']['detail']['ciPolicy'][
            'opType'] = PlanConstants.INDEXING_METADATA_AND_CONTENT
        request_json['ciPolicy'] = request_json['ciPolicyInfo']['ciPolicy']

        self._update_plan_props(request_json)


    def policy_subclient_ids(self) -> Dict:
        """Returns Policy subclient IDs of the plan

        Returns:
            dict: OS and its associated subclient ID

        Raises:
            SDKException:
                - If failed to get subclient Ids.

        Usage:
            plan.policy_subclient_ids()

        Example:
            {
                'Windows' : windows_subclient_policy_subclient_id,
                'Linux' : linux_subclient_policy_subclient_id,
                'Mac' : mac_subclient_policy_subclient_id
            }

        """
        result = dict()
        for backupset_id in self.subclient_policy:
            url = self._commcell_object._services['ADD_SUBCLIENT'] + '?clientId=2&applicationId=1030&backupsetid=' + str(backupset_id)

            flag, response = self._commcell_object._cvpysdk_object.make_request('GET', url)
            if flag:
                if response.json() and 'subClientProperties' in response.json():
                    subclient_id = response.json()['subClientProperties'][0]['subClientEntity']['subclientId']
                    backupset_name = response.json()['subClientProperties'][0]['subClientEntity']['backupsetName']
                    os = backupset_name.split()[-3]
                    result[os] = subclient_id
                else:
                    raise SDKException('Plan', 102, 'Failed to get subclient Ids.')
            else:
                raise SDKException('Plan', 102, response.text)

        return result


    def __update_content_policy(self, content: Dict) -> None:
        """Updates the content policy of the plan.

        Args:
            content (dict): Dictionary with backup content details.

        Raises:
            SDKException:
                - If failed to update backup content for the Plan.

        Usage:
            content = {
                "windowsIncludedPaths": ["Desktop"],
                "windowsExcludedPaths": ["Music"],
                "windowsFilterToExcludePaths": ["Videos"],
                "unixIncludedPaths": ["Desktop"],
                "unixExcludedPaths": ["Music"],
                "unixFilterToExcludePaths": ["Videos"],
                "macIncludedPaths": ["Desktop"],
                "macExcludedPaths": ["Music"],
                "macFilterToExcludePaths": ["Videos"],
                "backupSystemState": True,
                "useVSSForSystemState": True,
                "backupSystemStateOnlyWithFullBackup": False
            }
            plan.__update_content_policy(content)

        Note:
            For unix and mac, replace key name with respective os name, **IncludedPaths, **ExcludedPaths, **FilterToExcludePaths
        """

        request_json = {
            'backupContent' : content
        }

        request_url = self._commcell_object._services['V4_SERVER_PLAN'] % self.plan_id

        flag, response = self._commcell_object._cvpysdk_object.make_request('PUT', request_url, request_json)

        self.__handle_response(flag, response, f'Failed to update backup content for Plan: {self.plan_name}')


    def __map_content_to_new_format(self, content: Dict) -> Dict:
        """Method to map old content format to new format (if we need to update the content policy of plan)

        Args:
            content (dict): Dictionary containing the old content format.

        Returns:
            dict: Dictionary containing the new content format.

        Usage:
            old_content = {
                'Linux': {
                    'Content': ['/%Pictures%'],
                    'Exclude': ['/%Documents%']
                }
            }
            new_content = plan.__map_content_to_new_format(old_content)

        Note:
            We cannot remove the old format as it is still can be used to modify the content of plans created before SP32. So mapping old content to new ones as needed.
        """
        result = {
            "windowsIncludedPaths": [],
            "windowsExcludedPaths": [],
            "windowsFilterToExcludePaths": [],
            "unixIncludedPaths": [],
            "unixExcludedPaths": [],
            "unixFilterToExcludePaths": [],
            "macIncludedPaths": [],
            "macExcludedPaths": [],
            "macFilterToExcludePaths": [],
            "backupSystemState": True,
            "useVSSForSystemState": True,
            "backupSystemStateOnlyWithFullBackup": False
        }

        if 'Linux' in content:
            content['Unix'] = content.pop('Linux')

        for os, data in content.items():
            included_paths_key = f"{os.lower()}IncludedPaths"
            excluded_paths_key = f"{os.lower()}ExcludedPaths"
            filter_to_exclude_paths_key = f"{os.lower()}FilterToExcludePaths"

            if 'Content' in data:
                result[included_paths_key] = [path.split('%')[-2] for path in data['Content']]

            if 'Exclude' in data:
                result[excluded_paths_key] = [path.split('%')[-2] for path in data['Exclude']]

            if 'Except' in data:
                result[filter_to_exclude_paths_key] = [path.split('%')[-2] for path in data['Except']]

            if os == 'Windows':
                result['backupSystemState'] = data.get('Backup System State', True)
                result['useVSSForSystemState'] = data.get('useVSSForSystemState', True)
                result['backupSystemStateOnlyWithFullBackup'] = data.get('backupSystemStateOnlyWithFullBackup', False)

        return result


    def update_backup_content(self, content: Dict, request_type: str = 'OVERWRITE') -> None:
        """Updates the backup content for the plan.

        Args:
            content (dict): Dictionary with backup content details.
            request_type (str): Supported values 'OVERWRITE' (default), 'UPDATE', 'DELETE'.

        Raises:
            SDKException:
                - If failed to Change Content of Plan.

        Usage:
            content = {
                'Windows': {
                    'Content': ['\\%Pictures%', '\\%Desktop%'],
                    'Exclude': ['\\%Documents%'],
                    'Except': ['\\%Documents%'],
                    'Backup System State': True
                },
                'Linux': {
                    'Content': ['/%Pictures%'],
                    'Exclude': ['/%Documents%']
                },
                'Mac': {
                    'Content': ['/%Pictures%'],
                    'Exclude': ['/%Documents%']
                }
            }
            plan.update_backup_content(content)

            content = {
                "windowsIncludedPaths": ["Desktop"],
                "windowsExcludedPaths": ["Music"],
                "windowsFilterToExcludePaths": ["Videos"],
                "backupSystemState": True,
                "useVSSForSystemState": True,
                "backupSystemStateOnlyWithFullBackup": False
            }
            plan.update_backup_content(content)

        Note:
            For plans created from SP32, Please use below format of content
            For unix and mac, replace key name with respective os name, **IncludedPaths, **ExcludedPaths, **FilterToExcludePaths
        """

        update_request_type = {
            "OVERWRITE": 1,
            "UPDATE": 2,
            "DELETE": 3
        }

        subclients = self.policy_subclient_ids()

        if not subclients:
            if 'Windows' in content or 'Linux' in content or 'Mac' in content:
                content = self.__map_content_to_new_format(content)
            self.__update_content_policy(content)
            return

        for os, value in content.items():
            request_json = {
                "subClientProperties": {
                    "fsExcludeFilterOperationType": update_request_type.get(request_type, 1),
                    "fsContentOperationType" : update_request_type.get(request_type, 1)
                }
            }

            request_url = self._commcell_object._services['SUBCLIENT'] % subclients[os]

            contents = list()
            for key, val in value.items():
                if key.lower() == 'content':
                    for path in val: contents.append({"path" : path})
                if key.lower() == 'exclude':
                    for path in val: contents.append({"excludePath" : path})
                if os == 'Windows' and key == 'Backup System State':
                    request_json['subClientProperties']['fsSubClientProp'] = {'backupSystemState' : val}

            if contents:
                request_json['subClientProperties']['content'] = contents

            flag, response = self._commcell_object._cvpysdk_object.make_request('POST', request_url, request_json)

            if flag:
                if response.json() and 'response' in response.json():
                    errorCode = response.json()['response'][0].get('errorCode')
                    if errorCode:
                        raise SDKException('Plan', 102, 'Failed to Change Content of Plan.')
                else:
                    raise SDKException('Plan', 102, 'Failed to get subclient Ids.')
            else:
                raise SDKException('Plan', 102, response.text)


    def enable_data_aging(self, plan_copy_id: int, is_enable: bool = True) -> None:
        """Method is used to enable/disable the data aging for the plan copy

        Args:
            plan_copy_id (int): copy_id of the plan
            is_enable  (bool): value whether to be unable or disable the data aging

        Raises:
            SDKException:
                - If response is empty
                - If response is not success

        Usage:
            plan.enable_data_aging(plan_copy_id=23, is_enable=True)
            plan.enable_data_aging(plan_copy_id=23, is_enable=False)
        """
        payload = {
            "retentionRules": {
                "enableDataAging": is_enable
            }
        }

        api_url = self._services['ENABLE_DATA_AGING'] % (self._plan_id, plan_copy_id)
        flag, response = self._cvpysdk_object.make_request(method='PUT',
                                                           url=api_url, payload=payload)
        if not flag:
            raise SDKException('Response', '101',
                               self._commcell_object._update_response_(response.text))
        if not response:
            raise SDKException('Response', '102',
                               self._commcell_object._update_response_(response.text))


    @property
    def applicable_solutions(self) -> list:
        """Method to read applicable solutions"""
        return self._applicable_solutions


    @applicable_solutions.setter
    def applicable_solutions(self, solutions: list = list()) -> None:
        """Method to update applicable solutions of plan

        Args:
            solutions (list): List of Applicable Solutions

        Raises:
            SDKException:
                - If failed to update Applicable Solutions for Plan

        Usage:
            plan.applicable_solutions = ["File Servers", "Databases"]
            plan.applicable_solutions = []

        Note:
            ["File Servers", "Databases"] : FS and DB will be set as a applicable solutions
            [] : Passing empty list will reset applicable solutions to ALL
        """
        request_url  = self._commcell_object._services['APPLICABLE_SOLNS_ENABLE' if solutions else 'APPLICABLE_SOLNS_DISABLE'] % self.plan_id

        if solutions:
            supported_solutions =  self._commcell_object.plans.get_supported_solutions()
            request_json = {"solutions": [{"id": supported_solutions[soln_name], "name": soln_name} for soln_name in solutions]}
        else:
            request_json = None

        flag, response = self._commcell_object._cvpysdk_object.make_request('PUT', request_url, request_json)

        if not flag:
            raise SDKException('Response', '101', self._update_response_(response.text))

        if not response.json() or response.json()['errorCode']:
            raise SDKException('Plan', 102, 'Failed to update Applicable Solutions for Plan')

        self.refresh()


    @property
    def is_log_backup_to_disk_enabled(self):
        """Returns true if log backup to disk is enabled for the plan"""
        return self.get_schedule_properties(
            {"backupType": "TRANSACTIONLOG"}).get('scheduleOption', {}).get('useDiskCacheForLogBackups', False)

    def enable_log_backup_to_disk(self, commit_frequency=4):
        """Enables log backup to disk

        Args:
            commit_frequency (int): Commit frequency for sweep job

        Raises:
            SDKException:
                - If failed to enable log backup to disk

        """
        try:
            schedule_options = {
                "scheduleOption": {
                    "commitFrequencyInHours": commit_frequency,
                    "useDiskCacheForLogBackups": True
                }
            }

            self.edit_schedule(schedule_options, {"backupType": "TRANSACTIONLOG"})
        except Exception as e:
            raise SDKException(
                'Plan', 102, f"Failed to enable log backup to disk for plan '{self.plan_name}'")


    def disable_log_backup_to_disk(self):
        """Disables log backup to disk

        Raises:
            SDKException:
                - If failed to disable log backup to disk

        """
        try:
            schedule_options = {
                "scheduleOption": {
                    "commitFrequencyInHours": 4,
                    "useDiskCacheForLogBackups": False
                }
            }

            self.edit_schedule(schedule_options, {"backupType": "TRANSACTIONLOG"})
        except Exception as e:
            raise SDKException(
                'Plan', 102, f"Failed to disable log backup to disk for plan '{self.plan_name}'")

    def update_threat_detection_plan(self, malware_detection: bool = None, encryption_detection: bool = None,
                                     anomaly_detection: bool = None, yara_rules: list = None,
                                     ioc_rules: list = None, enable_yara: bool = None,
                                     use_custom_hash_feed: bool = None,
                                     use_commvault_hash_feed: bool = False) -> None:
        """Update threat detection plan with detection types and/or IOC rules.

        Args:
            malware_detection (bool, optional): Enable or disable malware detection (Default: True)
            encryption_detection (bool, optional): Enable or disable encryption detection (Default: True)
            anomaly_detection (bool, optional): Enable or disable anomaly detection (Default: True)
            yara_rules (list, optional): List of YARA rule names (strings) to add to the plan
                                        Example: ['rule1', 'rule2']
            ioc_rules (list, optional): List of IOC rule names (strings) to add to the plan
                                       Example: ['ioc_rule1', 'ioc_rule2']
            enable_yara (bool, optional): Flag to enable YARA rule scanning.
                                         Automatically set to True if yara_rules provided
            use_custom_hash_feed (bool, optional): Enable custom hash feed.
                                                  Automatically set to True if ioc_rules provided
            use_commvault_hash_feed (bool): Enable Commvault hash feed (default: False)

        Raises:
            SDKException:
                if failed to update the plan
                if yara_rule or ioc_rule does not exist in commcell
                if invalid rule names format
                if no detection types or IOC rules are provided

        Usage:
            # Update detection types only
            plan.update_threat_detection_plan(malware_detection=True, encryption_detection=True)

            # Update with YARA rules only
            plan.update_threat_detection_plan(yara_rules=['custoyara'])

            # Update with both detection types and IOC rules
            plan.update_threat_detection_plan(
                malware_detection=True,
                encryption_detection=True,
                yara_rules=['custoyara', 'rule2'],
                ioc_rules=['ioc1', 'ioc2']
            )
        """
        request_json = {"threatIndicator": {}}

        # Handle threat detection settings (malware, encryption, anomaly)
        has_detection_settings = malware_detection is not None or encryption_detection is not None or anomaly_detection is not None

        if has_detection_settings:
            # Only set what the user explicitly provided
            if not malware_detection and not encryption_detection and not anomaly_detection:
                raise SDKException('Plan', '102', 'At least one detection type must be enabled')

            request_json["threatIndicator"]["threatScan"] = {}
            request_json["threatIndicator"]["threatDetection"] = {}

            # Only include explicitly provided parameters
            if malware_detection is not None:
                request_json["threatIndicator"]["threatScan"]["threatAnalysis"] = malware_detection
            if encryption_detection is not None:
                request_json["threatIndicator"]["threatScan"]["fileDataAnalysis"] = encryption_detection
            if anomaly_detection is not None:
                request_json["threatIndicator"]["threatDetection"]["fileActivity"] = anomaly_detection
                request_json["threatIndicator"]["threatDetection"]["backupSize"] = anomaly_detection
                request_json["threatIndicator"]["threatDetection"]["fileType"] = anomaly_detection
                request_json["threatIndicator"]["threatDetection"]["canaryFile"] = anomaly_detection
                request_json["threatIndicator"]["threatDetection"]["fileExtension"] = anomaly_detection

        # Handle IOC/YARA rules
        # Check if user explicitly provided any IOC parameters BEFORE auto-setting
        has_ioc_settings = (yara_rules is not None or ioc_rules is not None or
                            enable_yara is not None or use_custom_hash_feed is not None)

        # Auto-set flags based on provided rules
        if yara_rules and isinstance(yara_rules, list) and len(yara_rules) > 0:
            enable_yara = True
        elif enable_yara is None:
            enable_yara = False

        if ioc_rules and isinstance(ioc_rules, list) and len(ioc_rules) > 0:
            use_custom_hash_feed = True
        elif use_custom_hash_feed is None:
            use_custom_hash_feed = False

        # Process YARA rules - look up rule names and get IDs
        processed_yara_rules = []
        if yara_rules:
            if not isinstance(yara_rules, list):
                raise SDKException('Plan', '102', 'yara_rules must be a list of strings')

            # Get YaraRules manager from activate
            yara_rules_manager = self._commcell_object.activate.entity_manager(entity_type=EntityManagerTypes.YARA_RULES)

            for rule_name in yara_rules:
                if not isinstance(rule_name, str):
                    raise SDKException('Plan', '102', f'Each yara_rule name must be a string, got {type(rule_name)}')

                # Check if rule exists
                if not yara_rules_manager.has_yara_rule(rule_name):
                    raise SDKException('Plan', '102', f'YARA rule "{rule_name}" does not exist in commcell')

                # Get rule properties and extract ID
                rule_props = yara_rules_manager.get_properties(rule_name)
                rule_id = rule_props.get('entityId')

                processed_yara_rules.append({
                    'id': rule_id,
                    'name': rule_name
                })

        # Process IOC rules - look up rule names and get IDs
        processed_ioc_rules = []
        if ioc_rules:
            if not isinstance(ioc_rules, list):
                raise SDKException('Plan', '102', 'ioc_rules must be a list of strings')

            # Get HashFeeds manager from activate
            hash_feeds_manager = self._commcell_object.activate.entity_manager(entity_type=EntityManagerTypes.HASH_FEEDS)

            for rule_name in ioc_rules:
                if not isinstance(rule_name, str):
                    raise SDKException('Plan', '102', f'Each ioc_rule name must be a string, got {type(rule_name)}')

                # Check if hash feed exists
                if not hash_feeds_manager.has_hash_feed(rule_name):
                    raise SDKException('Plan', '102', f'Hash feed (IOC rule) "{rule_name}" does not exist in commcell')

                # Get hash feed properties and extract ID
                feed_props = hash_feeds_manager.get_properties(rule_name)
                feed_id = feed_props.get('entityId')

                processed_ioc_rules.append({
                    'id': feed_id,
                    'name': rule_name
                })


        # Add IOC-related settings if any IOC parameters are provided
        if has_ioc_settings:
            if "threatScan" not in request_json["threatIndicator"]:
                request_json["threatIndicator"]["threatScan"] = {}

            request_json["threatIndicator"]["threatScan"]["yaraRule"] = enable_yara
            request_json["threatIndicator"]["threatScan"]["useCustomHashFeed"] = use_custom_hash_feed
            request_json["threatIndicator"]["threatScan"]["useCommvaultHashFeed"] = use_commvault_hash_feed

            if processed_yara_rules:
                request_json["threatIndicator"]["threatScan"]["yaraRules"] = processed_yara_rules

            if processed_ioc_rules:
                request_json["threatIndicator"]["threatScan"]["iocRules"] = processed_ioc_rules

        # Ensure at least something was provided
        if not has_detection_settings and not has_ioc_settings:
            raise SDKException('Plan', '102', 'At least one parameter must be provided to update the threat detection plan')

        flag, response = self._cvpysdk_object.make_request('PUT', self._V4_DC_PLAN, request_json)

        self.__handle_response(flag, response,
                               custom_error_message='Failed to update threat detection plan : '
                                                    f'[{self.plan_name}]')