from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).parent
CHARTS_DIR = BASE_DIR / "Charts"


def grade_from_pct(pct: float) -> str:
    if pct >= 90:
        return "A"
    if pct >= 80:
        return "B"
    if pct >= 70:
        return "C"
    if pct >= 60:
        return "D"
    return "F"


def main() -> None:
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(42)
    subjects = ["Math", "Physics", "Chemistry", "Python", "English"]
    df = pd.DataFrame(rng.integers(55, 99, size=(24, 5)), columns=subjects)
    df.insert(0, "Student", [f"S{i:02d}" for i in range(1, 25)])
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = df["Percentage"].apply(grade_from_pct)
    df.to_csv(BASE_DIR / "student_performance.csv", index=False)

    avgs = df[subjects].mean()
    plt.figure(figsize=(8, 4))
    bars = plt.bar(avgs.index, avgs.values, color="#4C72B0")
    plt.bar_label(bars, fmt="%.1f")
    plt.title("Average Marks per Subject")
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    plt.savefig(CHARTS_DIR / "subject_averages.png", dpi=300, bbox_inches="tight")
    plt.close()

    counts = df["Grade"].value_counts()
    explode = [0.08 if i == 0 else 0.0 for i in range(len(counts))]
    plt.figure(figsize=(6, 6))
    plt.pie(counts.values, labels=counts.index, autopct="%1.1f%%", explode=explode)
    plt.title("Grade Distribution")
    plt.savefig(CHARTS_DIR / "grade_distribution.png", dpi=300, bbox_inches="tight")
    plt.close()

    plt.figure(figsize=(8, 4))
    plt.hist(df["Percentage"], bins=8, edgecolor="black")
    plt.title("Percentage Distribution")
    plt.xlabel("Percentage")
    plt.ylabel("Students")
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    plt.savefig(CHARTS_DIR / "percentage_histogram.png", dpi=300, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    main()