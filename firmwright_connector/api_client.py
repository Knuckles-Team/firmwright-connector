"""The Firmwright CLI vectors, generated from the connector brief.

The SDK serves one MCP tool per public method. Every run is bounded by a timeout
setting, runs in a sandbox the run creates and cleans, and collects the declared
artifact patterns from the sandbox into the result.
"""

import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any

from scion_sdk.config import setting
from scion_sdk.exceptions import RefusalError


def _require_argument(value: str, name: str) -> None:
    """Refuse an empty argument with the code the contracts declare, before any run."""
    if value == "":
        raise RefusalError("INVALID_ARGUMENT", f"the argument {name!r} is empty")


def _command(binary: str) -> str:
    """The executable of one named binary, from its setting with the brief's default."""
    names = {
        "arduino": setting("FIRMWRIGHT_COMMAND", "arduino-cli"),
        "espidf": setting("FIRMWRIGHT_IDF_COMMAND", "idf.py"),
    }
    name = names[binary]
    if shutil.which(name) is None:
        raise RefusalError("CLI_NOT_FOUND", f"the executable {name!r} is not on PATH")
    return name


def _run(
    binary: str,
    vector: list[str],
    inputs: dict[str, str],
    artifacts: tuple[str, ...],
) -> dict[str, Any]:
    """One bounded run in the sandbox the run creates; the artifacts come back by name."""
    bound = setting("FIRMWRIGHT_TIMEOUT", 300)
    with tempfile.TemporaryDirectory(prefix="firmwright-") as sandbox:
        root = Path(sandbox)
        for file, text in inputs.items():
            (root / file).write_text(text, encoding="utf-8")
        try:
            done = subprocess.run(
                [_command(binary), *vector],
                cwd=root,
                timeout=bound,
                capture_output=True,
                text=True,
                check=False,
            )
        except subprocess.TimeoutExpired:
            raise RefusalError(
                "TIMEOUT", f"the run exceeded {bound} seconds and was killed"
            ) from None
        found = {}
        for pattern in artifacts:
            for path in sorted(root.glob(pattern)):
                found[path.name] = path.read_text(encoding="utf-8", errors="replace")
        return {"exit_code": done.returncode, "stdout": done.stdout, "artifacts": found}


class Api:
    """One method per Firmwright CLI vector."""

    def compile_sketch(self, sketch: str) -> dict[str, Any]:
        """Compile an Arduino sketch and report its size."""
        _require_argument(sketch, "sketch")
        return _run(
            "arduino",
            ["compile", sketch],
            inputs={},
            artifacts=("*.bin", "*.hex", "*.elf"),
        )

    def board_list(self) -> dict[str, Any]:
        """List connected boards and their ports."""
        return _run(
            "arduino",
            ["board", "list"],
            inputs={},
            artifacts=(),
        )

    def board_listall(self) -> dict[str, Any]:
        """List every board platform the CLI knows."""
        return _run(
            "arduino",
            ["board", "listall"],
            inputs={},
            artifacts=(),
        )

    def upload_sketch(self, sketch: str, port: str) -> dict[str, Any]:
        """Upload a compiled sketch to a board over a serial port (confirmed write)."""
        _require_argument(sketch, "sketch")
        _require_argument(port, "port")
        return _run(
            "arduino",
            ["upload", "--port", port, sketch],
            inputs={},
            artifacts=(),
        )

    def build_second_toolchain(self, project: str) -> dict[str, Any]:
        """Build an ESP-IDF project with the second toolchain and list the firmware artifacts it produced."""
        _require_argument(project, "project")
        return _run(
            "espidf",
            ["-C", project, "-B", "build", "build"],
            inputs={},
            artifacts=("build/*.bin", "build/*.elf"),
        )
