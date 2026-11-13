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

"""File for operating on an AWS S3 Vectors Subclient.

AwsS3VectorsSubclient is the only class defined in this file.

AwsS3VectorsSubclient:  Derived class from CloudAppsSubclient Base class, representing an
                         AWS S3 Vectors Cloud Apps subclient, and to perform operations on
                         that subclient

AwsS3VectorsSubclient:

    _get_subclient_properties()         --  Gets the properties of the AWS S3 Vectors subclient

    _get_subclient_properties_json()    --  Gets the properties JSON of the subclient

    content                             --  Gets/sets content as region/bucket path strings

    _set_content()                      --  Converts region paths to XML dicts and persists

    _build_content_item()               --  Wraps a region path in CloudDBEntity XML format

    _build_content_xml()                --  Build a CloudDBEntity XML string from region paths

    _parse_region_name()                --  Extracts a region/bucket path from a CloudDBEntity XML dict

    browse()                            --  Browse subclient backups

    restore()                           --  Restore AWS S3 Vectors data

"""
import re
from typing import Any, List, Optional

from ..casubclient import CloudAppsSubclient
from ...exception import SDKException
from ...job import Job


class AwsS3VectorsSubclient(CloudAppsSubclient):
    """
    Represents an AWS S3 Vectors Cloud Apps subclient for managing backup and restore operations.

    Content format (user-facing):
        Content is represented as a List[str] of plain region names,
        e.g. ["us-east-1", "ap-south-1"]. The SDK handles all XML wrapping
        (CloudDBEntity format) required by the underlying API internally.
    """

    @staticmethod
    def _build_content_item(content_path: str) -> dict:
        """Wrap a region/bucket path in the CloudDBEntity XML format expected by the API.

        Args:
            content_path: Region/bucket path, e.g. "us-east-1/vector-bucket".

        Returns:
            dict: A content path dict {"path": "<CloudDBEntity>...</CloudDBEntity>"}.

        #ai-gen-doc
        """
        normalized_path = content_path.strip('/')
        path_parts = normalized_path.split('/', 1)
        if len(path_parts) == 2:
            region_name, bucket_name = path_parts
            child = (
                f'<name>{bucket_name}</name>'
                f'<path>/{normalized_path}</path>'
                f'<displayName>{region_name} / {bucket_name}</displayName>'
                f'<type>24</type>'
                f'<workloadObjectType>24</workloadObjectType>'
                f'<isContainer>true</isContainer>'
            )
        else:
            child = (
                f'<name>{normalized_path}</name>'
                f'<path>/{normalized_path}</path>'
                f'<displayName>{normalized_path}</displayName>'
                f'<isContainer>true</isContainer>'
            )

        xml = f'<CloudDBEntity><children>{child}</children></CloudDBEntity>'
        return {"path": xml}

    @staticmethod
    def _build_content_xml(content_paths: List[str]) -> str:
        """Build a single CloudDBEntity XML string with bucket paths as children.

        Args:
            content_paths: Region/bucket paths to include in the payload.

        Returns:
            str: A single XML string matching the MachineBrowse content contract.

        #ai-gen-doc
        """
        children = []
        for content_path in content_paths:
            children.append(
                AwsS3VectorsSubclient._build_content_item(content_path)["path"]
                .replace('<CloudDBEntity><children>', '')
                .replace('</children></CloudDBEntity>', '')
            )

        return '<CloudDBEntity>{0}</CloudDBEntity>'.format(
            ''.join(f'<children>{child}</children>' for child in children)
        )

    @staticmethod
    def _parse_region_name(path_dict: dict) -> Optional[str]:
        """Extract a region/bucket path from a CloudDBEntity XML path dict.

        Args:
            path_dict: A content item dict returned by the API, containing
                       the CloudDBEntity XML string under the "path" key.

        Returns:
            The region/bucket path without a leading slash, or None if parsing fails.

        #ai-gen-doc
        """
        match = re.search(r'<path>([^<]+)</path>', path_dict.get('path', ''))
        return match.group(1).lstrip('/') if match else None

    def _get_subclient_properties(self) -> None:
        """Retrieve the properties specific to the AWS S3 Vectors subclient.

        #ai-gen-doc
        """
        super(AwsS3VectorsSubclient, self)._get_subclient_properties()
        self._s3vectors_content = self._subclient_properties.get('content', [])

    def _get_subclient_properties_json(self) -> dict:
        """Build the properties JSON payload for updating the AWS S3 Vectors subclient.

        Returns:
            dict: A dictionary containing all properties of the subclient
            suitable for a POST to the subclient update endpoint.

        #ai-gen-doc
        """
        subclient_json = {
            "subClientProperties": {
                "proxyClient": self._proxyClient,
                "subClientEntity": self._subClientEntity,
                "commonProperties": self._commonProperties,
                "cloudAppsSubClientProp": {
                    "instanceType": self._backupset_object._instance_object.ca_instance_type
                },
                "content": self._s3vectors_content
            }
        }
        return subclient_json

    def _set_content(self, content_paths: Optional[List[str]] = None) -> None:
        """Convert region/bucket paths to CloudDBEntity XML dicts and persist via API.

        Args:
            content_paths: List of region/bucket paths.
                          Pass None or an empty list to clear content.

        #ai-gen-doc
        """
        self._s3vectors_content = [
            self._build_content_item(path) for path in (content_paths or [])
        ]
        self._set_subclient_properties("content", self._s3vectors_content)

    @property
    def content(self) -> List[str]:
        """Get the region/bucket paths configured as content for this subclient.

        Returns:
            list: A list of paths, e.g. ``["us-east-1/vector-bucket"]``.

        #ai-gen-doc
        """
        paths = [self._parse_region_name(item) for item in self._s3vectors_content]
        return [path for path in paths if path is not None]

    @content.setter
    def content(self, content_paths: List[str]) -> None:
        """Set the region/bucket paths to back up for this subclient.

        Args:
            content_paths: A non-empty list of region/bucket path strings.

        Raises:
            SDKException: If region_names is not a non-empty list of strings.

        #ai-gen-doc
        """
        if isinstance(content_paths, list) and content_paths and all(isinstance(n, str) for n in content_paths):
            self._set_content(content_paths=content_paths)
        else:
            raise SDKException(
                'Subclient', '102',
                'Subclient content should be a non-empty list of region/bucket path strings'
            )

    def browse(self, *args: Any, **kwargs: Any) -> dict:
        """Browse the content of this AWS S3 Vectors subclient's instance backups.

        Args:
            *args: Optional positional arguments passed to the instance browse method.
            **kwargs: Optional keyword arguments passed to the instance browse method.

        Returns:
            dict: Browse results from the instance.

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
        """Restore AWS S3 Vectors data from the specified backup.

        If `paths` is not provided, the restore paths are automatically derived from
        the subclient's configured content (region names).

        Args:
            paths: List of paths to restore (e.g. ["/us-east-1"]).
                   If None, paths are derived from the subclient's content.
            overwrite: Whether to overwrite existing data during restore. Defaults to True.
            copy_precedence: The copy precedence to use. Defaults to 0 (latest backup).
            **kwargs: Additional keyword arguments forwarded to `restore_in_place`.

        Returns:
            Job: A Job object representing the submitted restore job.

        Raises:
            SDKException: If the restore operation fails or no paths can be resolved.
        """
        if paths is None:
            region_names = self.content
            if not region_names:
                raise SDKException(
                    'Subclient', '102',
                    'No content found in subclient; cannot derive restore paths'
                )
            paths = [
                path if path.startswith('/') else f'/{path}'
                for path in region_names
            ]

        return self._backupset_object._instance_object.restore_in_place(
            paths=paths,
            overwrite=overwrite,
            copy_precedence=copy_precedence,
            **kwargs
        )
