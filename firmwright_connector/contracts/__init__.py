"""The contracts package: the served tuples, assembled one resource at a time."""

from scion_sdk.surface_contracts import BusinessRole

from ._locations import LOCATIONS as LOCATIONS
from .board_list import BOARD_LIST_CONTRACTS, BOARD_LIST_LINKS
from .board_listall import BOARD_LISTALL_CONTRACTS, BOARD_LISTALL_LINKS
from .build_second_toolchain import (
    BUILD_SECOND_TOOLCHAIN_CONTRACTS,
    BUILD_SECOND_TOOLCHAIN_LINKS,
)
from .compile_sketch import COMPILE_SKETCH_CONTRACTS, COMPILE_SKETCH_LINKS
from .test_firmware import TEST_FIRMWARE_CONTRACTS, TEST_FIRMWARE_LINKS
from .upload_sketch import UPLOAD_SKETCH_CONTRACTS, UPLOAD_SKETCH_LINKS

CONTRACTS = (
    *COMPILE_SKETCH_CONTRACTS,
    *BOARD_LIST_CONTRACTS,
    *BOARD_LISTALL_CONTRACTS,
    *UPLOAD_SKETCH_CONTRACTS,
    *BUILD_SECOND_TOOLCHAIN_CONTRACTS,
    *TEST_FIRMWARE_CONTRACTS,
)
LINKS = (
    *COMPILE_SKETCH_LINKS,
    *BOARD_LIST_LINKS,
    *BOARD_LISTALL_LINKS,
    *UPLOAD_SKETCH_LINKS,
    *BUILD_SECOND_TOOLCHAIN_LINKS,
    *TEST_FIRMWARE_LINKS,
)
ROLES = (
    BusinessRole(
        "steward",
        tasks=(
            "firmwright-compile-sketch",
            "firmwright-board-list",
            "firmwright-board-listall",
            "firmwright-upload-sketch",
            "firmwright-build-second-toolchain",
            "firmwright-test-firmware",
        ),
    ),
)
