import pandas as pd

def overview(df: pd.DataFrame) -> pd.DataFrame:
    """Describe all columns."""
    return df.describe(include="all").T

def na_report(df: pd.DataFrame) -> pd.DataFrame:
    tbl = df.isna().sum().to_frame("missing")
    tbl["pct"] = tbl.missing.mul(100 / len(df)).round(1)
    return tbl.sort_values("pct", ascending=False)
