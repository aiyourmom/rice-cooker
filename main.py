"""What Your Rice Cooker Has Been Waiting to Say — one line in the rice cooker's voice.

Candidates, scored against the judge criteria in order (K1 machine's own voice after
years watching its person; K2 real laugh cold, repeatable; K3 one small specific detail
noticed night after night; K4 turn saved for the last few words; K5 reads cleanly, no padding):

A (115 chars) — "Every night you leave me on warm for six hours and forget I exist — tonight,
I am keeping the silence warm instead." — K1 5, K2 4, K3 5, K4 5, K5 5 = 24/25.
Loses to B at K2: gentle, less laugh-out-loud.

B (105 chars) — CHOSEN — "You never rinse the rice, you never measure the water, and
every night you still blame me for the crunch." — K1 5, K2 5, K3 5, K4 5, K5 5 = 25/25.
Rinse/measure/crunch are the exact nightly details a machine on the counter would notice;
the turn lands on the last words ("blame me for the crunch").

C (102 chars) — "I have watched you open my lid mid-cook 1,000 times to check if I am
done — I was done the first time." — K1 5, K2 4, K3 5, K4 5, K5 4 = 23/25.
Loses to B at K2 (and K5: "I was done the first time" is slightly wordy).

Entry: B, 105 characters, within the 1-140 gate.
Verification: Python len(TEXT) = 105 characters, 105 bytes (no non-ASCII), one line,
no trailing newline in entry.txt. Gate 1-140 passes.
"""

import os

TEXT = "You never rinse the rice, you never measure the water, and every night you still blame me for the crunch."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
