"""Yandex Search API plugin for Hermes Agent.

Distributed as a standalone pip package (Hermes's "no new third-party-product
plugins in-tree" policy — see AGENTS.md in the hermes-agent repo). Install
into the same Python environment as your hermes-agent install; the
``hermes_agent.plugins`` entry point below is auto-discovered on next
startup, no directory-copying required.
"""

from __future__ import annotations

from hermes_plugin_yandex_search.provider import YandexWebSearchProvider


def register(ctx) -> None:
    """Plugin entry point — called once at Hermes startup."""
    ctx.register_web_search_provider(YandexWebSearchProvider())
