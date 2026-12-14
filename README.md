# ad-roi-calculator

A lightweight, zero-dependency Python CLI tool for e-commerce operators and performance marketers to calculate **break-even ROI**, **maximum allowable CPA**, and **net campaign profit** after accounting for return rates, fulfillment costs, and platform commissions.

## Features

- **Real-world Unit Economics**: Factors in return rate shrinkage on both revenue and non-refundable shipping costs.
- **Break-Even ROI & Max CPA**: Instant baseline metrics before launching paid traffic campaigns.
- **Campaign Profit Simulation**: Project GMV, order volume, and net profit under custom ad budgets and ROI scenarios.
- **Zero Dependencies**: Built entirely with Python 3 standard library (`argparse`, `dataclasses`).

## Quick Start

Requires Python 3.8+. Clone the repository and run directly:

```bash
git clone [https://github.com/zyun6028-bigboss/ad-roi-calculator.git](https://github.com/zyun6028-bigboss/ad-roi-calculator.git)
cd ad-roi-calculator
python3 roi_calc.py --price 199 --cogs 65 --shipping 6 --return-rate 0.12 --fee-rate 0.05
