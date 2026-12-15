"""fetch_body's shell script run for real under sh with stub wget/head (ADR-0018
amendment). Why: the fake docker client only proves we build the argv we think;
these prove the pipeline itself — cap enforced in-container, a wget failure
yielding an empty body with exit 0, a missing head reported as 'could not run'.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest

from gluetun_monitor.connectivity import fetch_body
from gluetun_monitor.docker_client import ExecResult

pytestmark = pytest.mark.skipif(shutil.which("sh") is None, reason="needs sh")


class ShellClient:
    """exec_run that really runs the argv with PATH limited to a stub dir."""

    def __init__(self, bindir: Path) -> None:
        self.bindir = bindir
        self.calls: list[list[str]] = []

    def exec_run(self, name_or_id: str, cmd: list[str]) -> ExecResult:
        self.calls.append(cmd)
        env = {"PATH": str(self.bindir)}
        p = subprocess.run(cmd, capture_output=True, text=True, env=env, check=False)
        return ExecResult(p.returncode, p.stdout + p.stderr)


def _stub(bindir: Path, name: str, body: str) -> None:
    f = bindir / name
    f.write_text("#!/bin/sh\n" + body + "\n")
    f.chmod(0o755)


def _link_tools(bindir: Path) -> None:
    for tool in ("sh", "cat", "dd"):
        found = shutil.which(tool)
        assert found
        (bindir / tool).symlink_to(found)


@pytest.fixture
def bindir(tmp_path: Path) -> Path:
    d = tmp_path / "bin"
    d.mkdir()
    _link_tools(d)
    return d


def _head_stub(bindir: Path) -> None:
    # minimal head -c N via dd, so the test needs no real head
    _stub(bindir, "head", 'dd bs=1 count="$2" 2>/dev/null')


def test_script_returns_body_and_passes_args(bindir: Path) -> None:
    _stub(bindir, "wget", 'printf "%s|%s|%s" "$4" "$5" "$7"')  # -q -O - --timeout=.. --tries=.. -- URL
    _head_stub(bindir)
    body, why = fetch_body(ShellClient(bindir), "c", "http://x.example/a", 7, 3, 1000)  # type: ignore[arg-type]
    assert why == ""
    assert body == "--timeout=7|--tries=3|http://x.example/a"


def test_cap_is_enforced_in_container(bindir: Path) -> None:
    _stub(bindir, "wget", 'i=0; while [ $i -lt 50 ]; do printf "0123456789"; i=$((i+1)); done')
    _head_stub(bindir)
    body, _ = fetch_body(ShellClient(bindir), "c", "http://x.example", 5, 1, 64)  # type: ignore[arg-type]
    assert body is not None
    assert len(body) == 64


def test_wget_failure_is_an_empty_body_with_exit_zero(bindir: Path) -> None:
    _stub(bindir, "wget", "echo 'wget: bad address' >&2; exit 1")
    _head_stub(bindir)
    body, why = fetch_body(ShellClient(bindir), "c", "http://x.example", 5, 1, 64)  # type: ignore[arg-type]
    assert body == ""  # wget's stderr is NOT mistaken for body content
    assert why == ""


def test_missing_head_is_could_not_run(bindir: Path) -> None:
    _stub(bindir, "wget", "echo hi")
    body, why = fetch_body(ShellClient(bindir), "c", "http://x.example", 5, 1, 64)  # type: ignore[arg-type]
    assert body is None
    assert "could not run" in why
