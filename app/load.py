'''imports'''
import pandas as pd
from pathlib import Path

def load_data(
    df: pd.DataFrame,
    path: Path
)-> None:
    '''salva o df em excel'''
    return df.to_excel(path, index=False)
