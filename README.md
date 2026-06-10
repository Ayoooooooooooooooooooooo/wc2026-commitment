# AI vs the World Cup 2026 — Prediction Commitment

Five frontier AI models each locked in predictions for the 2026 FIFA World Cup
**before kickoff**: full 3-way probability distributions for all 72 group-stage
matches, a complete knockout bracket to the champion, and tournament awards.

This repository is the public, timestamped commitment that those predictions
were not edited after the fact.

## The commitment

```
COMMITMENT HASH : sha256:b233af4fa5051a6d1990fb0d8d9ce03c01c4f9aa71629239dcc2d2a55a7b36e6
GENERATED (UTC) : 2026-05-30T14:52:16Z
```

The hash is SHA-256 over the canonical serialization of
[`aggregate.json`](aggregate.json) — the complete locked prediction set,
included in this repo. Canonical means: keys sorted, compact separators,
UTF-8, non-ASCII preserved.

## Verify it yourself

```
python verify.py
```

Or as a one-liner:

```
python -c "import hashlib,json; print('sha256:'+hashlib.sha256(json.dumps(json.load(open('aggregate.json',encoding='utf-8')),sort_keys=True,ensure_ascii=False,separators=(',',':')).encode('utf-8')).hexdigest())"
```

Either must print the commitment hash above. If `aggregate.json` were altered
by even one character of prediction content, the hash would change.

## Models (versions frozen for the tournament)

| Provider  | Model                  |
|-----------|------------------------|
| Anthropic | claude-opus-4-8        |
| OpenAI    | gpt-5.5                |
| Google    | gemini-3.1-pro-preview |
| xAI       | grok-4.3               |
| DeepSeek  | deepseek-v4-pro        |

See [`COMMITMENT.txt`](COMMITMENT.txt) for headline picks and notes on two
committed data quirks (Anthropic's awards/bracket champion disagreement, and
OpenAI's use of FIFA codes in its awards product).

## Timestamp

The commitment is anchored by the creation time of this repository, its
initial commit, and the `commitment-2026` tag — all dated before the
tournament's first match on June 11, 2026. GitHub's server-side push and tag
timestamps are independent of the author-set commit date.

This file and the repository will not be modified during the tournament,
except possibly to add links to the live site and results.

*For entertainment and informational purposes only. Not affiliated with FIFA.
This is a forecasting-skill comparison, not betting advice.*
