# CONN-FIRMWRIGHT-CONNECTOR — Firmwright connector

Owner: firmwright-connector.

## Outcome

The Firmwright connector serves one MCP tool per brief vector and states the fleet joins.

## Scope

In scope: the vectors, prompts, skills, ontology and fleet joins of Firmwright.
Out of scope: server start, tests of SDK behavior, version files, container files and gates (the SDK and pipelines own them).

## Why a new spec

No spec in this repository owns the Firmwright operations.

## User Scenarios & Testing

### User Story 1 - Call a tool (Priority: P1)

An operator calls a served Firmwright tool.

**Acceptance Scenarios**:

1. **Given** a valid call, **When** the tool runs, **Then** the run is bounded by the timeout setting, sandboxed, and returns its exit code, stdout and artifacts, and the parsed json document under `data` when the vector declares `format: json`.

### User Story 2 - Every refusal is declared and produced (Priority: P1)

A caller makes the call the row refuses: when a caller invokes a vector tool with an empty argument, the executable is missing or the run exceeds its bound. or a vector that declares `format: json` runs and its stdout is no json.

**Acceptance Scenarios**:

1. **Given** that call, **When** the tool runs, **Then** The call refuses with the typed code the contracts declare, before any run or as the run is killed. The run that wrote no JSON refuses OUTPUT_INVALID once its stdout is parsed.

### Edge Cases

- A provider error reaches the caller as the SDK error, never as a swallowed result.

## Assumptions

- The Firmwright executable stays on PATH; every run stays bounded by the timeout setting.
- The SDK keeps owning the run bound, the sandbox and the typed refusal path.
- The vectors are the brief's real ones; extending them extends the rows in the same change.

## Cross-connector use cases

The Firmwright record classes join with the classes other fleet connectors serve
through the identities below. Each competency question joins this connector's classes
with the classes served by at least two other fleet connectors.

### CQ-1 Does the firmware compile against the board whose parts tracewright selected from partsbin, and does the pin map match the schematic?

- Join keys: board names and FQBNs to tracewright boards and partsbin parts
- OWL: ArduinoCompileResult compileAssessment core:Assessment; BoardInventory boardArtifact core:Artifact; EspIdfBuildResult buildAssessment core:Assessment; FirmwareTestResult testAssessment core:Assessment
- SHACL: every compile run is filed as an assessment; every board inventory names artifacts; every firmware test run is filed as an assessment with a verdict per case
- UQL: SELECT ?c ?a WHERE { ?c a fw:ArduinoCompileResult ; fw:compileAssessment ?a }

The join properties the ontology declares for this question:

- `:compileAssessment` joins `:ArduinoCompileResult` onto the declared core class `core:Assessment`.
- `:boardArtifact` joins `:BoardInventory` onto the declared core class `core:Artifact`.
- `:buildAssessment` joins `:EspIdfBuildResult` onto the declared core class `core:Assessment`.
- `:testAssessment` joins `:FirmwareTestResult` onto the declared core class `core:Assessment`.

### CQ-2 Which firmwright boards and firmware actions resolve to concordance identities shared with tracewright designs?

- Join keys: board platforms and upload actions to design identities
- OWL: BoardPlatformIndex boardIdentity core:IdentityGroup; SketchUploadResult uploadAction core:Action
- SHACL: every board platform carries an identity; every upload names its action
- UQL: SELECT ?b ?id WHERE { ?b a fw:BoardPlatformIndex ; fw:boardIdentity ?id }

The join properties the ontology declares for this question:

- `:boardIdentity` joins `:BoardPlatformIndex` onto the declared core class `core:IdentityGroup`.
- `:uploadAction` joins `:SketchUploadResult` onto the declared core class `core:Action`.

### CQ-3 Which firmware upload actions correspond to the parts orders that partsbin tracks and concordance identifies?

- Join keys: upload actions to part orders and identities
- OWL: SketchUploadResult actionIdentity core:IdentityGroup
- SHACL: every upload action resolves to an identity group
- UQL: SELECT ?u ?id WHERE { ?u a fw:SketchUploadResult ; fw:actionIdentity ?id }

The join properties the ontology declares for this question:

- `:actionIdentity` joins `:SketchUploadResult` onto the declared core class `core:IdentityGroup`.
