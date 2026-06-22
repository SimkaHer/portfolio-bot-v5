def build_target(scores):
    target = {}

    total = sum([max(0, s-60) for _, s in scores])

    for ticker, score in scores:
        if score < 70:
            continue

        weight = (score - 60) / total if total > 0 else 0
        target[ticker] = round(weight, 2)

    return target


def rebalancing(portfolio, target, value=2000):
    actions = []

    for t, tw in target.items():
        cw = portfolio.get(t, 0)
        diff = tw - cw

        if abs(diff) > 0.05:
            eur = round(diff * value)

            if eur > 0:
                actions.append(f"BUY {t} +{eur}€")
            else:
                actions.append(f"SELL {t} {eur}€")

    return actions