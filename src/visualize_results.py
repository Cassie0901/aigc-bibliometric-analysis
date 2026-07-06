from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = PROJECT_ROOT / "results"
FIGURES_DIR = PROJECT_ROOT / "figures"


def plot_annual_publications():
    data_path = RESULTS_DIR / "AIGC_annual_publications.csv"
    output_path = FIGURES_DIR / "reproduced_annual_publications.png"

    df = pd.read_csv(data_path)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(df["Year"], df["Publications"], marker="o", linewidth=2)
    ax.set_title("AIGC Annual Publications")
    ax.set_xlabel("Year")
    ax.set_ylabel("Publications")
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)
    return output_path


def plot_keyword_bursts(top_n=15):
    data_path = RESULTS_DIR / "AIGC_keyword_bursts_corrected.csv"
    output_path = FIGURES_DIR / "reproduced_keyword_bursts.png"

    df = pd.read_csv(data_path)
    plot_df = df.sort_values("Strength", ascending=False).head(top_n).sort_values("Strength")

    fig, ax = plt.subplots(figsize=(10, 7))
    ax.barh(plot_df["Keyword"], plot_df["Strength"])
    ax.set_title(f"Top {top_n} AIGC Keyword Bursts")
    ax.set_xlabel("Burst Strength")
    ax.set_ylabel("Keyword")
    ax.grid(axis="x", alpha=0.25)
    fig.tight_layout()
    fig.savefig(output_path, dpi=300)
    plt.close(fig)
    return output_path


def main():
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    annual_path = plot_annual_publications()
    burst_path = plot_keyword_bursts()
    print("Generated figures:")
    print(annual_path)
    print(burst_path)


if __name__ == "__main__":
    main()
