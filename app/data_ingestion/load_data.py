# this module contains the logic for loading the data into pandas dataframe.

import pandas as pd
import os
from typing import Any, Dict, List, Optional

class HouseTaxData:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def load(self):
        df = pd.read_excel(self.file_path, engine='openpyxl')
        return df
    

house_tax_data = HouseTaxData(r"./app/data/Khazipur-DCB.xlsx")
# print(house_tax_data.load())