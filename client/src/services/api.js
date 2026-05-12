// API service for backend communication

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

export const apiService = {
  // Auth endpoints
  login: (credentials) => fetch(`${API_BASE_URL}/auth/login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(credentials)
  }),

  register: (credentials) => fetch(`${API_BASE_URL}/auth/register`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(credentials)
  }),

  // Prediction endpoints
  predictXGBoost: (data, token) => fetch(`${API_BASE_URL}/predict/xgb`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`
    },
    body: JSON.stringify(data)
  }),

  predictLSTM: (data, token) => fetch(`${API_BASE_URL}/predict/lstm`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`
    },
    body: JSON.stringify(data)
  }),

  // History endpoints
  getHistory: (token) => fetch(`${API_BASE_URL}/history`, {
    method: 'GET',
    headers: {
      'Authorization': `Bearer ${token}`
    }
  }),

  // Health check
  health: () => fetch(`${API_BASE_URL}/health`)
};
