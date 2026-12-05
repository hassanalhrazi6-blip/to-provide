#!/usr/bin/env python3
"""Create a no-face/no-voice marketing starter pack without inventing products."""
from pathlib import Path
from datetime import datetime, timezone

today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
text = f"""# Marketing and sales execution starter pack

Generated: {today}

This is a production-ready draft pack, not a claim that any product, affiliate link, supplier, or customer offer has been verified. Replace bracketed fields only after checking the official offer and its terms. Do not publish placeholder copy.

## 1. Affiliate product promotion — short video

**Visual sequence (15–20 seconds, no face or voice):**
1. Close-up of the real product and its packaging.
2. Show the problem it solves.
3. Demonstrate one real feature.
4. Show the actual price and shipping terms from the seller.
5. End with a clear disclosure and the affiliate link location.

**On-screen hook:** "هل يستحق [اسم المنتج] الشراء؟"
**Caption:** "جرّبنا/راجعنا [اسم المنتج] من ناحية [ميزة حقيقية]. السعر والتوفر قد يتغيران؛ راجع تفاصيل البائع قبل الطلب. هذا رابط عمولة وقد أحصل على عمولة إذا اشتريت من خلاله، دون تكلفة إضافية عليك: [رابط العمولة]."
**English:** "Is [product] worth it? A quick look at [verified feature]. Price and availability can change; check the seller's listing. This is an affiliate link, so I may earn a commission at no extra cost to you: [affiliate link]."

## 2. Digital design service — client acquisition post

**Visual:** A before/after portfolio slide using only work you own or have permission to show.
**Hook:** "تحتاج إعلاناً مرتباً لمتجرك؟"
**Arabic caption:** "أصمم منشورات وعروضاً للمتاجر والمطاعم بالعربية والإنجليزية. أرسل نوع النشاط والمقاس المطلوب لتحصل على نموذج مبدئي ونطاق سعر واضح. لا تدفع قبل الاتفاق على العمل والتسليم."
**English caption:** "Need clean Arabic/English social posts for your shop or restaurant? Share your business type and required size for a clear scope and quote. No payment before the deliverables and terms are agreed."

## 3. Supplier-fulfilled product test — no inventory

**Do not list or advertise until:** supplier identity is checked; sample/quality evidence is reviewed; shipping to Malaysia and delivery time are confirmed; landed cost, tax/customs, returns, refunds and platform fees are calculated; product claims and images are authorized; and a realistic margin remains.

**Validation post draft:** "نفكر بإضافة [فئة المنتج]. ما أهم شيء عندك: السعر، الجودة، أم سرعة التوصيل؟"
This is a demand-research question, not an offer or pre-order.

## 4. Two-week no-face/no-voice content calendar

| Day | Format | Topic | Required proof before publishing |
|---|---|---|---|
| 1 | Slideshow | Problem → solution | Real product/service |
| 2 | Short clip | Three features | Verified features |
| 3 | Carousel | Common buying mistake | Accurate advice |
| 4 | Before/after | Design transformation | Rights to both images |
| 5 | Short clip | How it works | Real demonstration |
| 6 | Comparison | Option A vs B | Current specs/prices |
| 7 | FAQ | Answer one question | Verified answer |
| 8 | Slideshow | Who benefits most | Honest use case |
| 9 | Short clip | Packaging or process | Actual footage |
| 10 | Carousel | Cost breakdown | Full costs disclosed |
| 11 | Short clip | Customer problem | No fabricated testimonial |
| 12 | FAQ | Shipping/returns/payment | Official policy |
| 13 | Comparison | Value vs price | Evidence and date |
| 14 | Recap | What we learned | Real results only |

## 5. Publishing checklist

- Confirm the account, target country, offer, and intended audience.
- Verify the official seller/affiliate terms and that Malaysia is eligible.
- Confirm payout method and threshold; never assume PayPal is supported.
- Disclose affiliate relationships clearly wherever required.
- Use only licensed product photos/video and accurate claims.
- Never fabricate reviews, sales, scarcity, discounts, or customer results.
- Check platform rules and applicable Malaysian requirements before publishing.

## 6. What the cloud agent can execute now

- Discover and organize public leads across work, affiliate, design, and ecommerce.
- Produce ranked research reports and these marketing drafts on each scheduled run.
- Create draft captions, creative briefs, and validation checklists.

## 7. What remains blocked by missing account/offer data

- Registering for affiliate programs or marketplaces (identity, eligibility and contract acceptance).
- Creating tracked affiliate links (requires an approved affiliate account).
- Listing or advertising a real product (requires a verified product, supplier, price, shipping and returns).
- Publishing to social channels (requires a selected offer and media that truthfully represents it).
- Messaging customers, accepting orders, signing contracts, buying inventory or spending money.

The agent must not invent an offer or make financial/legal commitments on the user's behalf.
"""
Path("reports").mkdir(exist_ok=True)
Path("reports/marketing-starter-pack.md").write_text(text, encoding="utf-8")
print("Created Arabic/English marketing drafts and a 14-day no-face/no-voice content calendar.")
