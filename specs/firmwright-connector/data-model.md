# CONN-FIRMWRIGHT-CONNECTOR — Data model

The records below are the types this connector adds. The row that defines each type is `CONN-FIRMWRIGHT-CONNECTOR-R001`; the classes and join properties are declared in the ontology block of `firmwright_connector/ontology/firmwright.ttl`.

## Record classes

- `ArduinoCompileResult` (Arduino Compile Result) rolls up onto `core:Assessment`, `core:Concept`.
  - Source `firmwright_compile_sketch` read by `firmwright_compile_sketch`.
- `BoardInventory` (Board Inventory) rolls up onto `core:Collection`, `core:Concept`.
  - Source `firmwright_board_list` read by `firmwright_board_list`; the id is `port.hardware_id`; fields: `port.hardware_id` from `port.hardware_id`.
- `BoardPlatformIndex` (Board Platform Index) rolls up onto `core:Collection`, `core:Concept`.
  - Source `firmwright_board_listall` read by `firmwright_board_listall`.
- `SketchUploadResult` (Sketch Upload Result) rolls up onto `core:Action`, `core:Concept`.
  - Source `firmwright_upload_sketch` read by `firmwright_upload_sketch`.
- `EspIdfBuildResult` (Esp Idf Build Result) rolls up onto `core:Assessment`, `core:Concept`.
  - Source `firmwright_build_second_toolchain` read by `firmwright_build_second_toolchain`.
- `FirmwareTestResult` (Firmware Test Result) rolls up onto `core:Assessment`, `core:Concept`.
  - Source `firmwright_test_firmware` read by `firmwright_test_firmware`.

## Ontology

Join properties the ontology declares:

- `compileAssessment` joins `ArduinoCompileResult` onto the core class `Assessment`.
- `boardArtifact` joins `BoardInventory` onto the core class `Artifact`.
- `buildAssessment` joins `EspIdfBuildResult` onto the core class `Assessment`.
- `testAssessment` joins `FirmwareTestResult` onto the core class `Assessment`.
- `boardIdentity` joins `BoardPlatformIndex` onto the core class `IdentityGroup`.
- `uploadAction` joins `SketchUploadResult` onto the core class `Action`.
- `actionIdentity` joins `SketchUploadResult` onto the core class `IdentityGroup`.
