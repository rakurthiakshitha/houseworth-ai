import React, { useState, useEffect } from 'react';
import axios from 'axios';

function App() {
  const [location, setLocation] = useState('');
  const [bhk, setBhk] = useState('');
  const [sqft, setSqft] = useState('');
  const [price, setPrice] = useState(null);
  const [loading, setLoading] = useState(false);
  const [locations, setLocations] = useState([]);

  // Load locations when page opens
  useEffect(() => {
    axios.get('http://127.0.0.1:5000/get_locations')
      .then(res => setLocations(res.data.locations))
      .catch(err => console.log('Error loading locations:', err));
  }, []);

  const predictPrice = async () => {
    if (!location) return alert('Select a location');
    if (!bhk || !sqft) return alert('Enter BHK and Sqft');

    setLoading(true);
    setPrice(null);

    try {
      const res = await axios.post('http://127.0.0.1:5000/predict', {
        location: location,
        bhk: parseInt(bhk),
        sqft: parseFloat(sqft)
      });
      setPrice(res.data.price);
    } catch (err) {
      alert('Error: ' + (err.response?.data?.error || 'Server error'));
    }
    setLoading(false);
  };

  return (
    <div style={{padding: '40px', maxWidth: '500px', margin: 'auto', fontFamily: 'Arial'}}>
      <h1>HouseWorth AI</h1>

      <label><b>Location:</b></label>
      <select
        value={location}
        onChange={e => setLocation(e.target.value)}
        style={{width: '100%', padding: '10px', margin: '10px 0', fontSize: '16px'}}
      >
        <option value="">Select Location</option>
        {locations.map(loc => (
          <option key={loc} value={loc}>{loc}</option>
        ))}
      </select>

      <label><b>BHK:</b></label>
      <input
        placeholder="e.g. 2"
        type="number"
        value={bhk}
        onChange={e => setBhk(e.target.value)}
        style={{width: '100%', padding: '10px', margin: '10px 0', fontSize: '16px'}}
      />

      <label><b>Total Sqft:</b></label>
      <input
        placeholder="e.g. 1000"
        type="number"
        value={sqft}
        onChange={e => setSqft(e.target.value)}
        style={{width: '100%', padding: '10px', margin: '10px 0', fontSize: '16px'}}
      />

      <button
        onClick={predictPrice}
        disabled={loading}
        style={{width: '100%', padding: '12px', background: '#4CAF50', color: 'white', border: 'none', cursor: 'pointer', fontSize: '16px', marginTop: '10px'}}
      >
        {loading ? 'Predicting...' : 'Predict Price'}
      </button>

      {price && (
        <h2 style={{marginTop: '30px', color: 'green', textAlign: 'center'}}>
          Estimated Price: ₹{price} Lakhs
        </h2>
      )}
    </div>
  );
}

export default App;