import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import pickle

# Load data
df = pd.read_csv('Bengaluru_House_Data.csv')

# Data Cleaning - THIS FIXES YOUR 500sqft BUG
df = df.dropna()
df['bhk'] = df['size'].apply(lambda x: int(x.split(' ')[0]))
df['total_sqft'] = pd.to_numeric(df['total_sqft'], errors='coerce')

# Remove outliers - KEY FIX
df = df[df['total_sqft'] / df['bhk'] >= 300] # No 500sqft 3BHK nonsense
df = df[df['total_sqft'] <= 10000] # Remove huge houses
df = df[df['price'] >= 10] # Remove below 10L
df = df[df['price'] <= 1000] # Remove above 10Cr

# One-hot encode locations
dummies = pd.get_dummies(df['location'])
df1 = pd.concat([df, dummies], axis=1)
df1 = df1.drop(['location', 'size', 'society', 'availability'], axis=1)

# Final features
X = df1.drop('price', axis=1)
y = df1['price']

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model and columns
pickle.dump(model, open('model.pkl','wb'))
pickle.dump(X.columns.tolist(), open('columns.pkl','wb'))

print("Model trained successfully!")
print(f"Total locations: {len(X.columns) - 2}")