from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np
import pandas as pd

app = Flask(__name__)
CORS(app) # Allows your frontend to call this API

# Load trained model
model = pickle.load(open('model.pkl','rb'))
columns = pickle.load(open('columns.pkl','rb'))

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    location = data['location'].lower()
    bhk = int(data['bhk'])
    sqft = float(data['sqft'])
    
    # Create input row with all zeros
    x = np.zeros(len(columns))
    
    # Set location, bhk, sqft
    loc_col = f'loc_{location}'
    bhk_col = f'bhk_{bhk}.0'
    
    if loc_col in columns:
        x[columns.index(loc_col)] = 1
    if bhk_col in columns:
        x[columns.index(bhk_col)] = 1
    x[columns.index('total_sqft')] = sqft
    
    # Predict
    price = model.predict([x])[0]
    return jsonify({'price': round(price, 2)})

@app.route('/locations', methods=['GET'])
def locations():
    locs = [col.replace('loc_', '') for col in columns if 'loc_' in col]
    return jsonify({'locations': sorted(locs)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)