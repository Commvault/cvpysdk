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

"""File for operating on a Virtual Server Nutanix Prism Central Instance.

nutanixpcinstance is the only class defined in this file.

nutanixpcinstance:          Derived class from VirtualServerInstance
                            Base class, representing a Nutanix Prism
                            Central instance, and to perform operations
                            on that instance

    __init__(self, agent, name, iid)    --  initialize object of Nutanix
                                            Prism Central Instance object
                                            associated with the VirtualServer
                                            Instance

    _get_instance_properties()          --  VirtualServerInstance class method
                                            overwritten to get Nutanix Prism
                                            Central-specific instance properties
                                            as well

    _get_instance_properties_json()     --  get all instance related
                                            properties of this subclient.

"""

from ..vsinstance import VirtualServerInstance
from ...exception import SDKException
from ...instance import Instance


class nutanixpcinstance(VirtualServerInstance):
    """Class for representing Nutanix Prism Central instance of the Virtual Server agent"""

    def __init__(self, agent, name, iid):
        """Initialize the Instance object for the given Virtual Server instance

        Args:
            agent               (object)    --  the instance of the agent class

            name                (str)       --  the name of the instance

            iid                 (int)       --  the instance id

        """
        self._prism_central = None
        self._username = None
        self._server_name = []
        # Nutanix vendor id – same family as AHV (adjust if you use a different id)
        self._vendor_id = 36

        super(nutanixpcinstance, self).__init__(agent, name, iid)

    def _get_instance_properties(self):
        """Get the properties of this instance

        Raise:
            SDKException:
                if response is not empty
                if response is not success
        """

        super(nutanixpcinstance, self)._get_instance_properties()

        # Commvault often uses the same 'vmwareVendor' structure for multiple hypervisors,
        # including Nutanix. We just reuse that here, but treat the domainName as
        # the Prism Central FQDN / hostname.
        if "vmwareVendor" in self._virtualserverinstance:
            self._prism_central = self._virtualserverinstance['vmwareVendor'][
                'virtualCenter'].get('domainName')

        if 'virtualServerInstance' in self._properties:
            _member_servers = self._properties["virtualServerInstance"] \
                ["associatedClients"]["memberServers"]
            for _each_client in _member_servers:
                client = _each_client['client']
                if 'clientName' in client:
                    self._server_name.append(str(client['clientName']))

    def _get_instance_properties_json(self):
        """Get all instance related properties of this subclient.

        Returns:
            dict - all instance properties put inside a dict

        """
        instance_json = {
            "instanceProperties": {
                "isDeleted": False,
                "instance": self._instance,
                "instanceActivityControl": self._instanceActivityControl,
                "virtualServerInstance": {
                    "vsInstanceType": self._virtualserverinstance['vsInstanceType'],
                    "associatedClients": self._virtualserverinstance['associatedClients'],
                    "vmwareVendor": {
                        # For Prism Central, the same vendor block is used. The
                        # actual domain / FQDN is stored under virtualCenter.domainName.
                        # This structure is filled in by the service based on
                        # the instance metadata.
                    }
                }
            }
        }
        return instance_json

    @property
    def server_host_name(self):
        """Return the associated clients with the instance."""
        return self._server_name

    @property
    def prism_central(self):
        """Returns the Prism Central FQDN / hostname of the instance."""
        return self._prism_central

    @property
    def username(self):
        """Returns the username used to connect to Prism Central."""
        return self._username
