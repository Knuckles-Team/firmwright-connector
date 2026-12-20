"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

BOARD_LIST_CONTRACTS = (
    ToolUseContract(
        "firmwright-board-list",
        (
            ToolStep(
                "firmwright_board_list",
                params=(),
                result=("exit_code", "stdout", "artifacts", "data"),
                refusals=(
                    Refusal("CLI_NOT_FOUND", "the executable is not on PATH"),
                    Refusal("TIMEOUT", "the run exceeded its bound"),
                    Refusal("OUTPUT_INVALID", "the run wrote stdout that is no JSON"),
                ),
            ),
        ),
    ),
)
BOARD_LIST_LINKS = (
    SurfaceLink(
        "firmwright-board-list",
        tools=("firmwright_board_list",),
        prompts=("firmwright-operator", "firmwright-steward"),
        skills=("firmwright-operations",),
    ),
)
