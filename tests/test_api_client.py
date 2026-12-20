"""Tests of the Firmwright CLI vectors. SDK behavior is tested by the SDK plugin."""

from pathlib import Path

import pytest
from scion_sdk.exceptions import RefusalError

from firmwright_connector.api_client import Api
from firmwright_connector.connector_contracts import CONTRACTS


def _fake(tmp_path: Path, body: str) -> str:
    """A fake executable that runs `body` as a shell script."""
    script = tmp_path / "fake-cli"
    script.write_text("#!/bin/sh\n" + body + "\n", encoding="utf-8")
    script.chmod(0o755)
    return str(script)


# spec: CONN-FIRMWRIGHT-CONNECTOR-R001
@pytest.mark.spec("CONN-FIRMWRIGHT-CONNECTOR-R001")
def test_each_operation_calls_its_endpoint(tmp_path, monkeypatch):
    record = tmp_path / "argv.txt"
    monkeypatch.setenv("RECORD_PATH", str(record))
    monkeypatch.setenv(
        "FIRMWRIGHT_COMMAND", _fake(tmp_path, 'printf "%s\\n" "$@" > "$RECORD_PATH"')
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_IDF_COMMAND",
        _fake(tmp_path, 'printf "%s\\n" "$@" > "$RECORD_PATH"'),
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_PLATFORMIO_COMMAND",
        _fake(tmp_path, 'printf "%s\\n" "$@" > "$RECORD_PATH"'),
    )
    Api().compile_sketch("x")
    assert record.read_text().splitlines() == ["compile", "x"]
    monkeypatch.setenv(
        "FIRMWRIGHT_COMMAND",
        _fake(
            tmp_path,
            'printf "%s\\n" "$@" > "$RECORD_PATH"; printf \'%s\' \'{"detected_ports":[{"port":{"hardware_id":"fake-id"}}]}\'',
        ),
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_IDF_COMMAND",
        _fake(
            tmp_path,
            'printf "%s\\n" "$@" > "$RECORD_PATH"; printf \'%s\' \'{"detected_ports":[{"port":{"hardware_id":"fake-id"}}]}\'',
        ),
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_PLATFORMIO_COMMAND",
        _fake(
            tmp_path,
            'printf "%s\\n" "$@" > "$RECORD_PATH"; printf \'%s\' \'{"detected_ports":[{"port":{"hardware_id":"fake-id"}}]}\'',
        ),
    )
    Api().board_list()
    assert record.read_text().splitlines() == ["board", "list", "--format", "json"]
    Api().board_listall()
    assert record.read_text().splitlines() == ["board", "listall"]
    Api().upload_sketch("x", "x")
    assert record.read_text().splitlines() == ["upload", "--port", "x", "x"]
    Api().build_second_toolchain("x")
    assert record.read_text().splitlines() == ["-C", "x", "-B", "build", "build"]
    monkeypatch.setenv(
        "FIRMWRIGHT_COMMAND",
        _fake(
            tmp_path,
            'printf "%s\\n" "$@" > "$RECORD_PATH"; printf \'%s\' \'<testsuite><testcase classname="a.B" name="ok"></testcase></testsuite>\' > report.xml',
        ),
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_IDF_COMMAND",
        _fake(
            tmp_path,
            'printf "%s\\n" "$@" > "$RECORD_PATH"; printf \'%s\' \'<testsuite><testcase classname="a.B" name="ok"></testcase></testsuite>\' > report.xml',
        ),
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_PLATFORMIO_COMMAND",
        _fake(
            tmp_path,
            'printf "%s\\n" "$@" > "$RECORD_PATH"; printf \'%s\' \'<testsuite><testcase classname="a.B" name="ok"></testcase></testsuite>\' > report.xml',
        ),
    )
    Api().test_firmware("x")
    assert record.read_text().splitlines() == [
        "test",
        "--project-dir",
        "x",
        "--junit-output-path",
        "report.xml",
    ]


# spec: CONN-FIRMWRIGHT-CONNECTOR-R001
@pytest.mark.spec("CONN-FIRMWRIGHT-CONNECTOR-R001")
def test_the_run_is_bounded_by_the_timeout_setting(tmp_path, monkeypatch):
    monkeypatch.setenv("FIRMWRIGHT_COMMAND", _fake(tmp_path, "sleep 30"))
    monkeypatch.setenv("FIRMWRIGHT_IDF_COMMAND", _fake(tmp_path, "sleep 30"))
    monkeypatch.setenv("FIRMWRIGHT_PLATFORMIO_COMMAND", _fake(tmp_path, "sleep 30"))
    monkeypatch.setenv("FIRMWRIGHT_TIMEOUT", "1")
    with pytest.raises(RefusalError) as error:
        Api().test_firmware("x")
    assert error.value.reason == "TIMEOUT"


# spec: CONN-FIRMWRIGHT-CONNECTOR-R001
@pytest.mark.spec("CONN-FIRMWRIGHT-CONNECTOR-R001")
def test_the_run_is_sandboxed_and_the_sandbox_is_cleaned(tmp_path, monkeypatch):
    record = tmp_path / "sandbox.txt"
    monkeypatch.setenv("RECORD_PATH", str(record))
    monkeypatch.setenv(
        "FIRMWRIGHT_COMMAND",
        _fake(
            tmp_path,
            'pwd > "$RECORD_PATH"; printf \'%s\' \'<testsuite><testcase classname="a.B" name="ok"></testcase></testsuite>\' > report.xml',
        ),
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_IDF_COMMAND",
        _fake(
            tmp_path,
            'pwd > "$RECORD_PATH"; printf \'%s\' \'<testsuite><testcase classname="a.B" name="ok"></testcase></testsuite>\' > report.xml',
        ),
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_PLATFORMIO_COMMAND",
        _fake(
            tmp_path,
            'pwd > "$RECORD_PATH"; printf \'%s\' \'<testsuite><testcase classname="a.B" name="ok"></testcase></testsuite>\' > report.xml',
        ),
    )
    Api().test_firmware("x")
    sandbox = Path(record.read_text().strip())
    assert sandbox != Path.cwd()
    assert not sandbox.exists()


# spec: CONN-FIRMWRIGHT-CONNECTOR-R001
@pytest.mark.spec("CONN-FIRMWRIGHT-CONNECTOR-R001")
def test_artifacts_are_collected_from_the_sandbox(tmp_path, monkeypatch):
    record = tmp_path / "input.txt"
    monkeypatch.setenv("RECORD_PATH", str(record))
    monkeypatch.setenv(
        "FIRMWRIGHT_COMMAND",
        _fake(
            tmp_path,
            "printf raw > artifact.bin; printf raw > artifact.hex; printf raw > artifact.elf",
        ),
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_IDF_COMMAND",
        _fake(
            tmp_path,
            "printf raw > artifact.bin; printf raw > artifact.hex; printf raw > artifact.elf",
        ),
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_PLATFORMIO_COMMAND",
        _fake(
            tmp_path,
            "printf raw > artifact.bin; printf raw > artifact.hex; printf raw > artifact.elf",
        ),
    )
    result = Api().compile_sketch("x")
    assert result["artifacts"] == {
        "artifact.bin": "raw",
        "artifact.hex": "raw",
        "artifact.elf": "raw",
    }


# spec: CONN-FIRMWRIGHT-CONNECTOR-R001
@pytest.mark.spec("CONN-FIRMWRIGHT-CONNECTOR-R001")
def test_test_firmware_maps_each_report_case_to_its_verdict(tmp_path, monkeypatch):
    monkeypatch.setenv(
        "FIRMWRIGHT_COMMAND",
        _fake(
            tmp_path,
            "printf '%s' '<testsuite><testcase classname=\"a.B\" name=\"ok\"></testcase></testsuite>' > report.xml",
        ),
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_IDF_COMMAND",
        _fake(
            tmp_path,
            "printf '%s' '<testsuite><testcase classname=\"a.B\" name=\"ok\"></testcase></testsuite>' > report.xml",
        ),
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_PLATFORMIO_COMMAND",
        _fake(
            tmp_path,
            "printf '%s' '<testsuite><testcase classname=\"a.B\" name=\"ok\"></testcase></testsuite>' > report.xml",
        ),
    )
    passing = Api().test_firmware("x")
    assert passing["cases"] == [{"name": "a.B.ok", "verdict": "pass"}]
    monkeypatch.setenv(
        "FIRMWRIGHT_COMMAND",
        _fake(
            tmp_path,
            'printf \'%s\' \'<testsuite><testcase classname="a.B" name="ok"></testcase><testcase classname="a.B" name="bad"><failure message="x"/></testcase></testsuite>\' > report.xml',
        ),
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_IDF_COMMAND",
        _fake(
            tmp_path,
            'printf \'%s\' \'<testsuite><testcase classname="a.B" name="ok"></testcase><testcase classname="a.B" name="bad"><failure message="x"/></testcase></testsuite>\' > report.xml',
        ),
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_PLATFORMIO_COMMAND",
        _fake(
            tmp_path,
            'printf \'%s\' \'<testsuite><testcase classname="a.B" name="ok"></testcase><testcase classname="a.B" name="bad"><failure message="x"/></testcase></testsuite>\' > report.xml',
        ),
    )
    failing = Api().test_firmware("x")
    assert failing["cases"] == [
        {"name": "a.B.ok", "verdict": "pass"},
        {"name": "a.B.bad", "verdict": "fail"},
    ]


# spec: CONN-FIRMWRIGHT-CONNECTOR-R001
@pytest.mark.spec("CONN-FIRMWRIGHT-CONNECTOR-R001")
def test_board_list_returns_the_parsed_json_stdout(tmp_path, monkeypatch):
    monkeypatch.setenv(
        "FIRMWRIGHT_COMMAND",
        _fake(
            tmp_path,
            'printf \'%s\' \'{"detected_ports":[{"port":{"hardware_id":"fake-id"}}]}\'',
        ),
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_IDF_COMMAND",
        _fake(
            tmp_path,
            'printf \'%s\' \'{"detected_ports":[{"port":{"hardware_id":"fake-id"}}]}\'',
        ),
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_PLATFORMIO_COMMAND",
        _fake(
            tmp_path,
            'printf \'%s\' \'{"detected_ports":[{"port":{"hardware_id":"fake-id"}}]}\'',
        ),
    )
    result = Api().board_list()
    assert result["data"] == {"detected_ports": [{"port": {"hardware_id": "fake-id"}}]}


# spec: CONN-FIRMWRIGHT-CONNECTOR-R002
@pytest.mark.spec("CONN-FIRMWRIGHT-CONNECTOR-R002")
def test_board_list_refuses_stdout_that_is_no_json(tmp_path, monkeypatch):
    monkeypatch.setenv("FIRMWRIGHT_COMMAND", _fake(tmp_path, "printf 'not json'"))
    monkeypatch.setenv("FIRMWRIGHT_IDF_COMMAND", _fake(tmp_path, "printf 'not json'"))
    monkeypatch.setenv(
        "FIRMWRIGHT_PLATFORMIO_COMMAND", _fake(tmp_path, "printf 'not json'")
    )
    with pytest.raises(RefusalError) as error:
        Api().board_list()
    assert error.value.reason == "OUTPUT_INVALID"


# spec: CONN-FIRMWRIGHT-CONNECTOR-R002
@pytest.mark.spec("CONN-FIRMWRIGHT-CONNECTOR-R002")
def test_every_contract_step_declares_its_refusals():
    for contract in CONTRACTS:
        for step in contract.steps:
            assert step.refusals, f"{contract.task}: {step.tool} declares no refusal"


# spec: CONN-FIRMWRIGHT-CONNECTOR-R002
@pytest.mark.spec("CONN-FIRMWRIGHT-CONNECTOR-R002")
def test_an_empty_argument_refuses_before_the_run(tmp_path, monkeypatch):
    record = tmp_path / "argv.txt"
    monkeypatch.setenv("RECORD_PATH", str(record))
    monkeypatch.setenv(
        "FIRMWRIGHT_COMMAND", _fake(tmp_path, 'printf "%s\\n" "$@" > "$RECORD_PATH"')
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_IDF_COMMAND",
        _fake(tmp_path, 'printf "%s\\n" "$@" > "$RECORD_PATH"'),
    )
    monkeypatch.setenv(
        "FIRMWRIGHT_PLATFORMIO_COMMAND",
        _fake(tmp_path, 'printf "%s\\n" "$@" > "$RECORD_PATH"'),
    )
    with pytest.raises(RefusalError) as error:
        Api().compile_sketch("")
    assert error.value.reason == "INVALID_ARGUMENT"
    assert not record.exists()
