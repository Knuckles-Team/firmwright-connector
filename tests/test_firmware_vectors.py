"""Fixture tests of the second toolchain build (CONN-FIRMWRIGHT-CONNECTOR-R004)."""

from pathlib import Path

import pytest
from scion_sdk.exceptions import RefusalError

from firmwright_connector.api_client import Api


def _fake(tmp_path: Path, body: str) -> str:
    script = tmp_path / "fake-cli"
    script.write_text("#!/bin/sh\n" + body + "\n", encoding="utf-8")
    script.chmod(0o755)
    return str(script)


# spec: CONN-FIRMWRIGHT-CONNECTOR-R004
@pytest.mark.spec("CONN-FIRMWRIGHT-CONNECTOR-R004")
def test_second_toolchain_vector_runs_its_command_and_lists_its_artifacts(
    tmp_path, monkeypatch
):
    record = tmp_path / "argv.txt"
    monkeypatch.setenv("RECORD_PATH", str(record))
    monkeypatch.setenv(
        "FIRMWRIGHT_IDF_COMMAND",
        _fake(
            tmp_path,
            'printf "%s\\n" "$@" > "$RECORD_PATH"; mkdir build;'
            " printf bin > build/app.bin; printf elf > build/app.elf;"
            " printf log > build/build.log",
        ),
    )

    built = Api().build_second_toolchain("project")

    assert record.read_text().splitlines() == ["-C", "project", "-B", "build", "build"]
    assert built["artifacts"] == {"app.bin": "bin", "app.elf": "elf"}


# spec: CONN-FIRMWRIGHT-CONNECTOR-R004
@pytest.mark.spec("CONN-FIRMWRIGHT-CONNECTOR-R004")
def test_second_toolchain_vector_refuses_an_empty_project_and_serves_no_erase(
    tmp_path, monkeypatch
):
    monkeypatch.setenv("FIRMWRIGHT_IDF_COMMAND", _fake(tmp_path, "exit 0"))
    with pytest.raises(RefusalError) as error:
        Api().build_second_toolchain("")
    assert error.value.reason == "INVALID_ARGUMENT"
    served = {name for name in dir(Api) if not name.startswith("_")}
    assert not {name for name in served if "erase" in name or "wipe" in name}
