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


# The report shape PlatformIO writes with `pio test --junit-output-path`: one testcase per case.
JUNIT_FIXTURE = """<?xml version="1.0" encoding="UTF-8"?>
<testsuites>
  <testsuite name="native" tests="3" failures="1" skipped="1">
    <testcase classname="test_blink" name="test_led_on"/>
    <testcase classname="test_blink" name="test_led_off"><failure message="expected 0"/></testcase>
    <testcase classname="test_uart" name="test_baud"><skipped/></testcase>
  </testsuite>
</testsuites>
"""


# spec: CONN-FIRMWRIGHT-CONNECTOR-R004
@pytest.mark.spec("CONN-FIRMWRIGHT-CONNECTOR-R004")
def test_firmware_test_vector_returns_a_verdict_per_case(tmp_path, monkeypatch):
    record = tmp_path / "argv.txt"
    monkeypatch.setenv("RECORD_PATH", str(record))
    fixture = tmp_path / "report.fixture.xml"
    fixture.write_text(JUNIT_FIXTURE, encoding="utf-8")
    monkeypatch.setenv(
        "FIRMWRIGHT_PLATFORMIO_COMMAND",
        _fake(
            tmp_path, f'printf "%s\\n" "$@" > "$RECORD_PATH"; cp {fixture} report.xml'
        ),
    )

    result = Api().test_firmware("project")

    assert record.read_text().splitlines() == [
        "test",
        "--project-dir",
        "project",
        "--junit-output-path",
        "report.xml",
    ]
    assert result["cases"] == [
        {"name": "test_blink.test_led_on", "verdict": "pass"},
        {"name": "test_blink.test_led_off", "verdict": "fail"},
        {"name": "test_uart.test_baud", "verdict": "skipped"},
    ]


# spec: CONN-FIRMWRIGHT-CONNECTOR-R004
@pytest.mark.spec("CONN-FIRMWRIGHT-CONNECTOR-R004")
def test_a_missing_or_malformed_test_report_refuses(tmp_path, monkeypatch):
    monkeypatch.setenv("FIRMWRIGHT_PLATFORMIO_COMMAND", _fake(tmp_path, "exit 1"))
    with pytest.raises(RefusalError) as missing:
        Api().test_firmware("project")
    assert missing.value.reason == "REPORT_INVALID"

    monkeypatch.setenv(
        "FIRMWRIGHT_PLATFORMIO_COMMAND",
        _fake(tmp_path, 'printf "<broken" > report.xml'),
    )
    with pytest.raises(RefusalError) as malformed:
        Api().test_firmware("project")
    assert malformed.value.reason == "REPORT_INVALID"
    with pytest.raises(RefusalError) as empty:
        Api().test_firmware("")
    assert empty.value.reason == "INVALID_ARGUMENT"
