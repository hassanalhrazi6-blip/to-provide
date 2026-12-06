# Cloud Opportunity Research and Digital Task Agent

This repository contains a research-and-drafting prototype, a local task desk, and a tested safety gate. It is not yet a fully autonomous commercial agent.

## What runs without new payment

- GitHub Actions has a free scheduled cycle at 09:00 and 21:00 Malaysia time (UTC+8), plus a manual run button. Each cycle compiles the Python modules, runs the safety tests, scans public feeds, prepares marketing drafts, and uploads reports as downloadable workflow artifacts (14-day retention). Open the repository's Actions tab and select **Free scheduled agent cycle** to run it manually or retrieve the latest report artifact.
- The scan searches public feeds for remote work, paid tasks, Arabic/English services, affiliate sales, design, digital products, ecommerce, suppliers, and food-related specialist work.
- Candidate leads are written to `reports/latest.md`.
- Arabic/English marketing drafts and a 14-day no-face/no-voice content calendar are prepared in `reports/marketing-starter-pack.md`.
- A file-based task queue (`task_inbox.py`) processes only allow-listed local jobs from `tasks/inbox/*.json`, records results under `tasks/done/` or `tasks/failed/`, and runs during scheduled cycles. Each packet must explicitly set `approved: true`. This is not a private chat/API inbox. Do not put personal, identity, financial, password, or confidential information in this public repository.

## Central task desk (new)

`task_desk.py` is a local SQLite task ledger. It supports creating tasks, adding steps, changing status, listing priorities, and resuming the next active task. It uses only Python's standard library.

Examples:

```bash
python task_desk.py add "Research a no-inventory income opportunity" --priority 1
python task_desk.py step 1 "Check official country eligibility and payout terms"
python task_desk.py status 1 in_progress
python task_desk.py list
python task_desk.py show 1
python task_desk.py next
```

The database is created at `data/task_desk.sqlite3` and is excluded from Git. This means it is local runtime state, not yet synchronized to a private cloud database or accessible through a mobile interface. On an ephemeral GitHub Actions runner, it does not persist between runs. A persistent private host/database and authenticated owner interface are still required for cross-device, long-term operation.

## Safety controls

The `agent_runtime/approval_gate.py` module allows read-only research and local drafting, but blocks publishing, customer messages, account creation, purchases, money movement, contracts, deletion, and unknown action types unless the exact action is explicitly approved. Tests are in `agent_runtime/test_approval_gate.py`. Task desk persistence/lifecycle tests are in `tests/test_task_desk.py`; both suites run in the validation workflow.

## What is not complete

The system does not currently:
- Run as a continuously available 24/7 worker. GitHub scheduled workflows run only at scheduled/event-triggered times.
- Offer a private mobile/web interface or authenticated remote task inbox.
- Preserve task-desk SQLite state across GitHub Actions runs.
- Use a connected AI model/API to plan and execute arbitrary tasks.
- Verify jobs, suppliers, product demand, current prices, affiliate eligibility, commissions, or PayPal payout support end-to-end.
- Register accounts, join affiliate programs, publish public listings/posts, contact customers, accept orders, or take payments.
- Privately deliver paid customer work.
- Receive or transfer money through PayPal or Touch 'n Go.

## Hosting and cost protection

A continuously running Render background worker requires a paid instance. A Render Blueprint configuration currently exists in `render.yaml`, but its first plan failed because Render requires payment information for the selected worker plan. The connected Render workspace currently has **zero deployed services**. No deployment has been approved and no charge has been made. Do not approve or deploy paid services unless the account owner explicitly approves the exact cost.

The free scheduled GitHub Actions workflow is the intended no-cost operating mode. It runs in GitHub's cloud and does not depend on your phone being on, but it is not a continuously running, always-on agent. Its schedule is configured for 09:00 and 21:00 Malaysia time; actual successful execution must be confirmed from the Actions run history. Scheduled GitHub runs can be delayed, and reports are retained as workflow artifacts for 14 days.

## Before any commercial execution

A real offer must be checked on its official source. Confirm Malaysia eligibility, applicable work/residency rules, payout method and threshold, fees, commission attribution, refund/chargeback rules, shipping, customs, and returns. Do not pay application fees, buy inventory, accept orders, or promise delivery based only on a search result. Keep spending, contracts, public publishing, and customer commitments behind explicit approval.

## Current maturity

Research and draft generation have been exercised and reports have been produced. The task desk and approval gate have automated tests. The remaining major blockers are a private authenticated task intake/delivery channel, an AI reasoning/API integration for flexible task execution, authenticated platform integrations, persistent cloud storage, an always-on runtime, and verified payout/commerce setup. These cannot be truthfully marked complete without the required account access and, for continuous hosting, explicit approval of the exact hosting cost.


## Arabic local dashboard (prototype)

A simple mobile-friendly Arabic task dashboard is available in `task_dashboard.py`.
Run it on a computer that has Python installed:

```bash
python task_dashboard.py
```

Then open `http://127.0.0.1:8765` in a browser on that same device. It supports creating tasks, viewing them, and changing their status. It uses the existing local SQLite task desk.

**Important limitations:** it binds to localhost only and is not reachable from the internet or from your phone unless the server is running on that same phone (which is not currently packaged for Android). It has no login because it is deliberately local-only. Do not expose it publicly or change the bind address without adding authentication, HTTPS, and deployment hardening. This is a usable local prototype, not the deployed cloud dashboard or the always-on agent.
