import matplotlib.pyplot as plt
import seaborn as sns
from .config import REPORT_DIR
from .data_utils import load_climate_data, FEATURES

def main():
    df = load_climate_data()
    print(df.describe(include="all"))
    plt.figure(figsize=(10, 7))
    sns.heatmap(df[FEATURES + ["flood_risk", "extreme_weather"]].corr(),
                annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Climate feature correlation — DEMO DATA ONLY")
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "demo_correlation_heatmap.png", dpi=160)
    plt.close()
    df.groupby(df["date"].dt.month)["rainfall_mm"].mean().plot(kind="bar", figsize=(9,4))
    plt.title("Average monthly rainfall — DEMO DATA ONLY")
    plt.ylabel("Rainfall (mm)")
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "demo_monthly_rainfall.png", dpi=160)
    plt.close()
    print("EDA charts saved to reports/")

if __name__ == "__main__":
    main()
