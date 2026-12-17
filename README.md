# cold-email-formula-20261216

[![Competition](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![Rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/katsumitasachiko-afk/cold-email-formula-20261216/rank.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![Reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/katsumitasachiko-afk/cold-email-formula-20261216/reward.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)

## Entry

A reusable, phone-ready cold email formula for any product. The final entry is 977 UTF-8 characters and is reproduced verbatim below.

```text
HONEST-TRIGGER COLD EMAIL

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
```

Criterion 1: "Is a reusable 1000-character cold email formula for any product, with subject line variants, a short personalized opener template, one clear call to action and a follow-up message, all copy-paste ready; generic or unrelated copy loses to any cold email formula." -> exact phrase in final entry: 'Reply "look" and it is sent.'

Criterion 2: "Its subject line variants are distinct, specific to the prospect or the product, short enough to read on a phone, and written to earn an open without vague clickbait." -> exact phrase in final entry: '- Saw your {{trigger}}'

## Run

```bash
python3 main.py
```

The generator writes `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Two deterministic runs are byte-identical.
