"""Declared data sources: typed data the SDK reads with `load_declaration`."""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="firmwright_compile_sketch",
        source_id="firmwright_compile_sketch",
        record_type="ArduinoCompileResult",
        id_field="id",
        ontology_class="ArduinoCompileResult",
        fields={"id": "id"},
    ),
    source_meta(
        tool="firmwright_board_list",
        source_id="firmwright_board_list",
        record_type="BoardInventory",
        id_field="port.hardware_id",
        ontology_class="BoardInventory",
        fields={"port.hardware_id": "port.hardware_id"},
        records_path="data.detected_ports",
        edges=[
            {
                "relationship": "hasLinkKey",
                "target_field": "port.hardware_id",
                "contract": "robot-device-link",
                "role": "peer",
            },
        ],
    ),
    source_meta(
        tool="firmwright_board_listall",
        source_id="firmwright_board_listall",
        record_type="BoardPlatformIndex",
        id_field="id",
        ontology_class="BoardPlatformIndex",
        fields={"id": "id"},
    ),
    source_meta(
        tool="firmwright_upload_sketch",
        source_id="firmwright_upload_sketch",
        record_type="SketchUploadResult",
        id_field="id",
        ontology_class="SketchUploadResult",
        fields={"id": "id"},
    ),
    source_meta(
        tool="firmwright_build_second_toolchain",
        source_id="firmwright_build_second_toolchain",
        record_type="EspIdfBuildResult",
        id_field="id",
        ontology_class="EspIdfBuildResult",
        fields={"id": "id"},
    ),
    source_meta(
        tool="firmwright_test_firmware",
        source_id="firmwright_test_firmware",
        record_type="FirmwareTestResult",
        id_field="id",
        ontology_class="FirmwareTestResult",
        fields={"id": "id"},
    ),
)
