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
Module for the Data Posture 360 Data Catalog.

The Data Catalog of a resource (``/dataSecurity/dataCatalog?resourceId=<client id>&resourceType=<type>``)
runs Solr queries against ``dcube/dynamicfederated/3/<client id>/default?isDataSecurity=true``.
Each resource type (see ``CatalogResourceType``) uses its own filter queries, tiles and grid
columns; this module sends the same queries as the page.

Classes:
    DataCatalogResource:
        Data Catalog of a single resource.

        Methods:
            __init__()                      - Initialize a DataCatalogResource.
            to_dict()                       - Get the resource id, name and type.
            search()                        - Run a Solr query on the resource index.
            get_data_hygiene()              - Get the data hygiene tile counts.
            get_size_summary()              - Get the size / item count summary bars.
            get_risk_category_count()       - Get the item count per risk category.
            get_sensitivity_level_count()   - Get the item count per sensitivity level.
            get_top_entities()              - Get the item count of the most found entities.
            get_top_locations()             - Get the item count of the largest locations.
            get_item_type_count()           - Get the item count per item type.
            get_age_count()                 - Get the item count per age bucket.
            get_size_count()                - Get the item count per size bucket.
            get_sites()                     - Get the SharePoint sites of the resource.
            get_items()                     - Get one page of the items grid.
            get_all_items()                 - Get every item of the items grid.

        Properties:
            resource_id                     - Get the resource (client) id.
            resource_type                   - Get the resource type.
            resource_name                   - Get the resource name.

    DataPostureDataCatalog:
        Manager class for the resources that have a Data Catalog.

        Methods:
            __init__()                      - Initialize the DataPostureDataCatalog manager.
            has_resource()                  - Check if a Data Catalog resource exists.
            get_resource()                  - Get a Data Catalog resource by name.
            get_resource_by_id()            - Get a Data Catalog resource by client id and type.
            filter_resources()              - Get Data Catalog resources with optional filtering.
            refresh()                       - Refresh the resources and entities caches.
            __len__()                       - Get the number of Data Catalog resources.

        Properties:
            all_resources                   - Get the list of all Data Catalog resources.
            entities                        - Get the classifier entities and their sensitivity level.
            sensitivity_entities            - Get the entity keys of each sensitivity level.
"""

import json
from typing import Any, Dict, List, Optional, TYPE_CHECKING

from .constants import (
    ARCHIVE_EXTENSIONS,
    DATA_CATALOG_ENTITY_TYPE,
    DATA_CATALOG_FACET_LIMIT,
    DATA_CATALOG_ITEMS_PAGE_SIZE,
    DOCUMENT_EXTENSIONS,
    ENTITY_KEY,
    ITEM_COUNT,
    ITEMS,
    MEDIA_EXTENSIONS,
    RESOURCE_ID,
    RESOURCE_NAME,
    SAMPLE_URL,
    SENSITIVITY_LEVEL,
    SITE_GUID,
    TEAMS_ITEM_TYPES,
    TOTAL_ITEM_COUNT,
    WORKLOAD_TYPE,
    CatalogResourceType,
    SensitivityLevel,
)
from .resources import DataPostureResources
from .utils import (
    get_response,
    normalize_facets,
    parse_buckets,
    parse_entity_details,
    parse_query_facets,
)
from ..exception import SDKException

if TYPE_CHECKING:
    from ..commcell import Commcell


_SENSITIVE_ITEMS_FILTER = 'count_entity_total_entities_extracted:[1 TO *]'
_DUPLICATE_FILES_FILTERS = [
    '{!cvduplicatefilesfilter tag=tag_data_hygiene_type select="all"}',
    'Size:[1 TO *]',
]
_COLLAPSE_VERSIONS_FILTER = "{!collapse field=CVObjectGUID sort='BackupStartTime desc'}"
_NO_ENTITY_QUERY = '(*:* AND -entities_extracted:[* TO *])'

_AGE_BUCKETS = {
    '0-3 months': '{NOW/DAY-3MONTHS TO *}',
    '3-6 months': '{NOW/DAY-6MONTHS TO NOW/DAY-3MONTHS}',
    '6-12 months': '{NOW/DAY-1YEAR TO NOW/DAY-6MONTHS}',
    '1 year+': '{* TO NOW/DAY-1YEAR}',
}
_SIZE_BUCKETS = {
    '1GB+': 'Size:{1073741824 TO *}',
    '500MB - 1GB': 'Size:{524288000 TO *} AND Size:[* TO 1073741824]',
    '100MB - 500MB': 'Size:{104857600 TO *} AND Size:[* TO 524288000]',
    '1MB - 100MB': 'Size:{1048576 TO *} AND Size:[* TO 104857600]',
    '0 - 1MB': 'Size:[* TO 1048576]',
}
_FILE_TYPES = ['document', 'media', 'archive', 'folder', 'other']
_MAIL_TYPES = ['message', 'attachment']


def _hygiene_facet(filters: Optional[List[str]] = None, sub_facets: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Build a data hygiene tile query facet over all items."""
    facet: Dict[str, Any] = {'type': 'query', 'q': '*:*'}
    if filters:
        facet['domain'] = {'filter': list(filters)}
    if sub_facets:
        facet['facet'] = dict(sub_facets)
    return facet


def _bars_facet(bar0_query: str, bar1_query: str) -> Dict[str, Any]:
    """Build the two-bar size summary facet of the File System, OneDrive and Teams Resource Type."""
    bars = {
        f'bar{index}': {'type': 'query', 'q': query, 'facet': {'size': 'sum(Size)'}}
        for index, query in enumerate((bar0_query, bar1_query))
    }
    return {
        'resource_bar0': bars['bar0'],
        'resource_bar1': bars['bar1'],
        'filtered': {'type': 'query', 'q': '*:*', 'facet': bars},
    }


def _query_facet(group: str, query: str, sub_facets: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Build a filter panel query facet (``tag_group_<group>`` excluded)."""
    facet: Dict[str, Any] = {
        'type': 'query',
        'domain': {'excludeTags': [f'tag_group_{group}', f'tag_{group}']},
        'minCount': 1,
        'q': query,
        'sort': {'count': 'desc'},
    }
    if sub_facets:
        facet['facet'] = dict(sub_facets)
    return facet


def _terms_facet(field: str, limit: int) -> Dict[str, Any]:
    """Build a filter panel terms facet (``tag_<field>`` excluded)."""
    return {
        'field': field,
        'domain': {'excludeTags': [f'tag_{field}']},
        'mincount': 1,
        'limit': limit,
        'sort': {'count': 'desc'},
        'type': 'terms',
    }


def _file_type_facets() -> Dict[str, Any]:
    """Build the file type facets of the File System, OneDrive and SharePoint."""
    documents = ' OR '.join(DOCUMENT_EXTENSIONS)
    media = ' OR '.join(MEDIA_EXTENSIONS)
    archives = ' OR '.join(ARCHIVE_EXTENSIONS)
    return {
        'type_document': _query_facet('type', f'(DocumentType:1) AND (FileExtension:({documents}))'),
        'type_media': _query_facet('type', f'(DocumentType:1) AND (FileExtension:({media}))'),
        'type_archive': _query_facet('type', f'(DocumentType:1) AND (FileExtension:({archives}))'),
        'type_folder': _query_facet('type', 'DocumentType:4'),
        'type_other': _query_facet(
            'type', f'(DocumentType:1) AND (-FileExtension:({documents} OR {media} OR {archives}))'
        ),
    }


def _mail_type_facets() -> Dict[str, Any]:
    """Build the message / attachment facets of the Exchange Resource Type."""
    return {
        'type_message': _query_facet('type', 'HasAttachment:false'),
        'type_attachment': _query_facet(
            'type', 'HasAttachment:true', {'attachment_count': 'countvals(Attachment)'}
        ),
    }


def _teams_item_type_facets() -> Dict[str, Any]:
    """Build the Teams item type facets of the Teams Resource Type."""
    queries = {4: '(TeamsItemType:10) AND (DocumentType:4)', 10: '(TeamsItemType:10) AND (DocumentType:1)'}
    return {
        f'TeamsItemType_{item_type}': _query_facet(
            'TeamsItemType', queries.get(item_type, f'TeamsItemType:{item_type}')
        )
        for item_type in TEAMS_ITEM_TYPES
    }


# Queries of the Data Catalog per resource type
_PROFILES: Dict[CatalogResourceType, Dict[str, Any]] = {
    CatalogResourceType.EXCHANGE: {
        'filter_queries': [
            '((ItemState:3333) OR (ItemState:3334) OR (ItemState:3335) OR (ItemState:1)) '
            'AND (IsVisible:true) AND (DocumentType:2)',
        ],
        'hygiene': {
            'total': _hygiene_facet(sub_facets={'mailbox_count': 'unique(OwnerName)'}),
            'hygiene_0': _hygiene_facet([_SENSITIVE_ITEMS_FILTER], {'mailbox_count': 'unique(OwnerName)'}),
            'hygiene_1': _hygiene_facet(['HasAttachment:true'], {'mailbox_count': 'unique(OwnerName)'}),
            'hygiene_2': _hygiene_facet(sub_facets={'mailbox_count': 'unique(OwnerName)'}),
            'hygiene_2_active': _hygiene_facet(
                ['ReceivedTime:[NOW-90DAYS TO *]'], {'mailbox_count': 'unique(OwnerName)'}
            ),
        },
        'size_summary': {
            'resource_mailbox_size': 'sum(Size)',
            'filtered': {
                'type': 'query',
                'q': '*:*',
                'facet': {
                    'attachment_data': {
                        'type': 'query',
                        'q': 'HasAttachment:true',
                        'facet': {'attachment_count': 'countvals(Attachment)'},
                    },
                    'mailbox_size': 'sum(Size)',
                },
            },
        },
        'location_field': 'Folder',
        'date_field': 'ReceivedTime',
        'item_type_prefix': 'type_',
        'item_types': _MAIL_TYPES,
        'item_type_facets': _mail_type_facets,
        'item_fields': 'Subject,Folder,Size,ReceivedTime,FromDisplay,ToDisplay,CCDisplay,Attachment,'
                       'OwnerName,entities_extracted,risk_category_ssv,contentid,DocumentType',
        'item_sort': None,
    },
    CatalogResourceType.FILE_SYSTEM: {
        'filter_queries': [],
        'hygiene': {
            'hygiene_0': _hygiene_facet(_DUPLICATE_FILES_FILTERS, {'IsFile': 'sum(IsFile)'}),
            'hygiene_1': _hygiene_facet(
                [
                    '((*:* -OwnerName:*) OR OwnerName:"") AND -ReadAccessSID:* AND -AllowWriteSID:* '
                    'AND -AllowFullControlSID:* AND -AllowDeleteSID:* AND -AllowListSID:* '
                    'AND -AllowModifySID:* AND -AllowExecuteSID:*',
                    'Size:[1 TO *]',
                ],
                {'IsFile': {'query': 'IsFile:1'}},
            ),
        },
        'size_summary': _bars_facet('IsFile:1', 'IsFolder:1'),
        'location_field': 'FolderName',
        'date_field': 'ModifiedTime',
        'item_type_prefix': 'type_',
        'item_types': _FILE_TYPES,
        'item_type_facets': _file_type_facets,
        'item_fields': 'FileName,Url,DocumentType,Size,AccessTime,CreatedTime,ModifiedTime,OwnerName,'
                       'entities_extracted,risk_category_ssv,contentid,AllowListUsername,'
                       'AllowWriteUsername,AllowModifyUsername',
        'item_sort': 'entities_extracted desc',
    },
    CatalogResourceType.ONEDRIVE: {
        'filter_queries': [
            '{!cvpostfilter}((IsVisible:true) AND (((ItemState:3333) OR (cistate:3333)) '
            'OR ((ItemState:1) OR (cistate:1)) OR ((ItemState:3334) OR (cistate:3334)) '
            'OR ((ItemState:3335) OR (cistate:3335))))',
            _COLLAPSE_VERSIONS_FILTER,
        ],
        'hygiene': {
            'total': _hygiene_facet(sub_facets={'mailbox_count': 'unique(OwnerName)'}),
            'hygiene_0': _hygiene_facet(sub_facets={'mailbox_count': 'unique(OwnerName)'}),
            'hygiene_1': _hygiene_facet([_SENSITIVE_ITEMS_FILTER]),
            'hygiene_2': _hygiene_facet(_DUPLICATE_FILES_FILTERS, {'mailbox_count': 'unique(OwnerName)'}),
        },
        'size_summary': _bars_facet('DocumentType:1', 'DocumentType:4'),
        'location_field': 'FolderName',
        'date_field': 'ModifiedTime',
        'item_type_prefix': 'type_',
        'item_types': _FILE_TYPES,
        'item_type_facets': _file_type_facets,
        'item_fields': 'FileName,FolderName,DocumentType,Size,OwnerName,entities_extracted,'
                       'risk_category_ssv,contentid',
        'item_sort': None,
    },
    CatalogResourceType.SHAREPOINT: {
        'filter_queries': [
            '{!cvpostfilter}((IsVisible:true) AND ((ItemState:1) OR (cistate:1)))',
            _COLLAPSE_VERSIONS_FILTER,
            '(DocumentType:1)',
        ],
        'hygiene': {
            'total_sites': _hygiene_facet(sub_facets={'site_count': 'unique(SPWebGUID)'}),
            'hygiene_0': _hygiene_facet([_SENSITIVE_ITEMS_FILTER], {'site_count': 'unique(SPWebGUID)'}),
            'hygiene_1': _hygiene_facet([_SENSITIVE_ITEMS_FILTER]),
            'hygiene_2': _hygiene_facet(_DUPLICATE_FILES_FILTERS),
        },
        'size_summary': {
            'resource_total_size': 'sum(Size)',
            'total_sites': 'unique(SPWebGUID)',
            'filtered': {
                'type': 'query',
                'q': '*:*',
                'facet': {
                    'file_count': {'type': 'query', 'q': 'DocumentType:1'},
                    'site_count': 'unique(SPWebGUID)',
                    'total_size': 'sum(Size)',
                },
            },
        },
        'location_field': 'SPObjectURL',
        'date_field': 'ModifiedTime',
        'item_type_prefix': 'type_',
        'item_types': _FILE_TYPES,
        'item_type_facets': _file_type_facets,
        'item_fields': 'FileName,SPObjectURL,OwnerID,entities_extracted,risk_category_ssv,contentid,'
                       'DocumentType,Size',
        'item_sort': None,
    },
    CatalogResourceType.TEAMS: {
        'filter_queries': [
            '{!cvpostfilter}((IsVisible:true) AND ((ItemState:3333) OR (ItemState:1) '
            'OR (ItemState:3334) OR (ItemState:3335)))',
            _COLLAPSE_VERSIONS_FILTER,
            '(TeamsItemType:[1 TO *])',
        ],
        'hygiene': {
            'total': _hygiene_facet(),
            'hygiene_0': _hygiene_facet(['TeamsItemType:50']),
            'hygiene_1': _hygiene_facet(['TeamsItemType:1']),
            'hygiene_2': _hygiene_facet([_SENSITIVE_ITEMS_FILTER]),
        },
        'size_summary': _bars_facet('(TeamsItemType:10) AND (DocumentType:1)', 'TeamsItemType:(25 OR 55 OR 60)'),
        'location_field': None,
        'date_field': 'ModifiedTime',
        'item_type_prefix': 'TeamsItemType_',
        'item_types': list(TEAMS_ITEM_TYPES),
        'item_type_facets': _teams_item_type_facets,
        'item_fields': 'TeamsItemName,TeamsItemType,TeamsConvSenderName,TeamsUserName,ModifiedTime,Size,'
                       'entities_extracted,risk_category_ssv,contentid,DocumentType',
        'item_sort': 'TeamsUserName asc',
    },
}


def _to_resource_type(resource_type: int) -> CatalogResourceType:
    """Validate a resource type and return it as ``CatalogResourceType``.

    Raises:
        SDKException: If the resource type has no Data Catalog.
    """
    try:
        return CatalogResourceType(int(resource_type))
    except (TypeError, ValueError):
        raise SDKException(
            'Response', '102',
            f'Resource type [{resource_type}] has no Data Catalog; '
            f'supported types: {[member.value for member in CatalogResourceType]}'
        )


class DataCatalogResource:
    """Data Catalog of a single Data Posture 360 resource.

    Every ``get_*`` method issues a fresh request, so results always reflect the
    current index. Counts are item counts as returned by the server.
    """

    def __init__(
        self,
        data_catalog: 'DataPostureDataCatalog',
        resource_id: int,
        resource_type: int,
        resource_name: Optional[str] = None,
    ) -> None:
        """Initialize a DataCatalogResource.

        Args:
            data_catalog: DataPostureDataCatalog manager that owns the resource.
            resource_id: Client id of the resource (``resourceId`` of the manager route).
            resource_type: Resource type, see ``CatalogResourceType``.
            resource_name: Resource name (optional, informational).

        Returns:
            None

        Raises:
            SDKException: If ``resource_type`` has no Data Catalog manager.

        Example:
            >>> resource = DataCatalogResource(commcell.data_posture.data_catalog, 5458,
            ...                                CatalogResourceType.TEAMS, 'Teams_client01')
        """
        self._data_catalog = data_catalog
        self._cvpysdk_object = data_catalog._cvpysdk_object
        self._update_response_ = data_catalog._update_response_
        self._resource_id = int(resource_id)
        self._resource_type = _to_resource_type(resource_type)
        self._resource_name = resource_name
        self._profile = _PROFILES[self._resource_type]
        self._search_url = data_catalog._services['DATA_POSTURE_DATA_CATALOG_SEARCH'] % (
            DATA_CATALOG_ENTITY_TYPE, self._resource_id
        )

    def __repr__(self) -> str:
        """Get the string representation of the resource.

        Returns:
            String with the resource name, id and type.
        """
        return (f'DataCatalogResource(name={self._resource_name!r}, id={self._resource_id}, '
                f'type={self._resource_type.name})')

    def to_dict(self) -> Dict[str, Any]:
        """Get the resource id, name and type.

        Returns:
            Dict with ``resource_id``, ``resource_name`` and ``workload_type``.

        Example:
            >>> resource.to_dict()
            {'resource_id': 5458, 'resource_name': 'CommVault_DP360Teams', 'workload_type': 8036}
        """
        return {
            RESOURCE_ID: self._resource_id,
            RESOURCE_NAME: self._resource_name,
            WORKLOAD_TYPE: int(self._resource_type),
        }

    @property
    def resource_id(self) -> int:
        """Get the resource (client) id.

        Returns:
            The client id used in the Data Catalog queries
        """
        return self._resource_id

    @property
    def resource_type(self) -> CatalogResourceType:
        """Get the resource type.

        Returns:
            The ``CatalogResourceType`` of the resource
        """
        return self._resource_type

    @property
    def resource_name(self) -> Optional[str]:
        """Get the resource name.

        Returns:
            The resource name, or None if it was not given
        """
        return self._resource_name

    def search(
        self,
        json_facet: Optional[Dict[str, Any]] = None,
        start: Optional[int] = None,
        rows: int = 0,
        facet: bool = False,
        fields: Optional[str] = None,
        sort: Optional[str] = None,
        filter_queries: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        """Run a Solr query on the resource index with the base filter queries.

        Args:
            json_facet: Solr JSON facet request (optional).
            start: Offset of the first document to return (optional).
            rows: Number of documents to return (default 0, facets only).
            facet: Send ``facet=true`` (optional).
            fields: Comma separated field list (``fl``) of the returned documents (optional).
            sort: Solr sort clause, e.g. ``"Size desc"`` (optional).
            filter_queries: Extra ``fq`` clauses added after the base ones (optional).

        Returns:
            The raw Solr response JSON (``response``, ``facets``).

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> response = resource.search(rows=5, fields='FileName,Size', filter_queries=['Size:[1 TO *]'])
            >>> response['response']['numFound']
            67003
        """
        params: List[Dict[str, Any]] = [
            {'key': 'q', 'value': '*:*'},
            {'key': 'wt', 'value': 'json'},
            {'key': 'defType', 'value': 'edismax'},
            {'key': 'useDCubeReq', 'value': True},
        ]
        if start is not None:
            params.append({'key': 'start', 'value': int(start)})
        params.append({'key': 'rows', 'value': int(rows)})
        if facet:
            params.append({'key': 'facet', 'value': True})
        if json_facet:
            params.append({'key': 'json.facet', 'value': json.dumps(json_facet, separators=(',', ':'))})
        if fields:
            params.append({'key': 'fl', 'value': fields})
        if sort:
            params.append({'key': 'sort', 'value': sort})
        for filter_query in list(self._profile['filter_queries']) + list(filter_queries or []):
            params.append({'key': 'fq', 'value': filter_query})

        return get_response(
            self._cvpysdk_object, self._update_response_, self._search_url, 'POST', {'searchParams': params}
        )

    def get_data_hygiene(self) -> Dict[str, Any]:
        """Get the data hygiene tile counts.

        The facet names are the ones the uses; their filters depend on the resource type:

        * Exchange:     ``total``; ``hygiene_0`` items with sensitive data; ``hygiene_1`` items with
          attachments; ``hygiene_2`` all items; ``hygiene_2_active`` items received in the last 90 days.
          Each holds ``count`` and ``mailbox_count``.
        * File System:  ``hygiene_0`` duplicate files (``IsFile`` = file count); ``hygiene_1`` items
          without owner or permissions (``IsFile.count`` = file count).
        * OneDrive:     ``total`` / ``hygiene_0`` all items (with ``mailbox_count`` = user count);
          ``hygiene_1`` items with sensitive data; ``hygiene_2`` duplicate files.
        * SharePoint:   ``total_sites`` all items (with ``site_count``); ``hygiene_0`` / ``hygiene_1``
          items with sensitive data; ``hygiene_2`` duplicate files.
        * Teams:        ``total``; ``hygiene_0`` items of TeamsItemType 50; ``hygiene_1`` items of
          TeamsItemType 1; ``hygiene_2`` items with sensitive data.

        Returns:
            Dict with ``total_item_count`` and one entry per facet above.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> resource.get_data_hygiene()
            {'total_item_count': 322, 'total': {'count': 322}, 'hygiene_0': {'count': 0}, ...}
        """
        return self._facet_summary(self._profile['hygiene'])

    def get_size_summary(self) -> Dict[str, Any]:
        """Get the size / item count summary.

        * Exchange:     ``resource_mailbox_size`` and ``filtered`` (``mailbox_size``,
          ``attachment_data.count`` and ``attachment_data.attachment_count``).
        * File System:  ``resource_bar0`` files and ``resource_bar1`` folders (``count``, ``size``).
        * OneDrive:     ``resource_bar0`` files and ``resource_bar1`` folders (``count``, ``size``).
        * SharePoint:   ``resource_total_size``, ``total_sites`` and ``filtered`` (``file_count``,
          ``site_count``, ``total_size``).
        * Teams:        ``resource_bar0`` files and ``resource_bar1`` TeamsItemType 25/55/60 items.

        ``filtered`` holds the same bars for the current (here: unfiltered) view. Sizes are in bytes.

        Returns:
            Dict with ``total_item_count`` and the facets above.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> resource.get_size_summary()['resource_bar0']
            {'count': 66586, 'size': 930488223}
        """
        return self._facet_summary(self._profile['size_summary'])

    def get_risk_category_count(self, limit: int = DATA_CATALOG_FACET_LIMIT) -> Dict[str, int]:
        """Get the item count per risk category.

        Args:
            limit: Maximum number of categories to return (default 10).

        Returns:
            Dict ``{risk_category_name: item_count}`` sorted by count, descending. Names match the
            ``RiskCategory`` member names (``PII``, ``PII_LINKABLE``, ...); the server can also
            return other values (e.g. ``"0"``), which are kept as is.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> resource.get_risk_category_count()
            {'PII': 220, 'PII_LINKABLE': 205, 'SECRETS': 74}
        """
        return self._terms_count('risk_category_ssv', 'risk_category_ssv', limit)

    def get_sensitivity_level_count(self) -> Dict[int, int]:
        """Get the item count per sensitivity level.

        Level 1 counts the items without any extracted entity; level N (2-4) counts the items holding
        at least one entity whose sensitivity level is N. An item can count in several levels.

        Returns:
            Dict ``{sensitivity_level: item_count}`` for every ``SensitivityLevel``. A level without
            any entity is not queried and counts 0.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> resource.get_sensitivity_level_count()
            {1: 98, 2: 10, 3: 176, 4: 220}
        """
        entity_keys = self._data_catalog.sensitivity_entities
        json_facet = {}
        for level in SensitivityLevel:
            if level == SensitivityLevel.NONE:
                query = _NO_ENTITY_QUERY
            elif entity_keys.get(int(level)):
                query = ' OR '.join(f'entities_extracted:{key}' for key in entity_keys[int(level)])
            else:
                continue
            json_facet[f'sensitivityLevel_{int(level)}'] = _query_facet('sensitivityLevel', query)

        response_json = self.search(json_facet, start=0)
        return parse_query_facets(
            response_json.get('facets') or {}, 'sensitivityLevel_', [int(level) for level in SensitivityLevel]
        )

    def get_top_entities(self, limit: int = DATA_CATALOG_FACET_LIMIT) -> Dict[str, int]:
        """Get the item count of the most found entities.

        Args:
            limit: Maximum number of entities to return (default 10).

        Returns:
            Dict ``{entity_key: item_count}`` sorted by count, descending.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> resource.get_top_entities()
            {'germany_pk': 220, 'email': 118, 'hostname': 115}
        """
        return self._terms_count('entities_extracted', 'entities_extracted', limit)

    def get_top_locations(self, limit: int = DATA_CATALOG_FACET_LIMIT) -> Dict[str, int]:
        """Get the item count of the largest locations (folders, mail folders or SharePoint URLs).

        Args:
            limit: Maximum number of locations to return (default 10).

        Returns:
            Dict ``{location: item_count}`` sorted by count, descending.

        Raises:
            SDKException: If the resource type has no location facet (Teams), or the
                API request fails or returns an error.

        Example:
            >>> resource.get_top_locations(limit=3)
            {'Inbox': 14607652, 'Inbox\\\\M063': 12663, 'Inbox\\\\M067': 12255}
        """
        field = self._profile['location_field']
        if field is None:
            raise SDKException(
                'Response', '102', f'The {self._resource_type.name} Data Catalog has no location facet'
            )
        return self._terms_count('location', field, limit)

    def get_item_type_count(self) -> Dict[Any, int]:
        """Get the item count per item type.

        Returns:
            * File System, OneDrive, SharePoint: ``{'document', 'media', 'archive', 'folder', 'other': count}``.
            * Exchange: ``{'message': count, 'attachment': count}`` (messages without / with attachments).
            * Teams: ``{teams_item_type: count}`` for every code of ``TEAMS_ITEM_TYPES``
              (code 4 counts Teams folders).

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> resource.get_item_type_count()
            {'document': 59425, 'media': 74, 'archive': 2, 'folder': 417, 'other': 0}
        """
        response_json = self.search(self._profile['item_type_facets'](), start=0)
        return parse_query_facets(
            response_json.get('facets') or {}, self._profile['item_type_prefix'], self._profile['item_types']
        )

    def get_age_count(self) -> Dict[str, int]:
        """Get the item count per age bucket (modified time; received time for Exchange).

        Returns:
            Dict ``{'0-3 months', '3-6 months', '6-12 months', '1 year+': item_count}``.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> resource.get_age_count()
            {'0-3 months': 292, '3-6 months': 30, '6-12 months': 0, '1 year+': 0}
        """
        field = self._profile['date_field']
        json_facet = {
            f'date_{bucket}': _query_facet('date', f'{field}:{time_range}')
            for bucket, time_range in _AGE_BUCKETS.items()
        }
        response_json = self.search(json_facet, start=0)
        return parse_query_facets(response_json.get('facets') or {}, 'date_', list(_AGE_BUCKETS))

    def get_size_count(self) -> Dict[str, int]:
        """Get the item count per size bucket.

        Returns:
            Dict ``{'1GB+', '500MB - 1GB', '100MB - 500MB', '1MB - 100MB', '0 - 1MB': item_count}``.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> resource.get_size_count()
            {'1GB+': 0, '500MB - 1GB': 0, '100MB - 500MB': 1, '1MB - 100MB': 19, '0 - 1MB': 302}
        """
        json_facet = {
            f'Size_{bucket}': _query_facet('Size', query) for bucket, query in _SIZE_BUCKETS.items()
        }
        response_json = self.search(json_facet, start=0)
        return parse_query_facets(response_json.get('facets') or {}, 'Size_', list(_SIZE_BUCKETS))

    def get_sites(self) -> List[Dict[str, Any]]:
        """Get the SharePoint sites of the resource.

        Returns:
            List of dicts with ``site_guid``, ``item_count`` and ``sample_url`` (one item URL of
            the site, as indexed, or None).

        Raises:
            SDKException: If the resource is not a SharePoint resource, or the API
                request fails or returns an error.

        Example:
            >>> resource.get_sites()
            [{'site_guid': '283507b4...', 'item_count': 374, 'sample_url': '\\\\MB\\\\https://.../sites/DP360-docx'}]
        """
        if self._resource_type != CatalogResourceType.SHAREPOINT:
            raise SDKException(
                'Response', '102', f'The {self._resource_type.name} Data Catalog has no site list'
            )
        json_facet = {
            'sites': {
                'type': 'terms',
                'field': 'SPWebGUID',
                'limit': -1,
                'facet': {'sample_url': {'type': 'terms', 'field': 'Url', 'limit': 1}},
            }
        }
        response_json = self.search(json_facet, facet=True)
        sites = []
        for bucket in ((response_json.get('facets') or {}).get('sites') or {}).get('buckets') or []:
            sample_urls = list(parse_buckets(bucket.get('sample_url')))
            sites.append({
                SITE_GUID: bucket.get('val'),
                ITEM_COUNT: int(bucket.get('count', 0)),
                SAMPLE_URL: sample_urls[0] if sample_urls else None,
            })
        return sites

    def get_items(
        self,
        start: int = 0,
        rows: int = DATA_CATALOG_ITEMS_PAGE_SIZE,
        sort: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Get one page of the items grid.

        The returned fields depend on the resource type (the server's item fields). Fields the
        server has no value for are missing from the item dict.

        Args:
            start: Offset of the first item (default 0).
            rows: Number of items to return (default 1000).
            sort: Solr sort clause; defaults to the page's sort (``entities_extracted desc`` for
                File System, ``TeamsUserName asc`` for Teams, none otherwise). Pass ``''`` for no sort.

        Returns:
            Dict with ``total_item_count`` and ``items`` (list of item dicts).

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> page = resource.get_items(rows=25)
            >>> page['total_item_count'], page['items'][0]['FileName']
            (67003, 'Paula Morse lots 2141.txt')
        """
        response_json = self.search(
            start=start,
            rows=rows,
            fields=self._profile['item_fields'],
            sort=self._profile['item_sort'] if sort is None else sort,
        )
        response = response_json.get('response') or {}
        return {
            TOTAL_ITEM_COUNT: int(response.get('numFound', 0)),
            ITEMS: list(response.get('docs') or []),
        }

    def get_all_items(
        self,
        max_items: Optional[int] = None,
        page_size: int = DATA_CATALOG_ITEMS_PAGE_SIZE,
        sort: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        """Get all items from the Data Catalog.

        Resources can hold millions of items; pass ``max_items`` to bound the read.

        Args:
            max_items: Stop after this many items (optional, default all).
            page_size: Items per request (default 1000).
            sort: Solr sort clause, see :meth:`get_items` (optional).

        Returns:
            List of item dicts.

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> items = resource.get_all_items(max_items=500)
            >>> len(items)
            500
        """
        items: List[Dict[str, Any]] = []
        start = 0
        while max_items is None or len(items) < max_items:
            rows = page_size if max_items is None else min(page_size, max_items - len(items))
            page = self.get_items(start=start, rows=rows, sort=sort)
            items.extend(page[ITEMS])
            start += len(page[ITEMS])
            if not page[ITEMS] or start >= page[TOTAL_ITEM_COUNT]:
                break
        return items

    def _facet_summary(self, json_facet: Dict[str, Any]) -> Dict[str, Any]:
        """Run a ``facet=true`` query and return ``total_item_count`` plus the normalized facets."""
        response_json = self.search(json_facet, facet=True)
        facets = normalize_facets(dict(response_json.get('facets') or {}))
        facets.pop('count', None)
        return {
            TOTAL_ITEM_COUNT: int((response_json.get('response') or {}).get('numFound', 0)),
            **facets,
        }

    def _terms_count(self, facet_name: str, field: str, limit: int) -> Dict[str, int]:
        """Run a terms facet query and return ``{value: count}``."""
        response_json = self.search({facet_name: _terms_facet(field, limit)}, start=0)
        return parse_buckets((response_json.get('facets') or {}).get(facet_name))


class DataPostureDataCatalog:
    """Manager class for the Data Posture 360 resources that have a Data Catalog.

    The resource list and the classifier entities are loaded
    lazily and cached until :meth:`refresh` is called.
    """

    def __init__(self, commcell: 'Commcell', resources: Optional[DataPostureResources] = None) -> None:
        """Initialize the DataPostureDataCatalog manager.

        Args:
            commcell: Commcell object used to make API requests.
            resources: Resources manager to reuse (optional).

        Returns:
            None

        Example:
            >>> from cvpysdk.commcell import Commcell
            >>> commcell = Commcell('webconsole_hostname', 'username', 'password')
            >>> data_catalog = DataPostureDataCatalog(commcell)
        """
        self._commcell = commcell
        self._cvpysdk_object = commcell._cvpysdk_object
        self._services = commcell._services
        self._update_response_ = commcell._update_response_
        self._resources_manager = resources if resources is not None else DataPostureResources(commcell)
        self._resources: List[DataCatalogResource] = []
        self._entities: Optional[List[Dict[str, Any]]] = None
        self._is_loaded = False

    def has_resource(self, resource_name: str, resource_type: Optional[int] = None) -> bool:
        """Check if a resource with a Data Catalog exists.

        Args:
            resource_name: Resource name (case-insensitive).
            resource_type: Resource type to match, see ``CatalogResourceType`` (optional).

        Returns:
            True if at least one matching resource exists, False otherwise

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> data_catalog.has_resource('CommVault_DP360Teams')
            True
        """
        return bool(self._find(resource_name, resource_type))

    def get_resource(self, resource_name: str, resource_type: Optional[int] = None) -> DataCatalogResource:
        """Get the Data Catalog of a resource by name.

        Args:
            resource_name: Resource name (case-insensitive).
            resource_type: Resource type to match, needed when the same name exists for more
                than one resource type (optional).

        Returns:
            The matching DataCatalogResource

        Raises:
            SDKException: If the API request fails, no resource matches, or
                more than one resource matches.

        Example:
            >>> teams = data_catalog.get_resource('CommVault_DP360Teams')
            >>> teams.get_risk_category_count()
        """
        matches = self._find(resource_name, resource_type)
        if not matches:
            raise SDKException('Response', '102', f'Data Catalog resource [{resource_name}] not found')
        if len(matches) > 1:
            raise SDKException(
                'Response', '102',
                f'{len(matches)} Data Catalog resources named [{resource_name}] found; pass resource_type'
            )
        return matches[0]

    def get_resource_by_id(
        self,
        resource_id: int,
        resource_type: int,
        resource_name: Optional[str] = None,
    ) -> DataCatalogResource:
        """Get the Data Catalog of a resource by client id and type, without loading the resource list.

        Args:
            resource_id: Client id of the resource
            resource_type: Resource type, see ``CatalogResourceType``.
            resource_name: Resource name (optional, informational).

        Returns:
            The DataCatalogResource

        Raises:
            SDKException: If ``resource_type`` has no Data Catalog.

        Example:
            >>> exchange = data_catalog.get_resource_by_id(1595, CatalogResourceType.EXCHANGE)
        """
        return DataCatalogResource(self, resource_id, resource_type, resource_name)

    def filter_resources(self, resource_type: Optional[int] = None) -> List[DataCatalogResource]:
        """Get Data Catalog resources with optional filtering.

        Args:
            resource_type: Keep resources of this ``CatalogResourceType`` (optional).

        Returns:
            List of DataCatalogResource objects matching the filter

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> data_catalog.filter_resources(CatalogResourceType.EXCHANGE)
        """
        return [
            resource for resource in self.all_resources
            if resource_type is None or resource.resource_type == resource_type
        ]

    def refresh(self) -> None:
        """Refresh the resource list and the classifier entities.

        Returns:
            None

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> data_catalog.refresh()
        """
        self._load_entities()

        self._resources_manager.refresh()
        supported_types = {member.value for member in CatalogResourceType}
        self._resources = [
            DataCatalogResource(self, resource.client_id, resource.workload_type, resource.name)
            for resource in self._resources_manager.all_resources
            if resource.client_id is not None and resource.workload_type in supported_types
        ]
        self._is_loaded = True

    def __len__(self) -> int:
        """Get the number of resources that have a Data Catalog.

        Returns:
            The number of Data Catalog resources
        """
        return len(self.all_resources)

    @property
    def all_resources(self) -> List[DataCatalogResource]:
        """Get the resources that have a Data Catalog, sorted by name.
        Resources without a client (cloud resources) or of a type without a Data Catalog are left out.

        Returns:
            List of DataCatalogResource objects

        Example:
            >>> for resource in data_catalog.all_resources:
            ...     print(resource.resource_name, resource.resource_type.name)
        """
        if not self._is_loaded:
            self.refresh()
        return list(self._resources)

    @property
    def entities(self) -> List[Dict[str, Any]]:
        """Get the classifier entities and their risk category and sensitivity level.

        Returns:
            List of dicts with ``entity_id``, ``entity_key``, ``entity_name``, ``entity_type``,
            ``risk_category``, ``sensitivity_level``, ``enabled`` and ``is_system_defined``

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> [entity['entity_key'] for entity in data_catalog.entities if entity['sensitivity_level'] == 2]
            ['finance_tags', 'org_80_test']
        """
        if self._entities is None:
            self._load_entities()
        return [dict(entity) for entity in self._entities]

    @property
    def sensitivity_entities(self) -> Dict[int, List[str]]:
        """Get the entity keys of each sensitivity level, as used by the sensitivity tile.
        Disabled entities are included.

        Returns:
            Dict ``{sensitivity_level: [entity_key, ...]}`` in the server order

        Raises:
            SDKException: If the API request fails or returns an error.

        Example:
            >>> data_catalog.sensitivity_entities[2]
            ['finance_tags', 'org_80_test']
        """
        levels: Dict[int, List[str]] = {}
        for entity in self.entities:
            if entity[SENSITIVITY_LEVEL] is None or not entity[ENTITY_KEY]:
                continue
            levels.setdefault(entity[SENSITIVITY_LEVEL], []).append(entity[ENTITY_KEY])
        return levels

    def _load_entities(self) -> None:
        """Load the classifier entities from ``DatasecurityGroup/RiskCategoriesEntities``.

        Raises:
            SDKException: If the API request fails or returns an error.
        """
        response_json = get_response(
            self._cvpysdk_object, self._update_response_, self._services['DATA_POSTURE_RISK_CATEGORY_ENTITIES']
        )
        self._entities = parse_entity_details(response_json)

    def _find(self, resource_name: str, resource_type: Optional[int]) -> List[DataCatalogResource]:
        """Get the Data Catalog resources matching a name and optional type.

        Args:
            resource_name: Resource name (case-insensitive).
            resource_type: Resource type to match (optional).

        Returns:
            List of matching DataCatalogResource objects
        """
        name = resource_name.lower()
        return [
            resource for resource in self.all_resources
            if (resource.resource_name or '').lower() == name
            and (resource_type is None or resource.resource_type == resource_type)
        ]
