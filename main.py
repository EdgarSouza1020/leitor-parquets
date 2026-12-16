import pandas as pd
from app import config
from app import extract
from app import load

df = extract.load_data(
    config.INPUT_DIR / "dim_email_relatorio.parquet"
)
print(df)

load.load_data(
    df,
    config.OUTPUT_DIR / "base.xlsx"
)
