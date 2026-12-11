from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"
SRC = DATA / "sales.csv"
DST = DATA / "orders_det.csv"

# GMV — оборот до вычетов (скидки, возвраты, отмены); revenue — выручка после них.
# Доля вычетов по городам (придумана): revenue_города = GMV_города * (1 - доля).
DEDUCTION = {
    "Москва": 0.04,
    "Екатеринбург": 0.06,
    "Казань": 0.07,
    "Новосибирск": 0.08,
    "Самара": 0.10,
}


def build_orders_det(path: Path = SRC) -> pd.DataFrame:
    df = pd.read_csv(path)
    k = df["city"].map(DEDUCTION)
    gmv = (df["revenue"] / (1 - k)).round(2)

    # подгоняем копейки в последней строке города, чтобы GMV города = выручка / (1 - доля)
    for city, d in DEDUCTION.items():
        idx = df.index[df["city"] == city]
        target = round(df.loc[idx, "revenue"].sum() / (1 - d), 2)
        gmv[idx[-1]] += round(target - gmv[idx].sum(), 2)

    out = df[["date", "city", "category"]].copy()
    out["price"] = (gmv / df["qty"]).round(2)  # цена за 1 шт (до вычетов)
    out["GMV"] = gmv.round(2)
    out["av_check"] = out.groupby("city")["GMV"].transform("mean").round(2)  # средний чек по городу
    return out[["date", "city", "category", "price", "av_check", "GMV"]]


if __name__ == "__main__":
    res = build_orders_det()
    res.to_csv(DST, index=False)

    sales = pd.read_csv(SRC)
    total = sales["revenue"].sum()  # напрямую из CSV
    by_city = sales.groupby("city")["revenue"].sum()
    gmv_city = res.groupby("city")["GMV"].sum()
    net = gmv_city * (1 - pd.Series(DEDUCTION))
    print("Выручка sales.csv:", total, "| GMV:", round(res["GMV"].sum(), 2))
    print("GMV*(1-доля) по городам, макс. отклонение от revenue:", round((net - by_city).abs().max(), 2))
    print("Сумма GMV*(1-доля):", round(net.sum(), 2))
    print("GMV >= revenue в каждой строке:", bool((res["GMV"] >= sales["revenue"]).all()))
