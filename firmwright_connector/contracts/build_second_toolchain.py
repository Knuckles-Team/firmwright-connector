"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

BUILD_SECOND_TOOLCHAIN_CONTRACTS = (
    ToolUseContract(
        "firmwright-build-second-toolchain",
        (
            ToolStep(
                "firmwright_build_second_toolchain",
                params=("project",),
                result=("exit_code", "stdout", "artifacts"),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "an argument is empty"),
                    Refusal("CLI_NOT_FOUND", "the executable is not on PATH"),
                    Refusal("TIMEOUT", "the run exceeded its bound"),
                ),
            ),
        ),
    ),
)
BUILD_SECOND_TOOLCHAIN_LINKS = (
    SurfaceLink(
        "firmwright-build-second-toolchain",
        tools=("firmwright_build_second_toolchain",),
        prompts=("firmwright-operator", "firmwright-steward"),
        skills=("firmwright-operations",),
    ),
)
