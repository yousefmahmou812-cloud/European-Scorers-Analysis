import pandas as pd
import numpy as np
import os

# 1. Determine the file path based on the script's current directory
script_dir = os.path.dirname(os.path.abspath(__file__))
file_name = os.path.join(script_dir, 'scorers_data_dirty.xlsx')
output_name = os.path.join(script_dir, 'European_Scorers_Dirty_Version.csv')

# Check if the file exists
if not os.path.exists(file_name):
    print(f"Error: File '{file_name}' not found!")
    print("Available files:", os.listdir())
else:
    # 2. Load the data
    df = pd.read_excel(file_name) 
    print("Success: File loaded.")

    # 3. Introduce duplicate rows
    df_duplicates = df.head(50)
    df = pd.concat([df, df_duplicates], ignore_index=True)

    # 4. Introduce missing values
    for col in df.columns:
        df.loc[df.sample(frac=0.1).index, col] = np.nan 

    # 5. Introduce outlier values in Goals column
    if 'Goals' in df.columns:
        outlier_indices = df.sample(n=10).index
        df.loc[outlier_indices, 'Goals'] = [5000, 9999, -50, 8888, -1, 7777, 0.5, 4444, 3333, -999]

    # 6. Scramble player name casing
    if 'Player' in df.columns:
        df.loc[df.sample(frac=0.05).index, 'Player'] = df['Player'].str.upper()
        df.loc[df.sample(frac=0.05).index, 'Player'] = df['Player'].str.lower()

    # 7. Save the new "dirty" file
    df.to_csv(output_name, index=False, encoding='utf-8-sig')

    print("-" * 30)
    print(f"Done! New dirty file created: {output_name}")
    print(f"Total rows now: {len(df)}")