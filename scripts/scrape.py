from io import StringIO

import pandas as pd
import requests

link = (
    "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies#S&P_500_component_stocks"
)
# SEC's ticker list gives the exchange each company's shares trade on (Nasdaq, NYSE, CBOE).
sec_link = "https://www.sec.gov/files/company_tickers_exchange.json"

response = requests.get(
    link,
    headers={"User-Agent": "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"},
    timeout=30,
)
response.raise_for_status()

df = pd.read_html(StringIO(response.text), header=0)[0]
# Wikipedia's footnote markers come through as text ("West Falls Church, Virginia[2]"): drop them.
df = df.replace(r"\[(?:\d+|[a-z]|note \d+)\]", "", regex=True)

# Add the listing exchange: match on ticker (Wikipedia writes BRK.B, SEC BRK-B), else on CIK
# when the SEC lists that company on a single exchange. Values outside EXCHANGES (e.g. a secondary
# TXSE listing) are left empty and counted as missing, so the schema's enum never blocks the update.
EXCHANGES = {"NYSE", "Nasdaq", "CBOE"}
sec = requests.get(sec_link, headers={"User-Agent": "DataHub Research hello@datahub.io"}, timeout=30)
sec.raise_for_status()
sec = sec.json()
by_ticker, by_cik = {}, {}
for cik, _name, ticker, exchange in sec["data"]:
    if exchange:
        by_ticker[ticker.upper()] = exchange
        by_cik.setdefault(cik, set()).add(exchange)


def exchange_for(row):
    ex = by_ticker.get(str(row["Symbol"]).replace(".", "-").upper())
    if ex is None and pd.notna(row["CIK"]) and len(by_cik.get(int(row["CIK"]), ())) == 1:
        ex = next(iter(by_cik[int(row["CIK"])]))
    return ex if ex in EXCHANGES else None


df["Exchange"] = df.apply(exchange_for, axis=1)
missing = df[df["Exchange"].isna()]["Symbol"].tolist()
if len(missing) > 5:
    raise SystemExit(f"no exchange found for {len(missing)} symbols: {missing}")

# Write constituents
df.to_csv("data/constituents.csv", index=False)

# Derive sector counts
sector_counts = (
    df.groupby("GICS Sector", sort=False)
    .size()
    .reset_index(name="count")
    .rename(columns={"GICS Sector": "sector"})
    .sort_values("count", ascending=False)
)
sector_counts.to_csv("data/sector-counts.csv", index=False)
