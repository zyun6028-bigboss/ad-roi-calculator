#!/usr/bin/env python3
"""
E-Commerce Ad Break-Even ROI & Profit Simulator
A zero-dependency CLI tool to calculate break-even ROI, target CPA, and net profit
across different return rates and platform commission tiers.
"""

import argparse
import sys
from dataclasses import dataclass


@dataclass
class ProductMetrics:
    price: float
    cogs: float
    shipping: float
    return_rate: float
    platform_fee_rate: float


def calculate_metrics(m: ProductMetrics) -> dict:
    if not (0 <= m.return_rate < 1):
        raise ValueError("Return rate must be between 0.0 and 0.99.")
    if not (0 <= m.platform_fee_rate < 1):
        raise ValueError("Platform fee rate must be between 0.0 and 0.99.")

    effective_revenue = m.price * (1 - m.return_rate)
    platform_fee = effective_revenue * m.platform_fee_rate
    # Fulfillment cost applies to all shipped orders (including returned ones)
    variable_cost = (m.cogs * (1 - m.return_rate)) + m.shipping + platform_fee

    gross_margin_amount = effective_revenue - variable_cost
    if gross_margin_amount <= 0:
        raise ValueError("Unit economics are negative even before ad spend.")

    break_even_roi = m.price / gross_margin_amount
    max_cpa = gross_margin_amount

    return {
        "effective_revenue": round(effective_revenue, 2),
        "gross_margin_amount": round(gross_margin_amount, 2),
        "gross_margin_pct": round((gross_margin_amount / effective_revenue) * 100, 2),
        "break_even_roi": round(break_even_roi, 2),
        "max_cpa": round(max_cpa, 2),
    }


def simulate_ad_spend(m: ProductMetrics, budget: float, actual_roi: float) -> dict:
    gmv = budget * actual_roi
    orders = gmv / m.price
    base = calculate_metrics(m)
    net_profit = (orders * base["gross_margin_amount"]) - budget
    return {
        "budget": round(budget, 2),
        "actual_roi": actual_roi,
        "estimated_gmv": round(gmv, 2),
        "estimated_orders": round(orders, 1),
        "net_profit": round(net_profit, 2),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Calculate e-commerce break-even ROI and simulate ad campaign profit."
    )
    parser.add_argument("--price", type=float, required=True, help="Selling price per unit")
    parser.add_argument("--cogs", type=float, required=True, help="Cost of goods sold per unit")
    parser.add_argument("--shipping", type=float, default=3.5, help="Shipping & packaging cost per order")
    parser.add_argument("--return-rate", type=float, default=0.10, help="Estimated return rate (e.g., 0.15 for 15%%)")
    parser.add_argument("--fee-rate", type=float, default=0.05, help="Platform commission rate (e.g., 0.05 for 5%%)")
    parser.add_argument("--budget", type=float, default=0.0, help="Optional ad budget to simulate net profit")
    parser.add_argument("--target-roi", type=float, default=0.0, help="Optional actual/target ROI for profit simulation")

    args = parser.parse_args()

    try:
        metrics = ProductMetrics(
            price=args.price,
            cogs=args.cogs,
            shipping=args.shipping,
            return_rate=args.return_rate,
            platform_fee_rate=args.fee_rate,
        )
        res = calculate_metrics(metrics)
    except ValueError as err:
        print(f"Error: {err}", file=sys.stderr)
        sys.exit(1)

    print("\n=== Unit Economics & Break-Even Analysis ===")
    print(f"Selling Price:      {metrics.price:.2f}")
    print(f"Effective Revenue:  {res['effective_revenue']:.2f} (after {metrics.return_rate*100:.1f}% returns)")
    print(f"Gross Margin / Unit:{res['gross_margin_amount']:.2f} ({res['gross_margin_pct']:.1f}%)")
    print(f"Max CPA Allowed:    {res['max_cpa']:.2f}")
    print(f"Break-Even ROI:     {res['break_even_roi']:.2f}")

    if args.budget > 0 and args.target_roi > 0:
        sim = simulate_ad_spend(metrics, args.budget, args.target_roi)
        print("\n=== Campaign Profit Simulation ===")
        print(f"Ad Budget:          {sim['budget']:.2f}")
        print(f"Campaign ROI:       {sim['actual_roi']:.2f}")
        print(f"Projected GMV:      {sim['estimated_gmv']:.2f}")
        print(f"Projected Orders:   {sim['estimated_orders']}")
        print(f"Net Profit:         {sim['net_profit']:.2f}\n")


if __name__ == "__main__":
    main()
