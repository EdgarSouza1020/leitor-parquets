import pandas as pd
from app import config
from app import extract

df = extract.load_data(
    config.INPUT_DIR / "dim_email_relatorio.parquet"
)
print(df)
