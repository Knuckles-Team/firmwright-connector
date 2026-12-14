"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

COMPILE_SKETCH_CONTRACTS = (
    ToolUseContract(
        "firmwright-compile-sketch",
        (
            ToolStep(
                "firmwright_compile_sketch",
                params=("sketch",),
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
COMPILE_SKETCH_LINKS = (
    SurfaceLink(
        "firmwright-compile-sketch",
        tools=("firmwright_compile_sketch",),
        prompts=("firmwright-operator", "firmwright-steward"),
        skills=("firmwright-operations",),
    ),
)
