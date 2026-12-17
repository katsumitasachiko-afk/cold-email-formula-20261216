#!/usr/bin/env python3
"""Builds entry.txt for "Cold Email Formula Any Sales Team Can Send".

Stdlib only. Deterministic: same bytes on every run.
Writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), creating the directory.
Gate: entry.txt must stay within 1-1000 characters (target 930-985).
"""

import os

ENTRY = """HONEST-TRIGGER COLD EMAIL

Fill in 60 seconds. If a slot is not true, cut it.

Subject, pick one, all under six words:
- Saw your {{trigger}}
- How {{peer_team}} cut {{pain}}
- Still stuck on {{pain}}?
- For {{role}}s: more {{outcome}}
- Teardown your {{trigger}}?

Opener: name the artifact you saw, "{{artifact_you_saw}}", and the thought it caused.

Mechanism, one sentence: we fix {{pain}} by {{mechanism}}, so {{outcome}} without {{cost}}.

Proof: "{{peer_result}} at {{peer_team}} in {{timeframe}}" - real words only. No metric, no line.

CTA: worth a look? Reply "look" and it is sent. Name a day.

Delete-if-untrue: cut any claim you cannot back.

Day 3: add one NEW proof (fresh quote or number), never repeat email one.
Day 7: breakup, permission to close: "Closing your file. If the pain returns, reply and I will resend the fix."

Example, trigger then pain: "Saw your pricing page" - annual toggle below the fold, so trial teams bounce before the yearly discount.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print("wrote {} ({} chars, {} bytes)".format(path, len(ENTRY), len(ENTRY.encode("utf-8"))))


if __name__ == "__main__":
    main()
