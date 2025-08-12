# Power BI — Banking Dashboard

This folder contains the main Power BI report: `dashboards/Banking_Dashboard.pbix`.

## Pages
- **Home** — KPI overview and navigation
- **Loan Analysis** — total loan, bank loan, business lending, credit cards (with visuals)
- **Deposit Analysis** — total deposits, bank deposits, savings/checking, foreign currency
- **Summary** — KPI grid with clients, fees, CC amount, etc.
- **Drill Through** — detailed drillthrough target page(s)

Screenshots are in `docs/assets/`:
- `home.png`, `loan-analysis.png`, `deposit-analysis.png`, `summary.png`
- `drillthrough-1.png`, `drillthrough-2.png`

## Data Source Setup
1. Open the PBIX in Power BI Desktop.
2. In **Transform Data → Data Source Settings**, point to your local `data/raw/` folder.
3. Click **Apply Changes** to refresh.

> Tip: keep file names stable (e.g., `banking.csv`) so relative paths work across machines.

## Suggested Measures (DAX)
```DAX
Total Deposit = SUM(Deposits[Amount])
Total Loan    = SUM(Loans[Amount])
Total Fees    = SUM(Fees[Amount])
Total Clients = DISTINCTCOUNT(Clients[ClientID])

Savings Amount   = CALCULATE([Total Deposit], Deposits[Type] = "Savings")
Checking Amount  = CALCULATE([Total Deposit], Deposits[Type] = "Checking")
Foreign Currency = CALCULATE([Total Deposit], Deposits[Currency] <> "USD")
```

## Relationships (example)
- `Clients[ClientID]` 1⟶* `Loans[ClientID]`
- `Clients[ClientID]` 1⟶* `Deposits[ClientID]`
- `Clients[GenderID]` *⟶1 `Gender[GenderID]`

## Exporting GIF/MP4 for README
- Use a screen recorder while interacting with the report and export as GIF/MP4.
- Save files to `docs/assets/` and reference them in the main `README.md`.

## Versioning
Large binaries (PBIX, images) are configured for **Git LFS** via `.gitattributes`.