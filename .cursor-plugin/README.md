# MemPalace — Cursor Plugin

Give your AI a persistent memory — mine projects and conversations into a searchable palace backed by ChromaDB, with 30 MCP tools, auto-save hooks, and guided skills.

## Prerequisites

- Python 3.9+
- Cursor IDE with plugin support
- `mempalace-mcp` on PATH — install via:

```bash
uv tool install mempalace   # recommended
# or: pip install mempalace
```

The plugin wires MCP to `mempalace-mcp`. Without the package installed, MCP tools and hooks will not work.

## Installation

### Cursor Marketplace

After the plugin is listed, install from **Cursor Settings → Plugins → Marketplace**.

Maintainers: submit this public repo at [cursor.com/marketplace/publish](https://cursor.com/marketplace/publish).

### Local development / testing

```bash
mkdir -p ~/.cursor/plugins/local
ln -sf /path/to/mempalace ~/.cursor/plugins/local/mempalace
```

Reload Cursor (**Developer: Reload Window**), then enable the plugin under **Settings → Plugins**.

## Post-install setup

Run the **init** skill (or invoke `/init`) to complete setup — install CLI, initialize a palace, and verify MCP:

```bash
mempalace instructions init
```

## Available skills

| Skill | Description |
|-------|-------------|
| `help` | Show available commands and usage tips |
| `init` | Initialize a new memory palace |
| `search` | Semantic search across all mined memories |
| `mine` | Mine a project or conversation into your palace |
| `status` | Show palace status, room counts, and health |

## Hooks

The plugin registers two hooks automatically:

- **stop** — Saves conversation context every 15 human messages.
- **preCompact** — Mines transcript synchronously before context compaction.

Set `MEMPAL_DIR` to a directory path to run `mempalace mine` on that directory during each save trigger.

Hook logs: `~/.mempalace/hook_state/hook.log`

## MCP server

The plugin configures a local MCP server (`mempalace-mcp`) with tools for storing, searching, and managing memories. No manual `.cursor/mcp.json` setup is required when the plugin is enabled.

Manual fallback (without the plugin):

```json
{
  "mcpServers": {
    "mempalace": {
      "command": "mempalace-mcp"
    }
  }
}
```

## Support

- Repository: https://github.com/MemPalace/mempalace
- Issues: https://github.com/MemPalace/mempalace/issues
