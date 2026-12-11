# -*- coding: utf-8 -*-

"""Shopify Cloud Apps subclient support."""

from typing import Any, List, Optional

from ..casubclient import CloudAppsSubclient
from ...exception import SDKException
from ...job import Job


class ShopifySubclient(CloudAppsSubclient):
    """Represents the default subclient for the Shopify Universal Workload."""

    def _get_subclient_properties(self) -> None:
        super(ShopifySubclient, self)._get_subclient_properties()
        self._shopify_content = self._subclient_properties.get("content", [])

    def _get_subclient_properties_json(self) -> dict:
        return {
            "subClientProperties": {
                "proxyClient": self._proxyClient,
                "subClientEntity": self._subClientEntity,
                "commonProperties": self._commonProperties,
                "cloudAppsSubClientProp": {
                    "instanceType": self._backupset_object._instance_object.ca_instance_type
                },
                "content": self._shopify_content,
            }
        }

    @property
    def content(self) -> List[str]:
        """Return configured Shopify paths as strings."""
        values = []
        for item in self._shopify_content:
            if isinstance(item, dict):
                values.append(item.get("path", ""))
            elif isinstance(item, str):
                values.append(item)
        return [value for value in values if value]

    @content.setter
    def content(self, items: List[str]) -> None:
        if not isinstance(items, list) or not items or not all(isinstance(item, str) for item in items):
            raise SDKException(
                "Subclient",
                "102",
                "Subclient content should be a non-empty list of Shopify paths",
            )
        self._shopify_content = [{"path": item} for item in items]
        self._set_subclient_properties("content", self._shopify_content)

    def restore(
        self,
        paths: Optional[List[str]] = None,
        overwrite: bool = True,
        copy_precedence: int = 0,
        **kwargs: Any
    ) -> Job:
        """Restore Shopify data from backup, defaulting to the store root."""
        paths = paths or ["/"]
        return self._backupset_object._instance_object.restore_in_place(
            paths=paths,
            overwrite=overwrite,
            copy_precedence=copy_precedence,
            **kwargs
        )
