import numpy as np

def volatility(returns):
    return returns.std() * np.sqrt(252)


def var(returns):
    return np.percentile(returns, 5)


def monte_carlo(start, mean, vol, days=252):
    results = []

    for _ in range(500):
        value = start
        for _ in range(days):
            value *= (1 + np.random.normal(mean, vol))
        results.append(value)

    return results


def stress_test(portfolio, shock=-0.35):
    return {k: v * (1 + shock) for k, v in portfolio.items()}