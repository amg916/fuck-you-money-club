"""Volume 035 diagrams: Subject-To & Wraparound Note Arbitrage."""

from typing import Any, Dict, List

VOLUME_035_SUBTITLE: str = (
    "Buy on a Mirror Wrap, Sell on an Equity Wrap: Subject-To Takeovers, "
    "Hybrid Seller Notes, Due-on-Sale Defense, Servicer-Run Back Offices, "
    "and Note Partials That Recycle Capital"
)


def build_volume_035_diagrams_data() -> List[Dict[str, Any]]:
    """Return the eight Volume 035 diagram specifications."""
    return [
        {
            "diagram_id": "diag-01-wrap-mechanics-process-flow",
            "chapter_number": 1,
            "title": "The Wrap Machine, From Target List to Servicer",
            "subtitle": "Mirror wrap in, equity wrap out, spread earned on the full balance",
            "caption": (
                "Five steps practitioners describe for laying a larger wrap note over a live "
                "underlying loan, with the buyer paying the wrap holder and a servicer paying "
                "the original lender first."
            ),
            "assumptions_note": (
                "Targeting filters come from Chris Goff's nationwide query; buy-side and "
                "sell-side structures come from Bill Brunchick; servicing order comes from "
                "Scott Horne. No figures beyond those reported are implied."
            ),
            "note": (
                "Sources: Chris Goff (X_UODDIMvFs), Bill Brunchick with Kris Haskins "
                "(kM__5b36grI), Scott Horne's Owner Finance Network (VDXOvtqzbZk)."
            ),
            "chart_type": "process_flow",
            "stages": [
                {
                    "step": "01",
                    "label": "Pull Absentee-Owner Targets",
                    "value": "Step 1",
                    "detail": (
                        "Chris Goff filters absentee owners with values above $300,000, at least "
                        "20% equity and two-plus years of ownership; his nationwide query "
                        "returned 7,284,401 properties."
                    ),
                },
                {
                    "step": "02",
                    "label": "Buy on a Mirror Wrap",
                    "value": "Step 2",
                    "detail": (
                        "Brunchick buys on a mirror wrap when there is little or no equity, "
                        "matching the underlying terms."
                    ),
                },
                {
                    "step": "03",
                    "label": "Sell on an Equity Wrap",
                    "value": "Step 3",
                    "detail": (
                        "Mark up both price and rate so the spread runs on the full balance; "
                        "Brunchick shows 6% on $20,000 of equity plus a 2% gap on an $80,000 "
                        "first at 4%."
                    ),
                },
                {
                    "step": "04",
                    "label": "Record the Security Instrument",
                    "value": "Step 4",
                    "detail": (
                        "Never record the note itself; record the deed of trust or mortgage "
                        "with the wraparound rider (Brunchick)."
                    ),
                },
                {
                    "step": "05",
                    "label": "Board a Payment Servicer",
                    "value": "Step 5",
                    "detail": (
                        "Scott Horne routes every payment through a servicer that pays the "
                        "underlying lender first and the seller last, the industry's "
                        "fraud preventer."
                    ),
                },
            ],
        },
        {
            "diagram_id": "diag-02-due-on-sale-exposure-funnel",
            "chapter_number": 6,
            "title": "Due-on-Sale Exposure, From Deal Samples to Cure Clocks",
            "subtitle": "Reported call counts narrow to the operator's time-boxed controls",
            "caption": (
                "Practitioner-reported sample sizes and call counts show the clause is a "
                "lender right rarely exercised, followed by the two clocks operators manage "
                "when it matters."
            ),
            "assumptions_note": (
                "Each stage is a separate practitioner sample or rule, not one cohort; "
                "conversions restate each speaker's own reported outcome and are not "
                "chained probabilities."
            ),
            "note": (
                "Sources: Investor Army Podcast guest (WFGzQCgPP54), Horne Real Estate Law "
                "(00RujvVfDRc), Pace Morby (cOTyo3LTDPk), In Rem Podcast (d9fjKwIC-VE)."
            ),
            "chart_type": "funnel",
            "stages": [
                {
                    "label": "Owner-Financed Mortgages Tracked",
                    "value": 15000,
                    "display": "15,000 mortgages",
                    "conversion": "Fewer than ten calls reported",
                    "detail": "Investor Army Podcast guest's count across owner-financed mortgages.",
                },
                {
                    "label": "Owner-Finance Wrap Closings",
                    "value": 10000,
                    "display": "10,000 deals",
                    "conversion": "13 due-on-sale cases",
                    "detail": "Horne Real Estate Law's reported incidence across its wrap closings.",
                },
                {
                    "label": "Subject-To Houses per Call",
                    "value": 500,
                    "display": "About 1 in 500 houses",
                    "conversion": "About one call per 500 houses",
                    "detail": (
                        "Pace Morby's estimate, including deals using land trusts; he adds a "
                        "land trust does not stop the clause."
                    ),
                },
                {
                    "label": "Acceleration Cure Window",
                    "value": 30,
                    "display": "30 days",
                    "conversion": "Pay off, refinance, or deed back",
                    "detail": (
                        "In Rem Podcast found a 30-day window in every clause reviewed, with "
                        "lenders usually offering a 30-day title-back option."
                    ),
                },
                {
                    "label": "Post-Reinstatement Wait",
                    "value": 15,
                    "display": "10 to 15 days",
                    "conversion": "No deed transfer before the wait clears",
                    "detail": (
                        "Morby waits 10 to 15 days after reinstatement to close escrow; a "
                        "deed moved 3 days in is his most common cause of a call."
                    ),
                },
            ],
        },
        {
            "diagram_id": "diag-03-tampa-wrap-entry-waterfall",
            "chapter_number": 3,
            "title": "Entry Profit Before the First Wrap Payment",
            "subtitle": "Dom Inglese's Tampa sub-to at 2.75% resold on a 7% wrap",
            "caption": (
                "The buyer's down payment exceeds the operator's cash in, so the deal is "
                "profitable before monthly spread begins."
            ),
            "assumptions_note": (
                "All figures are Dom Inglese's reported deal numbers; the $330,000 all-in "
                "basis is shown as a reference bar, and no cash-flow figure is projected."
            ),
            "note": "Source: Dom Inglese (Lv34MZLHg1I @ 00:03:24).",
            "chart_type": "waterfall",
            "bars": [
                {"label": "Operator All-In Basis", "value": 330000, "display": "$330,000", "kind": "total"},
                {"label": "Wrap Sale Price", "value": 400000, "display": "$400,000", "kind": "total"},
                {"label": "Wrap Note Carried at 7%", "value": 350000, "display": "-$350,000", "kind": "deduction"},
                {"label": "Buyer Down Payment", "value": 50000, "display": "$50,000", "kind": "total"},
                {"label": "Operator Cash In", "value": 40000, "display": "-$40,000", "kind": "deduction"},
                {"label": "Entry Profit Before Cash Flow", "value": 10000, "display": "$10,000", "kind": "result"},
            ],
        },
        {
            "diagram_id": "diag-04-subto-pitch-percentages",
            "chapter_number": 2,
            "title": "The Numbers Behind the Subject-To Pitch",
            "subtitle": "Seller costs, entry scores and the friction points practitioners report",
            "caption": (
                "Percentages subject-to buyers cite when pitching sellers and screening "
                "entry, from retail-sale cost to title and insurance friction."
            ),
            "assumptions_note": (
                "Single-point claims show identical min, max and typical values; the entry "
                "fee bar spans the 16% scored deal to the 25% ceiling."
            ),
            "note": (
                "Sources: Pace Morby (1GjR0GDWoyo, bKMcgnoYXfQ, X94W660WDh8), Flipping "
                "Mastery TV (rYMNGajRMfo), Lex Levinrad (YY7F8y8K0cU)."
            ),
            "chart_type": "horizontal_bars",
            "unit": "Percent",
            "bars": [
                {
                    "label": "Seller Retail Sale Cost (Morby)",
                    "min": 10,
                    "max": 10,
                    "typical": 10,
                    "display": "About 10% (3% + 3% + about 4%)",
                },
                {
                    "label": "Sub-To Entry Fee Score (Flipping Mastery TV)",
                    "min": 16,
                    "max": 25,
                    "typical": 16,
                    "display": "16% scored; under 25% is high",
                },
                {
                    "label": "Sellers Deferring Equity (Morby)",
                    "min": 80,
                    "max": 80,
                    "typical": 80,
                    "display": "80% defer equity 3 to 4 years",
                },
                {
                    "label": "Buyers Tripped by Insurance Step (Levinrad)",
                    "min": 90,
                    "max": 90,
                    "typical": 90,
                    "display": "90% trip on keeping the seller's policy",
                },
                {
                    "label": "Title Reports Showing Issues (Morby)",
                    "min": 99,
                    "max": 99,
                    "typical": 99,
                    "display": "99% of reports he sees",
                },
            ],
        },
        {
            "diagram_id": "diag-05-hybrid-underwriting-gates",
            "chapter_number": 5,
            "title": "Four Gates Before a Hybrid or Wrap Closes",
            "subtitle": "Lien coverage, real arrears, active income, borrower pre-screen",
            "caption": (
                "Kill-or-proceed gates practitioners apply when structuring subject-to plus "
                "seller-note hybrids and carrying wrap paper."
            ),
            "assumptions_note": (
                "Gate order is an organizing sequence; each rule is stated by the attributed "
                "practitioner, and the $5,000 buffer is Pace Morby's reported legal-fee gap."
            ),
            "note": (
                "Sources: Scott Horne's Owner Finance Network (it6vSh38OhY), Pace Morby "
                "(t7aFESM6V_k, rQCg4GFRLAI), Fusion Notes (JAyoDBTIEIE)."
            ),
            "chart_type": "decision_tree",
            "nodes": [
                {
                    "gate": "G1",
                    "question": (
                        "Is the wrap balance at least equal to every underlying lien, including "
                        "modification, down-payment assistance and 0% HUD liens?"
                    ),
                    "pass_next": "G2",
                    "fail_action": "Restructure; the position can drift upside down (Scott Horne).",
                },
                {
                    "gate": "G2",
                    "question": (
                        "Are payoff and arrears confirmed with the lender, plus about $5,000 "
                        "for legal fees?"
                    ),
                    "pass_next": "G3",
                    "fail_action": "Rebuild the entry fee; the title company is not the bank (Pace Morby).",
                },
                {
                    "gate": "G3",
                    "question": "If using the Morby Method, is active income coming in on the deal?",
                    "pass_next": "G4",
                    "fail_action": "Kill the Morby Method; people take the cash out and bail (Pace Morby).",
                },
                {
                    "gate": "G4",
                    "question": (
                        "Does a five-minute pre-screen show no bankruptcies, foreclosures or "
                        "missed mortgage payments in the last 12 months?"
                    ),
                    "pass_next": "Carry the paper and close",
                    "fail_action": "Decline to carry paper on the wrap (Fusion Notes).",
                },
            ],
        },
        {
            "diagram_id": "diag-06-note-buyer-operating-model",
            "chapter_number": 11,
            "title": "The Non-Performing Note Buyer's Operating Model",
            "subtitle": "First-position paper, licensed servicing, borrower-first resolution",
            "caption": (
                "The note buyer sits at the center of servicers, sourcing channels, diligence "
                "and borrower resolution, exiting through the borrower before foreclosure."
            ),
            "assumptions_note": (
                "Headcount was not reported by practitioners; spoke KPIs restate reported "
                "rules and results only."
            ),
            "note": (
                "Sources: Colin Whitenack (gxiK62dzE34), PPR Capital Management "
                "(DEk2gIFHJiM), Fusion Notes (PXDW2SqUfMA), Sierra Davis (UimgP_cJydU), "
                "FIXnotes (lxjMbDIOEGw), Lauren Wells via Preferred Trust (nauUgmh1YZg)."
            ),
            "chart_type": "org_architecture",
            "center": {
                "role": "Note Buyer",
                "headcount": "Not reported; boutique shops up to a $600-700M NPL desk",
                "focus": "First-position, secured single-family collateral with deep equity",
            },
            "spokes": [
                {
                    "role": "Licensed Loan Servicer",
                    "type": "Required partner",
                    "kpi": "Boarded at closing or the deal is killed (Whitenack, PPR)",
                },
                {
                    "role": "Servicers and Foreclosure Attorneys",
                    "type": "Off-market sourcing",
                    "kpi": "Leads on portfolio sales and fund closings (Fusion Notes)",
                },
                {
                    "role": "Diligence on People, Property, Paperwork",
                    "type": "Bid gate",
                    "kpi": "Finished inside a 14 to 21 day window with BPO, insurance, taxes (Sierra Davis)",
                },
                {
                    "role": "Borrower Resolution",
                    "type": "Rapport and intel",
                    "kpi": "About 90% reperform, under 5% liquidated (Lauren Wells, 7e Investments)",
                },
            ],
        },
        {
            "diagram_id": "diag-07-seller-finance-vs-bank-entry",
            "chapter_number": 4,
            "title": "Making the Seller the Bank, by the Percentages",
            "subtitle": "Creative entry cost against bank down payments and seller-note rates",
            "caption": (
                "Pace Morby's average 8% entry compares with the 30-35% down a bank requires, "
                "while Key & Capital models seller notes at 6-9%."
            ),
            "assumptions_note": (
                "Buckets are percentages reported by different practitioners and are shown "
                "side by side, not summed."
            ),
            "note": (
                "Sources: Pace Morby (_M0q3Da-vxU), Key & Capital (dzuLMB2Szxc), Flipping "
                "Mastery TV (-E2cCPmM_Q0)."
            ),
            "chart_type": "stacked_comparison",
            "total_range": "8% creative entry vs 30-35% bank down payment (percent of price)",
            "buckets": [
                {
                    "label": "Pace Morby Average All-In Entry",
                    "low": 8,
                    "high": 8,
                    "notes": "Down payment plus closing costs, about 8%.",
                },
                {
                    "label": "Bank Down Payment Requirement",
                    "low": 30,
                    "high": 35,
                    "notes": "$80-100K on a $300K house, per Pace Morby.",
                },
                {
                    "label": "Key & Capital Seller-Note Rates",
                    "low": 6,
                    "high": 9,
                    "notes": "Modeled with 5-7 year balloons; a 0% seller note is not clever.",
                },
                {
                    "label": "Real Estate Owned Free and Clear",
                    "low": 30,
                    "high": 30,
                    "notes": "Pace's sizing of the seller-finance target pool.",
                },
            ],
        },
        {
            "diagram_id": "diag-08-partial-sale-roadmap",
            "chapter_number": 12,
            "title": "From Bid to Partial Sale to First Position",
            "subtitle": "Price it, audit it, size the partial, clean up the wrap",
            "caption": (
                "A four-stage path for buying a note, selling a front partial and keeping "
                "the tail, built from Paperstac and Cal Ewing operating rules."
            ),
            "assumptions_note": (
                "Week labels are an organizing frame; practitioners did not state a "
                "four-week timeline. Dollar and yield figures are their reported examples."
            ),
            "note": (
                "Sources: Paperstac (MkofIE1Xq0o, XRyBErGyKgQ, 5bOm5hdSRXc), Cal Ewing "
                "(LCY-eZOK6gw)."
            ),
            "chart_type": "timeline_roadmap",
            "weeks": [
                {
                    "week": "Week 1",
                    "title": "Lock an Indicative Bid",
                    "deliverable": "Bid built off verified rate, UPB, origination date and last pay date",
                    "gate": "Never lowball every listing by $20,000 (Paperstac)",
                },
                {
                    "week": "Week 2",
                    "title": "Clean the Collateral",
                    "deliverable": "FBO wording, address and signer confirmed and screenshotted",
                    "gate": "Vesting verified before collateral goes to the auditor (Paperstac)",
                },
                {
                    "week": "Week 3",
                    "title": "Size and Model the Partial",
                    "deliverable": (
                        "On a $400 payment, 12 months equals $4,800; paying $4,000 earns about "
                        "20% while $5,000 loses money"
                    ),
                    "gate": "Payoff, auction and REO splits modeled before any partial sells (Cal Ewing)",
                },
                {
                    "week": "Week 4",
                    "title": "Move the Wrap to First Position",
                    "deliverable": "Title run, underlying lien disclosed, partial proceeds pay it off",
                    "gate": "Assignments and deeds recorded (Paperstac)",
                },
            ],
        },
    ]


VOLUME_035_POSITIONING_ALTERNATIVES: List[Dict[str, Any]] = [
    {
        "title": "The Spread on the Full Balance",
        "subtitle": "Buy on a mirror wrap, sell on an equity wrap, and get paid before the first payment",
        "audience": "Investors holding or acquiring low-rate subject-to loans who want wrap disposition income",
        "research_basis": (
            "Bill Brunchick's roughly 1,200 wrap closings and 6%-plus-2% spread example, Chris "
            "Goff's $126,000 full-cycle model, Dom Inglese's $10,000 entry profit, and Propelio "
            "TV's $142,377 collected on $20,000 of equity."
        ),
        "sources": [
            "https://www.youtube.com/watch?v=kM__5b36grI&t=656s",
            "https://www.youtube.com/watch?v=X_UODDIMvFs&t=332s",
            "https://www.youtube.com/watch?v=Lv34MZLHg1I&t=204s",
            "https://www.youtube.com/watch?v=pCK7ihJF_-Q&t=970s",
            "https://www.youtube.com/watch?v=6Bdxz-HKeFI&t=1040s",
        ],
        "validation_status": "Grounded strictly in Vol. 035 YouTube practitioner transcripts.",
    },
    {
        "title": "Defusing the Due-on-Sale Boogeyman",
        "subtitle": "Insurance, timing, servicing and bankruptcy screens that keep sub-to deals alive",
        "audience": "Subject-to and wrap operators who want an operational risk playbook instead of fear",
        "research_basis": (
            "Pace Morby's 1-in-500 call rate and 10 to 15 day reinstatement wait, Horne Real "
            "Estate Law's 13 cases in 10,000 deals, Eddie Speed's 90% insurance trigger, Evan "
            "Ragsdale's deed-back cure, and the 90-day seller bankruptcy clawback window."
        ),
        "sources": [
            "https://www.youtube.com/watch?v=cOTyo3LTDPk&t=207s",
            "https://www.youtube.com/watch?v=00RujvVfDRc&t=1144s",
            "https://www.youtube.com/watch?v=coT9sTaZqQg&t=787s",
            "https://www.youtube.com/watch?v=m8scT0nPuzY&t=128s",
            "https://www.youtube.com/watch?v=nAfkFrw2mTU&t=60s",
        ],
        "validation_status": "Grounded strictly in Vol. 035 YouTube practitioner transcripts.",
    },
    {
        "title": "Paper You Can Sell",
        "subtitle": "Servicer-boarded notes, partial sales and NPL resolutions that turn wraps into liquidity",
        "audience": "Note holders and buyers who want to recycle capital through partials and reperforming paper",
        "research_basis": (
            "Scott Horne's servicer payment order, the Reweys' 96-payment partial sale for $47,615, Cal Ewing's "
            "10.48% partial IRR, Paperstac's buy-full, sell-front-partial play, and 7e "
            "Investments' roughly 90% reperformance rate."
        ),
        "sources": [
            "https://www.youtube.com/watch?v=VDXOvtqzbZk&t=467s",
            "https://www.youtube.com/watch?v=adTW0EyLeRk&t=596s",
            "https://www.youtube.com/watch?v=UwiEQOh84Y4&t=1685s",
            "https://www.youtube.com/watch?v=LCY-eZOK6gw&t=591s",
            "https://www.youtube.com/watch?v=XRyBErGyKgQ&t=805s",
            "https://www.youtube.com/watch?v=nauUgmh1YZg&t=507s",
        ],
        "validation_status": "Grounded strictly in Vol. 035 YouTube practitioner transcripts.",
    },
]
