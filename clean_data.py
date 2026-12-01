"""Step 1: Load raw Superstore data, clean it and save a processed CSV."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "superstore.csv"
CLEAN = ROOT / "data" / "processed" / "superstore_clean.csv"


def load_raw() -> pd.DataFrame:
    # Superstore file me special characters hote hain, isliye encoding fallback
    for enc in ("utf-8", "cp1252", "latin-1"):
        try:
            return pd.read_csv(RAW, encoding=enc)
        except UnicodeDecodeError:
            continue
    raise ValueError("Could not read the raw file")


def clean(df: pd.DataFrame) -> pd.DataFrame:
    print(f"Raw shape: {df.shape}")

    # 1. Column names clean karo: "Order Date" -> "order_date"
    df.columns = (df.columns.str.strip().str.lower()
                  .str.replace(" ", "_").str.replace("-", "_"))

    # 2. Text columns me extra spaces hatao
    text_cols = df.select_dtypes(include="object").columns
    df[text_cols] = df[text_cols].apply(lambda s: s.str.strip())

    # 2b. File ke end me 806 faltu rows hain (kisi doosri table ke "Yes" + order_id).
    #     Inme order_date nahi hai, isliye ye asli sales rows nahi hain. Inhe hata do.
    junk = df["order_date"].isna()
    print(f"Junk rows without order_date removed: {int(junk.sum())}")
    df = df[~junk].copy()
    df["row_id"] = df["row_id"].astype(int)

    # 2c. Postal code missing hai Burlington, Vermont ke liye (asli zip 05401)
    missing_zip = df["postal_code"].isna()
    print(f"Missing postal codes filled: {int(missing_zip.sum())}")
    df.loc[missing_zip, "postal_code"] = 5401
    df["postal_code"] = df["postal_code"].astype(int)

    # 3. Dates ko datetime me convert karo
    df["order_date"] = pd.to_datetime(df["order_date"], format="%m/%d/%Y")
    df["ship_date"] = pd.to_datetime(df["ship_date"], format="%m/%d/%Y")

    # 4. Duplicates aur missing values
    before = len(df)
    df = df.drop_duplicates()
    print(f"Duplicates removed: {before - len(df)}")
    print(f"Missing values: {int(df.isna().sum().sum())}")

    # 5. Naye columns (feature engineering)
    df["year"] = df["order_date"].dt.year
    df["month"] = df["order_date"].dt.month
    df["year_month"] = df["order_date"].dt.strftime("%Y-%m")
    df["ship_days"] = (df["ship_date"] - df["order_date"]).dt.days
    df["profit_margin_pct"] = (df["profit"] / df["sales"] * 100).round(2)

    # 6. Sanity checks
    assert (df["ship_days"] >= 0).all(), "Ship date order date se pehle nahi ho sakti"
    assert (df["sales"] > 0).all(), "Sales positive honi chahiye"

    print(f"Clean shape: {df.shape}")
    return df


def main() -> pd.DataFrame:
    df = clean(load_raw())
    CLEAN.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN, index=False)
    print(f"Saved -> {CLEAN.relative_to(ROOT)}")
    return df


if __name__ == "__main__":
    main()
