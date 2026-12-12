# Travel Budget Estimator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Travel Budget Estimator — total trip cost estimate for 12 destinations across budget, mid-range and luxury styles.

## Features

- Sample daily costs for 12 destinations in budget, mid-range and luxury styles
- On-ground + flight breakdown and per-person total
- Adjustable trip length, traveller count and flight cost
- `--list` shows daily costs for every destination

## How to Run

```bash
python3 travel_budget_estimator.py
```

```bash
python3 travel_budget_estimator.py --dest japan --days 10 --style mid --travellers 2
python3 travel_budget_estimator.py --list
```

## Example Output

```
Trip estimate - Thailand, 7 days, mid style, 2 traveller(s)
  Daily cost per person:   $90
  On-ground total:         $1,260
  Flights total:           $800
  TOTAL:                   $2,060
  Per person:              $1,030
```

## Author

**Shabd Vyas** — Junior AI Engineer

- Portfolio: https://shabdvyas.in
- GitHub: https://github.com/shabdvyas
