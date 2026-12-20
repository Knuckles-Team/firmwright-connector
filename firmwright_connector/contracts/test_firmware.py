"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

TEST_FIRMWARE_CONTRACTS = (
    ToolUseContract(
        "firmwright-test-firmware",
        (
            ToolStep(
                "firmwright_test_firmware",
                params=("project",),
                result=("exit_code", "stdout", "artifacts", "cases"),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "an argument is empty"),
                    Refusal("CLI_NOT_FOUND", "the executable is not on PATH"),
                    Refusal("TIMEOUT", "the run exceeded its bound"),
                    Refusal("REPORT_INVALID", "the report is missing or unreadable"),
                ),
            ),
        ),
    ),
)
TEST_FIRMWARE_LINKS = (
    SurfaceLink(
        "firmwright-test-firmware",
        tools=("firmwright_test_firmware",),
        prompts=("firmwright-operator", "firmwright-steward"),
        skills=("firmwright-operations",),
    ),
)
