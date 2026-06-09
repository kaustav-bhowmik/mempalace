"""Execution tests for Cursor plugin hook wrapper scripts."""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
PLUGIN_HOOKS_DIR = REPO_ROOT / ".cursor-plugin" / "hooks"
BASH = shutil.which("bash")

pytestmark = pytest.mark.skipif(
    BASH is None,
    reason="bash required for Cursor plugin hook wrapper tests",
)

SCRIPT_CASES = [
    ("mempal-hook.sh", "stop"),
    ("mempal-hook.sh", "precompact"),
]


def _shell_path(path: Path) -> str:
    return path.as_posix()


def _write_executable(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")
    path.chmod(0o755)


def _make_bin_dir(tmp_path: Path, executables: dict[str, str]) -> Path:
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name, content in executables.items():
        _write_executable(bin_dir / name, content)
    return bin_dir


def _capture_stdin_to(output_path: Path) -> str:
    return (
        'stdin_payload=""\n'
        'while IFS= read -r line || [ -n "$line" ]; do\n'
        '  stdin_payload="${stdin_payload}${line}"\n'
        "done\n"
        f'printf \'%s\' "$stdin_payload" > "{_shell_path(output_path)}"\n'
        "printf '{}\\n'\n"
    )


def _run_hook(
    script_name: str,
    hook_name: str,
    payload: str,
    bin_dir: Path,
) -> subprocess.CompletedProcess[str]:
    assert BASH is not None

    env = os.environ.copy()
    env["PATH"] = str(bin_dir)

    return subprocess.run(
        [BASH, _shell_path(PLUGIN_HOOKS_DIR / script_name), hook_name],
        input=payload,
        text=True,
        capture_output=True,
        cwd=REPO_ROOT,
        env=env,
    )


@pytest.mark.parametrize(("script_name", "hook_name"), SCRIPT_CASES)
def test_cursor_plugin_hook_wrapper_invokes_cursor_harness(
    tmp_path: Path, script_name: str, hook_name: str
) -> None:
    args_file = tmp_path / "args.txt"
    stdin_file = tmp_path / "stdin.json"

    bin_dir = _make_bin_dir(
        tmp_path,
        {
            "mempalace": (
                "#!/bin/sh\n"
                f'printf \'%s\' "$*" > "{_shell_path(args_file)}"\n'
                f"{_capture_stdin_to(stdin_file)}"
            ),
        },
    )

    payload = '{"conversation_id":"abc123","loop_count":0}'
    result = _run_hook(script_name, hook_name, payload, bin_dir)

    assert result.returncode == 0
    assert result.stdout == "{}\n"
    assert args_file.read_text(encoding="utf-8") == f"hook run --hook {hook_name} --harness cursor"
    assert stdin_file.read_text(encoding="utf-8") == payload
