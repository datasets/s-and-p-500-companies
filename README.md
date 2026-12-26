<a className="gh-badge" href="https://datahub.io/core/s-and-p-500-companies"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

## What stands out

About a third of the companies in today's S&P 500 joined the index in the past ten years. Industrials, financials and tech together make up almost half the list (counts of companies, not market value).

List of S&P 500 (Standard and Poor's 500) constituent securities, sourced from Wikipedia; a GitHub Action checks Wikipedia daily and commits when the list changes. The data contains 503 securities representing 500 distinct SEC Central Index Keys (CIKs), because some companies have more than one share class in the index.

## Data

Checked daily: a GitHub Action compares the data with Wikipedia and commits when membership changes ([workflow](.github/workflows/actions.yml)).

The scraper extracts constituent information from Wikipedia's [List of S&P 500 companies][sp-list].

The `Exchange` column gives the exchange each company's shares are listed on, matched by ticker from the SEC's [company tickers and exchanges list](https://www.sec.gov/files/company_tickers_exchange.json): about 340 of the 503 share classes trade on the NYSE, about 160 on Nasdaq and one (Cboe Global Markets) on Cboe (`CBOE`). Combine it with `Symbol` for tools that want `EXCHANGE:TICKER` (TradingView uses upper case, e.g. `NASDAQ:AAPL`). A cell is empty if the SEC list has no match for a new ticker yet.

The `Founded` field preserves mixed-format founding information from Wikipedia, including single years, multiple years and explanatory notes. Entries such as `2013 (1888)`, `1939 (2015)` and `1904/1946/1959` do not follow a uniform date ordering.

[sp-list]: https://en.wikipedia.org/wiki/List_of_S%26P_500_companies

## Sources

The index provider is S&P Dow Jones Indices ([website][sp-home]). The extraction source for this dataset is Wikipedia's [List of S&P 500 companies][sp-list]. The `Exchange` column comes from the US Securities and Exchange Commission (public domain).

[sp-home]: http://www.spindices.com/indices/equity/sp-500

> **Note**
> For aggregate information on the S&P (dividends, earnings, etc.) see [Standard and Poor's 500 Dataset on GitHub](https://github.com/datasets/s-and-p-500).

## General Financial Notes

US domestic reporting companies generally file Form 10-K annually and Form 10-Q for the first three fiscal quarters of their fiscal year. Other issuer categories may use different forms.

## Development

The pipeline relies on Python, so you'll need to have it installed on your machine. Then:

1. Create a virtual environment in a directory using Python's venv module: `python3 -m venv .env`
2. Activate the virtual environment: `source .env/bin/activate`
3. Install the dependencies: `pip install -r scripts/requirements.txt`
4. Run the scripts: `python scripts/scrape.py`

Alternatively, you can use the provided Makefile to run the scraping with a simple `make`. It'll create a virtual environment, install the dependencies and run the script.

## Source and licence

Source: Wikipedia's [List of S&P 500 companies][sp-list].

The data is derived from Wikipedia, whose text is available under the [Creative Commons Attribution-ShareAlike 4.0 License][ccbysa], so this dataset is licensed under the same terms. When you reuse it, credit Wikipedia's "List of S&P 500 companies" and share derived data under the same licence. All code is licensed under the MIT/BSD license.

[ccbysa]: https://creativecommons.org/licenses/by-sa/4.0/
[rp]: http://rufuspollock.com/
[okfn]: http://okfn.org/

## Trademark

S&P 500® is a trademark of S&P Dow Jones Indices LLC. DataHub is not affiliated with, sponsored by or endorsed by S&P Dow Jones Indices LLC.
