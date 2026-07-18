"""Test-only stub of the hermes-agent host ABC this plugin subclasses.

This repo intentionally does not depend on hermes-agent being installed to
run its own unit tests — the plugin runs *inside* a real hermes-agent
process in production, where ``agent.web_search_provider`` is the genuine
module. This stub mirrors that ABC's public contract (see hermes-agent's
``agent/web_search_provider.py``) closely enough to exercise this plugin's
logic in isolation.
"""
from __future__ import annotations

import abc
import sys
import types
from typing import Any, Dict, List


class _StubWebSearchProvider(abc.ABC):
    @property
    @abc.abstractmethod
    def name(self) -> str: ...

    @property
    def display_name(self) -> str:
        return self.name

    @abc.abstractmethod
    def is_available(self) -> bool: ...

    def supports_search(self) -> bool:
        return True

    def supports_extract(self) -> bool:
        return False

    def search(self, query: str, limit: int = 5) -> Dict[str, Any]:
        raise NotImplementedError

    def extract(self, urls: List[str], **kwargs: Any) -> Any:
        raise NotImplementedError

    def get_setup_schema(self) -> Dict[str, Any]:
        return {"name": self.display_name, "badge": "", "tag": "", "env_vars": []}


if "agent" not in sys.modules:
    agent_pkg = types.ModuleType("agent")
    agent_pkg.__path__ = []  # mark as a package
    sys.modules["agent"] = agent_pkg

if "agent.web_search_provider" not in sys.modules:
    wsp_module = types.ModuleType("agent.web_search_provider")
    wsp_module.WebSearchProvider = _StubWebSearchProvider
    sys.modules["agent.web_search_provider"] = wsp_module
    sys.modules["agent"].web_search_provider = wsp_module
