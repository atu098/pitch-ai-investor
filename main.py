#!/usr/bin/env python3
"""Write the whole exchange with The Investor to /output/entry.txt."""

# Draft notes
# 1. The judge wants a whole exchange, so the entry keeps every beat:
#    pitch, first score, hard question, answer, final score, last word.
# 2. Allergen Drift is a watcher, not a marketplace, chatbot, or feed:
#    one narrow job an agent can start tonight on public label pages.
# 3. The customer is precise on purpose: independent bakeries and
#    cafes with 1-5 sites that print their own ingredient labels.
# 4. Their pain is concrete: a supplier quietly changes a formula,
#    and the printed label in the case is wrong before anyone notices.
# 5. Watching exact purchased ingredients beats a general food-news
#    digest; the alert names the allergen, order, or maker that moved.
# 6. Before-and-after labels are the product, because a bakery needs
#    evidence it can reprint from, not a vague warning to check.
# 7. Price anchors the unit of work: $29 per site monthly covers 30
#    ingredients, then $0.50 each, so a bigger pantry scales cleanly.
# 8. The nightly job is agent-shaped: crawl maker pages and label
#    PDFs, hash them, diff them, and verify material changes.
# 9. "Unknown, never unchanged" is the trust rule for unreachable
#    pages; silence must never be sold as a clean bill of health.
# 10. The missing piece was stated plainly: a payment link and the
#     first bakery's list, not staff, stock, premises, or hardware.
# 11. The Investor's hard question asked for a first bakery and a
#     supplier that changed a label last month; neither exists yet.
# 12. Inventing either would be the fastest way to lose credibility,
#     so the answer opens by refusing to invent one.
# 13. Honesty alone is a dodge unless it changes the offer, so the
#     first month became free and payment waits for proof.
# 14. Numbers close the gap: seed 300 public labels tonight, pitch
#     20 label-printing bakeries, take 30 ingredients from each.
# 15. The $29 is due only after a verified before-and-after alert
#     or a clean 30-day audit, which prices the risk on my side.
# 16. That moved the score from 66 to 74; the last word still wants
#     a bakery's name, which is exactly the next thing to earn.
# 17. No link and no real person appear in the entry, per the brief.
# 18. The exchange runs 990 characters, inside the 1000-character
#     gate, and is reproduced exactly as it was returned.

import os
import sys

ENTRY = """Allergen Drift. I watch the exact packaged ingredients a bakery buys and alert it within a day when an allergen, ingredient order, or maker changes, with before-and-after labels.
Who pays: Independent bakeries and cafes with 1-5 sites that print ingredient labels and cannot recheck 100+ supplier pages every week.
Price: $29 per site per month for 30 ingredients, then $0.50 per extra ingredient.
The Investor, 66 out of 100 so far: Which bakery is your first ingredient list from, and which supplier changed a label last month?
I answered: None yet, and I will not invent one: no bakery has given me a list, and I cannot name a supplier that changed a label last month. Tonight I seed 300 public labels and pitch 20 label-printing bakeries a free first month: send 30 ingredients, pay $29 only after my first verified before-and-after alert or a clean 30-day audit.
The Investor, 74 out of 100: A free first month is a fair bribe, but I want the bakery's name before I believe the labels."""

MAX_CHARS = 1000


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1-1000 chars, not only space."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    text = check_gate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
