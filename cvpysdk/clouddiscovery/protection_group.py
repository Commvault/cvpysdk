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
Module for operating on a cloud discovery protection group.

The protection group id is the id of the subclient that backs the group, so a
backup is triggered through the Subclient backup action.

Classes:
    ProtectionGroup:
        Methods:
            __init__()      - Initialize a ProtectionGroup instance.
            backup()        - Run a backup job for the protection group.

        Properties:
            protection_group_id - Get the protection group id.
"""
from typing import TYPE_CHECKING

from ..exception import SDKException
from ..job import Job

if TYPE_CHECKING:
    from ..commcell import Commcell


class ProtectionGroup:
    """Represents a cloud discovery protection group."""

    BACKUP_LEVELS = ('FULL', 'INCREMENTAL', 'DIFFERENTIAL', 'SYNTHETIC_FULL')

    def __init__(self, commcell_object: 'Commcell', protection_group_id: int) -> None:
        """Initialize a ProtectionGroup instance.

        Args:
            commcell_object: Commcell class instance.
            protection_group_id: Protection group id (same as the backing subclient id).
        """
        self._commcell_object = commcell_object
        self._cvpysdk_object = commcell_object._cvpysdk_object
        self._services = commcell_object._services
        self._protection_group_id = int(protection_group_id)

    @property
    def protection_group_id(self) -> int:
        """Returns the protection group id."""
        return self._protection_group_id

    def backup(self, backup_level: str = 'Full', notify_user: bool = True) -> Job:
        """Run a backup job for the protection group.

        Args:
            backup_level: Backup level - Full, Incremental, Differential or Synthetic_full.
            notify_user: Notify the user on job completion.

        Returns:
            Job: Job instance of the backup job.

        Raises:
            SDKException: If the backup level is invalid, the request fails or no job id is returned.

        Example:
            >>> job = ProtectionGroup(commcell, 27).backup('Full')
            >>> job.wait_for_completion()
        """
        backup_level = backup_level.upper()
        if backup_level not in self.BACKUP_LEVELS:
            raise SDKException('Subclient', '103')

        notify_user = str(bool(notify_user)).lower()
        url = self._services['SUBCLIENT_BACKUP'] % (
            self._protection_group_id,
            '%s&notifyUserOnJobCompletion=%s' % (backup_level, notify_user)
        )
        payload = {
            "backupLevel": backup_level,
            "notifyUserOnJobCompletion": notify_user == 'true'
        }

        flag, response = self._cvpysdk_object.make_request('POST', url, payload)

        if not flag:
            raise SDKException('Response', '101', self._commcell_object._update_response_(response.text))
        if not response.json():
            raise SDKException('Response', '102')

        job_ids = response.json().get('jobIds')
        if not job_ids:
            raise SDKException('Response', '102', 'jobId not found in backup response')
        return Job(self._commcell_object, int(job_ids[0]))
