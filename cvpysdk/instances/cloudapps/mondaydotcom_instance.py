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

"""File for operating on a MondayDotCom Instance.

MondayDotComInstance is the only class defined in this file.

MondayDotComInstance: Derived class from CloudAppsInstance Base class,
representing a Monday.com Cloud Apps instance.
"""
from typing import Any, List, Optional

from ..cainstance import CloudAppsInstance


class MondayDotComInstance(CloudAppsInstance):
    """Represent a Monday.com Cloud Apps instance.

    Common Cloud Apps properties are inherited from CloudAppsInstance.
    This class adds the fixed Monday.com routing type and in-place restore.

    #ai-gen-doc
    """

    def __init__(
        self,
        agent_object: object,
        instance_name: str,
        instance_id: Optional[str] = None
    ) -> None:
        """Initialize a Monday.com instance.

        Args:
            agent_object: Agent object associated with this instance.
            instance_name: Name of the Monday.com instance.
            instance_id: Optional unique instance identifier.

        Example:
            >>> instance = MondayDotComInstance(agent, "Monday.com", "1678")

        #ai-gen-doc
        """
        self._monday_instance_type = None
        super(MondayDotComInstance, self).__init__(
            agent_object,
            instance_name,
            instance_id
        )

    def _get_instance_properties(self) -> None:
        """Retrieve and reset Monday.com instance properties.

        #ai-gen-doc
        """
        super(MondayDotComInstance, self)._get_instance_properties()
        self._monday_instance_type = 87

    @property
    def instance_type(self) -> int:
        """Return the Monday.com SDK instance type.

        Returns:
            int: Numeric instance type 87.

        Example:
            >>> instance.instance_type
            87

        #ai-gen-doc
        """
        return self._monday_instance_type

    def restore_in_place(
        self,
        paths: List[str],
        overwrite: bool = True,
        copy_precedence: int = 0,
        **kwargs: Any
    ):
        """Submit an in-place restore job for Monday.com paths.

        Args:
            paths: Monday.com paths or content entities to restore.
            overwrite: Whether to overwrite existing data.
            copy_precedence: Copy precedence for restore.
            **kwargs: Additional restore options.

        Returns:
            Job: Submitted restore job.

        Example:
            >>> job = instance.restore_in_place(["/"])

        #ai-gen-doc
        """
        return self._restore_in_place(
            paths=paths,
            overwrite=overwrite,
            copy_precedence=copy_precedence,
            **kwargs
        )
