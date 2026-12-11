from pathlib import Path

import pandas as pd

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "sales.csv"


def revenue_by_category(path: Path = CSV_PATH) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["date"])
    result = (
        df.groupby("category")
        .agg(qty=("qty", "sum"), revenue=("revenue", "sum"))
        .sort_values("revenue", ascending=False)
    )
    total = df["revenue"].sum()
    assert result["revenue"].sum() == total, "сумма по категориям не сходится с общей выручкой"
    result["share_%"] = (result["revenue"] / total * 100).round(1)
    result.loc["Итого"] = [df["qty"].sum(), total, 100.0]
    return result


if __name__ == "__main__":
    pd.options.display.float_format = "{:,.1f}".format
    print(revenue_by_category().to_string(formatters={"qty": "{:,.0f}".format, "revenue": "{:,.0f}".format}))
