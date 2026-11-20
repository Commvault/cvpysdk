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
Module for the Data Posture 360 container.

Classes:
    DataPosture:
        Single entry point for the Data Posture 360 managers.

        Methods:
            __init__()      - Initialize the DataPosture container.
            refresh()       - Clear the cached managers.

        Properties:
            overview        - Get the Overview manager.
            resources       - Get the Resources manager.
            data_catalog    - Get the Data Catalog manager.
            policies        - Get the Policies manager.
"""

from typing import Optional, TYPE_CHECKING

from .data_catalog import DataPostureDataCatalog
from .overview import DataPostureOverview
from .policies import DataPosturePolicies
from .resources import DataPostureResources

if TYPE_CHECKING:
    from ..commcell import Commcell


class DataPosture:
    """Container for the Data Posture 360 managers.

    Managers are created on first access and cached until :meth:`refresh`.
    The Data Catalog manager reuses the container's Resources manager.
    """

    def __init__(self, commcell: 'Commcell') -> None:
        """Initialize the DataPosture container.

        Args:
            commcell: Commcell object used to make API requests.

        Returns:
            None

        Example:
            >>> data_posture = commcell.data_posture
        """
        self._commcell = commcell
        self._overview: Optional[DataPostureOverview] = None
        self._resources: Optional[DataPostureResources] = None
        self._data_catalog: Optional[DataPostureDataCatalog] = None
        self._policies: Optional[DataPosturePolicies] = None

    def __repr__(self) -> str:
        """Get the string representation of the container.

        Returns:
            String representation of this object.

        Example:
            >>> print(commcell.data_posture)
        """
        return 'DataPosture class instance for Commcell'

    @property
    def overview(self) -> DataPostureOverview:
        """Get the Data Posture 360 Overview manager.

        Returns:
            DataPostureOverview object.

        Example:
            >>> score = commcell.data_posture.overview.get_risk_score()
        """
        if self._overview is None:
            self._overview = DataPostureOverview(self._commcell)
        return self._overview

    @property
    def resources(self) -> DataPostureResources:
        """Get the Data Posture 360 Resources manager.

        Returns:
            DataPostureResources object.

        Example:
            >>> print(len(commcell.data_posture.resources))
        """
        if self._resources is None:
            self._resources = DataPostureResources(self._commcell)
        return self._resources

    @property
    def data_catalog(self) -> DataPostureDataCatalog:
        """Get the Data Posture 360 Data Catalog manager.

        Returns:
            DataPostureDataCatalog object.

        Example:
            >>> teams = commcell.data_posture.data_catalog.get_resource('CommVault_DP360Teams')
        """
        if self._data_catalog is None:
            self._data_catalog = DataPostureDataCatalog(self._commcell, resources=self.resources)
        return self._data_catalog

    @property
    def policies(self) -> DataPosturePolicies:
        """Get the Data Posture 360 Policies manager.

        Returns:
            DataPosturePolicies object.

        Example:
            >>> policy = commcell.data_posture.policies.get_policy('GDPR PHI')
        """
        if self._policies is None:
            self._policies = DataPosturePolicies(self._commcell)
        return self._policies

    def refresh(self) -> None:
        """Clear the cached managers so they are recreated on next access.

        Returns:
            None

        Example:
            >>> commcell.data_posture.refresh()
        """
        self._overview = None
        self._resources = None
        self._data_catalog = None
        self._policies = None
