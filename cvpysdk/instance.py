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

"""Main file for performing instance operations.

Instances and Instance are 2 classes defined in this file.

Instances:  Class for representing all the instances associated with a specific agent

Instance:   Class for a single instance selected for an agent,
and to perform operations on that instance


Instances:
    __init__(agent_object)          --  initialise object of Instances class associated with
    the specified agent

    __str__()                       --  returns all the instances associated with the agent

    __repr__()                      --  returns the string for the object of the Instances class

    __len__()                       --  returns the number of instances associated to the Agent

    __getitem__()                   --  returns the name of the instance for the given instance ID
    or the details for the given instance name

    _get_instances()                --  gets all the instances associated with the agent specified

    all_instances()                 --  returns the dict of all the instances

    has_instance(instance_name)     --  checks if a instance exists with the given name or not

    get(instance_name)              --  returns the Instance class object
    of the input backup set name

    _process_add_response()         --  to process the add instance request using API call

    add_sap_hana_instance()         --  method to add new sap hana instance

    add_informix_instance()         --  adds new Informix Instance to given Client

    delete()                        --  deletes the instance specified by the instance_name
    from the agent.

    add_sybase_instance()           --  To add sybase server instance

    add_big_data_apps_instance()    --  To add an instance with the big data apps agent specified

    add_cloud_storage_instance()    --  Method to add a new cloud storage instance

    add_salesforce_instance()       --  Method to add a new salesforce instance

    add_postgresql_instance()       --  Method to add a new postgresql instance

    add_postgresql_cluster_pseudo_client --Method to add a new postgresql cluster

    add_postgresql_cluster          -- Method to add a new postgresql cluster instance

    add_cosmosdb_instance()         --  Method to add new cosmosdb instance
    
    add_clickhouse_instance()       --  Method to add new ClickHouse instance

    add_aws_bedrock_instance()      --  Method to add new AWS Bedrock instance

    add_hubspot_instance()          --  Method to add new HubSpot instance

    add_snowflake_instance()        --  Method to add new snowflake instance
 
    create_azure_storage_discovery_grp() -- Create an Azure storage discovery group
    create_azure_blob_discovery_grp()    -- Backward-compatible Azure Blob discovery method

    add_gcp_memorystore_instance()  --  Method to add new GCP Memorystore instance

    add_atlas_instance ()           --  Method to add new MongoDB Atlas Instance

    _set_general_properties_json()  --  setter for general cloud properties while adding a new
    cloud storage instance

    _set_instance_properties_json() --  setter for cloud storage instance properties while adding a
    new cloud storage instance

    refresh()                       --  refresh the instances associated with the agent
    
    add_mysql_instance()            --  Method to add new mysql Instance

    add_redshift_instance()         --  Adds a new Amazon Redshift instance to the given client

    add_trello_instance()           --  Adds a new Trello instance to the given client

    add_mailchimp_instance()         --  Adds a new Mailchimp instance to the given client

    add_shopify_instance()           --  Adds a new Shopify instance to the given client

    add_sap_iq_instance()           --  Adds a new SAP IQ instance (Cloud Apps type 107)


Instance:
    __init__()                      --  initialise object of Instance with the specified instance
    name and id, and associated to the specified agent

    __repr__()                      --  return the instance name, the object is associated with

    _get_instance_id()              --  method to get the instance id, if not specified in __init__

    _get_instance_properties()      --  method to get the properties of the instance

    _process_update_response()      --  updates the instance properties

    _process_restore_response()     --  processes the restore request sent to server
    and returns the restore job object

    _process_delete_response()      --  Runs the DeleteDocuments API with the request JSON provided for Delete,
                                        and returns the contents after parsing the response

    _filter_paths()                 --  filters the path as per the OS, and the Agent

    _impersonation_json()           --  setter for impersonation Property

    _restore_browse_option_json()   --  setter for  browse option  property in restore

    _restore_commonOptions_json()   --  setter for common options property in restore

    _restore_destination_json()     --  setter for destination options property in restore

    _restore_fileoption_json()      --  setter for file option property in restore
    _restore_cosmos_option_json()   --  Browse JSON for Backed up data

    _restore_virtual_rst_option_json --  setter for the virtualServer restore option in restore JSON

    _restore_destination_json()     --  setter for destination property in restore

    _restore_volume_rst_option_json()  --  setter for the volumeRst restore option in restore JSON

    _restore_json()                 --  returns the apppropriate JSON request to pass for either
    Restore In-Place or Out-of-Place operation

    _restore_in_place()             --  Restores the files/folders specified in the
    input paths list to the same location

    _restore_out_of_place()         --  Restores the files/folders specified in the input paths
    list to the input client, at the specified destination location

   _restore_bigdataapps_option_json() --  setter for bigdata apps option property in restore

    _task()                         --  the task dict used while restore/backup job

    _restore_sub_task()             --  the restore job specific sub task dict used to form
    restore json

    _process_update_request()       --  to process the request using API call

    _get_instance_properties_json() --  returns the instance properties

    update_properties()             --  to update the instance properties

    instance_id()                   --  id of this instance

    instance_name()                 --  name of this instance

    credentials()                   --  Sets the credentials for the instance

    browse()                        --  browse the content of the instance

    find()                          --  find content in the instance

    refresh()                       --  refresh the properties of the instance

Instance Attributes
-----------------

    **instance_id**          --  returns the instance id

    **instance_name**        --  returns the instance name

    **name**                 --  returns the instance display name

    **properties**           --  returns the properties of the instance

    **subclients**           --  returns the configured subclients for the instance

    **backupsets**           --  returns the backupsets associated with the instance

    **credentials**          --  returns the credentials associated with the instance

"""

from __future__ import absolute_import
from __future__ import unicode_literals

import copy
import time
import json

from typing import Any, List, Optional
from base64 import b64encode

from .job import Job
from .subclient import Subclients
from .constants import AppIDAType
from .exception import SDKException
from .schedules import SchedulePattern, Schedules


class Instances(object):
    """Class for getting all the instances associated with a client."""

    def __init__(self, agent_object):
        """Initialize object of the Instances class.

            Args:
                agent_object (object)  --  instance of the Agent class

            Returns:
                object - instance of the Instances class
        """
        self._agent_object = agent_object
        self._client_object = self._agent_object._client_object

        self._commcell_object = self._agent_object._commcell_object

        self._cvpysdk_object = self._commcell_object._cvpysdk_object
        self._services = self._commcell_object._services
        self._update_response_ = self._commcell_object._update_response_

        self._INSTANCES = self._services['GET_ALL_INSTANCES'] % (
            self._client_object.client_id
        )

        self._general_properties = None
        self._instance_properties = None
        self._instances = None
        self._vs_instance_type_dict = {}
        self.refresh()

    def __str__(self):
        """Representation string consisting of all instances of the agent of a client.

            Returns:
                str - string of all the instances of an agent of a client
        """
        representation_string = '{:^5}\t{:^20}\t{:^20}\t{:^20}\n\n'.format(
            'S. No.', 'Instance', 'Agent', 'Client'
        )

        for index, instance in enumerate(self._instances):
            sub_str = '{:^5}\t{:20}\t{:20}\t{:20}\n'.format(
                index + 1,
                instance,
                self._agent_object.agent_name,
                self._client_object.client_name
            )
            representation_string += sub_str

        return representation_string.strip()

    def __repr__(self):
        """Representation string for the instance of the Instances class."""
        return "Instances class instance for Agent: '{0}'".format(self._agent_object.agent_name)

    def __len__(self):
        """Returns the number of the instances associated to the Agent."""
        return len(self.all_instances)

    def __getitem__(self, value):
        """Returns the name of the instance for the given instance ID or
            the details of the instance for given instance Name.

            Args:
                value   (str / int)     --  Name or ID of the instance

            Returns:
                str     -   name of the instance, if the instance id was given

                dict    -   dict of details of the instance, if instance name was given

            Raises:
                IndexError:
                    no instance exists with the given Name / Id

        """
        value = str(value)

        if value in self.all_instances:
            return self.all_instances[value]
        else:
            try:
                return list(
                    filter(lambda x: x[1] == value, self.all_instances.items())
                )[0][0]
            except IndexError:
                raise IndexError('No instance exists with the given Name / Id')

    def _get_instances(self):
        """Gets all the instances associated to the agent specified by agent_object.

            Returns:
                dict - consists of all instances of the agent
                    {
                         "instance1_name": instance1_id,
                         "instance2_name": instance2_id
                    }

            Raises:
                SDKException:
                    if failed to get instances

                    if response is empty

                    if response is not success
        """
        if 'file system' in self._agent_object.agent_name:
            return_dict = {
                'defaultinstancename': 1
            }
            return return_dict

        flag, response = self._cvpysdk_object.make_request('GET', self._INSTANCES)

        if flag:
            if response.json():
                if 'instanceProperties' in response.json():
                    return_dict = {}

                    instance_properties = response.json()['instanceProperties']
                    for dictionary in instance_properties:

                        agent = dictionary['instance']['appName'].lower()

                        if (self._agent_object.agent_name in agent) or ('mariadb' in agent and 'mysql' in self._agent_object.agent_name):
                            temp_name = dictionary['instance']['instanceName'].lower()
                            temp_id = str(dictionary['instance']['instanceId']).lower()
                            return_dict[temp_name] = temp_id

                        if 'vsInstanceType' in dictionary.get('virtualServerInstance', ''):
                            self._vs_instance_type_dict[str(dictionary['instance']['instanceId'])] = dictionary[
                                "virtualServerInstance"]["vsInstanceType"]

                    return return_dict
                elif 'errors' in response.json():
                    error = response.json()['errors'][0]
                    error_string = error['errorString']
                    raise SDKException('Instance', '102', error_string)
                else:
                    return {}
            else:
                return {}
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    @property
    def all_instances(self):
        """Returns dict of all the instances associated with the agent

            dict - consists of all instances of the agent
                    {
                         "instance1_name": instance1_id,
                         "instance2_name": instance2_id
                    }

        """
        return self._instances

    def has_instance(self, instance_name):
        """Checks if a instance exists for the agent with the input instance name.

            Args:
                instance_name (str)  --  name of the instance

            Returns:
                bool - boolean output whether the instance exists for the agent or not

            Raises:
                SDKException:
                    if type of the instance name argument is not string
        """
        if not isinstance(instance_name, str):
            raise SDKException('Instance', '101')

        return self._instances and instance_name.lower() in self._instances

    def get(self, instance_name):
        """Returns a instance object of the specified instance name.

            Args:
                instance_name (str/int)  --  name or ID of the instance

            Returns:
                object - instance of the Instance class for the given instance name

            Raises:
                SDKException:
                    if type of the instance name argument is not string or Int

                    if no instance exists with the given name
        """
        if isinstance(instance_name, str):
            instance_name = instance_name.lower()

            if self.has_instance(instance_name):
                return Instance(self._agent_object, instance_name, self._instances[instance_name])

            raise SDKException(
                'Instance', '102', 'No instance exists with name: "{0}"'.format(instance_name)
            )
        elif isinstance(instance_name, int):
            instance_name = str(instance_name)
            instance_name = [name for name, instance_id in self.all_instances.items() if instance_name == instance_id]

            if instance_name:
                return self.get(instance_name[0])
            raise SDKException('Instance', '102', 'No Instance exists with the given ID: {0}'.format(instance_name))

        raise SDKException('Instance', '101')

    def _process_add_response(self, request_json):
        """Runs the Intance Add API with the request JSON provided,
            and returns the contents after parsing the response.

            Args:
                request_json    (dict)  --  JSON request to run for the API

            Returns:
                (bool, str, str):
                    bool -  flag specifies whether success / failure

                    str  -  error code received in the response

                    str  -  error message received

            Raises:
                SDKException:
                    if response is empty

                    if response is not success
        """
        flag, response = self._cvpysdk_object.make_request('POST', self._services['ADD_INSTANCE'], request_json)
        if flag:
            if response.json():
                if 'response' in response.json():
                    error_code = response.json()['response']['errorCode']

                    if error_code != 0:
                        error_string = response.json()['response']['errorString']
                        o_str = 'Failed to create instance\nError: "{0}"'.format(error_string)
                        raise SDKException('Instance', '102', o_str)
                    else:
                        # initialize the instances again
                        # so the instance object has all the instances
                        instance_name = response.json(
                        )['response']['entity']['instanceName']
                        self.refresh()
                        return self.get(instance_name)
                elif 'errorMessage' in response.json():
                    error_string = response.json()['errorMessage']
                    o_str = 'Failed to create instance\nError: "{0}"'.format(error_string)
                    raise SDKException('Instance', '102', o_str)
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def add_informix_instance(self, informix_options):
        """Adds new Informix Instance to given Client
            Args:
                Dictionary of informix instance creation options:
                    Example:
                       informix_options = {
                            'instance_name': "",
                            'onconfig_file': "",
                            'sql_host_file': "",
                            'informix_dir': "",
                            'user_name': "" (for unix),
                            'credential_name: "" (for windows),
                            'domain_name': "",
                            'password': "",
                            'storage_policy': "",
                            'description':'created from automation'
                        }

            Returns:
                object - instance of the Instance class

            Raises:
                SDKException:
                    if None value in informix options

                    if Informix instance with same name already exists

                    if given storage policy does not exists in commcell
        """
        if None in informix_options.values():
            raise SDKException(
                'Instance',
                '102',
                "One of the informix parameter is None so cannot proceed with instance creation")

        if self.has_instance(informix_options["instance_name"]):
            raise SDKException(
                'Instance', '102', 'Instance "{0}" already exists.'.format(
                    informix_options["instance_name"])
            )

        if not self._commcell_object.storage_policies.has_policy(
                informix_options["storage_policy"]):
            raise SDKException(
                'Instance',
                '102',
                'Storage Policy: "{0}" does not exist in the Commcell'.format(
                    informix_options["storage_policy"])
            )
        password = b64encode(informix_options["password"].encode()).decode()

        if informix_options.get('credential_name'):
            creds = {
                "savedCredential": {
                    "credentialName": informix_options.get('credential_name')
                }
            }
        elif informix_options.get('user_name'):
            creds = {
                "userName": informix_options["user_name"]
            }
        else:
            raise SDKException(
                'Instance',
                '102',
                'Please provide either user name (linux) or credential name (windows) for Informix instance creation'
            )

        request_json = {
            "instanceProperties": {
                "description": informix_options['description'],
                "instance": {
                    "clientName": self._agent_object._client_object.client_name,
                    "instanceName": informix_options["instance_name"],
                    "appName": "Informix Database"
                },
                "informixInstance": {
                    "onConfigFile": informix_options["onconfig_file"],
                    "sqlHostfile": informix_options["sql_host_file"],
                    "informixDir": informix_options["informix_dir"],
                    "informixUser": creds,
                    "informixStorageDevice": {
                        "dataBackupStoragePolicy": {
                            "storagePolicyName": informix_options["storage_policy"]
                        },
                        "deDuplicationOptions": {},
                        "logBackupStoragePolicy": {
                            "storagePolicyName": informix_options["storage_policy"]
                        },
                        "commandLineStoragePolicy": {
                            "storagePolicyName": informix_options["storage_policy"]
                        }
                    }
                }
            }
        }

        add_instance = self._commcell_object._services['ADD_INSTANCE']
        flag, response = self._commcell_object._cvpysdk_object.make_request(
            'POST', add_instance, request_json
        )
        if flag:
            if response.json() and 'response' in response.json():
                error_code = response.json()['response'].get('errorCode')

                if error_code != 0:
                    error_string = response.json()['response'].get('errorString')
                    raise SDKException(
                        'Instance',
                        '102',
                        'Error while creating instance\nError: "{0}"'.format(
                            error_string)
                    )
                else:
                    if 'entity' in response.json()['response']:
                        self.refresh()
                        return self.get(response.json()['response']['entity'].get('instanceName'))
                    else:
                        raise SDKException(
                            'Instance',
                            '102',
                            'Unable to get instance name and id'
                        )
            else:
                raise SDKException('Response', '102')
        else:
            response_string = self._commcell_object._update_response_(
                response.text)
            raise SDKException('Response', '101', response_string)

    def add_sap_hana_instance(self, **kwargs):
        """Adds new sap hana instance to given client
            Args:
                sid             (str)   -- Database SID
                hana_client_name(str)   --  Client where the hana server exists
                db_user_name   (str)    -- postgres user name
                db_password    (str)    -- DB password
                storage_policy  (str)   --  Storage Policy name
            Returns:
                object - instance of the Instance class

            Raises:
                SDKException:
                    if None value in sap hana options

                    if sap hana instance with same name already exists

                    if given storage policy does not exists in commcell
        """

        if self.has_instance(kwargs.get('sid', '')):
            raise SDKException(
                'Instance', '102', 'Instance "{0}" already exists.'.format(
                    kwargs.get('sid', ''))
            )
        password = b64encode(kwargs.get("db_password", "").encode()).decode()
        request_json = {
            "instanceProperties": {
                "instance": {
                    "clientName": self._client_object.client_name,
                    "instanceName": kwargs.get('sid', ''),
                    "applicationId": 135,
                },
                "saphanaInstance": {
                    "dbInstanceNumber": "00",
                    "hdbsqlLocationDirectory": f"/usr/sap/{kwargs.get('sid', '')}/HDB00/exe",
                    "SAPHANAUser": {
                        "userName": f"{kwargs.get('sid', '').lower()}adm"
                    },
                    "dbUser": {
                        "userName": kwargs.get("db_user_name", ""),
                        "password": password
                    },
                    "saphanaStorageDevice": {
                        "logBackupStoragePolicy": {
                            "storagePolicyName": kwargs.get("storage_policy", "")
                        },
                        "commandLineStoragePolicy": {
                            "storagePolicyName": kwargs.get("storage_policy", "")
                        }
                    },
                    "DBInstances": [
                        {
                            "clientName": kwargs.get("hana_client_name", "")
                        }
                    ]

                }
            }
        }
        self._process_add_response(request_json)

    def delete(self, instance_name):
        """Deletes the instance specified by the instance_name from the agent.

            Args:
                instance_name (str)  --  name of the instance to remove from the agent

            Raises:
                SDKException:
                    if type of the instance name argument is not string

                    if failed to delete instance

                    if response is empty

                    if response is not success

                    if no instance exists with the given name
        """
        if not isinstance(instance_name, str):
            raise SDKException('Instance', '101')
        else:
            instance_name = instance_name.lower()

        if self.has_instance(instance_name):
            delete_instance_service = self._commcell_object._services['INSTANCE'] % (
                self._instances.get(instance_name)
            )

            flag, response = self._commcell_object._cvpysdk_object.make_request(
                'DELETE', delete_instance_service
            )

            if flag:
                if response.json():
                    if 'response' in response.json():
                        response_value = response.json()['response'][0]
                        error_code = str(response_value.get('errorCode'))
                        error_message = None

                        if 'errorString' in response_value:
                            error_message = response_value['errorString']

                        if error_message:
                            o_str = 'Failed to delete instance\nError: "{0}"'
                            raise SDKException('Instance', '102', o_str.format(error_message))
                        else:
                            if error_code == '0':
                                # initialize the instances again
                                # so the instance object has all the instances
                                self.refresh()
                            else:
                                o_str = ('Failed to delete instance with Error Code: "{0}"\n'
                                         'Please check the documentation for '
                                         'more details on the error')
                                raise SDKException('Instance', '102', o_str.format(error_code))
                else:
                    raise SDKException('Response', '102')
            else:
                response_string = self._commcell_object._update_response_(response.text)
                raise SDKException('Response', '101', response_string)
        else:
            raise SDKException(
                'Instance', '102', 'No Instance exists with name: {0}'.format(instance_name)
            )

    def add_sybase_instance(self, sybase_options):
        """
            Method to Add new Sybase Instance to given Client
            Args:
                Dictionary of sybase instance creation options:
                    Example:
                       sybase_options = {
                            'instance_name': '',
                            'sybase_ocs': '',
                            'sybase_ase': '',
                            'backup_server': '',
                            'sybase_home': '',
                            'config_file': '',
                            'enable_auto_discovery': True,
                            'shared_memory_directory': '',
                            'storage_policy': '',
                            'credential_name':''
                            'masterkey_credential_name':''
                            'oscreds':''
                        }
            Raises:
                SDKException:
                    if None value in sybase options

                    if Sybase instance with same name already exists

                    if given storage policy does not exists in commcell

        """

        if None in sybase_options.values():
            raise SDKException(
                'Instance',
                '102',
                "One of the sybase parameter is None so cannot proceed with instance creation")

        if self.has_instance(sybase_options["instance_name"]):
            raise SDKException(
                'Instance', '102', 'Instance "{0}" already exists.'.format(
                    sybase_options["instance_name"])
            )

        if not self._commcell_object.storage_policies.has_policy(sybase_options["storage_policy"]):
            raise SDKException(
                'Instance',
                '102',
                'Storage Policy: "{0}" does not exist in the Commcell'.format(
                    sybase_options["storage_policy"])
            )
        if self._commcell_object.credentials.has_credential(sybase_options["credential_name"]):
            credential = self._commcell_object.credentials.get(sybase_options["credential_name"])
        else:
            credential = self._commcell_object.credentials.add_sybase_database_creds(sybase_options["credential_name"],
                                                                                     sybase_options["user_name"],
                                                                                     sybase_options["password"])

        enable_auto_discovery = sybase_options["enable_auto_discovery"]

        request_json = {
            "instanceProperties": {
                "instance": {
                    "clientName": self._client_object.client_name,
                    "appName": "Sybase",
                    "instanceName": sybase_options["instance_name"],
                    "_type_": 5,
                    "applicationId": 5
                },
                "planEntity": {
                    "planName": sybase_options["storage_policy"]
                },
                "sybaseInstance": {
                    "sybaseOCS": sybase_options["sybase_ocs"],
                    "sybaseBlockSize": 65536,
                    "backupServer": sybase_options["backup_server"],
                    "sybaseHome": sybase_options["sybase_home"],
                    "sybaseASE": sybase_options["sybase_ase"],
                    "configFile": sybase_options["config_file"],
                    "enableAutoDiscovery": enable_auto_discovery,
                    "sharedMemoryDirectory": sybase_options["shared_memory_directory"],
                    "saUser": {"savedCredential": {
                        "credentialID": credential.credential_id,
                        "credentialName": credential.credential_name
                    }},
                    "localAdministrator": {
                        "savedCredential": {}
                    }
                }
            }
        }
        if "masterkey_credential_name" in sybase_options.keys():
            credential = self._commcell_object.credentials.get(sybase_options["masterkey_credential_name"])
            request_json["instanceProperties"]["credentialEntity"] = {}
            request_json["instanceProperties"]["credentialEntity"]["credentialId"] = credential.credential_id
            request_json["instanceProperties"]["credentialEntity"]["credentialName"] = credential.credential_name

        if "oscreds" in sybase_options.keys():
            credential = self._commcell_object.credentials.get(sybase_options["oscreds"])
            request_json["instanceProperties"]["sybaseInstance"]["localAdministrator"]["savedCredential"][
                "credentialId"] = credential.credential_id
            request_json["instanceProperties"]["sybaseInstance"]["localAdministrator"]["savedCredential"][
                "credentialName"] = credential.credential_name

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_INSTANCE'], request_json
        )
        if flag:
            if response.json() and 'response' in response.json():
                error_code = response.json()['response']['errorCode']

                if error_code != 0:
                    error_string = response.json()['response']['errorString']
                    raise SDKException(
                        'Instance',
                        '102',
                        'Error while creating instance\nError: "{0}"'.format(
                            error_string)
                    )
                else:
                    instance_name = response.json(
                    )['response']['entity']['instanceName']
                    instance_id = response.json(
                    )['response']['entity']['instanceId']
                    agent_name = self._agent_object.agent_name
                    self.refresh()
                    return self.get(instance_name)
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def add_db2_instance(self, db2_options):
        """
            Method to Add new Db2 Instance to given Client
                Args:
                        Dictionary of db2 instance creation options:
                            Example:
                               db2_options = {
                                    'instance_name': 'db2inst1',
                                    'data_storage_policy': 'data_sp',
                                    'log_storage_policy': 'log_sp',
                                    'command_storage_policy': 'cmd_sp',
                                    'home_directory':'/home/db2inst1',
                                    'password':'#####',
                                    'user_name':'db2inst1',
                                    'credential_name': 'cred_name'
                                }
                    Raises:
                        SDKException:
                            if None value in db2 options

                            if db2 instance with same name already exists

                            if given storage policy does not exists in commcell

        """
        if not all(
                key in db2_options for key in(
                    "instance_name",
                    "data_storage_policy",
                    "log_storage_policy",
                    "command_storage_policy",
                    "home_directory",
                    "password",
                    "user_name")):
            raise SDKException(
                'Instance',
                '102',
                "Not all db2_options are provided")

        if not db2_options.get("instance_name"):
            raise SDKException(
                'Instance', '102', 'Instance "{0}" already exists.')

        storage_policy = db2_options.get('storage_policy',db2_options.get('data_storage_policy'))

        if not self._commcell_object.storage_policies.has_policy(storage_policy):
            raise SDKException(
                'Instance',
                '102',
                'Storage Policy: "{0}" does not exist in the Commcell'.format(
                    db2_options["data_storage_policy"])
            )

        if self._commcell_object.credentials.has_credential(db2_options["credential_name"]):
            credential = self._commcell_object.credentials.get(db2_options["credential_name"])
        else:
            credential = self._commcell_object.credentials.add_db2_database_creds(db2_options["credential_name"],
                                                                              db2_options["user_name"],
                                                                              db2_options["password"])

        # encodes the plain text password using base64 encoding

        #enable_auto_discovery = db2_options["enable_auto_discovery"]

        request_json = {
            "instanceProperties": {
                "instance": {
                    "clientName": self._client_object.client_name,
                    "clientId": int(self._client_object.client_id),
                    "instanceName": db2_options["instance_name"],
                    "commcellId": self._commcell_object.commcell_id,
                    "instanceId": -1,
                    "applicationId": int(self._agent_object.agent_id)
                },
                "credentialEntity": {
                    "credentialId": credential.credential_id,
                    "credentialName": credential.credential_name,
                    "description": credential.credential_description,
                    "recordType": credential._record_type,
                    "selected": True
                },
                "planEntity": {
                    "planId": int(self._commcell_object.plans.get(storage_policy).plan_id)
                },
                "db2Instance": {
                    "homeDirectory": db2_options["home_directory"],
                    "DB2StorageDevice": {
                        "dataBackupStoragePolicy": {
                            "storagePolicyId": 1
                        },
                        "commandLineStoragePolicy": {
                            "storagePolicyId": 1
                        },
                        "logBackupStoragePolicy": {
                            "storagePolicyId": 1
                        }
                    }
                }
            }
        }
        add_instance = self._commcell_object._services['ADD_INSTANCE']
        flag, response = self._commcell_object._cvpysdk_object.make_request(
            'POST', add_instance, request_json)
        if flag:
            if response.json() and 'response' in response.json():
                error_code = response.json()['response'].get('errorCode')

                if error_code != 0:
                    error_string = response.json()['response'].get('errorString')
                    raise SDKException(
                        'Instance',
                        '102',
                        'Error while creating instance\nError: "{0}"'.format(error_string))
                else:
                    if 'entity' in response.json()['response']:
                        self.refresh()
                        return self.get(response.json()['response']['entity'].get('instanceName'))
                    else:
                        raise SDKException('Instance', '102', 'Unable to get instance name and id'
                                           )
            else:
                response_string = self._commcell_object._update_response_(response.text)
                raise SDKException('Response', '101', response_string)

    def add_big_data_apps_instance(self, distributed_options):
        """
            Method to add big data apps instance to the given client.

            distributed_options {
                "instanceName": "ClusterInstance"
                "MasterNode" : $MASTER_NODE$ (Optional based on cluster Type. If not present set it to "")
                "dataAccessNodes": [
                    {
                        "clientName": "DataClient1"
                    }
                ]
            }

            Raises:
                SDKException:
                    if None value in Distributed options
                    if Big Data Apps instance with same name already exists
                    if cannot retrieve cluster type from default Instance
        """
        if None in distributed_options.values():
            raise SDKException(
                'Instance',
                '102',
                "One of the distributed parameter is None so cannot proceed with instance creation")

        if self.has_instance(distributed_options["instanceName"]):
            raise SDKException(
                'Instance', '102', 'Instance "{0}" already exists.'.format(
                    distributed_options["instanceName"])
            )

        """
            Get Cluster Type from Default Instance to assign it to the New Instance.
            Atleast one instance should be present in the client.
        """
        cluster_properties = {}
        flag, response = self._cvpysdk_object.make_request('GET', self._INSTANCES)
        if flag:
            if response.json() and "instanceProperties" in response.json():
                cluster_properties = response.json()["instanceProperties"][0]
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

        cluster_type = cluster_properties.get('distributedClusterInstance', {}).get('clusterType')
        cluster_config = {}
        uxfs_config = cluster_properties.get(
            'distributedClusterInstance', {}).get('clusterConfig', {}).get('uxfsConfig')
        hadoop_config = cluster_properties.get(
            'distributedClusterInstance', {}).get('clusterConfig', {}).get('hadoopConfig')
        if uxfs_config is not None:
            uxfs_config['coordinatorNode'] = {"clientName": distributed_options.get('MasterNode', '')}
            cluster_config['uxfsConfig'] = uxfs_config
        if hadoop_config is not None:
            hadoop_config['coordinatorNode'] = {"clientName": distributed_options.get('MasterNode', '')}
            hbase_config = hadoop_config.get('hadoopApps', {}).get('appConfigs', [{}])[0].get('hBaseConfig')
            if hbase_config is not None:
                hadoop_config["hadoopApps"]["appConfigs"][0]['hBaseConfig']["hbaseClientNode"] = {
                    "clientName": distributed_options.get('MasterNode', '')}
            cluster_config['hadoopConfig'] = hadoop_config

        request_json = {
            "instanceProperties": {
                "instance": {
                    "clientId": int(self._client_object.client_id),
                    "clientName": self._client_object.client_name,
                    "appName": self._agent_object.agent_name,
                    "instanceName": distributed_options["instanceName"],
                },
                "distributedClusterInstance": {
                    "clusterType": cluster_type,
                    "instance": {
                        "instanceName": distributed_options["instanceName"]
                    },
                    "clusterConfig": cluster_config,
                    "dataAccessNodes": {
                        "dataAccessNodes": distributed_options["dataAccessNodes"]
                    }
                }
            }
        }

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_INSTANCE'], request_json
        )
        if flag:
            if response.json() and 'response' in response.json():
                error_code = response.json()['response']['errorCode']

                if error_code != 0:
                    error_string = response.json()['response']['errorString']
                    raise SDKException(
                        'Instance',
                        '102',
                        'Error while creating instance\nError: "{0}"'.format(
                            error_string)
                    )
                else:
                    instance_name = response.json(
                    )['response']['entity']['instanceName']
                    self.refresh()
                    return self.get(instance_name)
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def add_cloud_storage_instance(self, cloud_options):
        """Returns the JSON request to pass to the API for adding a cloud storage instance

        Args:
            cloud_options    (dict)    --    Options needed for adding a new cloud storage instance.

        Example:
        Cloud : S3
        cloud_options = {
                            'instance_name': 'S3',
                            'description': 'instance for s3',
                            'storage_policy':'cs_sp',
                            'number_of_streams': 2,
                            'access_node': 'CS',
                            'accesskey':'xxxxxxxx',
                            'secretkey':'yyyyyyyy',
                            'cloudapps_type': 's3'

            }
        Cloud : Google Cloud
        cloud_options = {
                            'instance_name': 'google_test',
                            'description': 'instance for google',
                            'storage_plan':'cs_sp',
                            'number_of_streams': 2,
                            'access_node': 'CS',
                            'cloudapps_type': 'google_cloud'
                            'host_url':'storage.googleapis.com',
                            'access_key':'xxxxxx',
                            'secret_key':'yyyyyy'
                        }
        Cloud : Azure Datalake Gen2
        cloud_options = {

                            'instance_name': 'TestAzureDL',
                            'storage_plan':'cs_sp',
                            'access_node': 'CS',
                            'description': None,
                            'accountname': 'xxxxxx',
                            'accesskey': 'xxxxxx',
                            'number_of_streams': 1,
                            'cloudapps_type': 'azureDL'
                        }
        Cloud : Amazon RDS
        cloud_options = {
                            'instance_name': 'RDS',
                            'storage_plan': 'cs_sp',
                            'access_node': 'CS',
                            'access_key': 'xxxxx',
                            'secret_key': 'xxxxx',
                            'cloudapps_type': 'amazon_rds'
                        }
        Cloud : Amazon Redshift
        cloud_options = {

                            'instance_name': 'Redshift',
                            'storage_plan': 'cs_sp',
                            'access_node': 'CS',
                            'access_key': 'xxxxx',
                            'secret_key': 'xxxxx',
                            'cloudapps_type': 'amazon_redshift'
                        }
        Cloud : Amazon Document DB
        cloud_options = {
                            'instance_name': 'DocumentDB',
                            'storage_plan': 'cs_sp',
                            'access_node': 'CS',
                            'access_key': 'xxxxxx',
                            'secret_key': 'xxxxxx',
                            'cloudapps_type': 'amazon_docdb'
                        }
        Returns:
            dict     --   JSON request to pass to the API
        Raises :
            SDKException :

                if cloud storage instance with same name already exists

                if given storage policy does not exist in commcell

        Cloud : Amazon DynamoDB
        cloud_options = {
                            'instance_name': 'DynamoDB',
                            'storage_plan': 'cs_sp',
                            'access_node': 'CS',
                            'access_key': 'xxxxxx',
                            'secret_key': 'xxxxxx',
                            'cloudapps_type': 'amazon_dynamodb'
                        }
        Returns:
            dict     --   JSON request to pass to the API
        Raises :
            SDKException :

                if cloud storage instance with same name already exists

                if given storage policy does not exist in commcell

        """
        if cloud_options.get("instance_name"):
            if self.has_instance(cloud_options.get("instance_name")):
                raise SDKException(
                    'Instance', '102', 'Instance "{0}" already exists.'.format(
                        cloud_options.get("instance_name"))
                )
        else:
            raise SDKException(
                'Instance', '102', 'Empty instance name provided')

        # setting the storage_policy for the general_properties setter method
        if cloud_options.get('storage_plan') and not cloud_options.get('storage_policy'):
            cloud_options['storage_policy'] = cloud_options.get('storage_plan')

        # setting storage_plan if not passed and storage_policy is passed instead
        if cloud_options.get('storage_policy') and not cloud_options.get('storage_plan'):
            cloud_options['storage_plan'] = cloud_options.get('storage_policy')

        if cloud_options.get('description'):
            description = cloud_options.get('description')
        else:
            description = ''

        self._instance_properties_json = cloud_options
        request_json = {
            "instanceProperties": {
                "description": description,
                "instance": {
                    "clientName": self._agent_object._client_object.client_name,
                    "instanceName": cloud_options.get("instance_name"),
                    "appName": self._agent_object.agent_name,
                },
                "cloudAppsInstance": self._instance_properties_json
            }
        }

        if cloud_options.get("storage_plan"):
            if not self._commcell_object.storage_policies.has_policy(
                    cloud_options.get("storage_plan")):
                raise SDKException(
                    'Instance',
                    '102',
                    'Storage plan: "{0}" does not exist in the Commcell'.format(
                        cloud_options.get("storage_plan"))
                )
            request_json["instanceProperties"]["planEntity"] = {"planName": cloud_options.get("storage_plan")}
        else:
            raise SDKException(
                'Instance', '102', 'Empty storage plan provided')

        add_instance = self._commcell_object._services['ADD_INSTANCE']
        flag, response = self._commcell_object._cvpysdk_object.make_request(
            'POST', add_instance, request_json
        )
        if flag:
            if response.json() and 'response' in response.json():
                error_code = response.json()['response']['errorCode']

                if error_code != 0:
                    error_string = response.json()['response']['errorString']
                    raise SDKException(
                        'Instance',
                        '102',
                        'Error while creating instance\nError: "{0}"'.format(
                            error_string)
                    )
                else:
                    instance_name = response.json()['response']['entity']['instanceName']
                    instance_id = response.json()['response']['entity']['instanceId']
                    agent_name = self._agent_object.agent_name
                    self.refresh()
                    return self.get(instance_name)

            else:
                raise SDKException('Response', '102')
        else:
            response_string = self._commcell_object._update_response_(
                response.text)
            raise SDKException('Response', '101', response_string)

    def add_salesforce_instance(
            self, instance_name, access_node,
            salesforce_options,
            db_options=None, **kwargs):
        """Adds a new salesforce instance.

            Args:
                instance_name               (str)   -- instance_name
                access_node                 (str)   -- access node name
                salesforce_options          (dict)  -- salesforce options
                                                        {
                                                                "login_url": 'salesforce login url',
                                                                "consume_id": 'salesforce consumer key',
                                                                "consumer_secret": 'salesforce consumer secret',
                                                                "salesforce_user_name": 'salesforce login user',
                                                                "salesforce_user_password": 'salesforce user password',
                                                                "salesforce_user_token": 'salesforce user token'
                                                        }

                db_options                  (dict)  -- database options to configure sync db
                                                        {
                                                            "db_enabled": 'True or False',
                                                            "db_type": 'SQLSERVER or POSTGRESQL',
                                                            "db_host_name": 'database hostname',
                                                            "db_instance": 'database instance name',
                                                            "db_name": 'database name',
                                                            "db_port": 'port of the database',
                                                            "db_user_name": 'database user name',
                                                            "db_user_password": 'database user password'
                                                        }

                **kwargs                    (dict)   -- dict of keyword arguments as follows

                                                         download_cache_path     (str)   -- download cache path
                                                         mutual_auth_path        (str)   -- mutual auth cert path
                                                         storage_policy          (str)   -- storage policy
                                                         streams                 (int)   -- number of streams
            Returns:
                object  -   instance of the instance class for this new instance

            Raises:
                SDKException:
                    if instance with given name already exists

                    if failed to add the instance

                    if response is empty

                    if response is not success
        """
        if db_options is None:
            db_options = {'db_enabled': False}
        if self.has_instance(instance_name):
            raise SDKException('Instance', '102',
                               'Instance "{0}" already exists.'.format(instance_name))

        salesforce_password = b64encode(salesforce_options.get('salesforce_user_password').encode()).decode()
        salesforce_consumer_secret = b64encode(
            salesforce_options.get('consumer_secret', '3951207263309722430').encode()).decode()
        salesforce_token = b64encode(salesforce_options.get('salesforce_user_token', '').encode()).decode()
        db_user_password = ""
        if db_options.get('db_enabled', False):
            db_user_password = b64encode(db_options.get('db_user_password').encode()).decode()

        request_json = {
            "instanceProperties": {
                "instance": {
                    "clientName": self._client_object.client_name,
                    "instanceName": instance_name,
                    "appName": self._agent_object.agent_name
                },
                "cloudAppsInstance": {
                    "instanceType": 3,
                    "salesforceInstance": {
                        "enableREST": True,
                        "endpoint": salesforce_options.get('login_url', "https://login.salesforce.com"),
                        "consumerId": salesforce_options.get('consumer_id',
                                                             '3MVG9Nc1qcZ7BbZ0Ep18pfQsltTkZtbcMG9GMQzsVHGS8268yaOqmZ1lEEakAs8Xley85RBH1xKR1.eoUu1Z4'),
                        "consumerSecret": salesforce_consumer_secret,
                        "defaultBackupsetProp": {
                            "downloadCachePath": kwargs.get('download_cache_path', '/tmp'),
                            "mutualAuthPath": kwargs.get('mutual_auth_path', ''),
                            "token": salesforce_token,
                            "userPassword": {
                                "userName": salesforce_options.get('salesforce_user_name'),
                                "password": salesforce_password,
                            },
                            "syncDatabase": {
                                "dbEnabled": db_options.get('db_enabled', False),
                                "dbPort": db_options.get('db_port', "1433"),
                                "dbInstance": db_options.get('db_instance', ''),
                                "dbName": db_options.get('db_name', instance_name),
                                "dbType": db_options.get('db_type', 'SQLSERVER'),
                                "dbHost": db_options.get('db_host_name', ''),
                                "dbUserPassword": {
                                    "userName": db_options.get('db_user_name', ''),
                                    "password": db_user_password,

                                },
                            },
                        },
                    },
                    "generalCloudProperties": {
                        "numberOfBackupStreams": kwargs.get('streams', 2),
                        "proxyServers": [
                            {
                                "clientName": access_node
                            }
                        ],
                        "storageDevice": {
                            "dataBackupStoragePolicy": {
                                "storagePolicyName": kwargs.get('storage_policy', '')
                            },
                        },
                    },
                },
            },
        }
        self._process_add_response(request_json)

    def add_postgresql_instance(self, instance_name, **kwargs):
        """Adds new postgresql instance to given client
            Args:
                instance_name       (str)   --  instance_name
                kwargs              (dict)  --  dict of keyword arguments as follows:
                                                   storage_policy       (str)          -- storage policy
                                                   port                 (int or str)   -- port or end point
                                                   postgres_user_name   (str)          -- postgres user name
                                                   postgres_password    (str)          -- postgres password
                                                   version              (str)          -- postgres version
                                                   maintenance_db       (str)          -- maintenance db
                                                   binary_directory     (str)          -- postgres binary location
                                                   lib_directory        (str)          -- postgres lib location
                                                   archive_log_directory (str)         -- postgres archive log location
                                                   credential_name      (str)          -- PostgreSQL crdential name
            Returns:
                object - instance of the Instance class

            Raises:
                SDKException:
                    if None value in postgres options

                    if postgres instance with same name already exists

                    if given storage policy does not exist in commcell
        """

        if self.has_instance(instance_name):
            raise SDKException(
                'Instance', '102', 'Instance "{0}" already exists.'.format(
                    instance_name)
            )
        if not self._commcell_object.credentials.has_credential(kwargs.get("credential_name")):
            self._commcell_object.credentials.add_postgres_database_creds(
                kwargs.get("credential_name"), kwargs.get("user_name"), kwargs.get("password"))
        request_json = {
            "instanceProperties": {
                "instance": {
                    "clientName": self._client_object.client_name,
                    "instanceName": instance_name,
                    "appName": "PostgreSQL",
                },
                "version": kwargs.get("version", "10.0"),
                "postGreSQLInstance": {
                    "LibDirectory": kwargs.get("lib_directory", ""),
                    "MaintainenceDB": kwargs.get("maintenance_db", "postgres"),
                    "port": kwargs.get("port", "5432"),
                    "ArchiveLogDirectory": kwargs.get("archive_log_directory", ""),
                    "BinaryDirectory": kwargs.get("binary_directory", ""),
                    "SAUser": {},
                    "logStoragePolicy": {
                        "storagePolicyName": kwargs.get("storage_policy", "")
                    },
                    "credentialEntity": {
                        "credentialName": kwargs.get("credential_name", "")
                    }

                }
            }
        }
        self._process_add_response(request_json)

    def add_postgresql_cluster_pseudo_client(self, pseudo_client_name, plan_name):
        """Create PostgreSQL cluster pseudo client if missing and return client object."""
        if not pseudo_client_name:
            raise SDKException("Instance", "101", "pseudo_client_name is mandatory")
        if not plan_name:
            raise SDKException("Instance", "101", "plan_name is mandatory")
        if self._commcell_object.clients.has_client(pseudo_client_name):
            return self._commcell_object.clients.get(pseudo_client_name)

        plan_obj = self._commcell_object.plans.get(plan_name)
        request_json = {
            "registerClient": False,
            "clientInfo": {
                "clientType": 43,
                "dbClusterProperties": {
                    "appType": {
                        "applicationId": 125
                    },
                    "plan": {
                        "planName": plan_obj.plan_name,
                        "planId": int(plan_obj.plan_id)
                    }
                }
            },
            "entity": {
                "hostName": pseudo_client_name,
                "clientName": pseudo_client_name
            }
        }
        flag, response = self._cvpysdk_object.make_request(
            "POST",
            self._services["CREATE_PSEUDO_CLIENT"],
            request_json
        )
        if not flag:
            status_code = getattr(response, "status_code", None)
            response_text = ""
            if response is not None:
                try:
                    response_text = response.text
                except Exception:
                    response_text = ""
            raise SDKException(
                "Instance",
                "102",
                "Failed to execute pseudo client API call. status={0}, response={1}".format(
                    status_code,
                    response_text or "empty"
                )
            )
        response_json = response.json() if response and response.content else {}
        result = response_json.get("response", {})
        if result.get("errorCode", -1) != 0:
            raise SDKException(
                "Instance",
                "102",
                "Failed to create PostgreSQL pseudo client {0}: {1}".format(
                    pseudo_client_name,
                    response_json
                )
            )
        self._commcell_object.refresh()
        if not self._commcell_object.clients.has_client(pseudo_client_name):
            raise SDKException(
                "Instance",
                "102",
                "Pseudo client \"{0}\" not found after create API success".format(
                    pseudo_client_name
                )
            )
        return self._commcell_object.clients.get(pseudo_client_name)

    def add_postgresql_cluster_instance(self, instance_name, cluster_type=None, **kwargs):
        """Adds new PostgreSQL cluster instance for a given cluster type."""
        if self.has_instance(instance_name):
            raise SDKException(
                "Instance", "102", "Instance \"{0}\" already exists.".format(
                    instance_name)
            )
        nodes = kwargs.get('nodes') or []
        if not isinstance(nodes, list) or not nodes:
            raise SDKException("Instance", "101", "nodes should be a non-empty list")
        plan_name = kwargs.get('plan_name')
        if not plan_name:
            raise SDKException("Instance", "101", "plan_name is mandatory")
        credential_name = kwargs.get('credential_name')
        if not credential_name:
            raise SDKException("Instance", "101", "credential_name is mandatory")

        if not self._commcell_object.credentials.has_credential(credential_name):
            raise SDKException(
                "Instance",
                "101",
                "credential does not exist: {0}".format(credential_name)
            )
        cluster_type_from_kwargs = kwargs.pop("type", None)
        if cluster_type is None:
            cluster_type = cluster_type_from_kwargs
        elif cluster_type_from_kwargs is not None and str(cluster_type_from_kwargs).strip().lower() != str(cluster_type).strip().lower():
            raise SDKException(
                "Instance",
                "101",
                "Conflicting cluster type values passed via cluster_type and type"
            )
        cluster_type_value = str(cluster_type or "native").strip().lower()
        if not cluster_type_value:
            cluster_type_value = "native"
        cluster_manager_map = {
            "native": "NATIVE",
            "repmgr": "REPMGR",
            "patroni": "PATRONI",
            "edb_efm": "EDB_EFM",
            "alloydb_omni": 5
        }
        if cluster_type_value not in cluster_manager_map:
            raise SDKException(
                "Instance",
                "101",
                "unsupported cluster_type: {0}. Supported values: native, repmgr, patroni, edb_efm, alloydb_omni".format(
                    cluster_type
                )
            )
        cluster_manager_value = cluster_manager_map[cluster_type_value]
        if cluster_type_value == "alloydb_omni":
            self._add_alloydb_omni_instance(
                instance_name, cluster_manager_value, **kwargs
            )
            return self._get_cluster_instance_after_add(
                instance_name, kwargs.get("cluster_client_name", instance_name)
            )
        normalized_nodes = []
        for node in nodes:
            if not isinstance(node, dict):
                raise SDKException("Instance", "101", "each node should be a dict")
            server_name = node.get("server") or node.get("name")
            bin_dir = node.get("bin_dir")
            lib_dir = node.get("lib_dir")
            if not server_name or not bin_dir or not lib_dir:
                raise SDKException(
                    "Instance",
                    "101",
                    "each node should include server/name, bin_dir and lib_dir"
                )
            normalized_node = {
                "server": server_name,
                "bin_dir": bin_dir,
                "lib_dir": lib_dir
            }
            if cluster_type_value in ("patroni", "edb_efm"):
                normalized_node["cluster_bin"] = node.get("cluster_bin")
                normalized_node["cluster_conf"] = node.get("cluster_conf")
            normalized_nodes.append(normalized_node)
        cluster_client_name = kwargs.get("cluster_client_name", instance_name)
        self._commcell_object.clients.get(cluster_client_name)
        self._commcell_object.plans.get(plan_name)
        db_path = kwargs.get("db_path")
        archive_dir = kwargs.get("archive_log_directory")
        if not archive_dir and db_path:
            archive_dir = "{0}-wal".format(db_path)
        credential_entity = {
            "credentialName": credential_name
        }
        self._commcell_object.credentials.get(credential_name)
        node_entries = []
        for priority, node in enumerate(normalized_nodes):
            client_obj = self._commcell_object.clients.get(node["server"])
            postgres_props = {
                "BinaryDirectory": node["bin_dir"],
                "LibDirectory": node["lib_dir"],
                "MaintainenceDB": kwargs.get("maintenance_db", "postgres"),
                "port": str(kwargs.get("port", "5432")),
                "dbClusterManager": cluster_manager_value,
                "dbClusterNodesOperationType": "OVERWRITE"
            }
            if archive_dir:
                postgres_props["ArchiveLogDirectory"] = archive_dir
            if cluster_type_value in ("patroni", "edb_efm"):
                cluster_manager_binary_path = (
                        node.get("cluster_bin") or kwargs.get("cluster_manager_binary_path")
                )
                cluster_manager_config_path = (
                        node.get("cluster_conf") or kwargs.get("cluster_manager_config_path")
                )
                if cluster_manager_binary_path:
                    postgres_props["managerBinDir"] = cluster_manager_binary_path
                if cluster_manager_config_path:
                    postgres_props["managerConfig"] = cluster_manager_config_path
            node_entries.append({
                "clusterPriority": priority,
                "priority": priority,
                "physicalClient": {
                    "clientName": client_obj.client_name
                },
                "credentialEntity": {
                    "credentialName": credential_name
                },
                "postgresProps": postgres_props
            })
        request_json = {
            "instanceProperties": {
                "instance": {
                    "instanceName": instance_name,
                    "clientName": cluster_client_name,
                    "appName": "PostgreSQL"
                },
                "version": kwargs.get("version", "10.0"),
                "planEntity": {
                    "planName": plan_name
                },
                "credentialEntity": credential_entity,
                "postGreSQLInstance": {
                    "BinaryDirectory": normalized_nodes[0]["bin_dir"],
                    "LibDirectory": normalized_nodes[0]["lib_dir"],
                    "MaintainenceDB": kwargs.get("maintenance_db", "postgres"),
                    "port": str(kwargs.get("port", "5432")),
                    "dbClusterManager": cluster_manager_value,
                    "dbClusterNodesOperationType": "OVERWRITE",
                    "nodes": node_entries,
                    "clusterNodes": node_entries,
                    "clusterSettings": {
                        "enableClusterBackup": kwargs.get("enable_cluster_backup", True),
                        "enableFailOverToMaster": kwargs.get("enable_fail_over_to_master", True),
                        "useMasterForDataBkp": kwargs.get("use_master_for_data_bkp", False),
                        "useMasterForLogBkp": kwargs.get("use_master_for_log_bkp", False),
                        "clusterNodes": node_entries
                    },
                    "credentialEntity": credential_entity
                }
            }
        }
        if archive_dir:
            request_json["instanceProperties"]["postGreSQLInstance"]["ArchiveLogDirectory"] = archive_dir
        self._process_add_response(request_json)
        return self._get_cluster_instance_after_add(
            instance_name, kwargs.get("cluster_client_name", instance_name)
        )

    def _get_cluster_instance_after_add(
            self, instance_name: str, cluster_client_name: str) -> "Instance":
        """Return the PostgreSQL instance from its cluster pseudo client.
        Args:
            instance_name (str): Name of the instance to retrieve.
            cluster_client_name (str): Name of the pseudo client.
        Returns:
            Instance: The created PostgreSQL instance.
        Example:
            instance = instances._get_cluster_instance_after_add("db", "db")
        """
        if self._commcell_object.clients.has_client(cluster_client_name):
            cluster_client = self._commcell_object.clients.get(cluster_client_name)
            if cluster_client.agents.has_agent("postgresql"):
                cluster_instances = cluster_client.agents.get("postgresql").instances
                cluster_instances.refresh()
                if cluster_instances.has_instance(instance_name):
                    return cluster_instances.get(instance_name)

        raise SDKException("Instance", "102", "Failed to locate instance after creation: {0}".format(instance_name))

    def _add_alloydb_omni_instance(
            self, instance_name: str, cluster_manager_value: int,
            **kwargs) -> None:
        """Add an AlloyDB Omni instance to an existing PostgreSQL pseudo client.
        Args:
            instance_name (str): Instance name.
            cluster_manager_value (int): AlloyDB Omni cluster manager ID.
            **kwargs: Arguments accepted by add_postgresql_cluster_instance.
                Required keys are plan_name, credential_name,
                k8s_credential_name, access_nodes, cluster_name, and namespace.
        Returns:
            None
        """
        for key in ("plan_name", "credential_name", "k8s_credential_name",
                    "access_nodes", "cluster_name", "namespace"):
            if not kwargs.get(key):
                raise SDKException(
                    "Instance", "101",
                    "{0} is mandatory for alloydb_omni".format(key)
                )
        access_nodes = kwargs["access_nodes"]
        if isinstance(access_nodes, str):
            access_nodes = [access_nodes]
        elif not isinstance(access_nodes, (list, tuple)):
            raise SDKException(
                "Instance", "101",
                "access_nodes should be a string or a list of client names"
            )
        if not access_nodes:
            raise SDKException(
                "Instance", "101",
                "access_nodes should contain at least one client name"
            )
        for credential_name in (
                kwargs["credential_name"], kwargs["k8s_credential_name"]):
            if not self._commcell_object.credentials.has_credential(credential_name):
                raise SDKException(
                    "Instance", "101",
                    "credential does not exist: {0}".format(credential_name))
        cluster_client_name = kwargs.get("cluster_client_name", instance_name)
        self._commcell_object.clients.get(cluster_client_name)
        plan_obj = self._commcell_object.plans.get(kwargs["plan_name"])
        db_credential = self._commcell_object.credentials.get(kwargs["credential_name"])
        k8s_credential = self._commcell_object.credentials.get(kwargs["k8s_credential_name"])
        member_servers = []
        for access_node in access_nodes:
            client_obj = self._commcell_object.clients.get(access_node)
            member_servers.append({
                "client": {
                    "_type_": 3,
                    "clientId": int(client_obj.client_id),
                    "clientName": client_obj.client_name
                }
            })

        request_json = {
            "instanceProperties": {
                "instance": {
                    "instanceName": instance_name,
                    "clientName": cluster_client_name,
                    "appName": "PostgreSQL"
                },
                "planEntity": {
                    "planName": plan_obj.plan_name,
                    "planId": int(plan_obj.plan_id)
                },
                "credentialEntity": {
                    "credentialId": int(db_credential.credential_id),
                    "credentialName": db_credential.credential_name
                },
                "postGreSQLInstance": {
                    "standbyOptions": {
                        "useMasterForDataBkp": kwargs.get(
                            "use_master_for_data_bkp", True
                        ),
                        "useMasterForLogBkp": kwargs.get(
                            "use_master_for_log_bkp", False
                        ),
                        "useMasterForDumpBkp": kwargs.get(
                            "use_master_for_dump_bkp", False
                        )
                    },
                    "dbClusterManager": cluster_manager_value,
                    "databaseCredential": {
                        "credentialId": int(db_credential.credential_id)
                    },
                    "k8sDBInfo": {
                        "k8sDbEngine": 1,
                        "k8sDbName": kwargs["cluster_name"],
                        "k8sDbNamespace": kwargs["namespace"],
                        "k8sCredential": {
                            "credentialId": int(k8s_credential.credential_id),
                            "credentialName": k8s_credential.credential_name
                        },
                        "k8sAccessNodes": {
                            "memberServers": member_servers
                        }
                    }
                }
            }
        }
        self._process_add_response(request_json)

    @property
    def _general_properties_json(self):
        """Returns the general properties json."""
        return self._general_properties

    @_general_properties_json.setter
    def _general_properties_json(self, value):
        """setter for general cloud properties in instance JSON.

        Args:

            value    (dict)    --    options needed to set general cloud properties

        Example:

            value = {
                "number_of_streams":1,
                "access_node":"test",
                "storage_policy":"policy1",
                "access_key": "xxxxxx",
                "secret_key": "xxxxxx"
            }

        """

        supported_cloudapps_type = ["amazon_rds", "amazon_redshift",
                                    "amazon_docdb", "amazon_dynamodb"]
        if value.get("cloudapps_type") in supported_cloudapps_type:
            self._general_properties = {
                "accessNodes": {
                    "memberServers": [
                        {
                            "client": {
                                "clientName": value.get("access_node")
                            }
                        }
                    ]
                },
                "amazonInstanceInfo": {
                    "secretKey": value.get("secret_key"),
                    "accessKey": value.get("access_key")
                }
            }

        else:
            self._general_properties = {
                "numberOfBackupStreams": value.get("number_of_streams"),
                "proxyServers": [
                    {
                        "clientName": value.get("access_node")
                    }
                ],
                "storageDevice": {
                    "dataBackupStoragePolicy": {
                        "storagePolicyName": value.get("storage_policy")
                    }
                }
            }

    @property
    def _instance_properties_json(self):
        """Returns the instance properties json."""
        return self._instance_properties

    @_instance_properties_json.setter
    def _instance_properties_json(self, value):
        """setter for cloud storage instance properties in instance JSON.

        Args:

            value    (dict)    --    options needed to set cloud storage instance properties

        Example:
            value = {
                "accesskey" : "xxxxxxxxx"
                "secretkey" : "yyyyyyyy"
            }

        """

        supported_cloudapps_type = {"amazon_rds": 4, "amazon_redshift": 26,
                                    "amazon_docdb": 27, "amazon_dynamodb": 22}
        self._general_properties_json = value
        if value.get("cloudapps_type") == 's3':
            self._instance_properties = {
                "instanceType": 5,
                "s3Instance": {
                    "accessKeyId": value.get("accesskey"),
                    "secretAccessKey": value.get("secretkey"),
                    "hostURL": "s3.amazonaws.com"
                },
                "generalCloudProperties": self._general_properties_json
            }
        elif value.get("cloudapps_type") == 'azure':
            self._instance_properties = {
                "instanceType": 6,
                "azureInstance": {
                    "accountName": value.get("accountname"),
                    "accessKey": value.get("accesskey"),
                    "hostURL": "blob.core.windows.net"
                },
                "generalCloudProperties": self._general_properties_json
            }
        elif value.get("cloudapps_type") == 'oraclecloud':
            password = b64encode(value.get("password").encode()).decode()
            self._instance_properties = {
                "instanceType": 14,
                "oraCloudInstance": {
                    "endpointURL": value.get("endpointurl"),
                    "user": {
                        "password": password,
                        "userName": value.get("username")
                    }
                },
                "generalCloudProperties": self._general_properties_json
            }
        elif value.get("cloudapps_type") == 'openstack':
            apikey = b64encode(value.get("apikey").encode()).decode()
            self._instance_properties = {
                "instanceType": 15,
                "openStackInstance": {
                    "serverName": value.get("servername"),
                    "credentials": {
                        "password": apikey,
                        "userName": value.get("username")
                    }
                },
                "generalCloudProperties": self._general_properties_json
            }

        elif value.get("cloudapps_type") == 'google_cloud':
            secret_key = b64encode(value.get("secret_key").encode()).decode()
            self._instance_properties = {
                "instanceType": 20,
                "googleCloudInstance": {
                    "serverName": value.get("host_url"),
                    "credentials": {
                        "password": secret_key,
                        "userName": value.get("access_key")
                    }
                },
                "generalCloudProperties": self._general_properties_json
            }

        elif value.get("cloudapps_type") == 'azureDL':
            accesskey = b64encode(value.get("accesskey").encode()).decode()
            self._instance_properties = {
                "instanceType": 21,
                "azureDataLakeInstance": {
                    "serverName": "dfs.core.windows.net",
                    "credentials": {
                        "userName": value.get("accountname"),
                        "password": accesskey
                    }
                },
                "generalCloudProperties": self._general_properties_json
            }
        elif value.get("cloudapps_type") in supported_cloudapps_type:
            self._instance_properties = {
                "instanceType": supported_cloudapps_type[value.get("cloudapps_type")],
                "rdsInstance": {
                    "secretKey": value.get("secret_key"),
                    "accessKey": value.get("access_key"),
                    "regionEndPoints": "default"
                },
                "generalCloudProperties": self._general_properties_json
            }

    def add_mysql_instance(self, instance_name, database_options):
        """Adds new mysql Instance to given Client
            Args:
				instance_name       (str)   --  instance_name
              mysql_options       (dict)  --  dict of keyword arguments as follows:
                    Example:
                       database_options = {
                            'enable_auto_discovery': True,
                            'storage_policy': 'sai-sp',
                            'port': 'hotsname:port',
                            'mysql_user_name': 'mysqlusername'
                            'mysql_password': '######',
                            'version': '5.7',
                            'binary_directory': "",
                            'config_file': "",
                            'log_data_directory': "",
                            'data_directory': "",
                            'description': "Automation created instance"
                        }

            Returns:
                object - instance of the Instance class

            Raises:
                SDKException:
                    if None value in mysql options

                    if mysql instance with same name already exists

                    if given storage policy does not exists in commcell
        """
        if None in database_options.values():
            raise SDKException(
                'Instance',
                '102',
                "One of the mysql parameter is None so cannot proceed with instance creation")

        if self.has_instance(instance_name):
            raise SDKException(
                'Instance', '102', 'Instance "{0}" already exists.'.format(
                    instance_name)
            )

        if not self._commcell_object.storage_policies.has_policy(
                database_options["storage_policy"]):
            raise SDKException(
                'Instance',
                '102',
                'Storage Policy: "{0}" does not exist in the Commcell'.format(
                    database_options["storage_policy"])
            )
        if not self._commcell_object.credentials.has_credential(database_options.get("credential_name")):
            self._commcell_object.credentials.add_mysql_database_creds(
                database_options.get("credential_name"),
                database_options.get("mysql_user_name"),
                database_options.get("mysql_password"))

        request_json = {
            "instanceProperties": {
                "description": "Automation created instance",
                "instance": {
                    "clientName": self._agent_object._client_object.client_name,
                    "instanceName": instance_name,
                    "appName": "MySQL",
                    "applicationId": 104,
                    "_type_": 0
                },
                "credentialEntity": {
                    "credentialName": database_options.get("credential_name", "")
                },
                "mySqlInstance": {
                    "BinaryDirectory": database_options.get("binary_directory", ""),
                    "ConfigFile": database_options.get("config_file", ""),
                    "EnableAutoDiscovery": database_options.get("enable_auto_discovery", True),
                    "LogDataDirectory": database_options.get("log_data_directory", ""),
                    "dataDirectory": database_options.get("data_directory", ""),
                    "port": database_options.get("port", "3306"),
                    "version": database_options.get("version", "5.7"),
                    "sslCAFile": database_options.get("sslca_file_path", ""),
                    "SAUser": {
                    },
                    "proxySettings": {
                        "isProxyEnabled": False,
                        "isUseSSL": False,
                        "runBackupOnProxy": False
                    },
                    "mysqlStorageDevice": {
                        "commandLineStoragePolicy": {
                            "storagePolicyName": database_options.get("storage_policy", "")
                        },
                        "logBackupStoragePolicy": {
                            "storagePolicyName": database_options.get("storage_policy", "")
                        }
                    }
                }
            }
        }
        self._process_add_response(request_json)

    def add_oracle_instance(self, instance_name, **oracle_options):
        """Adds new oracle instance for the given client
            Args:
                instance_name       (str)   --  instance_name (Oracle SID)
                oracle_options      (dict)  --  dict of keyword arguments as follows:
                                        log_storage_policy    (str)  -- log storage policy
                                        cmdline_storage_policy (str) -- Commandline data storage policy
                                        oracle_domain_name (str)   -- Domain name- only for windows
                                        oracle_user_name   (str)   -- oracle OS user name
                                        oracle_password    (str)   -- oracle OS user password
                                        oracle_home        (str)   -- oracle home path
                                        tns_admin          (str)   -- tns admin path
                                        connect_string     (dict)  -- Credentials to connect to Oracle DB
                                        {
                                            "username": "", (str)         -- User to connect to Oracle DB
                                            "password": "", (str)         -- Password
                                            "service_name": ""  (str)     -- Oracle SID or service name
                                        }
                                        catalog_connect     (dict)--  Credentials to connect to catalog
                                        {
                                            "userName": "",  (str)        -- Catalog DB user name
                                            "password": "",  (str)        -- Password of catalog user
                                            "domainName": ""    (str)     -- SID of catalog database
                                        }
                                        credential_name    (str)   --  Oracl DB Credential Name
                                        catalog_credential (str)   --  Oracle Recovery Catalog credential name
                                        osuser_credential  (str)   --  OS User Account Credential Name
            Returns:
                object - instance of the Instance class
            Raises:
                SDKException:
                            if instance with same name exists already
                            if required options are not provided
                            Given storage policies do not exist in Commcell
        """

        if self.has_instance(instance_name):
            raise SDKException(
                'Instance', '102', 'Instance "{0}" already exists.'.format(
                    instance_name)
            )
        required_options = ['oracle_user_name', 'oracle_home', 'cmdline_storage_policy',
                            'log_storage_policy', 'connect_string', 'credential_name']
        for option in required_options:
            if option not in oracle_options.keys():
                raise SDKException(
                    'Instance',
                    '102',
                    "Required option: {0} is missing, Please provide all parameters:".format(option))

        password = b64encode(oracle_options.get("oracle_password", "").encode()).decode()
        connect_string_password = b64encode(
            oracle_options.get("connect_string", {}).get("password", "").encode()
        ).decode()
        username = oracle_options.get("connect_string", {}).get("username", "")
        service_name = oracle_options.get("connect_string", {}).get("service_name", "")

        request_json = {
            "instanceProperties": {
                "instance": {
                    "clientName": self._client_object.client_name,
                    "instanceName": instance_name,
                    "appName": "Oracle Database",
                },
                "oracleInstance": {
                    "TNSAdminPath": oracle_options.get("tns_admin", ""),
                    "oracleHome": oracle_options.get("oracle_home", ""),
                    "oracleStorageDevice": {
                        "commandLineStoragePolicy": {
                            "storagePolicyName": oracle_options.get("cmdline_storage_policy", "")
                        },
                        "logBackupStoragePolicy": {
                            "storagePolicyName": oracle_options.get("log_storage_policy", "")
                        }
                    },
                }
            }
        }

        if username == "/":
            request_json["instanceProperties"]["oracleInstance"]["sqlConnect"] = {
                "userName": "/"
            }
            request_json["instanceProperties"]["oracleInstance"]["dbConnectCredInfo"] = {
                "credentialName": ""
            }
        else:
            if not self._commcell_object.credentials.has_credential(oracle_options.get("credential_name")):
                self._commcell_object.credentials.add_oracle_database_creds(
                    oracle_options.get("credential_name"), username, connect_string_password, service_name)
            request_json["instanceProperties"]["oracleInstance"]["dbConnectCredInfo"] = {
                "credentialName": oracle_options.get("credential_name")
            }
            request_json["instanceProperties"]["oracleInstance"]["sqlConnect"] = {
                "userName": "",
                "domainName": ""
            }

        if oracle_options.get("catalog_connect") and oracle_options.get("catalog_credential"):
            catalog_username = oracle_options.get("catalog_connect", {}).get("userName", "")
            catalog_password = oracle_options.get("catalog_connect", {}).get("password", "")
            domain_name = oracle_options.get("catalog_connect", {}).get("domainName", "")
            if not self._commcell_object.credentials.has_credential(oracle_options.get("catalog_credential")):
                self._commcell_object.credentials.add_oracle_catalog_creds(
                    oracle_options.get("catalog_credential"), catalog_username, catalog_password, domain_name)
            request_json["instanceProperties"]["oracleInstance"]["useCatalogConnect"] = True
            request_json["instanceProperties"]["oracleInstance"]["catalogConnectCredInfo"] = {
                "credentialName": oracle_options.get("catalog_credential")
            }
        else:
            request_json["instanceProperties"]["oracleInstance"]["useCatalogConnect"] = False

        if 'win' in self._agent_object._client_object.os_info.lower():
            if oracle_options.get("oracle_domain_name") and oracle_options.get("oracle_user_name"):
                os_username = f"{oracle_options['oracle_domain_name']}\\{oracle_options['oracle_user_name']}"
                if not self._commcell_object.credentials.has_credential(oracle_options.get("osuser_credential")):
                    self._commcell_object.credentials.add("windows", oracle_options.get("osuser_credential"),
                                                          os_username, password)
                request_json["instanceProperties"]["oracleInstance"]["osUserCredInfo"] = {
                    "credentialName": oracle_options.get("osuser_credential")
                }
            else:
                request_json["instanceProperties"]["oracleInstance"]["oracleUser"] = {
                    "userName": "",
                    "domainName": ""
                }
        else:
            request_json["instanceProperties"]["oracleInstance"]["oracleUser"] = {
                "userName": oracle_options.get("oracle_user_name", "")
            }

        self._process_add_response(request_json)

    def add_cosmosdb_instance(self, instance_name, **instance_options):
        """Adds new cosmosdb cassandra api Instance to given Client
            Args:
                                instance_name       (str)   --  instance_name
                instance_options       (dict)  --  dict of keyword arguments as follows:
                    Example:
                       instance_options = {
                            'plan_name': 'server plan',
                            'cloudaccount_name': 'hotsname:port',
                            'cloudinstancetype': 'instancetype',
                        }

            Returns:
                object - instance of the Instance class

            Raises:
                SDKException:
                    if instance with same name already exists
                    if given plan name does not exists in commcell
        """

        if self.has_instance(instance_name):
            raise SDKException(
                'Instance', '102', 'Instance "{0}" already exists.'.format(
                    instance_name)
            )

        if not self._commcell_object.plans.has_plan(
                instance_options.get("plan_name")):
            raise SDKException(
                'Instance',
                '102',
                'Storage Policy: "{0}" does not exist in the Commcell'.format(
                    instance_options.get("plan_name"))
            )

        request_json = {
            "instanceProperties": {
                "cloudAppsInstance": {
                    "instanceType": instance_options.get("cloudinstancetype",""),
                    "rdsInstance": {
                    }
                },
                "instance": {
                    "applicationId": 134,
                    "clientId": int(self._client_object.client_id),
                    "clientName": instance_options.get("cloudaccount_name",""),
                    "instanceName": instance_name
                },
                "planEntity": {
                    "planName": instance_options.get("plan_name")
                }
            }
        }
        if (instance_options.get("useHosted")):
            cloudprop = {
                       "regionEndPoints": instance_options.get("region"),
                       "regionInfo": {
                         "name": instance_options.get("region"),
                         "regionType": "AZURE",
                         "associatedRegionBasedPlans": 0,
                         "selected": True,
                         "regionName": instance_options.get("region")
                       },
                       "accessNodes": {
                         "memberServers": []
                       }
                    }
            request_json["instanceProperties"]["cloudAppsInstance"]["generalCloudProperties"] = cloudprop
            request_json["instanceProperties"]["useResourcePoolInfo"] = True
        self._process_add_response(request_json)

    def add_atlas_instance(self, instance_name, **instance_options):
        """Adds new MongoDB Atlas Instance to given Client
            Args:
                instance_name       (str)   --  instance_name
                instance_options       (dict)  --  dict of keyword arguments as follows:
                    Example:
                       instance_options = {
                            'plan_name': 'server plan',
                            'cloudaccount_name': 'hotsname:port',
                            'cloudinstancetype': 'instancetype',
                        }

            Returns:
                object - instance of the Instance class

            Raises:
                SDKException:
                    if instance with same name already exists
                    if given plan name does not exists in commcell
        """
        if self.has_instance(instance_name):
            raise SDKException(
                'Instance', '102', 'Instance "{0}" already exists.'.format(
                    instance_name)
            )

        if not self._commcell_object.plans.has_plan(
                instance_options.get("plan_name")):
            raise SDKException(
                'Instance',
                '102',
                'Storage Policy: "{0}" does not exist in the Commcell'.format(
                    instance_options.get("plan_name"))
            )

        request_json = {
            "instanceProperties": {
                "cloudAppsInstance": {
                    "instanceType": instance_options.get("cloudinstancetype",""),
                    "rdsInstance": {
                    }
                },
                "instance": {
                    "applicationId": 134,
                    "clientId": int(self._client_object.client_id),
                    "clientName": instance_options.get("cloudaccount_name",""),
                    "instanceName": instance_name
                },
                "planEntity": {
                    "planName": instance_options.get("plan_name")
                }
            }
        }

        self._process_add_response(request_json)

    def add_pinecone_instance(self, instance_name, **instance_options):
        """Adds new Pinecone Instance to given Client
            Args:
                instance_name       (str)   --  instance_name
                instance_options    (dict)  --  dict of keyword arguments as follows:
                    Example:
                       instance_options = {
                            'plan_name': 'CS_Plan',
                            'account_name': 'PineconeAccountB',
                            'storage_integration_id': 'someid',
                            'staging_path': '/stage_path',
                            'staging_credential_name': 'staging_cred',
                            'content': ['<CloudDBEntity>...</CloudDBEntity>']
                        }

            Returns:
                object - instance of the Instance class

            Raises:
                SDKException:
                    if instance with same name already exists
                    if given plan name does not exist in commcell
        """
        if self.has_instance(instance_name):
            raise SDKException(
                'Instance', '102', 'Instance "{0}" already exists.'.format(
                    instance_name)
            )

        if instance_options.get("plan_name"):
            if not self._commcell_object.plans.has_plan(instance_options.get("plan_name")):
                raise SDKException(
                    'Instance',
                    '102',
                    'Plan: "{0}" does not exist in the Commcell'.format(
                        instance_options.get("plan_name"))
                )

        # Build custom properties JSON string
        custom_props = {}
        if instance_options.get("storage_integration_id"):
            custom_props["storageIntegrationId"] = instance_options.get("storage_integration_id")
        if instance_options.get("staging_path"):
            custom_props["stagingPath"] = instance_options.get("staging_path")
        if instance_options.get("staging_credential_name"):
            custom_props["stagingCredentialName"] = instance_options.get("staging_credential_name")
            staging_cred_obj = self._commcell_object.credentials.get(instance_options.get("staging_credential_name"))
            custom_props["stagingCredentialId"] = int(staging_cred_obj.credential_id)

        import json
        custom_props_json = json.dumps(custom_props) if custom_props else "{}"

        # Build the request JSON matching the API structure
        request_json = {
            "instanceName": instance_name,
            "instanceType": "PINECONE"
        }

        # Add plan if provided (resolve id from name)
        if instance_options.get("plan_name"):
            plan_obj = self._commcell_object.plans.get(instance_options.get("plan_name"))
            request_json["plan"] = {
                "id": int(plan_obj.plan_id),
                "name": instance_options.get("plan_name")
            }

        # Add account (resolve id from name if client exists)
        account_name = instance_options.get("account_name", instance_name)
        account = {"name": account_name}
        if self._commcell_object.clients.has_client(account_name):
            client_obj = self._commcell_object.clients.get(account_name)
            account["id"] = int(client_obj.client_id)
        request_json["account"] = account

        # Add content as a list of XML strings
        if instance_options.get("content"):
            request_json["content"] = instance_options.get("content")

        # Add custom properties if provided
        if custom_props:
            request_json["customProperties"] = {
                "nameValues": [
                    {
                        "name": "WorkloadInstanceCustomProperties",
                        "value": custom_props_json
                    }
                ]
            }

        flag, response = self._cvpysdk_object.make_request('POST', self._services['ADD_PINECONE_INSTANCE'], request_json)
        if flag:
            if response.json():
                response_data = response.json()

                # Handle V4 API successful response format: {'id': 24, 'name': 'instance_name'}
                if 'id' in response_data and 'name' in response_data:
                    # Successful creation - refresh and return instance
                    instance_name = response_data['name']
                    self.refresh()
                    return self.get(instance_name)
                # Handle legacy response wrapper format
                elif 'response' in response_data:
                    error_code = response_data['response']['errorCode']

                    if error_code != 0:
                        error_string = response_data['response']['errorString']
                        o_str = 'Failed to create instance\nError: "{0}"'.format(error_string)
                        raise SDKException('Instance', '102', o_str)
                    else:
                        # initialize the instances again
                        # so the instance object has all the instances
                        instance_name = response_data['response']['entity']['instanceName']
                        self.refresh()
                        return self.get(instance_name)
                # Handle error message format
                elif 'errorMessage' in response_data:
                    error_string = response_data['errorMessage']
                    error_code = response_data.get('errorCode', '')
                    o_str = 'Failed to create instance\nError: "{0}" (Code: {1})'.format(error_string, error_code)
                    raise SDKException('Instance', '102', o_str)
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def add_object_storage_s3_instance(
            self,
            instance_name,
            plan_name,
            credential_name,
            access_nodes=None,
            host_url='s3.amazonaws.com',
            use_iam_role=True,
            vendor_type=5,
            number_of_backup_streams=4,
            is_cloud_encryption_key_set=True,
            description=''
        ):
        """Add an Object Storage (Amazon S3) Cloud Apps instance.

        This is intended for environments where Object Storage accounts are modeled as Cloud Apps
        instances (visible under `GET Instance/CloudStorage`), and creation is done via `POST /Instance`.

        Unlike `add_cloud_storage_instance`, this method supports referencing an existing credential
        by name and specifying a `vendor_type` (e.g., Amazon S3 = 5, S3 Compatible = 56).

        Args:
            instance_name: Name of the object storage instance/account to create.
            plan_name: Plan name to associate.
            credential_name: Existing credential name configured on Commcell.
            access_nodes: Optional list of access node client names.
            host_url: S3 host URL.
            use_iam_role: Whether to use IAM Role auth.
            vendor_type: Vendor type integer (Amazon S3 typically 5).
            number_of_backup_streams: Number of backup streams.
            is_cloud_encryption_key_set: Whether cloud encryption key is set.
            description: Optional description.

        Returns:
            Instance: The created instance object.

        Raises:
            SDKException: For invalid inputs or API failures.

        #ai-gen-doc
        """
        if not isinstance(instance_name, str) or not instance_name.strip():
            raise SDKException('Instance', '101')
        if not isinstance(plan_name, str) or not plan_name.strip():
            raise SDKException('Plan', '101')
        if not isinstance(credential_name, str) or not credential_name.strip():
            raise SDKException('Credential', '101')

        instance_name = instance_name.strip()

        if self.has_instance(instance_name):
            raise SDKException('Instance', '102', f'Instance "{instance_name}" already exists.')

        if access_nodes is None:
            access_nodes = []
        if not isinstance(access_nodes, list):
            raise SDKException('Instance', '101')

        member_servers = []
        for node in access_nodes:
            if not isinstance(node, str) or not node.strip():
                raise SDKException('Instance', '101')
            member_servers.append({
                'client': {
                    'clientName': node.strip(),
                    '_type_': 3
                }
            })

        general_cloud_properties = {
            'memberServers': member_servers,
            'credentials': {
                'credentialName': credential_name.strip()
            }
        }
        # NOTE: Intentionally omit `numberOfBackupStreams` to keep streams as AUTO.
        # This makes the server pick the appropriate number of streams by default.

        request_json = {
            'instanceProperties': {
                'description': description or '',
                'instance': {
                    'clientName': self._client_object.client_name,
                    'instanceName': instance_name,
                    'appName': self._agent_object.agent_name,
                },
                'cloudAppsInstance': {
                    'instanceType': 5,
                    'vendorType': int(vendor_type),
                    'generalCloudProperties': general_cloud_properties,
                    'objectStorageInstance': {
                        'isCloudEncryptionKeySet': bool(is_cloud_encryption_key_set)
                    },
                    's3Instance': {
                        'hostURL': host_url,
                        'useIamRole': bool(use_iam_role)
                    }
                },
                'planEntity': {
                    'planName': plan_name.strip()
                }
            }
        }

        add_instance = self._commcell_object._services['ADD_INSTANCE']
        flag, response = self._commcell_object._cvpysdk_object.make_request(
            'POST', add_instance, request_json
        )

        if flag:
            response_data = response.json()
            if response_data and 'response' in response_data:
                response_obj = response_data['response']
                error_code = response_obj.get('errorCode', 0)
                if error_code != 0:
                    error_string = response_obj.get('errorString', '')
                    raise SDKException('Instance', '102', f'Error while creating instance\nError: "{error_string}"')

                created_name = response_obj.get('entity', {}).get('instanceName')
                if not created_name:
                    raise SDKException('Response', '102', 'Missing instance name in response')
                self.refresh()
                return self.get(created_name)
            raise SDKException('Response', '102')

        raise SDKException('Response', '101', self._update_response_(response.text))

    def add_clickhouse_instance(self, instance_name, plan_name, ch_client_credential_name, db_names):
        """Add a new ClickHouse Cloud Apps instance to the Commcell.

        Creates a ClickHouse instance using the V4 AI API.
        The caller provides plain database name strings which are internally
        wrapped into the CloudDBEntity XML format.

        Args:
            instance_name (str):                Name for the new ClickHouse instance.
            plan_name (str):                    Name of the plan to associate with the instance.
            ch_client_credential_name (str):    Name of the ClickHouse credential entity.
                                                Velocity workloads use the same entity for both
                                                credential and account. Its id and name are used
                                                as the "credential" and "account" fields in the
                                                API payload.
            db_names (list):                    List of ClickHouse database name strings to
                                                back up, e.g. ["my_db", "another_db"].

        Returns:
            Instance: The newly created ClickHouse instance object.

        Raises:
            SDKException: If the plan or credential does not exist, if instance
                          creation fails, or the server returns an error.
        """
        from .subclients.cloudapps.clickhouse_subclient import ClickHouseSubclient

        if not self._commcell_object.plans.has_plan(plan_name):
            raise SDKException(
                'Instance', '102',
                'Plan "{0}" does not exist in the Commcell'.format(plan_name)
            )

        if not self._commcell_object.credentials.has_credential(ch_client_credential_name):
            raise SDKException(
                'Instance', '102',
                'Credential "{0}" does not exist in the Commcell'.format(ch_client_credential_name)
            )

        plan = self._commcell_object.plans.get(plan_name)
        credential = self._commcell_object.credentials.get(ch_client_credential_name)

        content = [ClickHouseSubclient._build_content_xml(db_names)]

        request_json = {
            "instanceName": instance_name,
            "instanceType": "CLICKHOUSE",
            "plan": {
                "id": int(plan.plan_id),
                "name": plan_name
            },
            "account": {
                "name": ch_client_credential_name
            },
            "content": content,
            "credential": {
                "id": int(credential.credential_id),
                "name": ch_client_credential_name
            },
            "useResourcePoolInfo": True
        }

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_CLICKHOUSE_INSTANCE'], request_json
        )

        if flag:
            if response.json():
                response_data = response.json()
                if 'id' in response_data and 'name' in response_data:
                    self.refresh()
                    return self.get(response_data['name'])
                elif 'errorMessage' in response_data:
                    raise SDKException(
                        'Instance', '102',
                        'Failed to create ClickHouse instance\nError: "{0}"'.format(
                            response_data['errorMessage']
                        )
                    )
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))



    def create_azure_storage_discovery_grp(
            self,
            grp_name,
            plan_name,
            access_nodes=None,
            region=None,
            extra_cloudapps_instance=None,
            target_instance_type=6
        ):
        """Create an Azure storage Discovery GRP (Group) instance.

        Step 1 of the GRP-based Azure storage instance creation workflow.

        Args:
            grp_name: Name for the discovery GRP instance.
            plan_name: Plan name to associate.
            access_nodes: Optional list of access node client names.
            region: Optional dict for hosted infrastructure mode with keys:
                    - id (int): Region ID (e.g. 8)
                    - name (str): Region internal name (e.g. 'eastus2')
                    - displayName (str): Region display name (e.g. '(US) East US 2')
                    When provided, hosted infra is used instead of access nodes.
            extra_cloudapps_instance: Optional dictionary merged into cloudAppsInstance.
                    Elastic Compute settings are not supported with hosted infrastructure.
            target_instance_type: Azure storage workload type (6=Blob, 21=Data Lake,
                55=Files). Defaults to 6 for backward compatibility.

        Returns:
            int: The created GRP instance ID.

        Raises:
            SDKException: For invalid inputs or API failures.
        """
        if not isinstance(grp_name, str) or not grp_name.strip():
            raise SDKException('Instance', '101')
        if not isinstance(plan_name, str) or not plan_name.strip():
            raise SDKException('Plan', '101')
        if target_instance_type not in (6, 21, 55):
            raise SDKException(
                'Instance', '101',
                'target_instance_type must be 6 (Azure Blob), 21 (Azure Data Lake), or 55 (Azure Files)'
            )
        if extra_cloudapps_instance is not None and not isinstance(extra_cloudapps_instance, dict):
            raise SDKException(
                'Instance',
                '101',
                'extra_cloudapps_instance must be a dictionary'
            )
        if region and extra_cloudapps_instance and 'elasticCompute' in extra_cloudapps_instance:
            raise SDKException(
                'Instance',
                '101',
                'Elastic Compute is not supported with hosted infrastructure'
            )

        grp_name = grp_name.strip()

        if access_nodes is None:
            access_nodes = []

        member_servers = []
        elastic_compute_requested = bool(
            extra_cloudapps_instance and 'elasticCompute' in extra_cloudapps_instance
        )
        for node in access_nodes:
            if isinstance(node, str) and node.strip():
                node_name = node.strip()
                if self._commcell_object.client_groups.has_clientgroup(node_name):
                    if elastic_compute_requested:
                        raise SDKException(
                            'Instance',
                            '101',
                            'Elastic Compute does not support client groups as access nodes'
                        )
                    member_servers.append({
                        'client': {
                            'clientGroupName': node_name,
                            '_type_': 28
                        }
                    })
                else:
                    client_info = {
                        'clientName': node_name,
                        '_type_': 3
                    }
                    if elastic_compute_requested:
                        client_id = self._commcell_object.clients.get(node_name).client_id
                        if not client_id:
                            raise SDKException(
                                'Instance',
                                '101',
                                f'Could not resolve a client ID for Elastic Compute access node "{node_name}"'
                            )
                        client_info['clientId'] = int(client_id)
                    member_servers.append({
                        'client': client_info
                    })

        plan_id = None
        if self._commcell_object.plans.has_plan(plan_name.strip()):
            plan_obj = self._commcell_object.plans.get(plan_name.strip())
            plan_id = int(plan_obj.plan_id)

        plan_entity = {'planId': plan_id} if plan_id else {}

        use_hosted_infra = bool(region)

        # Build discovery rules
        discovery_rule = {
            'matchCriteria': 1,
            'discoveryTargetType': {
                'targetInstanceType': int(target_instance_type),
                'targetAppType': 134
            }
        }

        object_storage_instance = {}

        if use_hosted_infra:
            # Hosted infra: add region to discovery rule and regionInfo to objectStorageInstance
            discovery_rule['region'] = {
                'id': region.get('id'),
                'name': region.get('name'),
                'displayName': region.get('displayName'),
                'regionType': 'AZURE',
                'associatedRegionBasedPlans': 0,
                'selected': True,
                'regionId': region.get('id'),
                'regionName': region.get('name')
            }
            object_storage_instance = {
                'regionInfo': {
                    'regionId': region.get('id'),
                    'regionName': region.get('name'),
                    'displayName': region.get('displayName')
                }
            }
            # No access nodes for hosted infra
            member_servers = []

        request_json = {
            'instanceProperties': {
                'instance': {
                    'clientName': self._client_object.client_name,
                    'clientId': int(self._client_object.client_id),
                    'instanceName': grp_name,
                    'instanceId': -1,
                    'applicationId': 134,
                    '_type_': 5,
                },
                'cloudAppsInstance': {
                    'instanceType': 45,
                    'azureResourceDiscoveryInstance': {
                        'crdInstanceType': {
                            'discoveryTarget': {
                                'targetInstanceType': int(target_instance_type),
                                'targetAppType': 134
                            }
                        },
                        'discoveryRules': {
                            'rules': [discovery_rule]
                        }
                    },
                    'generalCloudProperties': {
                        'memberServers': member_servers
                    },
                    'objectStorageInstance': object_storage_instance
                },
                'planEntity': plan_entity
            },
            'useResourcePoolInfo': False
        }
        if extra_cloudapps_instance:
            request_json['instanceProperties']['cloudAppsInstance'].update(
                extra_cloudapps_instance
            )

        add_instance = self._commcell_object._services['ADD_INSTANCE']
        flag, response = self._commcell_object._cvpysdk_object.make_request(
            'POST', add_instance, request_json
        )

        if flag:
            response_data = response.json()
            if response_data and 'response' in response_data:
                response_obj = response_data['response']
                error_code = response_obj.get('errorCode', 0)
                if error_code != 0:
                    error_string = response_obj.get('errorString', '')
                    raise SDKException('Instance', '102',
                                       f'Error creating GRP\nError: "{error_string}"')
                instance_id = response_obj.get('entity', {}).get('instanceId')
                if not instance_id:
                    raise SDKException('Response', '102', 'Missing instanceId in GRP creation response')
                self.refresh()
                return int(instance_id)
            # Handle top-level response format (entity at root level)
            if response_data and 'entity' in response_data:
                instance_id = response_data['entity'].get('instanceId')
                if instance_id:
                    self.refresh()
                    return int(instance_id)
            raise SDKException('Response', '102')

        raise SDKException('Response', '101', self._update_response_(response.text))

    def create_azure_blob_discovery_grp(
            self,
            grp_name,
            plan_name,
            access_nodes=None,
            region=None
        ):
        """Create an Azure Blob discovery group using the legacy method name."""
        return self.create_azure_storage_discovery_grp(
            grp_name=grp_name,
            plan_name=plan_name,
            access_nodes=access_nodes,
            region=region,
            target_instance_type=6,
        )

    def add_hubspot_instance(self, instance_name, plan_name, hubspot_account_name, module_names):
        """Add a new HubSpot Cloud Apps instance to the Commcell.

        Creates a HubSpot instance using the V4 SAAS API.
        The caller provides plain module name strings (e.g. ["CRM", "Marketing"]) which are
        internally wrapped into the CloudDBEntity XML format required by the API.

        Args:
            instance_name (str):            Name for the new HubSpot instance.
            plan_name (str):                Name of the plan to associate with the instance.
            hubspot_account_name (str):     Name of the HubSpot account/credential entity.
                                            Velocity workloads use the same entity for both
                                            credential and account.
            module_names (list):            List of HubSpot module name strings to back up,
                                            e.g. ["CRM", "Marketing", "Sales"].

        Returns:
            Instance: The newly created HubSpot instance object.

        Raises:
            SDKException: If the plan or credential does not exist, if instance
                          creation fails, or the server returns an error.

        #ai-gen-doc
        """
        from .subclients.cloudapps.hubspot_subclient import HubSpotSubclient

        if not self._commcell_object.plans.has_plan(plan_name):
            raise SDKException(
                'Instance', '102',
                'Plan "{0}" does not exist in the Commcell'.format(plan_name)
            )

        if not self._commcell_object.credentials.has_credential(hubspot_account_name):
            raise SDKException(
                'Instance', '102',
                'Credential "{0}" does not exist in the Commcell'.format(hubspot_account_name)
            )

        plan = self._commcell_object.plans.get(plan_name)
        credential = self._commcell_object.credentials.get(hubspot_account_name)

        content = [HubSpotSubclient._build_content_xml(module_names)]

        request_json = {
            "instanceName": instance_name,
            "instanceType": "HUBSPOT",
            "plan": {
                "id": int(plan.plan_id),
                "name": plan_name
            },
            "account": {
                "name": hubspot_account_name
            },
            "content": content,
            "credential": {
                "id": int(credential.credential_id),
                "name": hubspot_account_name
            },
            "useResourcePoolInfo": True
        }

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_HUBSPOT_INSTANCE'], request_json
        )

        if flag:
            if response.json():
                response_data = response.json()
                if 'id' in response_data and 'name' in response_data:
                    self.refresh()
                    return self.get(response_data['name'])
                elif 'errorMessage' in response_data:
                    raise SDKException(
                        'Instance', '102',
                        'Failed to create HubSpot instance\nError: "{0}"'.format(
                            response_data['errorMessage']
                        )
                    )
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def add_aws_bedrock_instance(
            self,
            instance_name,
            plan_name,
            credential_name,
            content,
            account_name=None
    ):
        """Add a new AWS Bedrock Cloud Apps instance to the Commcell.

        Creates an AWS Bedrock instance using the V4 AI API.

        Args:
            instance_name (str): Name for the new AWS Bedrock instance.
            plan_name (str): Name of the plan to associate with the instance.
            credential_name (str): Name of the credential entity to use.
            content (list): List of CloudDBEntity XML strings representing selected content.
            account_name (str): Optional account name. Defaults to instance_name when not provided.

        Returns:
            Instance: The newly created AWS Bedrock instance object.

        Raises:
            SDKException: If plan/credential validation fails or instance creation fails.

        #ai-gen-doc
        """
        if not self._commcell_object.plans.has_plan(plan_name):
            raise SDKException(
                'Instance', '102',
                'Plan "{0}" does not exist in the Commcell'.format(plan_name)
            )

        if not self._commcell_object.credentials.has_credential(credential_name):
            raise SDKException(
                'Instance', '102',
                'Credential "{0}" does not exist in the Commcell'.format(credential_name)
            )

        if not isinstance(content, list) or not content:
            raise SDKException('Instance', '101', 'content should be a non-empty list')

        plan = self._commcell_object.plans.get(plan_name)
        credential = self._commcell_object.credentials.get(credential_name)

        request_json = {
            "instanceName": instance_name,
            "instanceType": "AWSBEDROCK",
            "plan": {
                "id": int(plan.plan_id),
                "name": plan_name
            },
            "account": {
                "name": account_name or instance_name
            },
            "content": content,
            "credential": {
                "id": int(credential.credential_id),
                "name": credential_name
            },
            "useResourcePoolInfo": True
        }

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_AWS_BEDROCK_INSTANCE'], request_json
        )
        if flag:
            if response.json():
                response_data = response.json()
                if 'id' in response_data and 'name' in response_data:
                    created_name = response_data.get('name') or instance_name
                    created_id = int(response_data.get('id'))

                    # V4 create can return before instance listing is fully consistent.
                    # Retry refresh/get briefly instead of failing immediately.
                    for _ in range(18):
                        self.refresh()
                        try:
                            return self.get(created_name)
                        except SDKException:
                            try:
                                return self.get(created_id)
                            except SDKException:
                                pass
                            try:
                                return self.get(instance_name)
                            except SDKException:
                                time.sleep(5)

                    raise SDKException(
                        'Instance', '102',
                        'AWS Bedrock instance creation acknowledged but instance was not visible '
                        'after retry window. Requested name: "{0}", response name: "{1}"'.format(
                            instance_name, created_name
                        )
                    )
                elif 'errorMessage' in response_data:
                    raise SDKException(
                        'Instance', '102',
                        'Failed to create AWS Bedrock instance\nError: "{0}"'.format(
                            response_data['errorMessage']
                        )
                    )
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def add_azure_foundry_instance(
            self,
            instance_name,
            plan_name,
            credential_name,
            content,
            account_name=None
    ):
        """Add a new Azure Foundry Cloud Apps instance to the Commcell.

        Creates an Azure Foundry instance using the V4 AI API.

        Args:
            instance_name (str): Name for the new Azure Foundry instance.
            plan_name (str): Name of the plan to associate with the instance.
            credential_name (str): Name of the credential entity to use.
            content (list): List of CloudDBEntity XML strings representing selected content.
            account_name (str): Optional account name. Defaults to instance_name when not provided.

        Returns:
            Instance: The newly created Azure Foundry instance object.

        Raises:
            SDKException: If plan/credential validation fails or instance creation fails.

        #ai-gen-doc
        """
        if not self._commcell_object.plans.has_plan(plan_name):
            raise SDKException(
                'Instance', '102',
                'Plan "{0}" does not exist in the Commcell'.format(plan_name)
            )

        if not self._commcell_object.credentials.has_credential(credential_name):
            raise SDKException(
                'Instance', '102',
                'Credential "{0}" does not exist in the Commcell'.format(credential_name)
            )

        if not isinstance(content, list) or not content:
            raise SDKException('Instance', '101', 'content should be a non-empty list')

        plan = self._commcell_object.plans.get(plan_name)
        credential = self._commcell_object.credentials.get(credential_name)

        request_json = {
            "instanceName": instance_name,
            "instanceType": "AZUREFOUNDRY",
            "plan": {
                "id": int(plan.plan_id),
                "name": plan_name
            },
            "account": {
                "name": account_name or instance_name
            },
            "content": content,
            "credential": {
                "id": int(credential.credential_id),
                "name": credential_name
            },
            "useResourcePoolInfo": True
        }

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_AZURE_FOUNDRY_INSTANCE'], request_json
        )
        if flag:
            if response.json():
                response_data = response.json()
                if 'id' in response_data and 'name' in response_data:
                    created_name = response_data.get('name') or instance_name
                    created_id = int(response_data.get('id'))

                    # V4 create can return before instance listing is fully consistent.
                    # Retry refresh/get briefly instead of failing immediately.
                    for _ in range(18):
                        self.refresh()
                        try:
                            return self.get(created_name)
                        except SDKException:
                            try:
                                return self.get(created_id)
                            except SDKException:
                                pass
                            try:
                                return self.get(instance_name)
                            except SDKException:
                                time.sleep(5)

                    raise SDKException(
                        'Instance', '102',
                        'Azure Foundry instance creation acknowledged but instance was not visible '
                        'after retry window. Requested name: "{0}", response name: "{1}"'.format(
                            instance_name, created_name
                        )
                    )
                elif 'errorMessage' in response_data:
                    raise SDKException(
                        'Instance', '102',
                        'Failed to create Azure Foundry instance\nError: "{0}"'.format(
                            response_data['errorMessage']
                        )
                    )
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def add_servicenow_instance(self, instance_name, plan_name, sn_credential_name, table_names=None):
        """Add a new ServiceNow Cloud Apps instance to the Commcell.

        Creates a ServiceNow instance using the V4 SAAS API.
        The caller optionally provides plain table name strings (e.g. ["incident", "change_request"])
        which are internally wrapped into the CloudDBEntity XML format required by the API.
        When table_names is None or empty, all tables are selected (default behaviour).

        Args:
            instance_name (str):        Name for the new ServiceNow instance.
            plan_name (str):            Name of the plan to associate with the instance.
            sn_credential_name (str):   Name of the ServiceNow credential entity.
                                        Velocity workloads use the same entity for both
                                        credential and account.
            table_names (list):         Optional list of ServiceNow table name strings to
                                        back up, e.g. ["incident", "change_request"].
                                        Pass None or an empty list to back up all tables.

        Returns:
            Instance: The newly created ServiceNow instance object.

        Raises:
            SDKException: If the plan or credential does not exist, if instance
                          creation fails, or the server returns an error.

        #ai-gen-doc
        """
        from .subclients.cloudapps.servicenow_subclient import ServiceNowSubclient

        if not self._commcell_object.plans.has_plan(plan_name):
            raise SDKException(
                'Instance', '102',
                'Plan "{0}" does not exist in the Commcell'.format(plan_name)
            )

        if not self._commcell_object.credentials.has_credential(sn_credential_name):
            raise SDKException(
                'Instance', '102',
                'Credential "{0}" does not exist in the Commcell'.format(sn_credential_name)
            )

        plan = self._commcell_object.plans.get(plan_name)
        credential = self._commcell_object.credentials.get(sn_credential_name)

        if table_names:
            content = [ServiceNowSubclient._build_content_xml(table_names)]
        else:
            content = ["<CloudDBEntity></CloudDBEntity>"]

        request_json = {
            "instanceName": instance_name,
            "instanceType": "SERVICENOW",
            "plan": {
                "id": int(plan.plan_id),
                "name": plan_name
            },
            "account": {
                "name": sn_credential_name
            },
            "content": content,
            "credential": {
                "id": int(credential.credential_id),
                "name": sn_credential_name
            },
            "useResourcePoolInfo": True
        }

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_SERVICENOW_INSTANCE'], request_json
        )

        if flag:
            if response.json():
                response_data = response.json()
                if 'id' in response_data and 'name' in response_data:
                    self.refresh()
                    return self.get(response_data['name'])
                elif 'errorMessage' in response_data:
                    raise SDKException(
                        'Instance', '102',
                        'Failed to create ServiceNow instance\nError: "{0}"'.format(
                            response_data['errorMessage']
                        )
                    )
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def add_snowflake_instance(self, instance_name, plan_name, sf_client_credential_name, db_names):
        """Add a new Snowflake Cloud Apps instance to the Commcell.

        Creates a Snowflake instance using the V4 AI API.
        The caller provides plain database name strings which are internally
        wrapped into the CloudDBEntity XML format.

        Args:
            instance_name (str):               Name for the new Snowflake instance.
            plan_name (str):                   Name of the plan to associate with the instance.
            sf_client_credential_name (str):   Name of the Snowflake client_credential entity.
                                               Velocity workloads use the same entity for both credential and client.
                                               It's id and name are used as the "account" field in the API payload
                                               (ref : fetching entity details from servers page in CC)

            db_names (list):                   List of Snowflake database name strings to
                                               back up, e.g. ["MY_DB", "ANOTHER_DB"].

        Returns:
            Instance: The newly created Snowflake instance object.

        Raises:
            SDKException: If the plan or credential does not exist, if instance
                          creation fails, or the server returns an error.
        """
        from .subclients.cloudapps.snowflake_subclient import SnowflakeSubclient

        if not self._commcell_object.plans.has_plan(plan_name):
            raise SDKException(
                'Instance', '102',
                'Plan "{0}" does not exist in the Commcell'.format(plan_name)
            )

        if not self._commcell_object.credentials.has_credential(sf_client_credential_name):
            raise SDKException(
                'Instance', '102',
                'Credential "{0}" does not exist in the Commcell'.format(sf_client_credential_name)
            )

        plan = self._commcell_object.plans.get(plan_name)
        sf_client_cred = self._commcell_object.clients.get(sf_client_credential_name)

        content = SnowflakeSubclient._build_content_xml(db_names)

        request_json = {
            "instanceName": instance_name,
            "instanceType": "SNOWFLAKE",
            "plan": {
                "id": int(plan.plan_id),
                "name": plan_name
            },
            "account": {
                "id": int(sf_client_cred.client_id),
                "name": sf_client_credential_name
            },
            "content": [content]
        }

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_SNOWFLAKE_INSTANCE'], request_json
        )

        if flag:
            if response.json():
                response_data = response.json()
                if 'id' in response_data and 'name' in response_data:
                    self.refresh()
                    return self.get(response_data['name'])
                elif 'errorMessage' in response_data:
                    raise SDKException(
                        'Instance', '102',
                        'Failed to create Snowflake instance\nError: "{0}"'.format(
                            response_data['errorMessage']
                        )
                    )
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def add_gcp_memorystore_instance(
        self,
        instance_name,
        plan_name,
        gcp_sa_credential_name,
        content_paths,
        region,
        project_id,
        project_name='',
        project_number='',
        engine_type='redis',
    ):
        """Add a new GCP Memorystore Cloud Apps instance to the Commcell.

        Creates a GCP Memorystore instance using the V4 AI API.  The caller provides
        plain GCP instance name strings (e.g. "my-redis-instance") which are internally
        wrapped into the CloudDBEntity XML format.

        The full Commvault instance name is constructed as ``"{instance_name} ({region})"``
        to match the format used by the Command Center onboarding wizard.

        Args:
            instance_name (str):            Base connection name (without region suffix).
                                            The final instance name will be
                                            ``"{instance_name} ({region})"``.
            plan_name (str):                Name of the plan to associate with the instance.
            gcp_sa_credential_name (str):   Name of the GCP service account credential stored
                                            in Commvault Credentials.
            content_paths (list):           List of GCP Memorystore instance short names to
                                            back up, e.g. ["my-redis-instance"].
            region (str):                   GCP region, e.g. "us-central1".  Appended to the
                                            instance name in the format ``"NAME (REGION)"``.
            project_id (str):               GCP project ID, e.g. "dbteam-memorystore-support".
            project_name (str):             GCP project display name (optional).
            project_number (str):           GCP project number (optional).
            engine_type (str):              Engine type string, default "redis".

        Returns:
            Instance: The newly created GCP Memorystore instance object.

        Raises:
            SDKException: If the plan or credential does not exist, if instance
                          creation fails, or the server returns an error.
        """
        from .subclients.cloudapps.gcp_memorystore_subclient import GcpMemorystoreSubclient

        if not self._commcell_object.plans.has_plan(plan_name):
            raise SDKException(
                'Instance', '102',
                'Plan "{0}" does not exist in the Commcell'.format(plan_name)
            )

        if not self._commcell_object.credentials.has_credential(gcp_sa_credential_name):
            raise SDKException(
                'Instance', '102',
                'Credential "{0}" does not exist in the Commcell'.format(gcp_sa_credential_name)
            )

        plan = self._commcell_object.plans.get(plan_name)
        cred_obj = self._commcell_object.credentials.get(gcp_sa_credential_name)

        # Full instance name includes the region suffix as set by the UI wizard
        full_instance_name = '{0} ({1})'.format(instance_name, region)

        content = [
            GcpMemorystoreSubclient._build_instance_content_item(inst)
            for inst in (content_paths or [])
        ]

        custom_props = {
            'engine_type': engine_type,
            'project_id': project_id,
        }
        if project_name:
            custom_props['project_name'] = project_name
        if project_number:
            custom_props['project_number'] = str(project_number)

        region_obj = {'name': region}
        try:
            if self._commcell_object.regions.has_region(region):
                region_obj['id'] = int(self._commcell_object.regions.get(region).region_id)
        except Exception:
            # Region id is optional for this payload; keep name-only fallback.
            pass

        request_json = {
            'instanceName': full_instance_name,
            'instanceType': 'GCP_MEMORYSTORE',
            'plan': {
                'id': int(plan.plan_id),
                'name': plan_name,
            },
            'account': {
                'name': full_instance_name,
            },
            'credential': {
                'id': int(cred_obj.credential_id),
                'name': full_instance_name,
            },
            'customProperties': {
                'nameValues': [
                    {
                        'name': 'WorkloadInstanceCustomProperties',
                        'value': json.dumps(custom_props),
                    }
                ]
            },
            'useResourcePoolInfo': True,
            'region': region_obj,
        }

        if content:
            request_json['content'] = content

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_GCP_MEMORYSTORE_INSTANCE'], request_json
        )

        if flag:
            if response.json():
                response_data = response.json()
                if 'id' in response_data and 'name' in response_data:
                    # GCP Memorystore instances are created as NEW pseudoclients in Commvault,
                    # not as sub-instances under the access-node agent used for the API call.
                    # self.refresh() only refreshes the access-node agent's instance list and
                    # will never see the newly created pseudoclient. Instead, poll the commcell
                    # clients list until the new pseudoclient appears, then return its instance.
                    created_client_name = full_instance_name  # "Name (region)"
                    commcell = self._commcell_object
                    self.log.info("ATTEMPTING TO FIND NEW PSEUDOCLIENT: {0}".format(created_client_name))

                    for attempt in range(12):  # up to 60 seconds
                        try:
                            commcell.clients.refresh()
                            if commcell.clients.has_client(created_client_name):
                                new_client = commcell.clients.get(created_client_name)
                                new_agent = new_client.agents.get('cloud apps')
                                new_agent.instances.refresh()
                                instance_keys = list(new_agent.instances.all_instances.keys())
                                self.log.info("Found new pseudoclient with {0} instances: {1}".format(len(instance_keys), instance_keys))
                                self.log.info(instance_keys[0])
                                if instance_keys:
                                    return new_agent.instances.get(instance_keys[0])
                        except SDKException:
                            pass
                        except Exception:
                            pass

                        if attempt < 11:
                            self.log.info("Sleeping")
                            time.sleep(5)

                    raise SDKException(
                        'Instance', '102',
                        'GCP Memorystore instance "{0}" was created (API returned id={1}) but '
                        'the pseudoclient did not appear in commcell clients after 60s.'.format(
                            created_client_name, response_data.get('id')
                        )
                    )
                elif 'errorMessage' in response_data:
                    raise SDKException(
                        'Instance', '102',
                        'Failed to create GCP Memorystore instance\nError: "{0}"'.format(
                            response_data['errorMessage']
                        )
                    )
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def add_klaviyo_instance(self, instance_name, plan_name, credential_name, content, **kwargs):
        """Add a new Klaviyo Cloud Apps instance to the Commcell.

        Creates a Klaviyo instance using the V4 SAAS API.
        The caller provides plain content name strings which are internally
        wrapped into the CloudDBEntity XML format.

        Args:
            instance_name (str):    Name for the new Klaviyo instance.
            plan_name (str):        Name of the plan to associate with the instance.
            credential_name (str):  Name of the credential entity.
                                    Its name identifies the Klaviyo account and its
                                    CommCell credential ID is used for authentication.
            content (list):         List of Klaviyo content name strings to back up,
                                    e.g. ["campaigns", "lists"].
            **kwargs:               Additional workload-specific parameters.

        Returns:
            Instance: The newly created Klaviyo instance object.

        Raises:
            SDKException: If the plan or credential does not exist, if instance
                          creation fails, or the server returns an error.

        Example:
            >>> instance = commcell.instances.add_klaviyo_instance(
            ...     instance_name="klaviyo_29june_3",
            ...     plan_name="DataVaultPlan",
            ...     credential_name="klaviyo_29june_3",
            ...     content=["campaigns", "lists"]
            ... )

        #ai-gen-doc
        """
        from .subclients.cloudapps.klaviyo_subclient import KlaviyoSubclient

        if not self._commcell_object.plans.has_plan(plan_name):
            raise SDKException(
                'Instance', '102',
                'Plan "{0}" does not exist in the Commcell'.format(plan_name)
            )

        if not self._commcell_object.credentials.has_credential(credential_name):
            raise SDKException(
                'Instance', '102',
                'Credential "{0}" does not exist in the Commcell'.format(credential_name)
            )

        plan = self._commcell_object.plans.get(plan_name)
        credential = self._commcell_object.credentials.get(credential_name)

        content_xml = KlaviyoSubclient._build_content_xml(content)

        request_json = {
            "instanceName": instance_name,
            "instanceType": "KLAVIYO",
            "plan": {
                "id": int(plan.plan_id),
                "name": plan_name
            },
            "account": {
                "name": credential_name
            },
            "content": [content_xml],
            "useResourcePoolInfo": True
        }

        request_json['credential'] = {
            "id": int(credential.credential_id),
            "name": credential_name
        }

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_KLAVIYO_INSTANCE'], request_json
        )

        if flag:
            if response.json():
                response_data = response.json()
                if 'id' in response_data and 'name' in response_data:
                    self.refresh()
                    return self.get(response_data['name'])
                elif 'errorMessage' in response_data:
                    raise SDKException(
                        'Instance', '102',
                        'Failed to create Klaviyo instance\nError: "{0}"'.format(
                            response_data['errorMessage']
                        )
                    )
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def add_mailchimp_instance(
            self,
            instance_name: str,
            plan_name: str,
            credential_name: str,
            content=None,
            **kwargs
    ):
        """Add a new Mailchimp Cloud Apps instance to the Commcell.

        Args:
            instance_name: Name for the new Mailchimp instance.
            plan_name: Name of the plan to associate with the instance.
            credential_name: Name of the Mailchimp SaaS credential.
            content: Mailchimp content category names to back up. When omitted,
                all supported categories are selected.
            **kwargs: Additional workload-specific parameters.

        Returns:
            Instance: The newly created Mailchimp instance object.

        Raises:
            SDKException: If the plan or credential does not exist, if instance
                creation fails, or the server returns an error.

        Example:
            >>> instance = commcell.instances.add_mailchimp_instance(
            ...     instance_name="mailchimp_account",
            ...     plan_name="DataVaultPlan",
            ...     credential_name="mailchimp_account",
            ...     content=["Templates", "Audiences", "Campaigns"]
            ... )

        #ai-gen-doc
        """
        from .subclients.cloudapps.mailchimp_subclient import MailchimpSubclient

        if self.has_instance(instance_name):
            raise SDKException(
                'Instance', '102', 'Instance "{0}" already exists.'.format(instance_name)
            )

        if not self._commcell_object.plans.has_plan(plan_name):
            raise SDKException(
                'Instance', '102',
                'Plan "{0}" does not exist in the Commcell'.format(plan_name)
            )

        if not self._commcell_object.credentials.has_credential(credential_name):
            raise SDKException(
                'Instance', '102',
                'Credential "{0}" does not exist in the Commcell'.format(credential_name)
            )

        plan = self._commcell_object.plans.get(plan_name)
        credential = self._commcell_object.credentials.get(credential_name)
        content_xml = MailchimpSubclient._build_content_xml(content)

        request_json = {
            "instanceName": instance_name,
            "instanceType": "MAILCHIMP",
            "plan": {
                "id": int(plan.plan_id),
                "name": plan_name
            },
            "account": {
                "name": credential_name
            },
            "content": [content_xml],
            "credential": {
                "id": int(credential.credential_id),
                "name": credential_name
            },
            "useResourcePoolInfo": True
        }

        if kwargs:
            overridden_fields = sorted(set(kwargs).intersection(request_json))
            if overridden_fields:
                raise SDKException(
                    'Instance', '101',
                    'Mailchimp instance fields cannot be overridden: {0}'.format(
                        ', '.join(overridden_fields)
                    )
                )
            request_json.update(kwargs)

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_MAILCHIMP_INSTANCE'], request_json
        )
        if flag:
            if response.json():
                response_data = response.json()
                if 'id' in response_data and 'name' in response_data:
                    self.refresh()
                    return self.get(response_data['name'])
                if 'errorMessage' in response_data:
                    raise SDKException(
                        'Instance', '102',
                        'Failed to create Mailchimp instance\nError: "{0}"'.format(
                            response_data['errorMessage']
                        )
                    )
                raise SDKException('Response', '102')
            raise SDKException('Response', '102')

        raise SDKException('Response', '101', self._update_response_(response.text))

    def add_azure_redis_instance(
            self,
            instance_name,
            plan_name,
            credential_name,
            content_paths,
            subscription_id=None,
            region=None):
        """Add a new Azure Redis Cloud Apps instance to the Commcell.

        Creates an Azure Redis instance using the V4 AI API.  The caller provides
        plain Azure resource group name strings (e.g. "ymidha-redis") which are internally
        wrapped into the CloudDBEntity XML format.

        Args:
            instance_name (str):        Name for the new Azure Redis instance.
                                        Also used as the Commvault connection entity name.
            plan_name (str):            Name of the plan to associate with the instance.
            credential_name (str):      Name of the Azure credential stored in Commvault
                                        Credentials. Used for Azure API authentication.
            content_paths (list):       List of Azure resource group name strings to back up,
                                        e.g. ["ymidha-redis"].
            subscription_id (str):      Azure subscription ID used to discover Redis resources.
            region (str):               Canonical Azure region name, e.g. "centralindia".

        Returns:
            Instance: The newly created Azure Redis instance object.

        Raises:
            SDKException: If the plan or credential does not exist, if instance
                          creation fails, or the server returns an error.
        """
        from .subclients.cloudapps.azure_redis_subclient import AzureRedisSubclient

        subscription_id = str(subscription_id).strip() if subscription_id is not None else ''
        region = str(region).strip() if region is not None else ''

        if not subscription_id:
            raise SDKException('Instance', '102', 'Azure Redis subscription_id is required')

        if not region:
            raise SDKException('Instance', '102', 'Azure Redis region is required')

        if not self._commcell_object.plans.has_plan(plan_name):
            raise SDKException(
                'Instance', '102',
                'Plan "{0}" does not exist in the Commcell'.format(plan_name)
            )

        if not self._commcell_object.credentials.has_credential(credential_name):
            raise SDKException(
                'Instance', '102',
                'Credential "{0}" does not exist in the Commcell'.format(credential_name)
            )

        plan = self._commcell_object.plans.get(plan_name)
        cred_obj = self._commcell_object.credentials.get(credential_name)

        content = [
            AzureRedisSubclient._build_content_item(resource_group)['path']
            for resource_group in (content_paths or [])
        ]

        request_json = {
            "instanceName": instance_name,
            "instanceType": "AZUREREDIS",
            "plan": {
                "id": int(plan.plan_id),
                "name": plan_name
            },
            "account": {
                "name": instance_name
            },
            "credential": {
                "id": int(cred_obj.credential_id),
                "name": credential_name
            },
            "useResourcePoolInfo": True
        }

        if content:
            request_json["content"] = content

        request_json["customProperties"] = {
            "nameValues": [
                {
                    "name": "WorkloadInstanceCustomProperties",
                    "value": json.dumps({"subscriptionId": subscription_id})
                }
            ]
        }

        region_obj = {"name": region}
        try:
            if self._commcell_object.regions.has_region(region):
                region_obj["id"] = int(self._commcell_object.regions.get(region).region_id)
        except Exception:
            pass

        request_json["region"] = region_obj

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_AZURE_REDIS_INSTANCE'], request_json
        )

        if flag:
            if response.json():
                response_data = response.json()
                if 'id' in response_data and 'name' in response_data:
                    # Azure Redis instances are created as NEW pseudoclients in Commvault,
                    # not as sub-instances under the access-node agent used for the API call.
                    # self.refresh() only refreshes the access-node agent's instance list and
                    # will never see the newly created pseudoclient. Instead, poll the commcell
                    # clients list until the new pseudoclient appears, then return its instance.
                    
                    created_client_name = instance_name
                    commcell = self._commcell_object
                    
                    for attempt in range(12):  # up to 60 seconds
                        try:
                            commcell.clients.refresh()
                            if commcell.clients.has_client(created_client_name):
                                new_client = commcell.clients.get(created_client_name)
                                new_agent = new_client.agents.get('cloud apps')
                                new_agent.instances.refresh()
                                instance_keys = list(new_agent.instances.all_instances.keys())
                                if instance_keys:
                                    return new_agent.instances.get(instance_keys[0])
                        except SDKException:
                            pass
                        except Exception:
                            pass
                        
                        if attempt < 11:
                            time.sleep(5)
                    
                    raise SDKException(
                        'Instance', '102',
                        'Azure Redis instance "{0}" was created (API returned id={1}) but '
                        'the pseudoclient did not appear in commcell clients after 60s.'.format(
                            created_client_name, response_data.get('id')
                        )
                    )
                elif 'errorMessage' in response_data:
                    raise SDKException(
                        'Instance', '102',
                        'Failed to create Azure Redis instance\nError: "{0}"'.format(
                            response_data['errorMessage']
                        )
                    )
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def add_aws_s3_vectors_instance(
            self,
                instance_name,
                plan_name,
                credential_name,
                content_paths,
                region_name=None,
                region_id=None
            ):
        """Add a new AWS S3 Vectors Cloud Apps instance to the Commcell.

        Creates an AWS S3 Vectors instance using the V4 AI API.
        The caller provides region/bucket content paths which are internally
        wrapped into the CloudDBEntity XML format.

        Args:
            instance_name (str):        Name for the new AWS S3 Vectors instance.
            plan_name (str):            Name of the plan to associate with the instance.
            credential_name (str):      Name of the credential entity (AWS credential).
                                        The credential's name is also used as the account name.
            content_paths (list):       List of region/bucket paths to back up,
                                        e.g. ["us-east-1/vector-bucket"].
            region_name (str, optional): AWS region name used by the instance.
            region_id (int, optional):   Commvault region ID from the onboarding payload.

        Returns:
            Instance: The newly created AWS S3 Vectors instance object.

        Raises:
            SDKException: If the plan or credential does not exist, if instance
                          creation fails, or the server returns an error.

        Example:
            >>> instances.add_aws_s3_vectors_instance(
            ...     "s3vectors-1", "Gold", "aws-credential",
            ...     ["us-east-1/vector-bucket"], "us-east-1", 58)
        """
        from .subclients.cloudapps.aws_s3_vectors_subclient import AwsS3VectorsSubclient

        if not self._commcell_object.plans.has_plan(plan_name):
            raise SDKException(
                'Instance', '102',
                'Plan "{0}" does not exist in the Commcell'.format(plan_name)
            )

        if not self._commcell_object.credentials.has_credential(credential_name):
            raise SDKException(
                'Instance', '102',
                'Credential "{0}" does not exist in the Commcell'.format(credential_name)
            )

        plan = self._commcell_object.plans.get(plan_name)
        credential = self._commcell_object.credentials.get(credential_name)

        content_paths = content_paths or []
        if not region_name and content_paths:
            region_name = content_paths[0].strip('/').split('/', 1)[0]
        if not region_name:
            raise SDKException(
                'Instance', '102',
                'AWS S3 Vectors region_name is required'
            )

        region = {'name': region_name}
        if region_id is not None:
            region['id'] = int(region_id)
        else:
            try:
                if self._commcell_object.regions.has_region(region_name):
                    region['id'] = int(
                        self._commcell_object.regions.get(region_name).region_id
                    )
            except Exception:
                pass

        content = AwsS3VectorsSubclient._build_content_xml(content_paths)

        request_json = {
            "instanceName": instance_name,
            "instanceType": "AWSS3VECTORS",
            "plan": {
                "id": int(plan.plan_id),
                "name": plan_name
            },
            "account": {
                "name": instance_name
            },
            "content": [content],
            "credential": {
                "id": int(credential.credential_id),
                "name": credential_name
            },
            "useResourcePoolInfo": True,
            "region": region
        }

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_AWS_S3_VECTORS_INSTANCE'], request_json
        )

        if flag:
            if response.json():
                response_data = response.json()
                if 'id' in response_data and 'name' in response_data:
                    created_client_name = instance_name
                    commcell = self._commcell_object

                    for attempt in range(12):
                        try:
                            commcell.clients.refresh()
                            if commcell.clients.has_client(created_client_name):
                                new_client = commcell.clients.get(created_client_name)
                                new_agent = new_client.agents.get('cloud apps')
                                new_agent.instances.refresh()
                                instance_keys = list(new_agent.instances.all_instances.keys())
                                if instance_keys:
                                    return new_agent.instances.get(instance_keys[0])
                        except SDKException:
                            pass
                        except Exception:
                            pass

                        if attempt < 11:
                            time.sleep(5)

                    raise SDKException(
                        'Instance', '102',
                        'AWS S3 Vectors instance "{0}" was created (API returned id={1}) '
                        'but the pseudoclient did not appear in the CommCell after 60s.'.format(
                            created_client_name, response_data.get('id')
                        )
                    )
                elif 'errorMessage' in response_data:
                    raise SDKException(
                        'Instance', '102',
                        'Failed to create AWS S3 Vectors instance\nError: "{0}"'.format(
                            response_data['errorMessage']
                        )
                    )
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    @staticmethod
    def add_gcp_firestore_instance(
            commcell, instance_name: str, plan_name: str, credential_name: str, db_names: list,
            project_id: str = None, project_name: str = None, project_number: str = None,
            region_name: str = None, region_commvault_id: int = None) -> 'Instance':
        """Create a GCP Firestore cloud connection and instance without an existing agent.

        Args:
            commcell: Authenticated Commcell object.
            instance_name (str): Name for the Cloud Apps client and instance.
            plan_name (str): Name of the plan to associate with the instance.
            credential_name (str): Name of the GCP service-account credential.
            db_names (list): Firestore content paths to protect.
            project_id (str, optional): GCP project ID.
            project_name (str, optional): GCP project name.
            project_number (str, optional): GCP project number.
            region_name (str, optional): GCP region name.
            region_commvault_id (int, optional): Commvault region ID.

        Returns:
            Instance: The created GCP Firestore instance.

        Raises:
            SDKException: If prerequisites are absent, the API call fails, or the
                created client and instance do not appear within 60 seconds.

        Example:
            >>> instance = Instances.add_gcp_firestore_instance(
            ...     commcell, instance_name="MyFirestoreInstance", plan_name="MyPlan",
            ...     credential_name="MyGCPCredential", db_names=["asia-south1/database1"]
            ... )
        """
        from .subclients.cloudapps.gcp_firestore_subclient import GCPFirestoreSubclient

        if not commcell.plans.has_plan(plan_name):
            raise SDKException(
                'Commcell', '102',
                'Plan "{0}" does not exist in the Commcell'.format(plan_name)
            )

        if not commcell.credentials.has_credential(credential_name):
            raise SDKException(
                'Commcell', '102',
                'Credential "{0}" does not exist in the Commcell'.format(credential_name)
            )

        plan = commcell.plans.get(plan_name)
        credential = commcell.credentials.get(credential_name)
        content = GCPFirestoreSubclient._build_content_xml(db_names)

        request_json = {
            "instanceName": instance_name,
            "instanceType": "GCP_FIRESTORE",
            "plan": {
                "id": int(plan.plan_id),
                "name": plan_name
            },
            "account": {
                "name": instance_name
            },
            "content": [content],
            "credential": {
                "id": int(credential.credential_id),
                "name": credential_name
            },
            "useResourcePoolInfo": True
        }

        custom_properties = {
            key: value for key, value in {
                "project_id": project_id,
                "project_name": project_name,
                "project_number": project_number,
            }.items() if value
        }
        if custom_properties:
            request_json["customProperties"] = {
                "nameValues": [
                    {
                        "name": "WorkloadInstanceCustomProperties",
                        "value": json.dumps(custom_properties)
                    }
                ]
            }

        if region_name and region_commvault_id:
            request_json["region"] = {
                "id": int(region_commvault_id),
                "name": region_name
            }

        flag, response = commcell._cvpysdk_object.make_request(
            'POST', commcell._services['ADD_GCP_FIRESTORE_INSTANCE'], request_json
        )

        if not flag:
            raise SDKException('Response', '101', commcell._update_response_(response.text))

        if not response.json():
            raise SDKException('Response', '102')

        response_data = response.json()
        if 'errorMessage' in response_data:
            raise SDKException(
                'Commcell', '102',
                'Failed to create GCPFirestore instance\nError: "{0}"'.format(
                    response_data['errorMessage']
                )
            )

        if 'id' not in response_data or 'name' not in response_data:
            raise SDKException('Response', '102')

        for attempt in range(12):
            commcell.clients.refresh()
            if commcell.clients.has_client(instance_name):
                client = commcell.clients.get(instance_name)
                agent = client.agents.get('cloud apps')
                agent.instances.refresh()
                if agent.instances.has_instance(response_data['name']):
                    return agent.instances.get(response_data['name'])
            if attempt < 11:
                time.sleep(5)

        raise SDKException(
            'Commcell', '102',
            'GCPFirestore instance "{0}" was created (API returned id={1}) but '
            'its Cloud Apps client did not appear in the Commcell after 60s.'.format(
                response_data['name'], response_data['id']
            )
        )

    def add_redshift_instance(self, instance_name, **instance_options):
        """Adds a new Amazon Redshift Instance to the given Client.

        Creates the instance via the Commvault REST API and associates it with
        the specified access node, credential, plan, and AWS region. The instance
        display name is set to ``<instance_name> [<region>]``.

            Args:
                instance_name       (str)   --  Name of the Redshift instance to create.

                instance_options    (dict)  --  Optional keyword arguments:

                    credential_name     (str)   --  Name of the saved credential in Commcell
                                                    used to authenticate against the Redshift
                                                    cluster.

                    plan_name           (str)   --  Name of the server plan to associate with
                                                    this instance.

                    access_node_name    (str)   --  EC2 instance ID or client name of the
                                                    backup gateway / access node that will
                                                    communicate with the Redshift cluster.

                    region              (str)   --  AWS region where the Redshift cluster
                                                    resides (e.g. ``'us-east-1'``).
                                                    Defaults to ``'us-east-1'``.

            Returns:
                object  -   Instance of the :class:`Instance` class for the newly created
                            Redshift instance.

            Raises:
                SDKException:
                    if an instance with the same name already exists

                    if the given plan name does not exist in the Commcell

                    if the given credential name does not exist in the Commcell
        """
        if self.has_instance(instance_name):
            raise SDKException(
                'Instance', '102', 'Instance "{0}" already exists.'.format(
                    instance_name)
            )

        if instance_options.get("plan_name"):
            if not self._commcell_object.plans.has_plan(instance_options.get("plan_name")):
                raise SDKException(
                    'Instance',
                    '102',
                    'Plan: "{0}" does not exist in the Commcell'.format(
                        instance_options.get("plan_name"))
                )

        if instance_options.get("credential_name"):
            if not self._commcell_object.credentials.has_credential(instance_options.get("credential_name")):
                raise SDKException(
                    'Instance',
                    '102',
                    'Credential: "{0}" does not exist in the Commcell'.format(
                        instance_options.get("credential_name"))
                )

        client_name = self._agent_object._client_object.client_name
        client = self._commcell_object.clients.get(client_name)
        access_node_name = instance_options.get('access_node_name')
        access_node_client = None
        if access_node_name and self._commcell_object.clients.has_client(access_node_name):
            access_node_client = self._commcell_object.clients.get(access_node_name)
        region = instance_options.get('region', 'us-east-1')
        instance_display_name = f"{instance_name} [{region}]"
        member_servers = []
        if access_node_client:
            member_servers = [{
                "client": {
                    "hostName": access_node_client.client_hostname,
                    "displayName": f"{access_node_name} ({access_node_client.client_hostname})",
                    "clientId": int(access_node_client.client_id),
                    "name": access_node_name,
                    "clientName": access_node_name
                }
            }]

        # Build the complete request JSON
        request_json = {
            "instanceProperties": {
                "instance": {
                    "instanceName": instance_display_name,
                    "applicationId": 134,
                    "clientId": int(client.client_id),
                    "clientName": client_name
                },
                "cloudAppsInstance": {
                    "instanceType": "AMAZON_REDSHIFT",
                    "rdsInstance": {},
                    "generalCloudProperties": {
                        "accessNodes": {
                            "memberServers": member_servers,
                            "usePredefinedAccessNodes": False
                        },
                        "regionEndPoints": region,
                        "regionInfo": {
                            "regionName": region
                        }
                    },
                    "amazonDynamoDB": {},
                    "azureTableStorageInstance": {},
                    "cloudSpannerInstance": {},
                    "cloudBigtableInstance": {},
                    "cloudBigQueryInstance": {},
                    "azureResourceDiscoveryInstance": {}
                },
                "planEntity": {
                    "planName": instance_options.get("plan_name")
                },
                "useResourcePoolInfo": False
            }
        }

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_INSTANCE'], request_json
        )

        if flag:
            if response.json():
                response_data = response.json()
                if 'id' in response_data and 'name' in response_data:
                    self.refresh()
                    return self.get(response_data['name'])
                elif 'response' in response_data:
                    # Legacy response wrapper format
                    error_code = response_data['response'].get('errorCode', 0)
                    if error_code == 0:
                        response_instance_name = response_data['response'].get('entity', {}).get('instanceName')
                        self.refresh()
                        return self.get(response_instance_name) if response_instance_name else self.get(instance_display_name)
                    else:
                        error_string = response_data['response'].get('errorString', 'Unknown error')
                        o_str = 'Failed to create Redshift instance\nError: "{0}"'.format(error_string)
                        raise SDKException('Instance', '102', o_str)
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def add_trello_instance(self, instance_name, plan_name, connection_name, content, **kwargs):
        """Add a new Trello Cloud Apps instance to the Commcell.

        Creates a Trello instance using the V4 AI API.

        Args:
            instance_name (str): Name for the new Trello instance.
            plan_name (str): Name of the plan to associate with the instance.
            connection_name (str): Name of the Commvault connection entity.
            content (list): List of content names to back up.
            **kwargs: Additional workload-specific parameters.

        Returns:
            Instance: The newly created Trello instance object.

        Raises:
            SDKException: If plan/connection validation fails or instance creation fails.
        """
        if self.has_instance(instance_name):
            raise SDKException(
                'Instance', '102', 'Instance "{0}" already exists.'.format(instance_name)
            )

        if not self._commcell_object.plans.has_plan(plan_name):
            raise SDKException(
                'Instance', '102',
                'Plan "{0}" does not exist in the Commcell'.format(plan_name)
            )

        has_client = self._commcell_object.clients.has_client(connection_name)
        has_credential = self._commcell_object.credentials.has_credential(connection_name)
        if not has_client and not has_credential:
            raise SDKException(
                'Instance', '102',
                'Connection "{0}" does not exist as a client or credential in the Commcell'.format(
                    connection_name
                )
            )

        plan = self._commcell_object.plans.get(plan_name)

        account = {"name": connection_name}
        if has_client:
            client_obj = self._commcell_object.clients.get(connection_name)
            account["id"] = int(client_obj.client_id)

        request_json = {
            "instanceName": instance_name,
            "instanceType": "TRELLO",
            "plan": {
                "id": int(plan.plan_id),
                "name": plan_name
            },
            "account": account,
            "content": ["<CloudDBEntity></CloudDBEntity>"],
            "useResourcePoolInfo": True
        }

        if has_credential:
            credential_obj = self._commcell_object.credentials.get(connection_name)
            request_json["credential"] = {
                "id": int(credential_obj.credential_id),
                "name": connection_name
            }

        if kwargs:
            request_json.update(kwargs)

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_TRELLO_INSTANCE'], request_json
        )
        if flag:
            if response.json():
                response_data = response.json()
                if 'id' in response_data and 'name' in response_data:
                    self.refresh()
                    return self.get(response_data['name'])
                elif 'errorMessage' in response_data:
                    raise SDKException(
                        'Instance', '102',
                        'Failed to create Trello instance\nError: "{0}"'.format(
                            response_data['errorMessage']
                        )
                    )
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def add_shopify_instance(self, instance_name, plan_name, connection_name, content=None, **kwargs):
        """Add a Shopify Universal Workload instance to the CommCell.

        Args:
            instance_name (str): Name for the new Shopify instance.
            plan_name (str): Name of the plan to associate with the instance.
            connection_name (str): Name of the Shopify Cloud Apps connection.
            content (list): Optional Shopify paths. The Universal Workload
                protects the complete store when content is omitted.
            **kwargs: Additional workload-specific request properties.

        Returns:
            Instance: The newly created Shopify instance object.
        """
        if self.has_instance(instance_name):
            raise SDKException(
                'Instance', '102', 'Instance "{0}" already exists.'.format(instance_name)
            )

        if not self._commcell_object.plans.has_plan(plan_name):
            raise SDKException(
                'Instance', '102',
                'Plan "{0}" does not exist in the Commcell'.format(plan_name)
            )

        has_client = self._commcell_object.clients.has_client(connection_name)
        has_credential = self._commcell_object.credentials.has_credential(connection_name)
        if not has_client and not has_credential:
            raise SDKException(
                'Instance', '102',
                'Connection "{0}" does not exist as a client or credential in the Commcell'.format(
                    connection_name
                )
            )

        plan = self._commcell_object.plans.get(plan_name)
        account = {'name': connection_name}
        if has_client:
            client_obj = self._commcell_object.clients.get(connection_name)
            account['id'] = int(client_obj.client_id)

        request_json = {
            'instanceName': instance_name,
            'instanceType': 'SHOPIFY',
            'plan': {
                'id': int(plan.plan_id),
                'name': plan_name
            },
            'account': account,
            'content': content or ['<CloudDBEntity></CloudDBEntity>'],
            'useResourcePoolInfo': True
        }

        if has_credential:
            credential_obj = self._commcell_object.credentials.get(connection_name)
            request_json['credential'] = {
                'id': int(credential_obj.credential_id),
                'name': connection_name
            }

        if kwargs:
            request_json.update(kwargs)

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_SHOPIFY_INSTANCE'], request_json
        )
        if flag:
            if response.json():
                response_data = response.json()
                if 'id' in response_data and 'name' in response_data:
                    self.refresh()
                    return self.get(response_data['name'])
                elif 'errorMessage' in response_data:
                    raise SDKException(
                        'Instance', '102',
                        'Failed to create Shopify instance\nError: "{0}"'.format(
                            response_data['errorMessage']
                        )
                    )
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def add_sap_iq_instance(
            self,
            database_name: str,
            plan_name: str,
            credential_name: str,
            access_node: str,
            engine_name: str,
            iq_dir: str,
            port: int = 2638,
            util_port: int = 19638):
        """Add a new SAP IQ Cloud Apps instance to the Commcell.

        Creates a SAP IQ instance using the V4 AI API. SAP IQ protects one whole database:
        the database name is used as the instance name, the pseudoclient (account) name,
        the backup content, and the ``databaseName`` custom property.

        Args:
            database_name (str):    Existing SAP IQ database to protect. Also becomes the
                                    instance and pseudoclient name.
            plan_name (str):        Name of the plan to associate with the instance.
            credential_name (str):  Name of the saved SAP IQ database credential.
            access_node (str):      Name of the access node client hosting SAP IQ.
            engine_name (str):      SAP IQ server engine name.
            iq_dir (str):           SAP IQ installation directory on the access node.
            port (int):             SAP IQ server port. Defaults to 2638.
            util_port (int):        SAP IQ utility database port. Defaults to 19638.

        Returns:
            Instance: The newly created SAP IQ instance object.

        Raises:
            SDKException: If the plan, credential, or access node does not exist, if
                          instance creation fails, or the server returns an error.

        Example:
            >>> instance = agent.instances.add_sap_iq_instance(
            ...     database_name='my_iq_db', plan_name='iq_plan',
            ...     credential_name='iq creds', access_node='sykbiq2',
            ...     engine_name='sykbiq2_test', iq_dir='/opt/sap')

        #ai-gen-doc
        """
        if not self._commcell_object.plans.has_plan(plan_name):
            raise SDKException(
                'Instance', '102',
                'Plan "{0}" does not exist in the Commcell'.format(plan_name)
            )

        if not self._commcell_object.credentials.has_credential(credential_name):
            raise SDKException(
                'Instance', '102',
                'Credential "{0}" does not exist in the Commcell'.format(credential_name)
            )

        if not self._commcell_object.clients.has_client(access_node):
            raise SDKException(
                'Instance', '102',
                'Access node "{0}" does not exist in the Commcell'.format(access_node)
            )

        plan = self._commcell_object.plans.get(plan_name)
        credential = self._commcell_object.credentials.get(credential_name)
        access_node_client = self._commcell_object.clients.get(access_node)

        custom_properties = {
            "name": database_name,
            "engineName": engine_name,
            "port": int(port),
            "databaseName": database_name,
            "iqDir": iq_dir,
            "utilPort": int(util_port)
        }

        request_json = {
            "instanceName": database_name,
            "instanceType": "SYBASE_IQ",
            "plan": {
                "id": int(plan.plan_id),
                "name": plan_name
            },
            "account": {
                "name": database_name
            },
            "content": [database_name],
            "excludeContent": [],
            "credential": {
                "id": int(credential.credential_id),
                "name": credential_name
            },
            "useResourcePoolInfo": False,
            "accessNodes": [
                {
                    "id": int(access_node_client.client_id),
                    "name": access_node_client.client_name
                }
            ],
            "customProperties": {
                "nameValues": [
                    {
                        "name": "WorkloadInstanceCustomProperties",
                        "value": json.dumps(custom_properties, separators=(',', ':'))
                    }
                ]
            }
        }

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_SAP_IQ_INSTANCE'], request_json
        )

        if flag:
            if response.json():
                response_data = response.json()
                if 'id' in response_data and 'name' in response_data:
                    # The instance lives on a new pseudoclient, not on this agent's client.
                    commcell = self._commcell_object
                    for attempt in range(12):
                        commcell.clients.refresh()
                        if commcell.clients.has_client(database_name):
                            new_agent = commcell.clients.get(database_name).agents.get('cloud apps')
                            new_agent.instances.refresh()
                            if new_agent.instances.has_instance(response_data['name']):
                                return new_agent.instances.get(response_data['name'])
                        if attempt < 11:
                            time.sleep(5)

                    raise SDKException(
                        'Instance', '102',
                        'SAP IQ instance "{0}" was created (API returned id={1}) but the '
                        'pseudoclient did not appear in commcell clients after 60s.'.format(
                            database_name, response_data.get('id')
                        )
                    )
                elif 'errorMessage' in response_data:
                    raise SDKException(
                        'Instance', '102',
                        'Failed to create SAP IQ instance\nError: "{0}"'.format(
                            response_data['errorMessage']
                        )
                    )
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def add_mondaydotcom_instance(
            self,
            instance_name: str,
            plan_name: str,
            credential_name: str,
            content: List[str],
            **kwargs: Any
    ) -> Any:
        """Add a new Monday.com Cloud Apps instance to the Commcell.

        Args:
            instance_name: Name for the Monday.com instance.
            plan_name: Name of the plan to associate with the instance.
            credential_name: Name of the Commvault credential entity.
            content: Monday.com paths to protect as plain path strings.
            **kwargs: Additional request fields to merge into the payload.

        Returns:
            Instance: Newly created Monday.com instance object.

        Raises:
            SDKException: If the plan or credential is missing or creation fails.

        Example:
            >>> instance = instances.add_mondaydotcom_instance(
            ...     "Monday.com", "Monthly", "Monday Credential", ["/"]
            ... )

        #ai-gen-doc
        """
        from .subclients.cloudapps.mondaydotcom_subclient import MondayDotComSubclient

        if self.has_instance(instance_name):
            raise SDKException(
                'Instance', '102',
                'Instance "{0}" already exists.'.format(instance_name)
            )

        if not self._commcell_object.plans.has_plan(plan_name):
            raise SDKException(
                'Instance', '102',
                'Plan "{0}" does not exist in the Commcell'.format(plan_name)
            )

        if not self._commcell_object.credentials.has_credential(credential_name):
            raise SDKException(
                'Instance', '102',
                'Credential "{0}" does not exist in the Commcell'.format(credential_name)
            )

        plan = self._commcell_object.plans.get(plan_name)
        credential = self._commcell_object.credentials.get(credential_name)

        account = {'name': credential_name}
        if self._commcell_object.clients.has_client(credential_name):
            client = self._commcell_object.clients.get(credential_name)
            account['id'] = int(client.client_id)

        content_xml = [
            MondayDotComSubclient._build_content_item(item)['path']
            for item in (content or ['/'])
        ]

        request_json = {
            'instanceName': instance_name,
            'instanceType': 'MONDAYDOTCOM',
            'plan': {
                'id': int(plan.plan_id),
                'name': plan_name
            },
            'account': account,
            'content': content_xml,
            'credential': {
                'id': int(credential.credential_id),
                'name': credential_name
            },
            'useResourcePoolInfo': True
        }

        if kwargs:
            request_json.update(kwargs)

        flag, response = self._cvpysdk_object.make_request(
            'POST', self._services['ADD_MONDAYDOTCOM_INSTANCE'], request_json
        )
        if flag:
            if response.json():
                response_data = response.json()
                if 'id' in response_data and 'name' in response_data:
                    self.refresh()
                    return self.get(response_data['name'])
                if 'errorMessage' in response_data:
                    raise SDKException(
                        'Instance', '102',
                        'Failed to create MondayDotCom instance\nError: "{0}"'.format(
                            response_data['errorMessage']
                        )
                    )
                raise SDKException('Response', '102')
            raise SDKException('Response', '102')
        raise SDKException(
            'Response', '101', self._update_response_(response.text)
        )

    def refresh(self):
        """Refresh the instances associated with the Agent of the selected Client."""
        self._instances = self._get_instances()


class Instance(object):
    """Class for performing instance operations for a specific instance."""

    def __new__(cls, agent_object, instance_name, instance_id=None):
        from .instances.vsinstance import VirtualServerInstance
        from .instances.cainstance import CloudAppsInstance
        from .instances.bigdataappsinstance import BigDataAppsInstance
        from .instances.sqlinstance import SQLServerInstance
        from .instances.hanainstance import SAPHANAInstance
        from .instances.oracleinstance import OracleInstance
        from .instances.sybaseinstance import SybaseInstance
        from .instances.saporacleinstance import SAPOracleInstance
        from .instances.mysqlinstance import MYSQLInstance
        from .instances.lotusnotes.lndbinstance import LNDBInstance
        from .instances.lotusnotes.lndocinstance import LNDOCInstance
        from .instances.lotusnotes.lndminstance import LNDMInstance
        from .instances.postgresinstance import PostgreSQLInstance
        from .instances.informixinstance import InformixInstance
        from .instances.vminstance import VMInstance
        from .instances.db2instance import DB2Instance
        from .instances.aadinstance import AzureAdInstance
        from .instances.sharepointinstance import SharepointInstance

        # add the agent name to this dict, and its class as the value
        # the appropriate class object will be initialized based on the agent
        _instances_dict = {
            'virtual server': [VirtualServerInstance, VMInstance],
            'big data apps': BigDataAppsInstance,
            'cloud apps': CloudAppsInstance,
            'sql server': SQLServerInstance,
            'sap hana': SAPHANAInstance,
            'oracle': OracleInstance,
            'oracle rac': OracleInstance,
            'sybase': SybaseInstance,
            'sap for oracle': SAPOracleInstance,
            'mysql': MYSQLInstance,
            'notes database': LNDBInstance,
            'notes document': LNDOCInstance,
            'domino mailbox archiver': LNDMInstance,
            'postgresql': PostgreSQLInstance,
            'informix': InformixInstance,
            'db2': DB2Instance,
            'azure ad': AzureAdInstance,
            'sharepoint server': SharepointInstance
        }
        agent_name = agent_object.agent_name

        if agent_name in _instances_dict:
            if isinstance(_instances_dict[agent_name], list):
                if instance_name == "vminstance":
                    _class = _instances_dict[agent_name][-1]
                else:
                    _class = _instances_dict[agent_name][0]
            else:
                _class = _instances_dict[agent_name]
            if _class.__new__ == cls.__new__:
                return object.__new__(_class)
            return _class.__new__(_class, agent_object, instance_name, instance_id)
        else:
            # Fall back to appTypeId (applicationId) check for agents whose display name
            # differs from the registered key (e.g. 'Distributed Apps' instead of 'Big Data Apps').
            try:
                app_type_id = str(
                    agent_object._client_object.agents.all_agents.get(agent_name, '')
                )
            except Exception:
                app_type_id = ''
            if app_type_id == '64':
                return BigDataAppsInstance.__new__(
                    BigDataAppsInstance, agent_object, instance_name, instance_id
                )
            return object.__new__(cls)

    def __init__(self, agent_object, instance_name, instance_id=None):
        """Initialise the instance object.

            Args:
                agent_object    (object)  --  instance of the Agent class

                instance_name   (str)     --  name of the instance

                instance_id     (str)     --  id of the instance
                    default: None

            Returns:
                object - instance of the Instance class
        """
        self._agent_object = agent_object
        self._commcell_object = self._agent_object._commcell_object

        self._cvpysdk_object = self._commcell_object._cvpysdk_object
        self._services = self._commcell_object._services
        self._update_response_ = self._commcell_object._update_response_
        self._instance_name = instance_name.lower()

        if instance_id:
            # Use the instance id provided in the arguments
            self._instance_id = str(instance_id)
        else:
            # Get the id associated with this instance
            self._instance_id = self._get_instance_id()

        self._INSTANCE = self._services['INSTANCE'] % (self._instance_id)
        self._ALLINSTANCES = self._services['GET_ALL_INSTANCES'] % (
            self._agent_object._client_object.client_id
        )
        self._RESTORE = self._services['RESTORE']
        self._DELETE = self._services['DELETE']
        self._SEARCH_DURING_RESTORE = self._services['DO_WEB_SEARCH']
        self._DOBROWSE = self._services['BROWSE']
        self._properties = None
        self._restore_association = None

        # Restore json instance var
        self._commonopts_restore_json = {}

        self._backupsets = None
        self._subclients = None
        self.refresh()

    def _get_instance_id(self):
        """Gets the instance id associated with this backupset.

             Returns:
                str - id associated with this instance
        """
        instances = Instances(self._agent_object)
        return instances.get(self.instance_name).instance_id

    def __repr__(self):
        """String representation of the instance of this class."""
        representation_string = 'Instance class instance for Instance: "{0}" of Agent: "{1}"'
        return representation_string.format(
            self._instance["instanceName"], self._agent_object.agent_name
        )

    def _get_instance_properties(self):
        """Gets the properties of this instance.

            Raises:
                SDKException:
                    if response is empty

                    if response is not success
        """
        # skip GET instance properties api call if instance id is 1
        if int(self.instance_id) == 1:
            self._properties = {
                'instance': {
                    "clientId": int(self._agent_object._client_object.client_id),
                    "clientName": self._agent_object._client_object.client_name,
                    "instanceName": self.instance_name,
                    "appName": self._agent_object.agent_name,
                    "instanceId": int(self.instance_id),
                    "applicationId": int(self._agent_object.agent_id)
                }
            }

            self._instance = self._properties["instance"]
            # stop the execution here for instance id 1 (DefaultInstanceName)
            return

        instance_service = (
            "{0}?association/entity/clientId={1}&association/entity/applicationId={2}".format(
                self._INSTANCE, self._agent_object._client_object.client_id,
                self._agent_object.agent_id
            )
        )
        flag, response = self._cvpysdk_object.make_request('GET', instance_service)

        if flag:
            if response.json() and "instanceProperties" in response.json():
                self._properties = response.json()["instanceProperties"][0]
                try:
                    self._instance = self._properties["instance"]
                    self._instance_name = self._properties["instance"]["instanceName"].lower()
                    self._instanceActivityControl = self._properties["instanceActivityControl"]
                except KeyError:
                    instance_service = (
                        "{0}&applicationId={1}".format(self._ALLINSTANCES, self._agent_object.agent_id))
                    flag, response = self._cvpysdk_object.make_request('GET', instance_service)
                    if flag:
                        if response.json() and "instanceProperties" in response.json():
                            self._properties = response.json()["instanceProperties"][0]
                            self._instance = self._properties["instance"]
                            self._instance_name = self._properties["instance"]["instanceName"].lower()
                            self._instanceActivityControl = self._properties["instanceActivityControl"]
                    else:
                        raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def _get_instance_properties_json(self):
        """get the all instance related properties.

           Returns:
                dict - all instance properties put inside a dict

        """
        instance_json = {
            "instanceProperties": {
                "isDeleted": False,
                "instance": self._instance,
                "instanceActivityControl": self._instanceActivityControl
            }
        }

        return instance_json

    def _set_instance_properties(self, attr_name, value):
        """sets the properties of this sub client.value is updated to instance once when post call
            succeeds.

            Args:
                attr_name   (str)   --  old value of the property. this should be instance variable

                value       (str)   --  new value of the property. this should be instance variable

            Raises:
                SDKException:
                    if failed to update number properties for subclient

        """
        try:
            backup = eval('self.%s' % attr_name)        # Take backup of old value
        except (AttributeError, KeyError):
            backup = None

        exec("self.%s = %s" % (attr_name, 'value'))     # set new value

        # _get_instance_properties_json method must be added in all child classes
        # not to be added for classes, which does not support updating properties
        request_json = self._get_instance_properties_json()

        flag, response = self._cvpysdk_object.make_request('POST', self._INSTANCE, request_json)

        output = self._process_update_response(flag, response)
        if output[0]:
            return
        else:
            o_str = 'Failed to update properties of subclient\nError: "{0}"'

            # Restore original value from backup on failure
            exec("self.%s = %s" % (attr_name, backup))
            raise SDKException('Subclient', '102', o_str.format(output[2]))

    def _process_update_response(self, flag, response):
        """Updates the subclient properties with the request provided.

            Args:
                update_request  (str)  --  update request specifying the details to update

            Returns:
                (bool, str, str):
                    bool -  flag specifies whether success / failure

                    str  -  error code received in the response

                    str  -  error message received

            Raises:
                SDKException:
                    if failed to update properties

                    if response is empty

                    if response is not success
        """
        if flag:
            if response.json():
                if "response" in response.json():
                    error_code = str(response.json()["response"][0]["errorCode"])

                    if error_code == "0":
                        return (True, "0", "")
                    else:
                        error_message = ""

                        if "errorString" in response.json()["response"][0]:
                            error_message = response.json()["response"][0]["errorString"]

                        if error_message:
                            return (False, error_code, error_message)
                        else:
                            return (False, error_code, "")
                elif "errorCode" in response.json():
                    error_code = str(response.json()['errorCode'])
                    error_message = response.json()['errorMessage']

                    if error_code == "0":
                        return (True, "0", "")

                    if error_message:
                        return (False, error_code, error_message)
                    else:
                        return (False, error_code, "")
                else:
                    raise SDKException('Response', '102')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def _process_search_response(self, request_json):
        """Runs the Search API with the request JSON provided for Find and Restore,
                    and returns the contents after parsing the response.
            Args:
                request_json    (dict)  --  JSON request to run for the API
            Returns:
                result          (list)  -- list of messages eligible for restore for as per request json
                    Raises:
                        SDKException:
                            if response is empty
                            if response is not success
        """
        flag, response = self._cvpysdk_object.make_request('POST', self._SEARCH_DURING_RESTORE, request_json)
        self._restore_association = None
        result = []
        if flag:
            if response.json():
                res = response.json()
                result_item_result = res.get("searchResult", {}).get("resultItem", [])
                for item in result_item_result:
                    app_specific = item.get("appSpecific", {})
                    e_mail = app_specific.get("eMail", {})
                    link = e_mail.get("links")
                    result.append(link)
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))
        return result

    def _process_restore_response(self, request_json):
        """Runs the CreateTask API with the request JSON provided for Restore,
            and returns the contents after parsing the response.

            Args:
                request_json    (dict)  --  JSON request to run for the API

            Returns:
                object - instance of the Job class for this restore job

            Raises:
                SDKException:
                    if restore job failed

                    if response is empty

                    if response is not success
        """
        flag, response = self._cvpysdk_object.make_request('POST', self._RESTORE, request_json)

        self._restore_association = None

        if flag:
            if response.json():
                if "jobIds" in response.json():
                    return Job(self._commcell_object, response.json()['jobIds'][0])

                elif "taskId" in response.json():
                    return Schedules(self._commcell_object).get(task_id=response.json()['taskId'])

                elif "errorCode" in response.json():
                    error_message = response.json()['errorMessage']

                    o_str = 'Restore job failed\nError: "{0}"'.format(error_message)
                    raise SDKException('Subclient', '102', o_str)
                else:
                    raise SDKException('Subclient', '102', 'Failed to run the restore job')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def _process_delete_response(self, request_json):
        """Runs the DeleteDocuments API with the request JSON provided for Delete,
            and returns the contents after parsing the response.

            Args:
                request_json    (dict)  --  JSON request to run for the API

            Returns:
                object - instance of the Job class for this Delete job if it is a folder

            Raises:
                SDKException:
                    if Delete job failed

                    if response is empty

                    if response is not success
        """
        flag, response = self._cvpysdk_object.make_request('POST', self._DELETE, request_json)

        if flag:
            if response.json():
                if "jobIds" in response.json():
                    return Job(self._commcell_object, response.json()['jobIds'][0])
                elif "processingInfo" in response.json():
                    pass
                elif "errorCode" in response.json():
                    error_message = response.json()['errorMessage']
                    o_str = 'Delete job failed\nError: "{0}"'.format(error_message)
                    raise SDKException('Instance', '102', o_str)
                else:
                    raise SDKException('Instance', '102', 'Failed to run the Delete job')
            else:
                raise SDKException('Response', '102')
        else:
            raise SDKException('Response', '101', self._update_response_(response.text))

    def _filter_paths(self, paths, is_single_path=False):
        """Filters the paths based on the Operating System, and Agent.

            Args:
                paths           (list)  --  list containing paths to be filtered

                is_single_path  (bool)  --  boolean specifying whether to return a single path
                                                or the entire list

            Returns:
                list    -   if the boolean is_single_path is set to False

                str     -   if the boolean is_single_path is set to True
        """
        for index, path in enumerate(paths):
            if int(self._agent_object.agent_id) == AppIDAType.WINDOWS_FILE_SYSTEM:
                path = path.strip('\\').strip('/')
                if path:
                    path = path.replace('/', '\\')
                else:
                    path = '\\'
            elif int(self._agent_object.agent_id) == AppIDAType.LINUX_FILE_SYSTEM:
                path = path.strip('\\').strip('/')
                if path:
                    path = path.replace('\\', '/')
                else:
                    path = '\\'
                path = '/' + path

            paths[index] = path

        if is_single_path:
            return paths[0]
        else:
            return paths

    def _restore_json(
            self,
            **kwargs):
        """Returns the JSON request to pass to the API as per the options selected by the user.

            Args:
                kwargs   (list)  --  list of options need to be set for restore

            Returns:
                dict - JSON request to pass to the API
        """

        restore_option = {}
        if kwargs.get("restore_option"):
            restore_option = kwargs["restore_option"]
            for key in kwargs:
                if not key == "restore_option":
                    restore_option[key] = kwargs[key]
        else:
            restore_option.update(kwargs)

        if self._restore_association is None:
            self._restore_association = self._instance

        if restore_option.get('deduce_bkset_subcl') == True:
            del self._restore_association['backupsetName']
            del self._restore_association['subclientName']
            del self._restore_association['backupsetId']
            del self._restore_association['subclientId']
            del self._restore_association['subclientGUID']


        if restore_option.get('copy_precedence') is None:
            restore_option['copy_precedence'] = 0

        if restore_option.get('overwrite') is not None:
            restore_option['unconditional_overwrite'] = restore_option['overwrite']

        if restore_option.get('live_browse'):
            restore_option['liveBrowse'] = True
        else:
            restore_option['liveBrowse'] = False

        if restore_option.get('file_browse'):
            restore_option['fileBrowse'] = True
        else:
            restore_option['fileBrowse'] = False

        # restore_option should use client key for destination client info
        client = restore_option.get("client", self._agent_object._client_object)

        if isinstance(client, str):
            client = self._commcell_object.clients.get(client)

        restore_option["client_name"] = client.client_name
        restore_option["client_id"] = int(client.client_id)

        # set time zone
        from_time = restore_option.get("from_time", None)
        to_time = restore_option.get("to_time", None)
        time_list = ['01/01/1970 00:00:00', '1/1/1970 00:00:00']

        if from_time and from_time not in time_list:
            restore_option["from_time"] = from_time

        if to_time and to_time not in time_list:
            restore_option["to_time"] = to_time

        # set versions
        if "versions" in restore_option:
            versions = restore_option['versions']
            if not isinstance(versions, list):
                raise SDKException('Instance', '101')
            if 'win' in self._agent_object._client_object.os_info.lower() or self._agent_object._agent_name == "virtual server":
                version_string = "|\\|#15!vErSiOnS|#15!\\{0}"
            else:
                version_string = "|/|#15!vErSiOnS|#15!/{0}"

            for version in versions:
                version = version_string.format(version)
                restore_option["paths"].append(version)

        self._restore_browse_option_json(restore_option)
        self._restore_common_options_json(restore_option)
        if 'credentialName' in restore_option:
            self._impersonation_savedcred_json(restore_option)
        else:
            self._impersonation_json(restore_option)
        self._restore_destination_json(restore_option)
        self._restore_fileoption_json(restore_option)
        self._restore_virtual_rst_option_json(restore_option)
        self._restore_volume_rst_option_json(restore_option)
        self._sync_restore_option_json(restore_option)
        self._restore_common_opts_json(restore_option)

        if not restore_option.get('index_free_restore', False):
            if restore_option.get("paths") == []:
                raise SDKException('Subclient', '104')

        request_json = {
            "taskInfo": {
                "associations": [self._restore_association],
                "task": self._json_task,
                "subTasks": [{
                    "subTaskOperation": 1,
                    "options": {
                        "commonOpts": self._commonopts_restore_json,
                        "restoreOptions": {
                            "impersonation": self._impersonation_json_,
                            "browseOption": self._browse_restore_json,
                            "commonOptions": self._commonoption_restore_json,
                            "destination": self._destination_restore_json,
                            "fileOption": self._fileoption_restore_json,
                            "virtualServerRstOption": self._virtualserver_restore_json,
                            "sharePointRstOption": self._restore_sharepoint_json,
                            "volumeRstOption": self._volume_restore_json
                        }
                    }
                }]
            }
        }

        if restore_option.get('index_free_restore', False):
            request_json["taskInfo"]["subTasks"][0]["subTask"] = self._json_restore_by_job_subtask
            jobs_list = restore_option.get('restore_jobs')
            request_json["taskInfo"]["subTasks"][0]["options"]["restoreOptions"]["jobIds"] = jobs_list
            source_item = []
            for i in jobs_list:
                source_item.append("2:{0}".format(i))
            request_json["taskInfo"]["subTasks"][0]["options"]["restoreOptions"]["fileOption"]["sourceItem"] = source_item

        else:
            request_json["taskInfo"]["subTasks"][0]["subTask"] = self._json_restore_subtask

        if restore_option.get('schedule_pattern') is not None:
            request_json = SchedulePattern().create_schedule(request_json,
                                                             restore_option['schedule_pattern'])

        if restore_option.get("multinode_restore", False):

            self._distributed_restore_json = {
                "clientType": restore_option.get('client_type', 0),
                "distributedRestore": restore_option.get("multinode_restore", False),
                "dataAccessNodes": {
                    "dataAccessNodes": restore_option.get('data_access_nodes', [])
                },
                "isMultiNodeRestore": restore_option.get("multinode_restore", False),
                "backupConfiguration": {
                    "backupDataAccessNodes": restore_option.get('data_access_nodes', [])
                }
            }

            self._qr_restore_option = {
                "destAppTypeId": restore_option.get('destination_appTypeId', 64)
            }

            request_json["taskInfo"]["subTasks"][0]["options"]["restoreOptions"]["adminOpts"] = {
                "contentIndexingOption": {
                    "subClientBasedAnalytics": False
                }
            }

            request_json["taskInfo"]["subTasks"][0]["options"]["restoreOptions"]["distributedAppsRestoreOptions"] = self._distributed_restore_json
            request_json["taskInfo"]["subTasks"][0]["options"]["restoreOptions"]["qrOption"] = self._qr_restore_option

        if restore_option.get("destination_appTypeId", False):
            self._qr_restore_option = {
                "destAppTypeId": restore_option.get('destination_appTypeId')
            }
            request_json["taskInfo"]["subTasks"][0]["options"]["restoreOptions"][
                "qrOption"] = self._qr_restore_option

        if restore_option.get("useAutoStreamCalculation", False):
            request_json["taskInfo"]["subTasks"][0]["options"]["restoreOptions"][
                "useAutoStreamCalculation"] = True

        if "sync_restore" in restore_option:
            request_json["taskInfo"]["subTasks"][0]["options"]["restoreOptions"]["syncOption"] = self._sync_restore_json
            request_json["taskInfo"]["subTasks"][0]["options"]["restoreOptions"]["browseOption"]["includeMetaData"] = True
            request_json["taskInfo"]["subTasks"][0]["options"]["restoreOptions"]["destination"]["inPlace"] = True

        if 'backup_level' in restore_option:
            backup_opt_json = {
                "backupLevel": restore_option.get('backup_level', 'Incremental')
            }
            request_json["taskInfo"]["subTasks"][0]["options"]["backupOpts"] = backup_opt_json

        if restore_option.get('restore_acls_only', False):
            request_json["taskInfo"]["subTasks"][0]["options"]["restoreOptions"]["restoreACLsType"] = 1

        if restore_option.get('restore_data_only', False):
            request_json["taskInfo"]["subTasks"][0]["options"]["restoreOptions"]["restoreACLsType"] = 2

        if 'latest_version' in restore_option:
            request_json["taskInfo"]["subTasks"][0]["options"]["restoreOptions"][
                "commonOptions"]["restoreLatestVersionOnly"] = restore_option.get('latest_version', True)

        return request_json

    def _restore_in_place(
            self,
            paths,
            overwrite=True,
            restore_data_and_acl=True,
            copy_precedence=None,
            from_time=None,
            to_time=None,
            fs_options=None,
            schedule_pattern=None,
            proxy_client=None,
            restore_jobs=[],
            advanced_options=None
    ):
        """Restores the files/folders specified in the input paths list to the same location.

            Args:
                paths                   (list)  --  list of full paths of files/folders to restore

                overwrite               (bool)  --  unconditional overwrite files during restore
                    default: True

                restore_data_and_acl    (bool)  --  restore data and ACL files
                    default: True

                copy_precedence         (int)   --  copy precedence value of storage policy copy
                    default: None

                from_time           (str)       --  time to retore the contents after
                        format: YYYY-MM-DD HH:MM:SS

                    default: None

                to_time           (str)         --  time to retore the contents before
                        format: YYYY-MM-DD HH:MM:SS

                    default: None

                fs_options      (dict)          -- dictionary that includes all advanced options

                    options:

                        preserve_level      : preserve level option to set in restore

                        proxy_client        : proxy that needed to be used for restore

                        impersonate_user    : Impersonate user options for restore

                        impersonate_password: Impersonate password option for restore
                                                in base64 encoded form

                        all_versions        : if set to True restores all the versions of the
                                                specified file

                        versions            : list of version numbers to be backed up

                        validate_only       : To validate data backed up for restore

                        no_of_streams   (int)       -- Number of streams to be used for restore

                        allowEncryptedFilesRestore: Flag to allow encrypted files restore (Threat Scan restore)

                proxy_client    (str)          -- Proxy client used during FS under NAS operations

                restore_jobs    (list)          --  list of jobs to be restored if the job is index free restore

                advanced_options    (dict)  -- Advanced restore options

                    Options:

                        job_description (str)   --  Restore job description

                        timezone        (str)   --  Timezone to be used for restore

                            **Note** make use of TIMEZONES dict in constants.py to pass timezone

            Returns:
                object - instance of the Job class for this restore job if its an immediate Job
                         instance of the Schedule class for this restore job if its a scheduled Job

            Raises:
                SDKException:
                    if paths is not a list

                    if failed to initialize job

                    if response is empty

                    if response is not success

        """
        if not (isinstance(paths, list) and
                isinstance(overwrite, bool) and
                isinstance(restore_data_and_acl, bool)):
            raise SDKException('Subclient', '101')

        paths = self._filter_paths(paths)

        request_json = self._restore_json(
            paths=paths,
            in_place=True,
            overwrite=overwrite,
            restore_data_and_acl=restore_data_and_acl,
            copy_precedence=copy_precedence,
            from_time=from_time,
            to_time=to_time,
            restore_option=fs_options,
            schedule_pattern=schedule_pattern,
            proxy_client=proxy_client,
            restore_jobs=restore_jobs,
            advanced_options=advanced_options
        )

        return self._process_restore_response(request_json)

    def _restore_out_of_place(
            self,
            client,
            destination_path,
            paths,
            overwrite=True,
            restore_data_and_acl=True,
            copy_precedence=None,
            from_time=None,
            to_time=None,
            fs_options=None,
            schedule_pattern=None,
            proxy_client=None,
            restore_jobs=[],
            advanced_options=None,
    ):
        """Restores the files/folders specified in the input paths list to the input client,
            at the specified destionation location.

            Args:
                client                (str/object) --  either the name of the client or
                                                           the instance of the Client

                destination_path      (str)        --  full path of the restore location on client

                paths                 (list)       --  list of full paths of
                                                           files/folders to restore

                overwrite             (bool)       --  unconditional overwrite files during restore
                    default: True

                restore_data_and_acl  (bool)       --  restore data and ACL files
                    default: True

                copy_precedence         (int)   --  copy precedence value of storage policy copy
                    default: None

                from_time           (str)       --  time to retore the contents after
                        format: YYYY-MM-DD HH:MM:SS

                    default: None

                to_time           (str)         --  time to retore the contents before
                        format: YYYY-MM-DD HH:MM:SS

                    default: None

                fs_options      (dict)          -- dictionary that includes all advanced options

                    options:

                        preserve_level      : preserve level option to set in restore

                        proxy_client        : proxy that needed to be used for restore

                        impersonate_user    : Impersonate user options for restore

                        impersonate_password: Impersonate password option for restore
                                                in base64 encoded form

                        all_versions        : if set to True restores all the versions of the
                                                specified file

                        versions            : list of version numbers to be backed up

                        media_agent         : Media Agent need to be used for Browse and restore

                        validate_only       : To validate data backed up for restore

                        no_of_streams   (int)       -- Number of streams to be used for restore

                        allowEncryptedFilesRestore: Flag to allow encrypted files restore (Threat Scan restore)

                        allowInfectedFilesRestore: Flag to allow infected (malware) files restore (Threat Scan restore)

                proxy_client    (str)          -- Proxy client used during FS under NAS operations

                restore_jobs    (list)          --  list of jobs to be restored if the job is index free restore

                advanced_options    (dict)  -- Advanced restore options

                    Options:

                        job_description (str)   --  Restore job description

                        timezone        (str)   --  Timezone to be used for restore

                            **Note** make use of TIMEZONES dict in constants.py to pass timezone

            Returns:
                object - instance of the Job class for this restore job if its an immediate Job
                         instance of the Schedule class for this restore job if its a scheduled Job

            Raises:
                SDKException:
                    if client is not a string or Client instance

                    if destination_path is not a string

                    if paths is not a list

                    if failed to initialize job

                    if response is empty

                    if response is not success

        """
        from .client import Client

        if not ((isinstance(client, str) or isinstance(client, Client)) and
                isinstance(destination_path, str) and
                isinstance(paths, list) and
                isinstance(overwrite, bool) and
                isinstance(restore_data_and_acl, bool)):
            raise SDKException('Subclient', '101')

        if fs_options is None:
            fs_options = {}

        if isinstance(client, Client):
            client = client
        elif isinstance(client, str):
            client = Client(self._commcell_object, client)
        else:
            raise SDKException('Subclient', '105')

        paths = self._filter_paths(paths)

        destination_path = self._filter_paths([destination_path], True)

        request_json = self._restore_json(
            paths=paths,
            in_place=False,
            client=client,
            destination_path=destination_path,
            overwrite=overwrite,
            restore_data_and_acl=restore_data_and_acl,
            copy_precedence=copy_precedence,
            from_time=from_time,
            to_time=to_time,
            restore_option=fs_options,
            schedule_pattern=schedule_pattern,
            proxy_client=proxy_client,
            restore_jobs=restore_jobs,
            advanced_options=advanced_options
        )

        return self._process_restore_response(request_json)

    def _process_update_request(self, request_json):
        """Runs the Instance update API

            Args:
                request_json    (dict)  -- request json sent as payload

            Raises:
                SDKException:
                    if response is empty

                    if response is not success

        """
        flag, response = self._cvpysdk_object.make_request(
            'POST', self._INSTANCE, request_json
        )

        status, _, error_string = self._process_update_response(flag, response)

        if not status:
            raise SDKException('Instance', '102', 'Failed to update the instance properties\nError: "{0}"'.format(
                error_string))
        self.refresh()

    def update_properties(self, properties_dict):
        """Updates the instance properties

            Args:
                properties_dict (dict)  --  instance properties dict which is to be updated

            Returns:
                None

            Raises:
                SDKException:
                    if failed to add

                    if response is empty

                    if response code is not as expected

        **Note** self.properties can be used to get a deep copy of all the properties, modify the properties which you
        need to change and use the update_properties method to set the properties

        """
        request_json = {
            "instanceProperties": {

            }
        }

        request_json['instanceProperties'].update(properties_dict)
        self._process_update_request(request_json)

    @property
    def backupsets(self):
        """Returns the instance of the Backupsets class representing the list of Backupsets
        installed / configured on the Client for the selected Instance.
        """
        if self._backupsets is None:
            from .backupset import Backupsets
            self._backupsets = Backupsets(self)

        return self._backupsets

    @property
    def subclients(self):
        """Returns the instance of the Subclients class representing the list of Subclients
        installed / configured on the Client for the selected Instance.
        """
        if self._subclients is None:
            self._subclients = Subclients(self)

        return self._subclients

    @property
    def properties(self):
        """Returns the instance properties"""
        return copy.deepcopy(self._properties)

    @property
    def name(self):
        """Returns the Instance Display name"""
        return self._properties["instance"]["instanceName"]

    @property
    def _task(self):
        """Treats the task dict as read only property"""
        task = {
            "initiatedFrom": 2,
            "taskType": 1,
            "policyType": 0,
            "taskFlags": {
                "disabled": False
            }
        }

        return task

    @property
    def _restore_sub_task(self):
        """Treats the sub task dict as read only property"""
        sub_task = {
            "subTaskType": 3,
            "operationType": 1001
        }

        return sub_task

    @property
    def instance_id(self):
        """Treats the instance id as a read-only attribute."""
        return self._instance_id

    @property
    def instance_name(self):
        """Treats the instance name as a read-only attribute."""
        return self._instance_name

    def browse(self, *args, **kwargs):
        """Browses the content of the Instance.

            Args:
                Dictionary of browse options:
                    Example:

                        browse({
                            'path': 'c:\\\\hello',

                            'show_deleted': True,

                            'from_time': '2014-04-20 12:00:00',

                            'to_time': '2016-04-21 12:00:00'
                        })

            Kwargs:
                Keyword argument of browse options:
                    Example:

                        browse(
                            path='c:\\hello',

                            show_deleted=True,

                            from_time='2014-04-20 12:00:00',

                            to_time='2016-04-21 12:00:00'
                        )

            Returns:
                (list, dict)
                    list    -   List of only the file, folder paths from the browse response

                    dict    -   Dictionary of all the paths with additional metadata retrieved
                    from browse operation

            Raises:
                SDKException:
                    if there are more than one backupsets in the instance


            Refer `default_browse_options`_ for all the supported options.

            .. _default_browse_options: https://github.com/CommvaultEngg/cvpysdk/blob/master/cvpysdk/backupset.py#L565

        """
        # do browse operation if there is only one backupset in the instance
        # raise `SDKException` if there is more than one backupset in the instance

        if len(self.backupsets.all_backupsets) == 1:
            backupset_name = list(self.backupsets.all_backupsets.keys())[0]
            temp_backupset_obj = self.backupsets.get(backupset_name)
            return temp_backupset_obj.browse(*args, **kwargs)
        else:
            raise SDKException('Instance', '104')

    def find(self, *args, **kwargs):
        """Searches a file/folder in the backed up content of the instance,
            and returns all the files matching the filters given.

            Args:
                Dictionary of browse options:
                    Example:

                        find({
                            'file_name': '*.txt',

                            'show_deleted': True,

                            'from_time': '2014-04-20 12:00:00',

                            'to_time': '2016-04-31 12:00:00'
                        })

            Kwargs:
                Keyword argument of browse options:
                    Example:

                        find(
                            file_name='*.txt',

                            show_deleted=True,

                            'from_time': '2014-04-20 12:00:00',

                            to_time='2016-04-31 12:00:00'
                        )

            Returns:
                (list, dict)
                    list    -   List of only the file, folder paths from the browse response

                    dict    -   Dictionary of all the paths with additional metadata retrieved
                    from browse operation

            Raises:
                SDKException:
                    if there are more than one backupsets in the instance


            Refer `default_browse_options`_ for all the supported options.

            Additional options supported:
                file_name       (str)   --  Find files with name

                file_size_gt    (int)   --  Find files with size greater than size

                file_size_lt    (int)   --  Find files with size lesser than size

                file_size_et    (int)   --  Find files with size equal to size

            .. _default_browse_options: https://github.com/CommvaultEngg/cvpysdk/blob/master/cvpysdk/backupset.py#L565

        """
        # do find operation if there is only one backupset in the instance
        # raise `SDKException` if there is more than one backupset in the instance

        if len(self.backupsets.all_backupsets) == 1:
            backupset_name = list(self.backupsets.all_backupsets.keys())[0]
            temp_backupset_obj = self.backupsets.get(backupset_name)
            return temp_backupset_obj.find(*args, **kwargs)
        else:
            raise SDKException('Instance', '104')

    def _impersonation_json(self, value):
        """setter of Impersonation Json entity of Json"""

        if not isinstance(value, dict):
            raise SDKException('Subclient', '101')

        use_impersonate = bool(value.get("impersonate_user"))

        self._impersonation_json_ = {
            "useImpersonation": use_impersonate,
            "user": {
                "userName": value.get("impersonate_user", ""),
                "password": value.get("impersonate_password", "")
            }
        }

    def _impersonation_savedcred_json(self, value):
        """setter of Impersonation Json entity of Json"""

        if not isinstance(value, dict):
            raise SDKException('Subclient', '101')

        use_impersonate = bool(value.get("credentialName"))

        self._impersonation_json_ = {
            "useImpersonation": use_impersonate,
            "user": {
                "savedCredential": {
                    "credentialName": value.get("credentialName", "")
                }

            }
        }

    def _restore_browse_option_json(self, value):
        """setter  the Browse options for restore in Json"""

        if not isinstance(value, dict):
            raise SDKException('Subclient', '101')

        if "copy_precedence" in value and value["copy_precedence"] != 0:
            value["copy_precedence_applicable"] = True

        time_range_dict = {}
        options = value.get("advanced_options") or {}

        if value.get('from_time'):
            time_range_dict['fromTimeValue'] = value.get('from_time')

        if value.get('to_time'):
            time_range_dict['toTimeValue'] = value.get('to_time')

        self._browse_restore_json = {
            "listMedia": False,
            "useExactIndex": False,
            "noImage": value.get("no_image", False),
            "commCellId": 2,
            "liveBrowse": value.get('live_browse', False),
            "mediaOption": {
                "mediaAgent": {
                    "mediaAgentName": value.get("media_agent", None) or ""
                },
                "proxyForSnapClients": {
                    "clientName": value.get("snap_proxy", None) or value.get("proxy_client", None) or ""
                },
                "library": {},
                "copyPrecedence": {
                    "copyPrecedenceApplicable": value.get("copy_precedence_applicable", False),
                    "copyPrecedence": value.get("copy_precedence", 0)
                },
                "drivePool": {}
            },
            "backupset": {
                "clientName": self._agent_object._client_object.client_name,
                "appName": self._agent_object.agent_name
            },
            "timeRange": time_range_dict
        }

        if options.get("timezone"):
            self._browse_restore_json["timeZone"] = {"TimeZoneName": options["timezone"]}

        if "browse_job_id" in value:
            self._browse_restore_json["browseJobId"] = value.get("browse_job_id", False)
            self._browse_restore_json["browseJobCommCellId"] = value.get(
                "commcell_id", self._commcell_object.commcell_id)

        if value.get('iscsi_server'):

            self._browse_restore_json['mediaOption']['iSCSIServer'] = {
                'clientName': value.get("iscsi_server")
            }

        # Add this option to enable restoring of troubleshooting folder
        if value.get("include_metadata", False):
            self._browse_restore_json["includeMetaData"] = True

        if value.get('cvcBrowse'):
            self._browse_restore_json["cvcBrowse"] = True

        if value.get("restore_to_disk", False):
            self._browse_restore_json.pop("backupset", None)
        if value.get('is_synthetic_recovery', False):
            self._browse_restore_json["isSyntheticRecovery"] = True

        if "allowEncryptedFilesRestore" in value:
            self._browse_restore_json["allowEncryptedFilesRestore"] = value.get(
                "allowEncryptedFilesRestore"
            )

        if "allowInfectedFilesRestore" in value:
            self._browse_restore_json["allowInfectedFilesRestore"] = value.get(
                "allowInfectedFilesRestore"
            )

    def _restore_common_opts_json(self, value):
        """ Method to set commonOpts for restore

        Args:
             value  (dict)  -- restore options dictionary

        """
        if not isinstance(value, dict):
            raise SDKException('Subclient', '101')

        options = value.get("advanced_options")

        if not options:
            return

        # taskInfo -> subTasks -> options -> commonOpts
        self._commonopts_restore_json = {
            "jobDescription": options.get("job_description", "")
        }

    def _restore_common_options_json(self, value):
        """setter for  the Common options of in restore JSON"""
        if not isinstance(value, dict):
            raise SDKException('Subclient', '101')

        self._commonoption_restore_json = {
            "systemStateBackup": False,
            "clusterDBBackedup": False,
            "powerRestore": False,
            "restoreToDisk": value.get("restore_to_disk", False),
            "indexFreeRestore": value.get("index_free_restore", False),
            "offlineMiningRestore": False,
            "onePassRestore": False,
            "detectRegularExpression": True,
            "wildCard": False,
            "preserveLevel": value.get("preserve_level", 1),
            "restoreToExchange": False,
            "stripLevel": 0,
            "skipErrorsAndContinue": value.get("skipErrorsAndContinue", False),
            "restoreACLs": value.get("restore_ACL", value.get("restore_data_and_acl", True)),
            "stripLevelType": value.get("striplevel_type", 0),
            "allVersion": value.get("all_versions", False),
            "unconditionalOverwrite": value.get("unconditional_overwrite", False),
            "includeAgedData": value.get("include_aged_data", False),
            "validateOnly": value.get("validate_only", False)
        }

        if value.get('advanced_options'):
            if value['advanced_options'].get("iSeriesObject"):
                ibmi_value = value['advanced_options']["iSeriesObject"]
                ibmi_opts = {}
                if ibmi_value.get("restorePrivateAuthority"):
                    ibmi_opts.update({'restorePrivateAuthority': ibmi_value.get('restorePrivateAuthority')})
                if ibmi_value.get("restoreSpooledFileData"):
                    ibmi_opts.update({'restoreSpooledFileData': ibmi_value.get('restoreSpooledFileData')})
                if ibmi_value.get("iseriesDifferentObjectType"):
                    if ibmi_value.get("iseriesDifferentObjectType") == "None":
                        ibmi_opts.update({'iseriesDifferentObjectType': "0"})
                    if ibmi_value.get("iseriesDifferentObjectType") == "*ALL":
                        ibmi_opts.update({'iseriesDifferentObjectType': "1"})
                    if ibmi_value.get("iseriesDifferentObjectType") == "*COMPATIBLE":
                        ibmi_opts.update({'iseriesDifferentObjectType': "2"})
                    if ibmi_value.get("iseriesDifferentObjectType") == "OTHER":
                        ibmi_opts.update({'iseriesDifferentObjectType': "3"})
                        if ibmi_value.get("autl"):
                            ibmi_opts.update({'autl': ibmi_value.get('autl')})
                        if ibmi_value.get("fileLevel"):
                            ibmi_opts.update({'fileLevel': ibmi_value.get('fileLevel')})
                        if ibmi_value.get("owner"):
                            ibmi_opts.update({'owner': ibmi_value.get('owner')})
                        if ibmi_value.get("pgp"):
                            ibmi_opts.update({'pgp': ibmi_value.get('pgp')})
                if ibmi_value.get("forceObjectConversionSelction"):
                    ibmi_opts.update({'forceObjectConversionSelction': ibmi_value.get(
                        'forceObjectConversionSelction')})
                if ibmi_value.get("securityDataParameter"):
                    ibmi_opts.update({'securityDataParameter': ibmi_value.get('securityDataParameter')})
                if ibmi_value.get("deferId"):
                    ibmi_opts.update({'deferId': ibmi_value.get('deferId')})

                self._commonoption_restore_json['iSeriesObject'] = ibmi_opts

        if value.get("instant_clone_options", {}).get("post_clone_script", None):
            self._commonoption_restore_json['prePostCloneOption'] = {
                'postCloneCmd': value.get("instant_clone_options").get("post_clone_script")
            }

        _advance_fs_keys = ["restoreDataInsteadOfStub",
                            "restoreOnlyStubExists",
                            "overwriteFiles",
                            "doNotOverwriteFileOnDisk",
                            "disableStubRestore"]

        if "fs_options" in value:
            _fs_option_value = value["fs_options"]
            if _fs_option_value is not None:
                for _key in _advance_fs_keys:
                    if _key in _fs_option_value:
                        self._commonoption_restore_json[_key] = _fs_option_value[_key]

    def _restore_destination_json(self, value):
        """setter for  the destination restore option in restore JSON"""
        if not isinstance(value, dict):
            raise SDKException('Subclient', '101')

        if value.get("proxy_client") is not None and \
                (self._agent_object.agent_name).upper() == "FILE SYSTEM":
            self._destination_restore_json = {
                "inPlace": value.get("in_place", True),
                "destClient": {
                    "clientName": value.get("proxy_client", "")
                }
            }
            if value.get('destination_path'):
                destination_path = value.get("destination_path", "")
                self._destination_restore_json["destPath"] = [destination_path] if destination_path != "" else []

        # For Index server restore, we need to set proxy client & in-place flag
        elif value.get("proxy_client") is not None and \
                (self._agent_object.agent_name).upper() in ["DISTRIBUTED DATA PLATFORMS","BIG DATA APPS"] and \
                self.name.upper() == "DYNAMICINDEXINSTANCE":
            self._destination_restore_json = {
                "inPlace": value.get("in_place", True),
                "destClient": {
                    "clientName": value.get("proxy_client", "")
                }
            }
        else:
            # removed clientId from destClient as VSA Restores fail with it
            self._destination_restore_json = {
                "isLegalHold": False,
                "inPlace": value.get("in_place", True),
                "destPath": [value.get("destination_path", "")],
                "destClient": {
                    "clientName": value.get("client_name", ""),
                }
            }
            # removing 'destPath' if restoring in place (but keep it for restore_to_disk)
            if value.get("in_place", True) and not value.get("restore_to_disk", False):
                self._destination_restore_json.pop('destPath', None)

        if value.get("multinode_restore", False) or value.get("no_of_streams", 1) > 1:
            self._destination_restore_json["destinationInstance"] = {
                "instanceName": value.get('destination_instance', self.instance_name)
            }
            if value.get('destination_instance_id') is not None:
                self._destination_restore_json["destinationInstance"]["instanceId"] = int(
                    value.get('destination_instance_id')
                    )

            self._destination_restore_json["noOfStreams"] = value.get('no_of_streams', 2)

    def _restore_fileoption_json(self, value):
        """setter for  the fileoption restore option in restore JSON"""
        self._fileoption_restore_json = {
            "sourceItem": value["instant_clone_options"]["instant_clone_src_path"] if value.get("instant_clone_options", None) else value.get("paths", []),
            "browseFilters": value.get("browse_filters", [])
        }

        if value.get("run_threat_analysis", False):
            self._fileoption_restore_json["runThreatAnalysis"] = True

        if value.get("instant_clone_options", None):
            self._fileoption_restore_json["fsCloneOptions"] = {
                "reservationTime": value["instant_clone_options"]["reservation_time"],
                "cloneMountPath": value["instant_clone_options"]["clone_mount_path"]}

            if value["instant_clone_options"].get("clone_cleanup_script", None):
                self._fileoption_restore_json["fsCloneOptions"]["cloneCleanupOptions"] = {
                    "cleanupScriptPath": value.get("instant_clone_options").get("clone_cleanup_script")
                }

        if value.get("run_threat_analysis", False):
            self._fileoption_restore_json["runThreatAnalysis"] = True

        if value.get('advanced_options'):
            if value['advanced_options'].get("mapFiles"):
                map_file = value['advanced_options']["mapFiles"]
                self._fileoption_restore_json["mapFiles"] = {
                    "useMapFile": True,
                    "mapFilePath": map_file.get('mapFilePath', ""),
                    "restoreUnmappedFiles": map_file.get("restoreUnmappedFiles", ""),
                    "renameFilesSuffix": map_file.get("renameFilesSuffix", ""),
                    "mapFileClient": {"clientName": map_file.get("clientName", "")}
                }

    def _restore_bigdataapps_option_json(self, value):
        """setter for Big Data Apps restore option in restore JSON"""
        request_json = self._restore_json(restore_option=value)

        request_json["taskInfo"]["associations"][0]["subclientId"] = value.get(
            "subclient_id", -1)
        request_json["taskInfo"]["associations"][0]["backupsetName"] = value.get(
            "backupset_name")
        request_json["taskInfo"]["associations"][0]["_type_"] = value.get(
            "_type_")

        distributed_restore_json = {
            "distributedRestore": True,
        }

        if value.get("cassandra_restore", False):
            distributed_restore_json["cassandraRestoreOptions"] = {
                "outofPlaceRestore": value.get("outofPlaceRestore", False),
                "runStageFreeRestore": value.get("runStageFreeRestore", False),
                "recover": value.get("recover", False),
                "replaceDeadNode": value.get("replaceDeadNode", False),
                "stagingLocation": value.get("stagingLocation"),
                "useSSTableLoader": value.get("useSSTableLoader", False),
                "runLogRestore": value.get("runLogRestore", False),
                "nodeMap": value.get("nodeMap", []),
                "dockerNodeMap": value.get("dockerNodeMap", []),
                "DBRestore": value.get("DBRestore", False),
                "truncateTables": value.get("truncateTables", False)
            }

        if value.get("cockroachdb_restore", False):
            request_json["taskInfo"]["subTasks"][0]["options"]["restoreOptions"]["cloudAppsRestoreOptions"] = {
                "instanceType": "AMAZON_S3"}
            distributed_restore_json["clientType"] = value.get("client_type")
            distributed_restore_json["isMultiNodeRestore"] = True
            distributed_restore_json["noSQLGenericRestoreOptions"] = {
                "pointInTime": {
                    "time": 0
                },
                "restoreCluster": False,
                "tableMap": [
                    {
                        "fromTable": value.get("fromtable"),
                        "toTable": value.get("totable")
                    }
                ]
            }

            access_nodes = []
            for node in value.get("accessnodes"):
                client_object = self._commcell_object.clients.get(node)
                client_object._get_client_properties()
                client_id = int(client_object.client_id)
                access_node = {
                    "clientId": client_id,
                    "clientName": client_object.client_name
                }
                access_nodes.append(access_node)

            distributed_restore_json["dataAccessNodes"] = {
                "dataAccessNodes": access_nodes
            }

        request_json["taskInfo"]["subTasks"][0]["options"]["restoreOptions"]["distributedAppsRestoreOptions"] = distributed_restore_json
        return request_json
    def _restore_cosmos_option_json(self,restore_dict: dict) -> dict:
       """
       Browse for backed up data and validates DB was backed up
       """
       browse_json = {
           "opType":0,
           "queries":[{"type":0,"queryId":"0"},
                {"type":1,"queryId":"1"}],
           "paths":
               [{"path":f"/{restore_dict['srcstorageaccount']}"}],
           "options":
               {"restoreIndex":True,
                "skipIndexRestore":False,
                "hideUserHidden":True,
                "showDeletedFiles":False},
           "advOptions":{
               "stubAsData":True},
           "timeRange":
               {"toTime":0},
           "entity":
               {"applicationId":134,
                "backupsetId":restore_dict["backupsetId"],
                "clientId":restore_dict["clientId"],
                "instanceId":restore_dict["instanceId"]
                },}
       flag, response = self._cvpysdk_object.make_request('POST', self._DOBROWSE, browse_json)
       response = response.json()
       result= response['browseResponses'][0]['browseResult']['dataResultSet']
       for name in result:
           if 'displayName' in name:
               if name['displayName'] == restore_dict["sourcedatabase"]:
                   break
           else:
               raise SDKException('Response','102','DB not found in backed up data')

    def _restore_virtual_rst_option_json(self, value):
        """setter for the virtualServer restore option in restore JSON"""
        self._virtualserver_restore_json = {
            "isFileBrowse": value.get("fileBrowse")
        }

    def _restore_volume_rst_option_json(self, value):
        """setter for the volumeRst restore option in restore JSON"""
        if not isinstance(value, dict):
            raise SDKException('Instance', '101')

        self._volume_restore_json = {
            "volumeLeveRestore": value.get("volume_level_restore", False),
            "volumeLevelRestoreType": value.get("volume_level_restore_type", "PHYSICAL_VOLUME")
        }

    def _sync_restore_option_json(self, value):
        """setter for the Sync. Restore option in restore JSON"""
        if not isinstance(value, dict):
            raise SDKException('Instance', '101')

        self._sync_restore_json = {
            "PreserveModifiedFiles": True,
            "isMigration": True,
            "isSyncRestore": True,
            "paths": value.get("sync_option_paths")
        }

    @property
    def _restore_sharepoint_json(self):
        """getter for Sharepoint restore option in JSON. it is read only attribute"""
        _sharepoint_restore_json = {
            "is90OrUpgradedClient": False
        }

        return _sharepoint_restore_json

    @property
    def _json_task(self):
        """getter for the task information in JSON"""

        _taks_option_json = {
            "initiatedFrom": 2,
            "taskType": 1,
            "policyType": 0,
            "taskFlags": {
                "disabled": False
            }
        }

        return _taks_option_json

    @property
    def _json_restore_subtask(self):
        """getter for the subtask in restore JSON . It is read only attribute"""

        _subtask_restore_json = {
            "subTaskType": 3,
            "operationType": 1001
        }

        return _subtask_restore_json

    @property
    def _json_restore_by_job_subtask(self):
        """getter for the subtast in restore by job JSON"""

        _subtask_restore_by_job_json = {
            "subTaskType": 3,
            "operationType": 1005
        }

        return _subtask_restore_by_job_json

    @property
    def _json_backup_subtasks(self):
        """getter for the subtask in restore JSON . It is read only attribute"""

        _backup_subtask = {
            "subTaskType": 2,
            "operationType": 2
        }

        return _backup_subtask

    @property
    def credentials(self):
        """Getter for the instance credentials

            Returns:
                str - name of the credential associated with the instance

        """
        return self._properties.get('credentialEntity', {}).get('credentialName', '')

    @credentials.setter
    def credentials(self, credential_name):
        """Setter for the instance credentials

            Args:
                credential_name (str)  --  name of the credential to be associated with the instance

        """
        properties = self._properties
        credential_id = self._commcell_object.credentials.get(credential_name).credential_id
        credential_json = {
            "credentialId": credential_id,
            "credentialName": credential_name
        }
        properties['credentialEntity'] = credential_json
        self.update_properties(properties)

    def refresh(self):
        """Refresh the properties of the Instance."""
        self._get_instance_properties()
        self._backupsets = None
        self._subclients = None

