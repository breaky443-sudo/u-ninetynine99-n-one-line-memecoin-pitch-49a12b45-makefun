#!/usr/bin/env python3
"""One-Line Memecoin Pitch (make.fun).

Judge brief, in order: (1) invented memecoin name + one-sentence pitch, name
and pitch need each other; (2) joke lands on the first read; (3) name sticks
-- short, strange, repeatable next day, with a slogan-like hook; (4) reads
like a real pitch, straight-faced claim or promise; (5) fresh -- not the
obvious first memecoin joke (no dogs, no moon, no Elon).

Candidates scored against the brief:
1. FOMOcoin, ex's portfolio up 400% since you sold -- the name is generic
   and the pitch would fit any coin (fails 1 and 5).
2. RENTDUE, pays your landlord in exposure -- muddled, two jokes fighting
   (fails 2).
3. $REGRET, buy the top sell the bottom, roadmap promises to do it again --
   the oldest memecoin joke there is (fails 5).
4. $DIP, every dip is a buying opportunity and every buying opportunity is
   a new dip -- circular logic, name and pitch lock together, deadpan. Good.
5. $GAS (GASFEE), so honest it charges $40 to read its whitepaper, and the
   whitepaper is just this sentence -- the fee is the product, the name is
   the punchline, and the straight face sells it. BEST.
6. $BAG, hold our bags long enough and the roadmap guarantees someone else's
   bags -- bagholder joke, well worn (fails 5).
7. $SLEEP, never sleeps because neither do you, checking the chart at 3 a.m.
   -- relatable but the name is soft and the pitch is a mood, not a claim
   (weak on 1 and 4).

Revision 1: "charges $40" became "charges you $40" -- the reader is now
the one paying, which makes the joke land on them instead of on a stranger.
Revision 2: "so honest" became "so transparent" -- a second joke layered
in, since transparency is the crypto pitch word and here it means the coin
shows you exactly how it takes your money.
"""

LINE = (
    "GASFEE ($GAS) -- the memecoin so transparent it charges you $40 to "
    "read its whitepaper, and the whitepaper is just this sentence."
)


def main():
    import os

    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out = os.path.abspath(out)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if not LINE.strip():
        raise SystemExit("refusing to write an empty entry line")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads the entry as a different user, so the output must
    # be world-readable; set 0644 explicitly so it holds under any umask.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
