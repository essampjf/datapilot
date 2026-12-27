import os
import pandas as pd

#=========================================================
#1. Extract / Data Ingestino)
#=========================================================

df = pd.read_csv("data/sales.csv")
df['data'] = pd.to_datetime(df['data'], errors='coerce')
df['mes'] = df['data'].dt.strftime('%Y-%m')
df['status'] = df['status'].str.strip().str.lower()
df['receita'] = (df['quantidade']*df['preco_unitario']).round(2)
df = df.drop_duplicates()
os.makedirs("data_processed", exist_ok=True)
df.to_csv("data_processed/sales_clean.csv", index=False, decimal=",", sep=";")
print("Arquivo processado e salvo em 'data_processed/sales_clean.csv' com sucesso!")
