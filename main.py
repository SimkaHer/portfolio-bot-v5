from universe import UNIVERSE
from config import PORTFOLIO, PORTFOLIO_VALUE
from data import get_data
from scoring import score_stock
from optimizer import build_target, rebalancing
from emailer import send_report


def main():

    scores = []

    # 1. scoring
    for t in UNIVERSE[:20]:
        hist, info = get_data(t)
        if hist.empty:
            continue

        score = score_stock(hist, info)
        scores.append((t, score))

    scores.sort(key=lambda x: x[1], reverse=True)

    # 2. portfolio optimization
    target = build_target(scores)
    actions = rebalancing(PORTFOLIO, target, PORTFOLIO_VALUE)

    # 3. report
    top = "\n".join([f"{t}: {s}" for t, s in scores[:10]])

    report = f"""
TOP STOCKS:
{top}

--- REBALANCING ---
{chr(10).join(actions)}
"""

    send_report(report)


if __name__ == "__main__":
    main()
