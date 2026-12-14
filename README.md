# firmwright-connector

![PyPI - Version](https://img.shields.io/pypi/v/firmwright-connector)
![PyPI - License](https://img.shields.io/pypi/l/firmwright-connector)
![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/firmwright-connector)

> MCP connector for Firmwright.

## Overview

The connector serves the Firmwright CLI vectors over MCP: every run is bounded, sandboxed and collects its artifacts. The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

## Tools

The SDK serves one tool per vector, named `firmwright_<vector>`.

| Tool | What it does |
|---|---|
| `firmwright_compile_sketch` | Compile an Arduino sketch and report its size |
| `firmwright_board_list` | List connected boards and their ports |
| `firmwright_board_listall` | List every board platform the CLI knows |
| `firmwright_upload_sketch` | Upload a compiled sketch to a board over a serial port (confirmed write) |
| `firmwright_build_second_toolchain` | Build an ESP-IDF project with the second toolchain and list the firmware artifacts it produced |
| `firmwright_test_firmware` | Run the unit tests of a firmware project and report the verdict of each test case |

## Data sources

Declared in `firmwright_connector/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `firmwright_compile_sketch` | `firmwright_compile_sketch` | `ArduinoCompileResult` |
| `firmwright_board_list` | `firmwright_board_list` | `BoardInventory` |
| `firmwright_board_listall` | `firmwright_board_listall` | `BoardPlatformIndex` |
| `firmwright_upload_sketch` | `firmwright_upload_sketch` | `SketchUploadResult` |
| `firmwright_build_second_toolchain` | `firmwright_build_second_toolchain` | `EspIdfBuildResult` |
| `firmwright_test_firmware` | `firmwright_test_firmware` | `FirmwareTestResult` |

## Installation

```bash
pip install firmwright-connector
firmwright-connector --transport stdio
```

For HTTP, `firmwright-connector --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

| Variable | Kind | Meaning |
|---|---|---|
| `FIRMWRIGHT_COMMAND` | Executable | The `arduino` command the run executes; unset uses the brief's default. |
| `FIRMWRIGHT_IDF_COMMAND` | Executable | The `espidf` command the run executes; unset uses the brief's default. |
| `FIRMWRIGHT_PLATFORMIO_COMMAND` | Executable | The `platformio` command the run executes; unset uses the brief's default. |
| `FIRMWRIGHT_TIMEOUT` | Seconds | The bound of one run; expired runs are killed with a typed refusal. |

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/firmwright-connector/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written. `specs/firmwright-connector/research.md` ends with a `Reviewer:` line that reads `pending` until a different agent has run the `spec-red-team` skill.

## Development

```bash
uv sync --all-extras
uv run pytest
uvx pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.
