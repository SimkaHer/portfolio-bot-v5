def quality_gate(info):
    try:
        if info.get("profitMargins", 0) is None:
            return False
        if info.get("debtToEquity", 0) and info.get("debtToEquity", 0) > 300:
            return False
        if info.get("freeCashflow", 1) < 0:
            return False
    except:
        return False
    return True


def score_stock(hist, info):
    if not quality_gate(info):
        return 40

    score = 0

    # quality
    score += min(30, (info.get("profitMargins", 0) or 0) * 100)

    # growth
    score += min(20, (info.get("revenueGrowth", 0) or 0) * 100)

    # financial health
    debt = info.get("debtToEquity", 100) or 100
    score += max(0, 25 - debt / 10)

    # trend
    price = hist["Close"].iloc[-1]
    ma200 = hist["Close"].rolling(200).mean().iloc[-1]
    score += 15 if price > ma200 else 5

    # volatility
    vol = hist["Close"].pct_change().std()
    score += max(0, 10 - vol * 100)

    return round(min(100, score))