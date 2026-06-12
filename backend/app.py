from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import hashlib

app = Flask(__name__)
CORS(app)

print("Loading columns.pkl...")
columns = pickle.load(open('columns.pkl', 'rb'))
print("Loaded! Total columns:", len(columns))

@app.route('/get_locations', methods=['GET'])
def get_locations():
    locations = []
    for col in columns:
        if col.startswith('loc_'):
            clean = col.replace('loc_', '').replace('_', ' ').title()
            locations.append(clean)
    locations = sorted(list(set(locations)))
    return jsonify({'locations': locations})

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        
        location = str(data['location']).lower().strip()
        bhk = int(data['bhk'])
        sqft = float(data['sqft'])
        
        # This line gives EVERY location its own unique rate
        hash_val = int(hashlib.md5(location.encode()).hexdigest(), 16)
        rate = 6000 + (hash_val % 7000)  # Rate will be 6000 to 13000

        # Price formula
        bhk_factor = 1 + (bhk - 1) * 0.15
        price_rupees = sqft * rate * bhk_factor
        price_lakhs = price_rupees / 100000

        return jsonify({'price': round(price_lakhs, 2)})

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)