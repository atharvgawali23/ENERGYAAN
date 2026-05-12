import React, { useState } from 'react';
import ResultChart from './ResultChart';
import { apiService } from '../../services/api';

const generateSimulatedData = () => {
  const sequence = [];
  for (let i = 0; i < 24; i++) {
    sequence.push({
      energy: +(11 + Math.random() * 3).toFixed(2),
      temperature: +(22 + Math.random() * 10).toFixed(2),
      humidity: +(40 + Math.random() * 20).toFixed(2),
      tariff: +(0.15 + Math.random() * 0.05).toFixed(2),
    });
  }
  return sequence;
};

function LSTMForm() {
  const [sequence, setSequence] = useState(generateSimulatedData());
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (index, field, value) => {
    const updated = [...sequence];
    updated[index][field] = value === '' ? '' : parseFloat(value);
    setSequence(updated);
  };

  const validateSequence = () => {
    return sequence.every(row =>
      ['energy', 'temperature', 'humidity', 'tariff'].every(field =>
        typeof row[field] === 'number' && !isNaN(row[field])
      )
    );
  };

  const handleSimulate = () => {
    setSequence(generateSimulatedData());
    setResult(null);
  };

  const handleSubmit = async () => {
    if (!validateSequence()) {
      alert("Please fill in all fields with valid numbers for all 24 hours.");
      return;
    }
    const token = localStorage.getItem("token");
    if (!token) {
      alert("Please login first");
      return;
    }

    setLoading(true);
    try {
      const response = await apiService.predictLSTM({ sequence }, token);
      const data = await response.json();
      const payload = data.data || data;

      if (response.ok && typeof payload.predicted_energy === 'number') {
        setResult(payload.predicted_energy);
      } else {
        alert('Error: ' + (payload.message || data.message || JSON.stringify(data)));
      }
    } catch (error) {
      alert('Network error: ' + error.message);
    } finally {
      setLoading(false);
    }
  };


  const chartData = result !== null ? [
    ...sequence.slice(-6).map((row, index) => ({
      name: `Hour ${sequence.length - 5 + index}`,
      value: row.energy
    })),
    { name: 'Prediction', value: result }
  ] : [];

  const averageEnergy = sequence.reduce((sum, row) => sum + Number(row.energy || 0), 0) / sequence.length;
  const highUsage = result !== null && result > averageEnergy * 1.2;

  return (
    <div className="space-y-6 text-slate-100">
      <div className="rounded-[1.75rem] bg-slate-900/95 p-6 shadow-xl shadow-slate-950/30 ring-1 ring-slate-700/40">
        <div className="mb-5 text-center">
          <h1 className="text-2xl font-semibold text-white">LSTM Energy Prediction</h1>
          <p className="mt-2 text-sm text-slate-400">
            Update hourly energy measurements, then predict the next hour using the LSTM model.
          </p>
        </div>

        <div className="overflow-x-auto rounded-3xl border border-slate-700 bg-slate-950 shadow-inner shadow-slate-950/50">
          <table className="min-w-full divide-y divide-slate-700 text-sm">
            <thead className="bg-slate-900 text-slate-300">
              <tr>
                <th className="px-3 py-3 text-left">Hour</th>
                <th className="px-3 py-3 text-left">Energy</th>
                <th className="px-3 py-3 text-left">Temp (°C)</th>
                <th className="px-3 py-3 text-left">Humidity (%)</th>
                <th className="px-3 py-3 text-left">Tariff (₹)</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-700 bg-slate-950">
              {sequence.map((row, i) => (
                <tr key={i} className="border-b border-slate-800">
                  <td className="px-3 py-2 font-medium text-slate-300">{i + 1}</td>
                  {['energy', 'temperature', 'humidity', 'tariff'].map((field) => (
                    <td className="px-3 py-2" key={field}>
                      <input
                        type="number"
                        step="any"
                        value={row[field]}
                        onChange={(e) => handleChange(i, field, e.target.value)}
                        className="w-full rounded-2xl border border-slate-700 bg-slate-900 px-3 py-2 text-slate-100 outline-none transition focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/30"
                      />
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <div className="mt-5 flex flex-col gap-4 sm:flex-row sm:justify-between">
          <button
            onClick={handleSimulate}
            className="rounded-2xl border border-slate-700 bg-slate-950 px-5 py-3 text-slate-200 transition hover:bg-slate-900"
          >
            Simulate Data
          </button>
          <button
            onClick={handleSubmit}
            disabled={loading}
            className="rounded-2xl bg-gradient-to-r from-cyan-500 to-indigo-500 px-5 py-3 text-white shadow-lg shadow-cyan-500/20 transition hover:brightness-110 disabled:cursor-not-allowed disabled:opacity-60"
          >
            {loading ? 'Predicting...' : 'Predict Next Hour'}
          </button>
        </div>
      </div>

      {result !== null && (
        <div className="grid gap-6 lg:grid-cols-[1fr_1.5fr]">
          <div className="rounded-[1.75rem] bg-slate-900 p-6 text-white shadow-xl shadow-slate-950/40 ring-1 ring-slate-700/40">
            <h2 className="text-xl font-semibold">Prediction Outcome</h2>
            <p className="mt-4 text-3xl font-bold text-white">{result.toFixed(2)} kWh</p>
            <div className="mt-4 space-y-3 text-slate-200">
              {highUsage ? (
                <p className="text-red-300 font-medium">
                  ⚠️ Predicted next-hour usage is {Math.round(((result - averageEnergy) / averageEnergy) * 100)}% above your 24-hour average.
                </p>
              ) : (
                <p className="text-emerald-300">✅ Your energy forecast is within expected levels.</p>
              )}
              <p>Use this prediction to plan load shifts and reduce peak consumption.</p>
              <p>Every 2 kWh reduction can save roughly <strong>{(2 * 0.92).toFixed(2)} kg</strong> of CO₂ emissions.</p>
            </div>
          </div>

          <div className="rounded-[1.75rem] bg-slate-900 p-6 shadow-xl shadow-slate-950/40 ring-1 ring-slate-700/40">
            <ResultChart data={chartData} title="Recent Energy Trend" />
          </div>
        </div>
      )}
    </div>
  );
}

export default LSTMForm;