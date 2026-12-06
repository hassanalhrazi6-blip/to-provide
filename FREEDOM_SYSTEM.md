# Freedom System — Build Specification

## Purpose
Build an owner-controlled, Arabic-first digital assistant that helps one person discover opportunities, learn by doing, create useful digital assets, and operate small online businesses with increasing automation.

This is a staged engineering project, not a claim that an autonomous business already exists.

## Operating principles
1. Start with free or already-available infrastructure. Do not create paid services or incur charges without the owner's explicit approval.
2. Prefer voice and plain Arabic explanations in the user-facing experience.
3. Keep the owner in control of money, contracts, account access, public publishing, customer commitments, and irreversible actions.
4. Record evidence, sources, dates, costs, assumptions, and outcomes. Never present an unverified lead as a verified opportunity.
5. Build portable components and document how to export data and move hosting.

## System architecture

### A. Central task desk
- Accept a task in plain language.
- Store its goal, status, deadline, required inputs, and next action.
- Break large goals into small tasks.
- Show progress and blockers in a short Arabic status report.

### B. Research and learning engine
- Discover opportunities across remote work, Arabic/English services, digital products, affiliate sales, and commerce.
- Prefer primary/official sources when validating an opportunity.
- Check eligibility, payout methods, fees, terms, customer demand, and risks.
- Separate facts from assumptions and assign a confidence level.

### C. Workbench
- Prepare research briefs, translations, product descriptions, marketing drafts, designs briefs, and customer-response drafts.
- Save every deliverable with its sources and revision history.
- Do not claim work has been completed when only a template or outline exists.

### D. Execution connectors
- Add external services only when required and authorized.
- Start with reversible, low-risk actions.
- Require one explicit approval for each consequential action; approval for one action is not blanket permission for future actions.

### E. Memory and reporting
- Keep a durable task ledger and decision log.
- Produce a concise daily digest: completed, pending, blocked, costs, and recommended next step.
- Never store passwords, one-time codes, or payment secrets in task records or reports.

## Autonomy policy

### May run unattended
- Public-source research and analysis
- Drafting and local report generation
- Organizing tasks and tracking progress
- Comparing options and preparing recommendations

### Requires explicit owner approval
- Spending, purchases, subscriptions, transfers, refunds
- Sending customer messages or making public posts
- Creating accounts or joining commercial programs
- Accepting orders, signing contracts, or making promises to customers
- Deleting data or changing account/payment settings

Unknown action types are blocked by default.

## Build phases and acceptance tests

### Phase 1 — Reliable foundation
- Review and test the existing researcher, report generator, task intake, and approval gate.
- Acceptance: automated tests pass; reports include dates, sources, limitations, and clear next steps.

### Phase 2 — Central task desk
- Add durable task records, statuses, retries, and a readable status endpoint.
- Acceptance: a task can be submitted, resumed after a restart, and reported without losing its state.

### Phase 3 — Arabic-first interface
- Add a simple mobile-friendly interface and voice input/output where supported.
- Acceptance: the owner can submit and understand a task in Arabic without editing code.

### Phase 4 — Verified opportunity workflow
- Validate shortlisted leads against official sources and the owner's eligibility and payout constraints.
- Acceptance: each recommendation includes evidence, costs, risks, and a no-spend test.

### Phase 5 — Approved execution
- Connect selected channels and services one at a time.
- Acceptance: the system can complete a real, low-risk task end-to-end while blocking unapproved external actions.

### Phase 6 — Scale
- Add additional business lanes only after the first lane produces measurable, repeatable results.

## Current known baseline
The repository already contains a public-feed opportunity scanner, content draft preparation, task intake/workbench, a fail-closed approval gate, GitHub Actions scheduled workflows, and a Render worker definition. A successful GitHub Actions run is evidence that those workflow steps ran; it is not evidence of a continuously running Render service, verified income, customer handling, or unrestricted autonomy.

Render currently has no deployed service for this project. Do not deploy a paid worker until the owner explicitly approves the recurring cost after seeing the exact plan and price.
