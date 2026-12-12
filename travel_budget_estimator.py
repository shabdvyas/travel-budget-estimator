#!/usr/bin/env python3
"""Travel Budget Estimator - estimate a trip's total cost before you book.

Offline sample daily costs (USD) for 12 destinations in three travel
styles. No live prices - use it for planning and comparison.
"""
import argparse

# Average daily cost per person (stay + food + local transport), USD.
DAILY = {
    "india": {"budget": 35, "mid": 80, "luxury": 220},
    "thailand": {"budget": 40, "mid": 90, "luxury": 250},
    "japan": {"budget": 70, "mid": 150, "luxury": 400},
    "france": {"budget": 80, "mid": 170, "luxury": 450},
    "uk": {"budget": 85, "mid": 180, "luxury": 480},
    "usa": {"budget": 90, "mid": 200, "luxury": 500},
    "uae": {"budget": 75, "mid": 180, "luxury": 500},
    "singapore": {"budget": 70, "mid": 160, "luxury": 420},
    "australia": {"budget": 80, "mid": 180, "luxury": 450},
    "egypt": {"budget": 30, "mid": 70, "luxury": 200},
    "brazil": {"budget": 45, "mid": 100, "luxury": 280},
    "switzerland": {"budget": 100, "mid": 220, "luxury": 550},
}

def estimate(dest, days, style, travellers, flight):
    daily = DAILY[dest][style]
    on_ground = daily * days * travellers
    flights = flight * travellers
    total = on_ground + flights
    return {
        "daily": daily, "on_ground": on_ground,
        "flights": flights, "total": total,
        "per_person": total / travellers,
    }

def main():
    p = argparse.ArgumentParser(description="Travel Budget Estimator (sample USD prices)")
    p.add_argument("--dest", default="thailand", help="Destination (default: thailand)")
    p.add_argument("--days", type=int, default=7, help="Trip length in days (default: 7)")
    p.add_argument("--style", choices=["budget", "mid", "luxury"], default="mid",
                   help="Travel style (default: mid)")
    p.add_argument("--travellers", type=int, default=2, help="Number of travellers (default: 2)")
    p.add_argument("--flight", type=float, default=400,
                   help="Return flight cost per person in USD (default: 400)")
    p.add_argument("--list", action="store_true", help="List destinations and daily costs")
    args = p.parse_args()
    if args.list:
        print("Sample daily cost per person (USD):")
        for d in sorted(DAILY):
            c = DAILY[d]
            print(f"  {d.title():<12} budget ${c['budget']}  mid ${c['mid']}  luxury ${c['luxury']}")
        return
    dest = args.dest.strip().lower()
    if dest not in DAILY:
        raise SystemExit(f"Unknown destination {args.dest!r}. Try --list.")
    if args.days < 1 or args.travellers < 1:
        raise SystemExit("Error: --days and --travellers must be at least 1.")
    r = estimate(dest, args.days, args.style, args.travellers, args.flight)
    print(f"Trip estimate - {dest.title()}, {args.days} days, {args.style} style, "
          f"{args.travellers} traveller(s)")
    print(f"  Daily cost per person:   ${r['daily']}")
    print(f"  On-ground total:         ${r['on_ground']:,.0f}")
    print(f"  Flights total:           ${r['flights']:,.0f}")
    print(f"  TOTAL:                   ${r['total']:,.0f}")
    print(f"  Per person:              ${r['per_person']:,.0f}")
    print("\nNote: sample planning figures in USD, not live prices.")

if __name__ == "__main__":
    main()
