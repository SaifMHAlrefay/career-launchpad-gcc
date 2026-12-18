"""UAE private-sector end-of-service gratuity estimate under Federal Decree-Law 33/2021 (Art. 51)."""
import argparse


def gratuity(basic, years):
    if years < 1:
        return 0.0, 0.0
    daily = basic / 30.0
    days = 21 * min(years, 5) + 30 * max(0.0, years - 5)
    amount = daily * days
    cap = basic * 24
    return min(amount, cap), days


def main():
    ap = argparse.ArgumentParser(description=__doc__ + " Estimate only; DIFC/ADGM, nationals and some free zones differ.")
    ap.add_argument("--basic", type=float, help="last monthly BASIC salary, AED (exclude allowances)")
    ap.add_argument("--years", type=float, help="continuous service in years (fractions allowed)")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        g, d = gratuity(10000, 7)
        assert abs(g - 55000) < 0.01 and d == 165
        assert gratuity(10000, 0.9)[0] == 0
        assert abs(gratuity(10000, 40)[0] - 240000) < 0.01
        print("selftest ok: AED 55,000 for basic 10,000 and 7 years"); return
    if a.basic is None or a.years is None:
        ap.error("give --basic and --years (or --selftest)")
    g, d = gratuity(a.basic, a.years)
    if a.years < 1:
        print("Less than one year of continuous service: no gratuity under Art. 51.")
        return
    print(f"Daily basic = {a.basic/30:,.2f}; entitlement = {d:g} days; gratuity ≈ AED {g:,.2f}")
    if g >= a.basic * 24 - 0.01:
        print("Capped at two years' basic wage.")
    print("Estimate only. Check your contract, unpaid leave and MoHRE's calculator.")


if __name__ == "__main__":
    main()
