import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load your Excel file
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
input_file = os.path.join(project_root, 'data cleaned', 'scorers_data_final_version.xlsx')
df = pd.read_excel(input_file)

# Check the number of rows (Must be 1000+)
print("Data Loaded Successfully!")
print("Number of Rows:", len(df))

# Show the first 5 rows to make sure columns are correct
print(df.head())


# --- 1. Top 10 players by total goals scored ---
# Group by player, sum goals, and pick the top 10
top_10 = df.groupby('Player')['Goals'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 5))
sns.barplot(x=top_10.values, y=top_10.index, palette='magma')
plt.title('Top 10 Goal Scorers')
plt.xlabel('Total Goals')
plt.show()

# --- 2. Goals percentage per league (Pie Chart) ---
# Shows each league's contribution to the total goals
plt.figure(figsize=(7, 7))
df.groupby('League')['Goals'].sum().plot(kind='pie', autopct='%1.1f%%', colors=sns.color_palette('Set2'))
plt.title('Goals % per League')
plt.ylabel('')
plt.show()

# --- Question 3: Number of scorers in each league (Count Plot) ---
plt.figure(figsize=(10, 5))
sns.countplot(x='League', data=df, palette='Set3')
plt.title('Number of Scorers per League')
plt.show() # Close this plot before the next one appears

# --- Question 4: Total goals trend over seasons (Line Chart) ---
# Check whether goals are increasing or decreasing over the years
season_goals = df.groupby('Season')['Goals'].sum()
plt.figure(figsize=(12, 6))
season_goals.plot(kind='line', marker='o', color='red', linewidth=2)
plt.title('Total Goals per Season')
plt.grid(True)
plt.show()

# --- Question 5: Average player goals per league (Box Plot) ---
# Shows the distribution of goals and highlights any outliers
plt.figure(figsize=(12, 6))
sns.boxplot(x='League', y='Goals', data=df)
plt.title('Goals Distribution per League')
plt.show()