import React, { useState } from 'react';
import ResultChart from './ResultChart';
import { apiService } from '../../services/api';

function PredictionForm() {
  const [input, setInput] = useState({
    energy_usage_kWh: '',
    temperature: '',
    humidity: '',
    tariff: ''
  });
  const [result, setResult] = useState(null);
  const [chartData, setChartData] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    const value = e.target.value;
    setInput({
      ...input,
      [e.target.name]: value === '' ? '' : parseFloat(value)
    });
  };

  const validateInput = () => {
    return Object.values(input).every(val => typeof val === 'number' && !isNaN(val));
  };

  const handleSubmit = async () => {
    if (!validateInput()) {
      alert("Please fill in all fields with valid numbers.");
      return;
    }
    const token = localStorage.getItem("token");
    if (!token) {
      alert("Please login first");
      return;
    }

    setLoading(true);
    try {
      const response = await apiService.predictXGBoost(input, token);
      const data = await response.json();
      const payload = data.data || data;

      if (response.ok && typeof payload.predicted_energy === 'number') {
        setResult(payload.predicted_energy);
        setChartData([
          { name: 'Current', value: input.energy_usage_kWh },
          { name: 'Prediction', value: payload.predicted_energy }
        ]);
      } else {
        alert('Error: ' + (payload.message || data.message || JSON.stringify(data)));
      }
    } catch (error) {
      alert('Network error: ' + error.message);
    } finally {
      setLoading(false);
    }
  };


  const avgEstimate = input.energy_usage_kWh;
  const highUsage = result !== null && result > avgEstimate * 1.2;
  const co2Saved = 2 * 0.92;

  return (
    <div className="space-y-6 text-slate-100">
      <div className="rounded-[1.75rem] bg-slate-900/95 p-6 shadow-xl shadow-slate-950/30 ring-1 ring-slate-700/40">
        <div className="mb-5">
          <h1 className="text-2xl font-semibold text-white">XGBoost Energy Prediction</h1>
          <p className="mt-2 text-sm text-slate-400">
            Enter current energy and weather inputs to get a fast, data-driven prediction.
          </p>
        </div>

        <div className="grid gap-4 sm:grid-cols-2">
          {['energy_usage_kWh', 'temperature', 'humidity', 'tariff'].map((field) => (
            <label key={field} className="block">
              <span className="text-sm font-medium text-slate-300">{field.replace(/_/g, ' ')}</span>
              <input
                type="number"
                name={field}
                step="any"
                value={input[field] === '' ? '' : input[field]}
                onChange={handleChange}
                className="mt-2 w-full rounded-2xl border border-slate-700 bg-slate-950 px-4 py-3 text-slate-100 transition focus:border-cyan-400 focus:outline-none focus:ring-2 focus:ring-cyan-400/30"
              />
            </label>
          ))}
        </div>

        <button
          onClick={handleSubmit}
          disabled={loading}
          className="mt-6 inline-flex w-full justify-center rounded-2xl bg-gradient-to-r from-indigo-500 to-cyan-500 px-5 py-3 text-base font-semibold text-white shadow-lg shadow-indigo-500/20 transition hover:opacity-95 disabled:cursor-not-allowed disabled:opacity-60"
        >
          {loading ? 'Predicting...' : 'Predict Energy'}
        </button>
      </div>

      {result !== null && (
        <div className="grid gap-6 lg:grid-cols-[1fr_1.6fr]">
          <div className="rounded-[1.75rem] bg-slate-900 p-6 text-white shadow-xl shadow-slate-950/40 ring-1 ring-slate-700/40">
            <h2 className="text-xl font-semibold">Prediction Summary</h2>
            <div className="mt-4 space-y-3 text-slate-200">
              <p className="text-3xl font-bold text-white">{result.toFixed(2)} kWh</p>
              <p>{highUsage ? '⚠️ This prediction is higher than your current input by over 20%.' : '✅ Your prediction is within a normal range.'}</p>
              <p>Forecast uses the XGBoost model for immediate energy usage guidance.</p>
              <p>Estimated CO₂ impact reduction if usage is optimized: <strong>{co2Saved.toFixed(2)} kg</strong></p>
            </div>
          </div>

          <div className="rounded-[1.75rem] bg-slate-900 p-6 shadow-xl shadow-slate-950/40 ring-1 ring-slate-700/40">
            <ResultChart data={chartData} title="Energy Usage Comparison" />
          </div>
        </div>
      )}
    </div>
  );
}

export default PredictionForm;