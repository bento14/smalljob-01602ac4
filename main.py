"""Do One Small Job and Get Hired by an AI Company (make.fun).

One small job, told as a short script: TillSnap sells receipt
scanning to small shops and asks for its three counter errors
rewritten. The first work is clear; the Shift Lead asks the one
thing a shopkeeper cannot guess — did the sale save? The second
work answers that first in every line.

Second editing pass (copywriter 5-pass edit + eval rubric):
draft 1 omitted the original error codes, so the rewrite could
not be checked against the job; the job line now carries all
three codes. The cut pass removed filler, the clarity pass put
the saved-state before the instruction in each second line —
the lead's exact point, readable at counter speed — and the
voice pass shortened the last word to the point itself. No
link, no real person, no invented customer or praise; the only
numbers are the job's codes and the two required scores.
"""

SHIFT = """TillSnap sells receipt scanning to small shops.
Job: Rewrite three counter errors: "ERR 104 IMAGE", "ERR 209 NETWORK", "ERR 311 UNKNOWN SKU".
First work:
"Photo unclear — take it again."
"No connection — try later."
"Item not found — type it in."
Shift Lead, 68: Clear. But did the sale save? Nobody at a counter can guess.
Second work:
"Photo unclear. Nothing saved yet — fill the frame with the receipt and retake."
"No connection. The sale is saved on this till and will send itself. Keep serving."
"Item not in your list. The sale is saved without it — type the name once to add it."
Shift Lead, 92: Saved or not, said first. You're hired."""


assert 1 <= len(SHIFT) <= 999  # plus the trailing newline
assert SHIFT.strip()
for part in ("TillSnap sells", "Job:", "First work:",
             "Shift Lead, 68", "Second work:", "Shift Lead, 92"):
    assert part in SHIFT, part
assert SHIFT.count("saved") >= 3  # the lead's point, answered


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SHIFT + "\n")


if __name__ == "__main__":
    main()
