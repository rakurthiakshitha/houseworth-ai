import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import pickle
import numpy as np
import re

df = pd.read_csv('Bengaluru_House_Data.csv')
df = df.dropna()

# Clean data
df['bhk'] = df['size'].str.extract('(\d+)').astype(float)
df = df[df['bhk'].isin([2,3])] 
df['location'] = df['location'].str.strip().str.lower()

# Fix total_sqft - remove text and convert ranges to average
def convert_sqft(x):
    try:
        # Handle ranges like "2100-2850"
        if '-' in str(x):
            nums = [float(i) for i in str(x).split('-')]
            return np.mean(nums)
        # Remove all non-numeric chars except decimal point
        return float(re.sub(r'[^0-9.]', '', str(x)))
    except:
        return np.nan

df['total_sqft'] = df['total_sqft'].apply(convert_sqft)
df = df.dropna(subset=['total_sqft']) # Remove rows we couldn't convert

# Filter locations with >20 entries
loc_stats = df['location'].value_counts()
df = df[df['location'].isin(loc_stats[loc_stats > 20].index)]

# Features: location + bhk + sqft
X = pd.concat([
    pd.get_dummies(df['location'], prefix='loc'),
    pd.get_dummies(df['bhk'], prefix='bhk'),
    df[['total_sqft']]
], axis=1)

y = df['price']
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

# Save
pickle.dump(model, open('model.pkl','wb'))
pickle.dump(X.columns.tolist(), open('columns.pkl','wb'))
print("Done. Model trained on", len(df), "rows")
print("Locations available:", len([c for c in X.columns if 'loc_' in c]))