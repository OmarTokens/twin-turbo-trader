# Twin Turbo season 2 rulebook

Frozen from Mon Jan 4 2027 to Fri Apr 2 2027 (13 weeks). No rule changes during the test. Results are shown in percent only.

## Why a new season

Season 1 (from Oct 5 2026) changed its rules twice in the first two weeks and added 22 recent winners to its stock list, so its result proves little. A price audit of every order showed the quoted prices were accurate: 10 of 11 placed orders filled at or better than the limit. What failed was the hand-off (about half of November's orders were never placed) and the dip-buying logic, which kept hitting its stops. After 8 weeks the account was at −12.0% against −13.2% for QQQ and −10.3% for simply holding its own stock list.

## The two parts

| Part | Share | Rule |
|---|---|---|
| Trend engine | 70% | Each Monday, rank the 62 stocks by 3-month return. Hold the top 5 that are above their 50-day average, about 14% each. Keep a holding while it stays in the top 10 and above its 50-day average. |
| Theme test | 30% | Up to 3 AI build-out names (SMH, MU, SNDK, VRT, GEV, CEG, CRWV), about 10% each, strongest first, only while above their 50-day average. Sell when one closes the week below it. A name the trend engine already holds is not bought twice. |

Removed from season 1: the dip-buying engine, the Lab and the shadow rules.

## Bad weather

If QQQ is below its 200-day average, the trend engine holds only its top 2 and the theme test holds nothing. The rest stays in cash.

## Orders

- One batch a week, on Monday at 9:45 AM Eastern, priced from live quotes: buys at the live price plus 0.5%, sells at the live price minus 0.5%. Limit orders, good for the day.
- Orders are prepared inside IBKR. The owner submits each one.
- A 1:30 PM check on Monday reports anything unsubmitted once, then cancels it.
- Each position gets a protective exit 12% below its entry, placed as a standing order at the broker where IBKR allows it, otherwise as a price alert.
- Long stocks and funds only. No options, margin, shorting or leveraged funds.

## Brakes

- Account 20% below its peak: no new theme-test buys.
- Account 35% below its peak: propose going to cash and wait for the owner.

## Taxes

No rebuy within 31 days of a sale at a loss, checked across every household account.

## How it is judged

| Measure | Pass |
|---|---|
| Result after costs | Ahead of holding the same 62 stocks with no trading |
| Worst drop | Under 20% |
| Hand-off | Every Monday order submitted the same day |
| Prices | Fills within 0.5% of the quoted price |

QQQ is shown as a yardstick. Verdict on Fri Apr 2 2027. A pass moves the account to the next autonomy stage. A fail closes it.

## Autonomy stages

1. Claude prepares the orders and the owner submits them. Next stage after 4 straight weeks with every order submitted on Monday and filled within 0.5%.
2. The owner approves the whole batch with one tap, then submits in IBKR. Next stage after 8 more weeks ahead of holding the list.
3. Claude submits within limits the owner sets. This depends on what IBKR allows.

## Files

- `engine.py`: the ranking and target arithmetic. No network access. Checked by `test_engine.py` (`python3 season2/test_engine.py`).
- `universe.json`: the 62 stocks and the theme names.
- `LOG.md`: weekly results.
