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
File for operating on a Virtual Server OpenNebula subclient.

OpenNebulaSubclient is the only class defined in this file.

OpenNebulaSubclient: Derived class from VirtualServerSubclient Base class, representing an
                     OpenNebula subclient, and to perform operations on that subclient

OpenNebulaSubclient:

    __init__(backupset_object, subclient_name, subclient_id)    --  initialize the subclient

    full_vm_restore_in_place()                                  --  restores the VMs in place

"""

from ..vssubclient import VirtualServerSubclient


class OpenNebulaSubclient(VirtualServerSubclient):
    """Represents an OpenNebula virtual server subclient."""

    def __init__(self, backupset_object, subclient_name, subclient_id=None):
        """Initialize the OpenNebulaSubclient.

        Args:
            backupset_object (object)  --  instance of the backupset class
            subclient_name   (str)     --  name of the subclient
            subclient_id     (str)     --  id of the subclient (optional)
        """
        super(OpenNebulaSubclient, self).__init__(backupset_object, subclient_name, subclient_id)
        self.diskExtension = ["qcow2", "raw", "img", "none"]

    def full_vm_restore_in_place(self, vm_to_restore=None, destination_client=None, proxy_client=None,
                                 overwrite=True, power_on=True, copy_precedence=0):
        """Restores the full VMs in the input list to their original location.

        Args:
            vm_to_restore       (list)  --  list of VMs to restore (all VMs if None)
            destination_client  (str)   --  OpenNebula hypervisor client name
            proxy_client        (str)   --  access node to use for the restore
            overwrite           (bool)  --  overwrite the existing VM
            power_on            (bool)  --  power on the restored VM
            copy_precedence     (int)   --  copy precedence value

        Returns:
            object  --  instance of the Job class for this restore job

        Raises:
            SDKException:
                if the restore job failed to start or the response is not successful

        Example:
            >>> job = subclient.full_vm_restore_in_place(['vm1'], proxy_client='access_node1')
            >>> job.wait_for_completion()
        """
        restore_option = {}

        if proxy_client is not None:
            restore_option['client_name'] = proxy_client

        if vm_to_restore and not isinstance(vm_to_restore, list):
            vm_to_restore = [vm_to_restore]

        self._set_restore_inputs(
            restore_option,
            in_place=True,
            vm_to_restore=self._set_vm_to_restore(vm_to_restore),
            destination_client=destination_client,
            unconditional_overwrite=overwrite,
            power_on=power_on,
            copy_precedence=copy_precedence,
            volume_level_restore=1
        )

        request_json = self._prepare_fullvm_restore_json(restore_option)
        return self._process_restore_response(request_json)
