# Cryptocurrency Market Analysis

Notebook analysis of cryptocurrency market-capitalisation snapshots: how
concentrated the market is, how Bitcoin compares with the rest of the top 10,
and how volatile daily and weekly returns are.

> **Scope note.** This is a Datacamp practice project, reproduced here as a
> worked exercise rather than original research. It makes no predictive claim
> and is not investment advice.

## Data

Two committed CoinMarketCap snapshots (2017-12-06 and 2018-01-06) under
`datasets/`, each listing price, market capitalisation, available supply and
1h/24h/7d percentage changes per coin:

| File | Snapshot | Notes |
|---|---|---|
| `datasets/coinmarketcap_06122017.csv` | 2017-12-06 | early bull-market snapshot |
| `datasets/coinmarketcap_06012018.csv` | 2018-01-06 | one month later, after the December run-up |

## What the notebook covers

1. Loading the snapshot and filtering coins with an unknown market cap.
2. Market-capitalisation concentration across the top 10 coins (bar plot, then
   log10 scale so the long tail is readable).
3. Volatility: the biggest daily and weekly gainers and losers.
4. How small-cap coins behave compared with large caps.

## Running it

```bash
pip install jupyter pandas matplotlib
jupyter notebook notebook.ipynb
```

The notebook reads only the committed CSV files; no network access or API key
is required.

## Checks

`scripts/check.py` (run in CI and in the weekly health check) validates that
the notebook is well-formed nbformat 4 JSON and that both snapshot CSVs parse
with the expected columns.

## License

Apache License 2.0 — see [LICENSE](LICENSE) and [NOTICE](NOTICE).
