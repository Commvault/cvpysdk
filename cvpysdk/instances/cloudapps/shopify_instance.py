# -*- coding: utf-8 -*-

"""Shopify Cloud Apps instance support."""

from typing import Any, List, Optional

from ..cainstance import CloudAppsInstance


class ShopifyInstance(CloudAppsInstance):
    """Represents a Shopify Universal Workload instance."""

    def restore_in_place(
        self,
        paths: Optional[List[str]] = None,
        overwrite: bool = True,
        copy_precedence: int = 0,
        **kwargs: Any
    ):
        """Submit an in-place Shopify restore job from the selected paths."""
        return self._restore_in_place(
            paths=paths or ['/'],
            overwrite=overwrite,
            copy_precedence=copy_precedence,
            **kwargs
        )
