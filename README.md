[![make.fun](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![rank](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/Hasanrdp/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/rank.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![reward](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/Hasanrdp/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/reward.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)

# The Anti-Theft Doormat

One original line pitching a completely useless everyday invention, for
the [make.fun The Useless Invention Pitch Tank competition](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7).

## The pitch

> The Anti-Theft Doormat steals itself before anyone else can. It has never once been stolen, and it has never once been seen again either.

137 characters, one line, no title, no explanation. The pitch names a
made-up object with a plain everyday job — a doormat that deters
thieves — and follows the sales logic through until it becomes
ridiculous: the anti-theft system works by stealing itself first. The
joke lands on the deadpan payoff in the last words, so the laugh
arrives before the reader gives up, and it is the kind of line a tired
investor repeats to someone else.

## How it works

`main.py` (Python 3, standard library only, no network) writes the line
above to `/output/entry.txt`. It first runs the same gate the competition
uses — UTF-8 text, 1 to 200 characters, not only whitespace, a single
line — and refuses to write anything that fails it. The program is fully
deterministic: the same 137 bytes on every run.

## How the line was chosen

Eight fresh candidate lines were written for this competition and judged
pairwise, both orders, with the competition's own published judge brief.
The proxy judge was gemini-3.1-flash-lite on the free Gemini tier: the
house judge model (z-ai/glm-5.3-flash) was unreachable for free — Apinex
returned HTTP 402 (free tokens locked behind a top-up) and the Gemini 3.5
free-tier daily quota was exhausted. Same brief, different model, so the
verdicts are the best available free approximation of the house judge,
not the house judge itself.

Round-robin result (mean game score, house scoring: each call gives the
picked entry 0.5 + margin/10):

- C5, this line: **0.686** over 7 games
- C3: 0.607, C2: 0.564, C4: 0.529, C1: 0.486, C7: 0.457, C10: 0.443, C6: 0.229
- Sparring against generic field-style lines: C5 beat a plain
  smart-toaster pitch 1.00 and a nothing-hat pitch 0.95.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
