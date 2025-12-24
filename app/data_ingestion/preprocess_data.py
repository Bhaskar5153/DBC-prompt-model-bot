from app.data_ingestion.load_data import house_tax_data
import os
import pandas as pd
import base64

tax_data = house_tax_data.load()

def encode_data_to_base64(df: pd.DataFrame) -> str:
    csv_data = df.to_csv(index=False)
    csv_bytes = csv_data.encode()
    base64_string = base64.b64encode(csv_bytes).decode()
    return base64_string

encoded_tax_data = encode_data_to_base64(tax_data)
# print(encoded_tax_data)

