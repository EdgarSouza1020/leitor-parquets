'''imports'''
from pathlib import Path
import pandas as pd

def load_data(
    path: Path
)-> pd.DataFrame:
    '''carrega o df'''
    return pd.read_parquet(path)
