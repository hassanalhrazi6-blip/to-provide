"""Fail-closed permission gate for future agent integrations.

Safe research and drafting can run unattended. External side effects require
an explicit, one-action approval supplied at execution time. This module does
not itself publish, send messages, spend money, or access user accounts.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


SAFE_ACTIONS = frozenset({
    "research", "analyze", "summarize", "draft", "prepare_report",
    "compare_public_options", "create_local_draft",
})

APPROVAL_ACTIONS = frozenset({
    "publish", "send_message", "contact_customer", "create_account",
    "join_program", "list_product", "accept_order", "purchase",
    "spend_money", "issue_refund", "transfer_money", "sign_contract",
    "delete_data", "change_account_settings",
})


@dataclass(frozen=True)
class Decision:
    allowed: bool
    reason: str
    requires_approval: bool = False


def decide(action: str, *, approved_action: str | None = None) -> Decision:
    """Return a fail-closed decision.

    approved_action must exactly match this single requested action. Approval
    is intentionally not reusable for another action or a different action
    type. Unknown actions are denied rather than assumed safe.
    """
    normalized = (action or "").strip().lower()
    if normalized in SAFE_ACTIONS:
        return Decision(True, "Allowed: read-only research or local draft.")
    if normalized in APPROVAL_ACTIONS:
        if approved_action and approved_action.strip().lower() == normalized:
            return Decision(True, "Allowed for this explicitly approved action.")
        return Decision(
            False,
            "Blocked: explicit user approval is required for this external or consequential action.",
            True,
        )
    return Decision(False, "Blocked: unknown actions are denied by default.")


def filter_actions(actions: Iterable[str]) -> tuple[list[str], list[str]]:
    """Split a proposed plan into unattended-safe and blocked action names."""
    allowed: list[str] = []
    blocked: list[str] = []
    for action in actions:
        decision = decide(action)
        (allowed if decision.allowed else blocked).append(action)
    return allowed, blocked
