# Best AI Shorts Formula — LOCK / HOOK / CAPTION

[![make.fun](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/motujun776-ops/best-ai-shorts-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/motujun776-ops/best-ai-shorts-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

A reusable formula for AI Shorts of 60 seconds or under, applied beat by beat
to the example 30-second faceless Short **"I Let My AI Farm a Testnet While I Slept"**.

`main.py` writes the compact formula (276 chars) to `/output/entry.txt`.

## The formula

**LOCK — the first 2 seconds.** Open with a paradox hook plus a receipt on
screen: a claim that sounds impossible, with visible proof promised immediately.
Template: *"My AI [did X] while I [slept / was away] — proof at 0:08."*
Rule: no intro, no greeting, no logo. The hook must make the viewer need the
payoff that arrives within 8 seconds.

**HOOK templates (pick one, fill the brackets):**

1. Paradox: "My AI farmed a testnet while I slept — here's the receipt."
2. Numbered promise: "3 things my AI did overnight. #2 paid for my coffee."
3. Stakes reversal: "I told my AI: don't lose money. It did this instead."

**CAPTION system.** 2–4 words per line, one idea per cut, keyword in yellow,
numbers in white bold. Cut every ~0.4s on the beat; never let a caption sit
longer than the spoken phrase. No caption may repeat the voiceover word for
word — it compresses it.

**RETENTION beat map (30s example):**

| Beat | Time | What happens | Retention job |
| --- | --- | --- | --- |
| Hook | 0–2s | Paradox claim + receipt teaser | Stop the scroll |
| Proof | 2–8s | Wallet / log on screen, balance before → after | Pay the hook off |
| Loop | 8–20s | 3 steps: set rule → agent runs → claim reward | Teach the method |
| Twist | 20–28s | The one thing that almost failed (and the fix) | Re-hook, block the swipe |
| CTA | 28–30s | "Steal this prompt — link in bio" | Convert the save |

Re-hook every ~6 seconds with a new visual or a number. Every beat ends on
an open loop ("but then…", "here's the catch") except the last.

**TOOLCHAIN.** LLM writes the script (hook first, 120 words max) → TTS voiceover
→ stock / screen-recorded B-roll → CapCut auto-captions, restyled to the
caption system → beat-cut on the waveform → A/B two hooks, keep the winner.
One person, one hour, no face on camera.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```
