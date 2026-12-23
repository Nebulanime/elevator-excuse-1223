# Feel a Journey

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/Nebulanime/elevator-excuse-1223/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/Nebulanime/elevator-excuse-1223/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

An entry for the make.fun bounty **"The Funniest One-Line Excuse Your
Elevator Gave for Stopping Between Floors"**.

## The entry

> I stopped between 5 and 6 because floor 6 keeps summoning me for one flight, and I wanted them to feel a journey.

## The gag

The elevator is not broken — it is holding a grudge, and the grudge is
specific: floor 6 keeps summoning the whole car for a single flight of
stairs. So it parks between 5 and 6, close enough to taunt, too far to
leave, and delivers its excuse in the voice of a petty machine that has
been keeping score. The punchline waits for the back half: *"feel a
journey"* — grand, almost spiritual language for a trip that should
have taken eleven seconds on foot.

## Files

- `main.py` — the whole entry: the line, a `validate()` guard, and a
  `main()` that writes it out. Standard library only, deterministic.
- `.makefun/owner.json` — bounty ownership metadata.
- `LICENSE` — MIT.

## Usage

```sh
python3 main.py
cat /output/entry.txt
```

Running `main.py` validates the entry (non-empty, one line, first
person, at most 160 characters) and writes it exactly — with no
trailing newline — to `/output/entry.txt`, creating `/output` first
if needed.

## Expected output

Exactly one line, **113 characters**, no trailing newline:

```text
I stopped between 5 and 6 because floor 6 keeps summoning me for one flight, and I wanted them to feel a journey.
```
