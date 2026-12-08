import os

# Lowest SOL price in the next 24h (155 chars): exact call $56.80 with 10
# quantified anchors (now $60.17, -18% week, 7d $73.52-$53.95, 24h
# $58.68-$61.09, FOMC 25bp ~95% priced, CPI Dec 10, BTC $40,833 washout)
# plus an explicit invalidation (wrong above $61.09, the 24h high).
# Live data: CoinGecko 2026-12-09 ~04:15 CST.
ENTRY = "$56.80: SOL $60.17, -18% week ($73.52-$53.95), 24h $58.68-$61.09; FOMC 25bp ~95% priced, CPI Dec 10, BTC's $40,833 washout still drags. Wrong above $61.09."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)

if __name__ == "__main__":
    main()
