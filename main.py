"""One excuse, said out loud to a boss, for a meeting I simply forgot.

Candidates I seriously weighed before picking:
1. "My calendar reminded me so aggressively that I assumed it was a
   threat and stayed away." - funny image, but it blames the tool,
   which is the oldest move in the office-excuse book.
2. "I was so prepared that I took a victory nap and woke up in the
   post-meeting era." - decent turn, yet the nap makes it sound
   careless rather than sheepish, and sheepish is what sells it.
3. "Sorry, I was in the meeting before this one, where we agreed this
   meeting could have been an email." - lands, but the email joke is
   threadbare; a comedy editor has read it four hundred times.
4. "My reminder fired while I was in the shower, so emotionally I
   attended the first minute." - charming, though the shower detail
   invites questions no boss wants answered.
5. The winner below: the mistake compounds itself. Remembering one
   minute late is relatable; spending the whole meeting rehearsing
   the apology instead of walking in is the escalation that makes a
   boss laugh, and it is painfully plausible. Seventeen words, one
   breath, no preamble.

Revision pass: I read the winner aloud as if across a desk. "Just
joining" earns its place because it admits the door was right
there the whole time; trimming "whole" would save a word but lose
the sense that the rehearsal consumed the entire meeting, which is
the confession the boss is actually laughing at. Kept as is, with
a whitespace guard added below so the spoken line stays clean.
"""

import os
from pathlib import Path

LINE = (
    "I remembered one minute late, then spent the whole meeting "
    "rehearsing this apology instead of just joining."
)


def main() -> None:
    words = LINE.split()
    assert LINE.strip() == LINE, "no surrounding whitespace"
    assert "\n" not in LINE, "must stay a single line"
    assert LINE.endswith("."), "one complete sentence"
    assert LINE.count(".") == 1, "exactly one sentence"
    assert len(words) <= 20, f"{len(words)} words exceeds the 20-word cap"
    assert 1 <= len(LINE) <= 150, f"{len(LINE)} chars outside the gate"

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars, {len(words)} words: {LINE}")


if __name__ == "__main__":
    main()
