def safe_pct_from_made_att(made: float, attempts: float) -> float:
    if attempts <= 0:
        return 0.0
    return 100.0 * float(made) / float(attempts)


def reconcile_percentage(given_pct: float, made: float, attempts: float) -> float:
    computed = safe_pct_from_made_att(made, attempts)
    if abs(float(given_pct) - computed) > 1.0:
        return computed
    return float(given_pct)