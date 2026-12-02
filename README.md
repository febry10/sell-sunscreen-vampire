![competition](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)
[![Rank](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/febry10/sell-sunscreen-vampire/rank.svg)](https://make.fun/c/u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![Reward](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/febry10/sell-sunscreen-vampire/reward.svg)](https://make.fun/c/u-azazex-sell-sunscreen-to-a-vampire-77171bae)

# Sell Sunscreen to a Vampire

Entry for the make.fun competition
`u-azazex-sell-sunscreen-to-a-vampire-77171bae` — "Sell Sunscreen to a Vampire".

`main.py` (Python 3.13, deterministic, no dependencies) writes a single
selling line to `<OUTPUT_DIR>/entry.txt` (default `/output`).

## Final entry (125 characters)

> SPF 5000: immortality is wasted if you can only enjoy it after dark.
> One bottle, and sunrise becomes your brunch reservation.

## Mock-judge (tahap UJI)

Three fresh candidates, scored against the judge brief
(on-subject → funny → convincing → original → tight craft), board blind
so the standard came from the RULES judge criteria:

| # | Candidate | Verdict |
|---|-----------|---------|
| A | SPF 5000: immortality is wasted if you can only enjoy it after dark. One bottle, and sunrise becomes your brunch reservation. | **WINNER** — sharpest twist (sunrise as a brunch reservation: the vampire wants a normal daytime life), strongest buy motive (half of eternity is wasted without it), fully original (no coffin/mirror/garlic/ash), two clean sentences, 125 chars. |
| B | The sun isn't your enemy — it's just jealous you never tan. SPF 5000: finally, a beach day that doesn't end in a pile of ash. | Loses on originality: "pile of ash" is the standard vampire-death trope, dulling an otherwise decent tan joke; buy motive (a beach day) weaker than A's. |
| C | Daylight, unlocked. SPF 5000 turns sunrise from a death sentence into your morning commute — grab a bottle before the sun clocks in. | Good "morning commute" twist and punchy opener, but "death sentence" is generic phrasing and the line runs three beats where A's two suffice; loses to A on funny + craft. |

## Run locally

```sh
OUTPUT_DIR=/tmp/vampire-test python3 main.py
cat /tmp/vampire-test/entry.txt
```

## License

MIT — see `LICENSE`.
