# CONN-FIRMWRIGHT-CONNECTOR — Data model

## Entities

- **ArduinoCompileResult** (ontology, under `core:Assessment`): the result of one sketch compile (`CONN-FIRMWRIGHT-CONNECTOR-R001`).
- **BoardInventory** and **BoardPlatformIndex** (ontology, under `core:Collection`): the connected boards and the known board platforms (`CONN-FIRMWRIGHT-CONNECTOR-R001`).
- **SketchUploadResult** (ontology, under `core:Action`): the result of one upload to a board (`CONN-FIRMWRIGHT-CONNECTOR-R001`).
- **EspIdfBuildResult** (ontology, under `core:Assessment`): the result of one second-toolchain build, with the artifact list the run collected (`CONN-FIRMWRIGHT-CONNECTOR-R004`).
- **Join properties** (ontology): `compileAssessment`, `boardArtifact`, `buildAssessment`, `boardIdentity`, `uploadAction` and `actionIdentity` link these classes to the core classes the fleet joins on (`CONN-FIRMWRIGHT-CONNECTOR-R003`).

The connector stores none of these. Each run result is built per call in a bounded sandbox that the run creates and cleans.
