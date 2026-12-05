# Cloud Opportunity Research and Digital Task Agent

A scheduled GitHub Actions prototype for discovering leads, preparing content drafts, and structuring digital task requests. It is **not** a continuously running autonomous business or a verified income source.

## 1. Opportunity discovery
- Runs automatically at 09:00 and 21:00 Malaysia time (UTC+8) and can be started manually from the Actions tab.
- Searches public news/search feeds across remote work, Arabic/English services, affiliate sales, design, digital products, ecommerce, suppliers, and food-related work.
- Saves candidate leads to [reports/latest.md](reports/latest.md).
- Generates Arabic/English marketing drafts and a 14-day no-face/no-voice content calendar in [reports/marketing-starter-pack.md](reports/marketing-starter-pack.md).

**Evidence limitation:** feed results are discovery leads, not verified vacancies, live product demand, supplier offers, current prices, or guaranteed commissions. Before acting, verify the official page, current terms, Malaysia eligibility, payout method, fees, shipping, returns, and legal/work-permission requirements. Never pay to apply or buy inventory based only on a lead.

## 2. Customer task packet
- Open **Issues → New issue → Request a digital task**.
- The workflow creates a structured task brief and a draft file.
- If `AI_API_KEY` is configured as a GitHub Actions secret, the worker calls an OpenAI-compatible chat-completions endpoint.
- Optional repository variables: `AI_BASE_URL` (defaults to `https://api.openai.com/v1`) and `AI_MODEL` (defaults to `gpt-4.1-mini`).
- Without `AI_API_KEY`, the workflow creates an explicitly labelled offline template. It does not pretend that a language model completed the task.
- The packet is uploaded as a workflow artifact for 14 days.

### Important: public intake
This repository's GitHub Issues are public. Do not use this intake for private customer work or submit personal data, identity documents, passwords, payment details, confidential files, or private business information. It is currently suitable only for non-sensitive test requests. A private customer portal and private delivery channel have not been implemented.

## 3. Safety and operating boundaries
The system does not currently:
- Verify a job vacancy, product demand, seller, supplier, affiliate commission, or payment method automatically.
- Create accounts, apply for jobs, join affiliate programs, contact customers, publish listings/posts, accept orders, or take payments.
- Privately deliver work to customers or make legal/commercial commitments.
- Run continuously 24/7. GitHub Actions runs on a schedule or on repository events.

Human review and explicit approval are required for public posting, spending, contracts, account creation, customer commitments, and other consequential actions.

## 4. Costs and credentials
- The scheduled discovery and offline task-packet path use public feeds and GitHub Actions; GitHub usage limits apply.
- Actual AI drafting requires an API key from a compatible provider and may incur provider charges. Do not add a paid key or enable paid billing unless the account owner explicitly chooses to do so.
- Never place an API key in source code, an issue, a report, or a public file. Use GitHub Actions Secrets.

## 5. Current maturity
Prototype / controlled test stage. The daily scan's Python research and content-generation steps have run successfully in prior executions, but a report-save conflict was observed and its retry logic was updated. The latest retry fix still needs a fresh successful run. The customer-task workflow has not yet been validated end-to-end with a test issue.
