from pathlib import Path
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).parent


def main() -> None:
    data = {
        "Order_ID": [101, 102, 103, 104, 105, 105],
        "Region": ["East", "West", "North", "South", "East", "East"],
        "Category": ["Books", "Tech", "Books", "Home", "Tech", "Tech"],
        "Units_Sold": [5, 2, np.nan, 4, 3, 3],
        "Unit_Price": [250.0, 1200.0, 300.0, np.nan, 900.0, 900.0],
    }
    df = pd.DataFrame(data).drop_duplicates()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    grouped = df.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"])
    df.to_csv(BASE_DIR / "cleaned_sales.csv", index=False)

    print(df.loc[:, ["Order_ID", "Region", "Total_Sales"]])
    print("\nGrouped Summary:\n", grouped)
    print("\nDescribe:\n", df["Total_Sales"].describe())


if __name__ == "__main__":
    main()