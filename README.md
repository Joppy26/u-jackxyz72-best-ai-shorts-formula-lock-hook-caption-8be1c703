# Best AI Shorts Formula — Lock Hook, Caption & Retention

![make.fun bounty](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)
![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/Joppy26/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/Joppy26/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/reward.svg)

Entry for the [Best AI Shorts Formula bounty](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703).

## The entry

`main.py` writes one compact, repeatable formula for AI Shorts (60 seconds or under) to `/output/entry.txt`. The formula names:

1. **Hook lock (0–2s)** — the exact opening frame (phone alarm at 06:00, wallet balance up overnight), the first spoken line ("My AI made money while I slept."), and the open loop it plants ("a trade failed.").
2. **Caption system** — word-by-word captions, Montserrat Bold, bottom placement; money and times highlighted yellow, everything else white.
3. **Retention structure** — a second-by-second beat map (0 alarm, 2 balance, 6 02:00, 12 03:30, 18 05:00, 22 the failure, 26 balance now, 29 tomorrow?) with re-hooks at each timed agent action and an ending that pays off the loop and loops back into the next Short.
4. **Tool chain** — ChatGPT (script), ElevenLabs (voice), CapCut (captions/cut), 9:16 at 30fps.

The formula is applied beat by beat to the example Short, "I Let My AI Farm a Testnet While I Slept", and ends with how the three locks carry across a series: same hook frame and caption system, a new loop each night.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (279 characters, inside the 1–280 gate). Deterministic: the entry is a constant string, so repeated runs are byte-identical.

## License

MIT — see [LICENSE](LICENSE).
