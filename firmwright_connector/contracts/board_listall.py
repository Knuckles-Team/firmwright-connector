"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

BOARD_LISTALL_CONTRACTS = (
    ToolUseContract(
        "firmwright-board-listall",
        (
            ToolStep(
                "firmwright_board_listall",
                params=(),
                result=("exit_code", "stdout", "artifacts"),
                refusals=(
                    Refusal("CLI_NOT_FOUND", "the executable is not on PATH"),
                    Refusal("TIMEOUT", "the run exceeded its bound"),
                ),
            ),
        ),
    ),
)
BOARD_LISTALL_LINKS = (
    SurfaceLink(
        "firmwright-board-listall",
        tools=("firmwright_board_listall",),
        prompts=("firmwright-operator", "firmwright-steward"),
        skills=("firmwright-operations",),
    ),
)
