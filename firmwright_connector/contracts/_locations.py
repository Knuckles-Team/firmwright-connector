"""The data locations of the surface: one per declared source."""

from scion_sdk.surface_contracts import DataLocation

LOCATIONS = (
    DataLocation(
        "firmwright_compile_sketch",
        ("ArduinoCompileResult",),
        "FIRMWRIGHT_COMMAND",
        "firmwright_compile_sketch",
        federation_key="id",
    ),
    DataLocation(
        "firmwright_board_list",
        ("BoardInventory",),
        "FIRMWRIGHT_COMMAND",
        "firmwright_board_list",
        federation_key="id",
    ),
    DataLocation(
        "firmwright_board_listall",
        ("BoardPlatformIndex",),
        "FIRMWRIGHT_COMMAND",
        "firmwright_board_listall",
        federation_key="id",
    ),
    DataLocation(
        "firmwright_upload_sketch",
        ("SketchUploadResult",),
        "FIRMWRIGHT_COMMAND",
        "firmwright_upload_sketch",
        federation_key="id",
    ),
    DataLocation(
        "firmwright_build_second_toolchain",
        ("EspIdfBuildResult",),
        "FIRMWRIGHT_IDF_COMMAND",
        "firmwright_build_second_toolchain",
        federation_key="id",
    ),
    DataLocation(
        "firmwright_test_firmware",
        ("FirmwareTestResult",),
        "FIRMWRIGHT_PLATFORMIO_COMMAND",
        "firmwright_test_firmware",
        federation_key="id",
    ),
)
