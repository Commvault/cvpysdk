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

"""File for operating on a MondayDotCom Subclient.

MondayDotComSubclient: Derived class from CloudAppsSubclient Base class,
representing a Monday.com subclient.
"""
import re
from typing import Any, List, Optional
from xml.sax.saxutils import escape, unescape

from ..casubclient import CloudAppsSubclient
from ...exception import SDKException
from ...job import Job


class MondayDotComSubclient(CloudAppsSubclient):
    """Represent a Monday.com Cloud Apps subclient.

    Content is exposed as plain Monday.com path strings and converted to
    CloudDBEntity XML for Commvault API properties.

    #ai-gen-doc
    """

    @staticmethod
    def _build_content_item(item_name: str) -> dict:
        """Wrap a Monday.com path in CloudDBEntity XML.

        Args:
            item_name: Monday.com entity path.

        Returns:
            dict: API content item containing CloudDBEntity XML.

        Example:
            >>> MondayDotComSubclient._build_content_item("/")
            {'path': '<CloudDBEntity><path>/</path></CloudDBEntity>'}

        #ai-gen-doc
        """
        if not item_name.startswith('/'):
            item_name = '/' + item_name
        xml = '<CloudDBEntity><path>{0}</path></CloudDBEntity>'.format(escape(item_name))
        return {'path': xml}

    @staticmethod
    def _build_content_xml(item_names: List[str]) -> str:
        """Build Monday.com CloudDBEntity XML from item paths.

        Args:
            item_names: Monday.com entity paths.

        Returns:
            str: CloudDBEntity XML string.

        Example:
            >>> MondayDotComSubclient._build_content_xml(["/"])

        #ai-gen-doc
        """
        if not item_names:
            item_names = ['/']
        return ''.join(
            MondayDotComSubclient._build_content_item(name)['path']
            for name in item_names
        )

    @staticmethod
    def _parse_item_name(path_dict: dict) -> Optional[str]:
        """Extract a Monday.com path from a CloudDBEntity item.

        Args:
            path_dict: API content item dictionary.

        Returns:
            str | None: Extracted path, or None if not present.

        #ai-gen-doc
        """
        path = path_dict.get('path', '')
        match = re.search(r'<path>([^<]+)</path>', path)
        return unescape(match.group(1)) if match else None

    def _get_subclient_properties(self) -> None:
        """Retrieve Monday.com subclient properties.

        #ai-gen-doc
        """
        super(MondayDotComSubclient, self)._get_subclient_properties()
        self._mondaydotcom_content = self._subclient_properties.get('content', [])

    def _get_subclient_properties_json(self) -> dict:
        """Build the Monday.com subclient properties payload.

        Returns:
            dict: API subclient properties payload.

        #ai-gen-doc
        """
        return {
            'subClientProperties': {
                'proxyClient': self._proxyClient,
                'subClientEntity': self._subClientEntity,
                'commonProperties': self._commonProperties,
                'cloudAppsSubClientProp': {
                    'instanceType': self._backupset_object._instance_object.ca_instance_type
                },
                'content': self._mondaydotcom_content
            }
        }

    def _set_content(self, items: Optional[List[str]] = None) -> None:
        """Convert Monday.com paths to CloudDBEntity XML and persist.

        Args:
            items: Monday.com paths to protect.

        #ai-gen-doc
        """
        self._mondaydotcom_content = [
            self._build_content_item(item) for item in (items or ['/'])
        ]
        self._set_subclient_properties('content', self._mondaydotcom_content)

    @property
    def content(self) -> List[str]:
        """Get configured Monday.com content paths.

        Returns:
            list[str]: Plain Monday.com paths.

        #ai-gen-doc
        """
        names = [self._parse_item_name(item) for item in self._mondaydotcom_content]
        return [name for name in names if name is not None]

    @content.setter
    def content(self, items: List[str]) -> None:
        """Set Monday.com content paths.

        Args:
            items: Non-empty list of Monday.com path strings.

        Raises:
            SDKException: If content is not a non-empty list of strings.

        #ai-gen-doc
        """
        if not isinstance(items, list) or not items:
            raise SDKException(
                'Subclient', '102',
                'Subclient content should be a non-empty list of MondayDotCom path strings'
            )

        if all(isinstance(item, str) for item in items):
            self._set_content(items=items)
            return

        # _set_subclient_properties assigns the normalized CloudDBEntity list
        # through this descriptor before posting the subclient properties.
        if all(isinstance(item, dict) and isinstance(item.get('path'), str) for item in items):
            self._mondaydotcom_content = items
            return

        raise SDKException(
            'Subclient', '102',
            'Subclient content should be a non-empty list of MondayDotCom path strings'
        )

    def browse(self, *args: Any, **kwargs: Any) -> dict:
        """Browse Monday.com backup content.

        Args:
            *args: Positional arguments passed to instance browse.
            **kwargs: Keyword arguments passed to instance browse.

        Returns:
            dict: Browse results.

        #ai-gen-doc
        """
        return self._backupset_object._instance_object.browse(*args, **kwargs)

    def restore(
        self,
        paths: Optional[List[str]] = None,
        overwrite: bool = True,
        copy_precedence: int = 0,
        **kwargs: Any
    ) -> Job:
        """Restore Monday.com data in place.

        Args:
            paths: Monday.com paths to restore. Uses subclient content if omitted.
            overwrite: Whether to overwrite existing data.
            copy_precedence: Copy precedence for restore.
            **kwargs: Additional restore options.

        Returns:
            Job: Submitted restore job.

        Raises:
            SDKException: If no restore paths can be resolved.

        #ai-gen-doc
        """
        if paths is None:
            paths = self.content
            if not paths:
                raise SDKException(
                    'Subclient', '102',
                    'No content found in subclient; cannot derive restore paths'
                )

        return self._backupset_object._instance_object.restore_in_place(
            paths=paths,
            overwrite=overwrite,
            copy_precedence=copy_precedence,
            **kwargs
        )
