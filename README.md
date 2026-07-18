# hermes-plugin-yandex-search

Yandex Search API web-search provider for [Hermes Agent](https://github.com/NousResearch/hermes-agent).

Search-only — pairs well with Firecrawl/Tavily/Exa/Parallel for `web_extract`. Implements the `WebSearchProvider` ABC and registers as backend `yandex`.

Distributed as a standalone plugin per Hermes's third-party-plugin policy (integrations for someone else's product ship outside the core tree — see `AGENTS.md` in the hermes-agent repo).

## Why "async"?

Yandex Cloud's Search API only exposes `WebSearchAsync.Search` for API-key auth — there's no synchronous variant. This plugin submits the query, then polls the operation-status endpoint (bounded at 20s) until results are ready, then decodes the base64-encoded XML response. That adds a little latency versus other backends, but it's how the upstream API actually works.

## Install

Install into the **same Python environment as your hermes-agent installation** (not a separate venv):

```bash
source ~/.hermes/hermes-agent/.venv/bin/activate   # or wherever your hermes-agent venv lives
pip install hermes-plugin-yandex-search
```

Restart Hermes — the plugin is auto-discovered via the `hermes_agent.plugins` entry point. Since it's a third-party plugin, it needs an explicit opt-in:

```bash
hermes plugins enable yandex-search
```

(Or set `plugins.enabled` in `config.yaml` — see [Plugins overview](https://hermes-agent.nousresearch.com/user-guide/features/plugins) in the Hermes docs.)

### Installing from source (no PyPI publish yet)

```bash
source ~/.hermes/hermes-agent/.venv/bin/activate
pip install git+https://github.com/w87x/hermes-plugin-yandex-search.git
```

### Manual drop-in (no pip)

If you'd rather not use pip, copy this repo's `hermes_plugin_yandex_search/` package contents directly into `~/.hermes/plugins/web/yandex/` as `provider.py`, add a matching `__init__.py` that imports from `provider` (relative import instead of the package-qualified one used here), and a minimal `plugin.yaml`:

```yaml
name: web-yandex
version: 1.0.0
kind: backend
provides_web_providers:
  - yandex
```

This is the manual "drop-in plugin" path Hermes also supports (`~/.hermes/plugins/web/<name>/`) — see the [Web Search Provider Plugins guide](https://hermes-agent.nousresearch.com/developer-guide/web-search-provider-plugin) for the full directory-scan discovery contract.

## Configuration

```bash
# ~/.hermes/.env
YANDEX_SEARCH_API_KEY=your-api-key-here
YANDEX_FOLDER_ID=your-folder-id-here

# Optional
YANDEX_SEARCH_REGION=225            # Yandex geo region ID
YANDEX_SEARCH_LANG=LOCALIZATION_EN  # result localization
YANDEX_SEARCH_TYPE=SEARCH_TYPE_RU   # search domain (default)
```

Get an API key and folder ID at [yandex.cloud/en/services/search-api](https://yandex.cloud/en/services/search-api). Both variables are required.

```yaml
# ~/.hermes/config.yaml
web:
  backend: "yandex"          # or search_backend: "yandex" for a per-capability split
```

Not included in Hermes's web-backend auto-detection chain (it needs two credentials, not one) — set `web.backend` explicitly.

## License

MIT
