"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

UPLOAD_SKETCH_CONTRACTS = (
    ToolUseContract(
        "firmwright-upload-sketch",
        (
            ToolStep(
                "firmwright_upload_sketch",
                params=("sketch", "port"),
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
UPLOAD_SKETCH_LINKS = (
    SurfaceLink(
        "firmwright-upload-sketch",
        tools=("firmwright_upload_sketch",),
        prompts=("firmwright-operator", "firmwright-steward"),
        skills=("firmwright-operations",),
    ),
)
