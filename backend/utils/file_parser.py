import pandas as pd
from fastapi import UploadFile

def parse_uploaded_file(file: UploadFile):
    filename = file.filename.lower()

    if filename.endswith(".csv"):
        return pd.read_csv(file.file)

    elif filename.endswith(".xlsx"):
        return pd.read_excel(file.file, engine="openpyxl")

    elif filename.endswith(".xls"):
        return pd.read_excel(file.file, engine="xlrd")

    raise Exception("Unsupported file format")
