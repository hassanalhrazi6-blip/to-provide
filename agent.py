#!/usr/bin/env python3
"""Multi-lane opportunity researcher for a Malaysia-based solo operator.

Scans public Google News RSS feeds. It discovers leads; it does not certify
legitimacy, create accounts, publish content, contact people, or transact.
"""
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from html import unescape
from urllib.parse import quote
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET
import re
from pathlib import Path

# Each lane explores a different income route. Search results are leads,
# not verified vacancies or guaranteed products/commissions.
LANES = {
    "Remote work and paid tasks": [
        '"remote jobs" Malaysia hiring',
        'freelance remote work Malaysia paid',
        '"AI data annotation" remote Malaysia',
        '"online tasks" Malaysia paid work',
        '"virtual assistant" remote Malaysia hiring',
        '"translation jobs" Arabic English freelance remote',
        '"Arabic language" remote freelance jobs',
    ],
    "Affiliate and commission sales": [
        'affiliate programs Malaysia commission signup',
        'affiliate marketing programs global PayPal commission',
        'brand ambassador commission sales remote Malaysia',
        'commission only sales remote international',
        'creator affiliate programs ecommerce Malaysia',
    ],
    "Design and digital services": [
        'freelance graphic design jobs remote paid',
        'Canva template designer freelance marketplace opportunities',
        'logo social media design freelance jobs remote',
        'digital product creator sell templates marketplace',
        'Arabic English content writing freelance remote',
    ],
    "Global products and ecommerce": [
        'global ecommerce product trends small sellers 2026',
        'cross border ecommerce products demand Southeast Asia',
        'print on demand seller opportunities Malaysia',
        'dropshipping supplier marketplace Malaysia international',
        'no inventory ecommerce supplier fulfillment opportunities',
        'marketplace seller trends international products',
    ],
    "Food and specialist opportunities": [
        'freelance recipe development food content remote',
        'Arabic cuisine food consultant freelance opportunities',
        'chef menu development remote freelance',
    ],
}

BAD = [
    "registration fee", "training fee", "deposit required", "pay to apply",
    "investment required", "forex signals", "multi-level marketing", "mlm",
    "buy a package", "starter kit", "guaranteed income", "pay for access",
    "processing fee", "crypto investment",
]
POSITIVE = [
    "hiring", "job", "freelance", "commission", "affiliate", "partner",
    "seller", "marketplace", "print on demand", "supplier", "ecommerce",
    "e-commerce", "remote", "paid", "creator", "design", "template",
    "product", "food", "chef", "translation", "brand ambassador",
]
MAX_AGE_DAYS = 75

def clean(value):
    value = re.sub(r"<[^>]+>", " ", value or "")
    return re.sub(r"\s+", " ", unescape(value)).strip()

def fetch(query):
    url = "https://news.google.com/rss/search?q=" + quote(query) + "&hl=en-MY&gl=MY&ceid=MY:en"
    req = Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; OpportunityResearchBot/2.0)"})
    with urlopen(req, timeout=25) as response:
        root = ET.fromstring(response.read())
    results = []
    for item in root.findall(".//item"):
        title = clean(item.findtext("title"))
        link = (item.findtext("link") or "").strip()
        description = clean(item.findtext("description"))
        pub = item.findtext("pubDate") or ""
        text = (title + " " + description).lower()
        positives = [word for word in POSITIVE if word in text]
        negatives = [word for word in BAD if word in text]
        try:
            published = parsedate_to_datetime(pub).astimezone(timezone.utc)
            age_days = (datetime.now(timezone.utc) - published).days
            date = published.strftime("%Y-%m-%d")
        except Exception:
            age_days, date = 9999, "Date unavailable"
        # Avoid filling the report with old evergreen articles.
        if positives and not negatives and title and link and age_days <= MAX_AGE_DAYS:
            results.append({
                "title": title, "link": link, "description": description[:500],
                "date": date, "age_days": age_days, "score": len(positives),
                "signals": ", ".join(positives[:6]),
            })
    return results

def main():
    found = {}
    errors = []
    lane_counts = {}
    for lane, queries in LANES.items():
        lane_links = set()
        for query in queries:
            try:
                for item in fetch(query):
                    item["lane"] = lane
                    found[item["link"]] = item
                    lane_links.add(item["link"])
            except Exception as exc:
                errors.append(f"{lane} / {query}: {type(exc).__name__}: {exc}")
        lane_counts[lane] = len(lane_links)

    items = sorted(found.values(), key=lambda x: (x["age_days"] <= 14, x["score"], -x["age_days"]), reverse=True)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# Multi-lane income and commerce opportunity scan", "",
        f"Last scan: **{now}**", "",
        "Coverage: remote work, paid tasks, Arabic/English services, affiliate and commission sales, design, digital products, global ecommerce, supplier/fulfilment models, and food-related specialist work.", "",
        f"Freshness filter: results older than {MAX_AGE_DAYS} days are excluded when a publication date is available.", "",
        "> Important: this is automated discovery from public news/search feeds, not a verified live-job or product-price database. A mention of a program or product is not proof that it accepts Malaysian applicants, pays by PayPal, or is profitable. Verify the official program, country eligibility, fees, commission rules, shipping, returns, and payment terms before acting. Never pay to apply, buy stock, or purchase a starter package based on this report.", "",
        "## Coverage by lane", ""
    ]
    for lane, count in lane_counts.items():
        lines.append(f"- **{lane}:** {count} candidate links")
    lines += ["", "## Leads to investigate", ""]
    if not items:
        lines.append("No fresh matching leads passed the initial filter in this scan. Search-feed coverage is incomplete; this is not proof that opportunities do not exist.")
    for i, item in enumerate(items[:60], 1):
        lines += [
            f"### {i}. {item['title']}",
            f"- Lane: {item['lane']}",
            f"- Published: {item['date']} ({item['age_days']} days old)",
            f"- Source: {item['link']}",
            f"- Matching terms: {item['signals']}",
            f"- Summary: {item['description'] or 'Open the source for details.'}",
            ""
        ]
    lines += [
        "## Decision checklist before spending time or money", "",
        "1. Open the original official company, marketplace, or affiliate-program page; do not rely on the news snippet.",
        "2. Confirm Malaysia is an eligible country and that the user’s residency/work status permits the activity.",
        "3. Confirm payout method, minimum withdrawal, fees, currency conversion, commission attribution, refund/chargeback rules, and payout timing. PayPal is preferred but must be explicitly supported.",
        "4. For physical goods, calculate landed cost, shipping time, customs/tax, returns, and customer support. Prefer validated demand and supplier-to-customer fulfilment; do not buy inventory before verified demand.",
        "5. For design/services, check the actual brief, deliverables, rights/licensing, deadline, and payment escrow.",
        "6. Reject upfront fees, paid training, deposits, pyramid schemes, guaranteed returns, and requests for passwords or verification codes.",
        "",
        "## Automation boundary", "",
        "This version researches and ranks public leads and writes this report daily. It does not open accounts, join affiliate programs, create or publish designs/listings, contact customers, accept orders, buy products, or move money. Those actions require suitable connected services, user-owned account access, and explicit approval where money, contracts, public posting, or customer commitments are involved.",
        "",
    ]
    if errors:
        lines += ["## Feeds that could not be reached", ""] + [f"- {e}" for e in errors] + [""]
    Path("reports").mkdir(exist_ok=True)
    Path("reports/latest.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Saved {len(items)} fresh candidate leads across {len(LANES)} lanes; {len(errors)} feed errors.")

if __name__ == "__main__":
    main()
