import React, { useState } from 'react';
import { planTrip } from './api';
import './App.css';

function App() {
  const [destination, setDestination] = useState('');
  const [duration, setDuration] = useState(5);
  const [tripPlan, setTripPlan] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handlePlanTrip = async () => {
    if (!destination) {
      setError('Please enter a destination.');
      return;
    }
    setLoading(true);
    setError('');
    setTripPlan(null);
    try {
      const plan = await planTrip(destination, duration);
      setTripPlan(plan);
    } catch (err) {
      setError('Failed to generate trip plan. Please try again later.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <h1>AI Trip Advisor Agent</h1>

      <div className="input-section">
        <div className="input-group">
          <label htmlFor="destination">Destination:</label>
          <input
            type="text"
            id="destination"
            value={destination}
            onChange={(e) => setDestination(e.target.value)}
            placeholder="e.g., Paris, Tokyo, New York"
          />
        </div>
        <div className="input-group">
          <label htmlFor="duration">Duration (days):</label>
          <input
            type="number"
            id="duration"
            value={duration}
            onChange={(e) => setDuration(Math.max(1, parseInt(e.target.value)))}
            min="1"
          />
        </div>
        <button onClick={handlePlanTrip} disabled={loading}>
          {loading ? 'Planning...' : 'Get Trip Plan'}
        </button>
      </div>

      {error && <p className="error-message">{error}</p>}
      {loading && <p className="loading-message">Generating your personalized trip plan...</p>}

      {tripPlan && (
        <div className="trip-plan-section">
          <h2>Your Trip to {tripPlan.destination}</h2>
          <p><strong>Total Estimated Amount:</strong> ${tripPlan.total_amount_usd.toFixed(2)}</p>
          
          <h3>Places to Visit:</h3>
          <ul className="places-list">
            {tripPlan.places_to_visit.map((place, index) => (
              <li key={index}>
                <h3>{place.place}</h3>
                <p>{place.description}</p>
              </li>
            ))}
          </ul>
          
          <div className="notes">
            <strong>Notes:</strong> {tripPlan.notes}
          </div>
        </div>
      )}
    </div>
  );
}

export default App;
