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
File for operating on a Virtual Server OpenNebula instance.

OpenNebulaInstance is the only class defined in this file.

OpenNebulaInstance: Derived class from VirtualServerInstance Base class, representing an
                    OpenNebula instance, and to perform operations on that instance

OpenNebulaInstance:

    __init__(agent_object, instance_name, instance_id)  --  initialize object of OpenNebula
                                                            Instance object associated with the
                                                            VirtualServer Instance

    _get_instance_properties()                          --  VirtualServer Instance class method
                                                            overwritten to get OpenNebula specific
                                                            instance properties as well

    _get_instance_properties_json()                     --  get the all instance related properties

    server_host_name                                    --  host name of the OpenNebula front-end

    server_name                                         --  client name of the OpenNebula hypervisor

"""

from typing import TYPE_CHECKING, List

from ..vsinstance import VirtualServerInstance

if TYPE_CHECKING:
    from ...agent import Agent


class OpenNebulaInstance(VirtualServerInstance):
    """Represents an OpenNebula instance of the Virtual Server agent."""

    def __init__(self, agent: 'Agent', instance_name: str, instance_id: str = None) -> None:
        """Initialize an OpenNebulaInstance object.

        Args:
            agent:          instance of the Agent class
            instance_name:  name of the OpenNebula instance
            instance_id:    id of the instance (optional)

        Example:
            >>> instance = agent.instances.get('OpenNebula')
            >>> instance.server_host_name
            ['one-frontend.example.com']
        """
        super(OpenNebulaInstance, self).__init__(agent, instance_name, instance_id)

        self._vendor_id = 37
        self._server_name = [self._virtualserverinstance['associatedClients']['memberServers'][0]['client'].get('clientName')]
        self._server_host_name = [self._virtualserverinstance['vmwareVendor']['virtualCenter']['domainName']]

    def _get_instance_properties(self) -> None:
        """Retrieve and update the properties of this OpenNebula instance.

        Raises:
            SDKException: if the response is empty or the request is not successful
        """
        super(OpenNebulaInstance, self)._get_instance_properties()

    def _get_instance_properties_json(self) -> dict:
        """Construct the JSON representation of this instance's properties.

        Returns:
            dict: all instance related properties
        """
        instance_json = {
            "instanceProperties": {
                "isDeleted": False,
                "instance": self._instance,
                "instanceActivityControl": self._instanceActivityControl,
                "virtualServerInstance": {
                    "vsInstanceType": self._virtualserverinstance['vsInstanceType'],
                    "associatedClients": self._virtualserverinstance['associatedClients']
                }
            }
        }
        return instance_json

    @property
    def server_host_name(self) -> List[str]:
        """Get the host name(s) of the OpenNebula front-end."""
        return self._server_host_name

    @server_host_name.setter
    def server_host_name(self, value: list) -> None:
        """Set the host name(s) of the OpenNebula front-end."""
        self._server_host_name = value

    @property
    def server_name(self) -> List[str]:
        """Get the client name(s) of the OpenNebula hypervisor."""
        return self._server_name
