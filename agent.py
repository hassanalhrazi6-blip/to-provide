#!/usr/bin/env python3
"""Daily public-web opportunity researcher. No account credentials required."""
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from html import unescape
from urllib.parse import quote
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET
import re
from pathlib import Path

QUERIES = [
    '"remote jobs" Malaysia no experience',
    'freelance remote Malaysia paid PayPal',
    '"AI data annotation" remote Malaysia',
    '"online tasks" Malaysia remote paid',
    '"virtual assistant" remote Malaysia entry level',
    '"translation jobs" Arabic English remote freelance',
    '"Arabic" Malay English remote freelance jobs',
]
GOOD = [
    "remote", "freelance", "part time", "part-time", "work from home",
    "data annotation", "virtual assistant", "translation", "proofreading",
    "customer support", "content moderation", "paid task", "contract"
]
BAD = [
    "registration fee", "training fee", "deposit required", "pay to apply",
    "investment required", "crypto", "forex", "multi-level marketing",
    "mlm", "buy a package", "starter kit", "guaranteed income"
]

def clean(value):
    value = re.sub(r"<[^>]+>", " ", value or "")
    return re.sub(r"\\s+", " ", unescape(value)).strip()

def fetch(query):
    url = "https://news.google.com/rss/search?q=" + quote(query) + "&hl=en-MY&gl=MY&ceid=MY:en"
    req = Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; OpportunityResearchBot/1.0)"})
    with urlopen(req, timeout=25) as response:
        root = ET.fromstring(response.read())
    results = []
    for item in root.findall(".//item"):
        title = clean(item.findtext("title"))
        link = (item.findtext("link") or "").strip()
        description = clean(item.findtext("description"))
        pub = item.findtext("pubDate") or ""
        text = (title + " " + description).lower()
        positive = sum(1 for word in GOOD if word in text)
        negative = [word for word in BAD if word in text]
        if positive and not negative and title and link:
            try:
                date = parsedate_to_datetime(pub).astimezone(timezone.utc).strftime("%Y-%m-%d")
            except Exception:
                date = "Date unavailable"
            results.append({
                "title": title, "link": link, "description": description[:420],
                "date": date, "score": positive
            })
    return results

def main():
    found = {}
    errors = []
    for query in QUERIES:
        try:
            for item in fetch(query):
                found[item["link"]] = item
        except Exception as exc:
            errors.append(f"{query}: {type(exc).__name__}: {exc}")
    items = sorted(found.values(), key=lambda x: (x["score"], x["date"]), reverse=True)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# Daily income opportunity scan",
        "",
        f"Last scan: **{now}**",
        "",
        "Search focus: Malaysia-accessible remote work, freelance tasks, Arabic/English language work, and entry-level online roles.",
        "",
        "> Safety filter: listings mentioning upfront fees, deposits, paid training, investment, crypto/forex, or MLM language are excluded when detected. This is an automated first-pass screen, not proof that an employer is legitimate. Verify the company and payment terms independently. Never pay to apply or share passwords/verification codes.",
        "",
        "## Opportunities to review",
        ""
    ]
    if not items:
        lines.append("No matching listings passed the initial filter in this scan. This does not mean no opportunities exist.")
    for i, item in enumerate(items[:30], 1):
        lines += [
            f"### {i}. {item['title']}",
            f"- Published: {item['date']}",
            f"- Source: {item['link']}",
            f"- Match signals: {item['score']}",
            f"- Details: {item['description'] or 'Open the source for details.'}",
            ""
        ]
    lines += [
        "## Important checks before applying",
        "- Confirm the employer's official website and independently verify the vacancy.",
        "- Check that applicants in Malaysia are eligible.",
        "- Confirm the exact pay, task, withdrawal threshold, and payment method before doing work.",
        "- Do not assume PayPal is supported unless the employer/platform states so.",
        "- This agent only researches and reports public listings. It does not create accounts, apply, message employers, or move money.",
        ""
    ]
    if errors:
        lines += ["## Sources that could not be reached", ""] + [f"- {e}" for e in errors] + [""]
    Path("reports").mkdir(exist_ok=True)
    Path("reports/latest.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Saved {len(items)} candidate listings; {len(errors)} source errors.")

if __name__ == "__main__":
    main()
