import logging, pathlib
import pandas as pd

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

def load_csv(path: str | pathlib.Path) -> pd.DataFrame:
    """Read raw CSV into a DataFrame."""
    df = pd.read_csv(path, low_memory=False)
    log.info("Loaded %s rows × %s cols", *df.shape)
    return df

def impute_missing(df: pd.DataFrame) -> pd.DataFrame:
    """Median for numeric, 'Unknown' for categoricals."""
    num = df.select_dtypes("number")
    cat = df.select_dtypes("object")
    df[num.columns] = num.fillna(num.median())
    df[cat.columns] = cat.fillna("Unknown")
    return df
