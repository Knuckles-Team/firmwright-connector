---
name: firmwright-operations
skill_type: skill
domain: connector
description: Operate Firmwright through its MCP tools. Use when reading or changing Firmwright records.
---

# Firmwright operations

Read before you change. Ask for approval before any write; delete only after the user confirms.

## Vectors
- `firmwright_compile_sketch`: Compile an Arduino sketch and report its size.
- `firmwright_board_list`: List connected boards and their ports.
- `firmwright_board_listall`: List every board platform the CLI knows.
- `firmwright_upload_sketch`: Upload a compiled sketch to a board over a serial port (confirmed write).
- `firmwright_build_second_toolchain`: Build an ESP-IDF project with the second toolchain and list the firmware artifacts it produced.
- `firmwright_test_firmware`: Run the unit tests of a firmware project and report the verdict of each test case.
