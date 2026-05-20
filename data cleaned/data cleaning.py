import pandas as pd
import numpy as np
import os

# 1. Specify the Excel file to clean
# Make sure this filename matches the actual file in the folder
script_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(script_dir)
input_file = os.path.join(parent_dir, 'European scorers data', 'European_Scorers_Data.xlsx')
output_file = os.path.join(script_dir, 'scorers_data_final_version.xlsx')

# Verify the file exists
if not os.path.exists(input_file):
    print(f"Error: File '{input_file}' not found.")
    print("Files in your folder are:", os.listdir())
else:
    # 2. Load the data
    df = pd.read_excel(input_file)
    print("Step 1: Data loaded.")

    # 3. Remove duplicates and empty rows
    df = df.drop_duplicates()
    df = df.dropna(subset=['Player'])
    df = df[~(df['Season'].isna() & df['League'].isna())]
    print("Step 2: Basic cleaning done.")

    # 4. Clean the Goals column
    df['Goals'] = pd.to_numeric(df['Goals'], errors='coerce')
    def fix_outlier_goals(val):
        if pd.isna(val) or val <= 100:
            return val
        return float(int(str(int(val))[:2]))
    
    df['Goals'] = df['Goals'].apply(fix_outlier_goals)
    df['Goals'] = df.groupby('League')['Goals'].transform(lambda x: x.fillna(x.median()))
    df['Goals'] = df['Goals'].fillna(df['Goals'].median())
    df['Goals'] = df['Goals'].round(0).astype('Int64')

    # 5. Handle Rank column and fill forward text columns
    if 'Rank' in df.columns:
        df['Rank'] = df['Rank'].fillna(df['Rank'].median())
    
    df['Season'] = df['Season'].ffill()
    df['League'] = df['League'].ffill()

    # 6. Save the cleaned file
    df.to_excel(output_file, index=False)
    print(f"Success! Your clean file is: {output_file}")