# Agent execution policy

This module is a safety boundary for future integrations.

- Read-only research, analysis, summaries, reports, and local drafts may run unattended.
- Publishing, messaging, account creation, joining commercial programs, listing products, accepting orders, purchases, money movement, refunds, contracts, deletion, and account changes are blocked until the exact action receives explicit approval.
- Unknown action types are denied by default.
- Approval is action-specific and is not a blanket permission.

Run the tests with:

    python -m unittest agent_runtime.test_approval_gate

This policy does not create a 24/7 agent or connect external services. It is a tested guardrail to be used by a future task executor.
