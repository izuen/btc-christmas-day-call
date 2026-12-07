import os

# Christmas Day 2026 BTC call: headline $48,500, range $44,000-$52,000.
ENTRY = (
    "Bitcoin trades near $46,800 in early December, down from its autumn highs "
    "as spot ETF inflows cooled and year-end profit-taking set in. Three drivers "
    "decide Christmas Day. First, ETF flows: after November's net outflows, "
    "renewed inflows of $200-400M a day would rebuild the bid fast. Second, "
    "supply: exchange balances keep drifting lower and post-halving issuance "
    "stays tight, so sellers have less ammunition. Third, macro: rate-cut "
    "expectations support risk assets, while thin holiday liquidity cuts both "
    "ways and can amplify moves. Funding rates sit near neutral, so there is "
    "no crowded long to flush. Base case: buyers defend $44,000, flows "
    "stabilise, and BTC grinds higher into thin Christmas trading. "
    "Christmas Day 2026 call: $48,500, range $44,000-$52,000, confidence 55%."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
