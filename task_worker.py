#!/usr/bin/env python3
"""Turn a public task issue into a structured, safe execution packet.

This first worker does deterministic triage and creates a draft brief.
It does not pretend to perform AI translation, research, design, or customer work.
"""
import json
import os
import re
from pathlib import Path

def field(body, heading):
    match = re.search(r"### " + re.escape(heading) + r"\s*\n+(.*?)(?=\n### |\Z)", body, re.S | re.I)
    value = match.group(1).strip() if match else ""
    value = re.sub(r"^[-*]\s*", "", value)
    if value.lower() in {"(not provided)", "not provided", "_no response_"}:
        return ""
    return value

def clean(value):
    value = re.sub(r"\r", "", value or "")
    value = re.sub(r"\n{3,}", "\n\n", value)
    return value.strip()

def main():
    event_path = os.environ.get("GITHUB_EVENT_PATH")
    if not event_path:
        raise SystemExit("GITHUB_EVENT_PATH is required")
    event = json.loads(Path(event_path).read_text(encoding="utf-8"))
    issue = event.get("issue", {})
    number = issue.get("number")
    title = issue.get("title", "Task request")
    body = clean(issue.get("body", ""))
    category = field(body, "Task category")
    request = field(body, "What do you need?")
    source = field(body, "Source material")
    deadline = field(body, "Desired deadline")
    contact = field(body, "Contact method (optional)")
    if not number or not request:
        raise SystemExit("Issue number or task description is missing")

    sensitive = re.compile(r"(password|passcode|one[- ]time code|otp|bank account|credit card|passport number|national id)", re.I)
    warning = "Potential sensitive-data terms detected. Do not reproduce or process secrets; ask the requester to remove them." if sensitive.search(body) else "No obvious sensitive-data keywords detected; this is not a privacy guarantee."
    safe_source = "[Source material omitted from generated packet for privacy review.]" if sensitive.search(source) else (source or "(Not supplied)")
    out = Path("task-output") / f"task-{number}"
    out.mkdir(parents=True, exist_ok=True)

    brief = f"""# Task intake packet — #{number}

- Title: {title}
- Category: {category or "Not selected"}
- Desired deadline: {deadline or "Not supplied"}
- Contact: {contact or "Not supplied"}
- Intake status: RECEIVED — NOT ACCEPTED

## Customer request

{request}

## Source material

{safe_source}

## Safety and privacy check

{warning}

This issue is public. Do not publish personal identity documents, passwords, bank/payment details, private customer information, or confidential business data.

## Execution decision

This packet is an intake and scoping aid, not a promise to perform the work. A human must confirm scope, capability, deadline, rights to source material, and any legal or commercial constraints before accepting the task.
"""
    brief += "\n"
    (out / "task-brief.md").write_text(brief, encoding="utf-8")

    category_l = (category or "").lower()
    if "translation" in category_l:
        draft = """# Translation workbench

## Required before execution
- Source language and target language
- Full source text and intended audience
- Tone (formal, conversational, marketing, technical)
- Whether formatting must be preserved

## Deliverable
A translated draft with a terminology/ambiguity note. No translation has been performed by this intake worker.
"""
    elif "menu" in category_l or "recipe" in category_l:
        draft = """# Menu / recipe workbench

## Suggested deliverable structure
- Item name (Arabic / English)
- Short accurate description
- Ingredients and allergen notes supplied by the requester
- Portion size
- Price (only if provided and confirmed)
- Preparation notes

## Missing information
Do not invent ingredients, allergen status, prices, halal claims, or food-safety claims.
"""
    elif "market" in category_l or "product" in category_l:
        draft = """# Market research workbench

## Research questions
1. Who is the target customer and location?
2. What problem or demand signal is being tested?
3. What competing offers and price points need checking?
4. What supplier, shipping, returns, taxes and platform fees apply?
5. What evidence would validate demand before spending money?

## Evidence rule
This intake worker has not searched the live market. Add dated sources and distinguish verified facts from assumptions before making a recommendation.
"""
    elif "social media" in category_l or "writing" in category_l:
        draft = """# Content / copy workbench

## Drafting requirements
- Platform and target audience
- Product/service facts and proof
- Desired language and tone
- Call to action and destination
- Required dimensions or character limits

## Truthfulness rule
Do not invent product features, discounts, testimonials, results, scarcity, or affiliate relationships.
"""
    elif "design" in category_l:
        draft = """# Design brief workbench

## Required design inputs
- Platform and dimensions
- Brand name, logo and permitted assets
- Exact copy and language
- Audience and visual direction
- Output format

## Rights check
Use only assets the requester owns or is authorized to use. This worker has not generated a visual design.
"""
    else:
        draft = """# Execution workbench

The request needs manual scoping. Break it into:
1. Exact deliverable
2. Inputs and permissions required
3. Acceptance criteria
4. Deadline and estimated effort
5. Privacy, copyright, safety, and legal checks

No customer work has been performed by this intake worker.
"""
    (out / "execution-workbench.md").write_text(draft, encoding="utf-8")
    print(f"Prepared intake packet for issue #{number} in {out}")

if __name__ == "__main__":
    main()
