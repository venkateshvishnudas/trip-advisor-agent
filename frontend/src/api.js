import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000'; // Backend runs on port 8000

export const planTrip = async (destination, duration_days) => {
  try {
    const response = await axios.post(`${API_BASE_URL}/plan-trip`, {
      destination,
      duration_days,
    });
    return response.data;
  } catch (error) {
    console.error('Error planning trip:', error);
    throw error;
  }
};
