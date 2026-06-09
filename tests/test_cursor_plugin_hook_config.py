"""Schema tests for Cursor plugin hook config."""

import json
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
HOOK_CONFIG = REPO_ROOT / ".cursor-plugin" / "hooks" / "hooks.json"
PLUGIN_MANIFEST = REPO_ROOT / ".cursor-plugin" / "plugin.json"

EXPECTED_EVENTS = ("stop", "preCompact")


@pytest.fixture(scope="module")
def hook_config() -> dict:
    return json.loads(HOOK_CONFIG.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def plugin_manifest() -> dict:
    return json.loads(PLUGIN_MANIFEST.read_text(encoding="utf-8"))


def test_cursor_hook_config_version(hook_config: dict) -> None:
    assert hook_config.get("version") == 1


@pytest.mark.parametrize("event", EXPECTED_EVENTS)
def test_cursor_hook_events_declared(hook_config: dict, event: str) -> None:
    hooks = hook_config.get("hooks", {})
    assert event in hooks, f"missing event {event!r} in Cursor hook config"
    entries = hooks[event]
    assert isinstance(entries, list) and entries, f"no entries declared for {event}"
    assert len(entries) == 1, f"{event} expected exactly one entry"


@pytest.mark.parametrize("event", EXPECTED_EVENTS)
def test_cursor_hook_commands_use_plugin_root(hook_config: dict, event: str) -> None:
    command = hook_config["hooks"][event][0]["command"]
    assert "${CURSOR_PLUGIN_ROOT}" in command
    assert "mempal-hook.sh" in command
    assert "bash" in command


def test_cursor_hook_manifest_paths(plugin_manifest: dict) -> None:
    assert plugin_manifest["hooks"] == ".cursor-plugin/hooks/hooks.json"
    assert plugin_manifest["mcpServers"] == ".cursor-plugin/mcp.json"
    assert plugin_manifest["skills"] == ".cursor-plugin/skills/"
