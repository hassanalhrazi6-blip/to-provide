# Cloud Opportunity Research and Digital Task Agent

A zero-upfront-cost prototype using GitHub Actions. It is a scheduled researcher plus a public customer-task intake and AI draft workflow.

## 1. Opportunity research
- Runs daily at 09:00 Malaysia time using GitHub Actions.
- Scans public feeds for remote work, paid tasks, Arabic/English services, affiliate programs, design, digital products, ecommerce, suppliers, and food-related work.
- Saves findings to [reports/latest.md](reports/latest.md).
- Generates Arabic/English marketing drafts and a 14-day no-face/no-voice content calendar in [reports/marketing-starter-pack.md](reports/marketing-starter-pack.md).

Search-feed results are leads only. They do not prove a vacancy is open, a product is in demand, Malaysia is eligible, PayPal is supported, or a business is profitable.

## 2. Customer task intake and AI draft
- Open **Issues → New issue → Request a digital task**.
- The workflow parses the request and generates a structured task brief plus an AI first draft using GitHub Models and the workflow's built-in token.
- The workflow uploads the packet as an artifact for 14 days and comments with a link to the workflow run.
- Current model: `mistral-ai/ministral-3b`. GitHub Models availability and rate limits apply; no separate paid API key is configured.
- Supported request categories include translation, writing, menu/recipe documents, market/product research, social copy, and design briefs.

## 3. Important boundaries
- **Requests are not automatically accepted.** The AI output is a draft and must be checked for accuracy, missing inputs, rights, privacy, and scope.
- Market research drafts do not constitute live web research or verified prices, demand, suppliers, commissions, or country eligibility.
- Customer issues and comments are public in this repository. Do not submit passwords, identity documents, bank/payment details, confidential business data, or private customer information.
- The current workflow does not privately deliver files to customers, contact customers outside GitHub, create affiliate accounts, publish listings or posts, accept payments, buy products, sign contracts, or make commitments.
- Any financial, legal, public-publishing, account, or customer commitment requires human approval.

## 4. Cost
The repository uses GitHub Actions, public RSS feeds, and GitHub Models. GitHub's free usage limits and model rate limits apply; paid usage must not be enabled without checking the current terms and obtaining approval.
