# Cloud Opportunity Research and Digital Task Agent

This repository contains a working research-and-drafting prototype plus a tested safety gate. It is not yet a fully autonomous commercial agent.

## What runs without new payment

- GitHub Actions has a free scheduled cycle at 09:00 and 21:00 Malaysia time (UTC+8), plus a manual run button. Each cycle compiles the Python modules, runs the safety tests, scans public feeds, prepares marketing drafts, and uploads the two reports as a downloadable workflow artifact (14-day retention). Open the repository's Actions tab and select **Free scheduled agent cycle** to run it manually or retrieve the latest report artifact.
- The scan searches public feeds for remote work, paid tasks, Arabic/English services, affiliate sales, design, digital products, ecommerce, suppliers, and food-related specialist work.
- Candidate leads are written to reports/latest.md.
- Arabic/English marketing drafts and a 14-day no-face/no-voice content calendar are prepared in reports/marketing-starter-pack.md.
- A file-based task queue (`task_inbox.py`) now processes allow-listed local jobs from `tasks/inbox/*.json`, records results under `tasks/done/` or `tasks/failed/`, and runs during scheduled cycles. Supported jobs are opportunity scans, marketing drafts, or both. Each packet must explicitly set `approved: true`. This queue is repository-file based, not a private chat/API inbox. Do not put personal, identity, financial, password, or confidential information in this public repository.

## New safety controls

The agent_runtime/approval_gate.py module allows read-only research and local drafting, but blocks publishing, customer messages, account creation, purchases, money movement, contracts, deletion, and unknown action types unless the exact action is explicitly approved. Tests are in agent_runtime/test_approval_gate.py and run through the Agent policy tests GitHub Actions workflow.

## What is not complete

The system does not currently:
- Run as a continuously available 24/7 worker. GitHub scheduled workflows run only at scheduled/event-triggered times.
- Verify jobs, suppliers, product demand, current prices, affiliate eligibility, commissions, or PayPal payout support end-to-end.
- Register accounts, join affiliate programs, publish public listings/posts, contact customers, accept orders, or take payments.
- Privately deliver paid customer work.
- Receive or transfer money through PayPal or Touch 'n Go.

## Hosting and cost protection

A continuously running Render background worker requires a paid instance. A Render Blueprint configuration currently exists in `render.yaml`, but its first plan failed because Render requires payment information for the selected worker plan. The connected Render workspace currently has **zero deployed services**. No deployment has been approved and no charge has been made. Do not approve or deploy paid services unless the account owner explicitly approves the exact cost.

The free scheduled GitHub Actions workflow is the intended no-cost operating mode. It runs in GitHub's cloud at scheduled/event-triggered times and does not depend on your phone being on, but it is not a continuously running, always-on agent. Its schedule is configured for 09:00 and 21:00 Malaysia time; actual successful execution must be confirmed from the Actions run history. Scheduled GitHub runs can be delayed, and reports are retained as workflow artifacts for 14 days.

## Before any commercial execution

A real offer must be checked on its official source. Confirm Malaysia eligibility, applicable work/residency rules, payout method and threshold, fees, commission attribution, refund/chargeback rules, shipping, customs, and returns. Do not pay application fees, buy inventory, accept orders, or promise delivery based only on a search result. Keep spending, contracts, public publishing, and customer commitments behind explicit approval.

## Current maturity

Research and draft generation have been exercised and reports have been produced. The new safety gate and its automated tests have been added. The next major blockers are a private authenticated task intake/delivery channel, an AI reasoning/API integration for flexible task execution, authenticated platform integrations, a persistent always-on runtime, and a verified payout/commerce setup. The file queue only runs three predefined safe local jobs; it is not able to accept arbitrary customer work or communicate with customers. These cannot be truthfully marked complete without the required account access and, for continuous hosting, an approved hosting cost.
