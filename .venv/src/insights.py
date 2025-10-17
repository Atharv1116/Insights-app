from dataclasses import dataclass
import pandas as pd
from .visuals import volume_trend, top_n_bar, corr_heatmap

@dataclass
class Insight:
    title: str
    figure: "matplotlib.figure.Figure"
    explanation: str

def build_insights(df: pd.DataFrame) -> list[Insight]:
    return [
        Insight(
            "Volume Trend",
            volume_trend(df),
            "Helps plan partitions & scaling."),
        Insight(
            "Top 10 Categories",
            top_n_bar(df, "category"),
            "Shows skew; guides indexing."),
        Insight(
            "Correlation Heatmap",
            corr_heatmap(df),
            "Reveals multicollinearity for feature selection."),
    ]
