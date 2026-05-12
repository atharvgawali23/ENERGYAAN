import React, { useEffect, useMemo, useState } from 'react';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer
} from 'recharts';
import { apiService } from '../services/api';

function History() {
  const [history, setHistory] = useState([]);
  const [filtered, setFiltered] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState('all');

  useEffect(() => {
    const fetchHistory = async () => {
      const token = localStorage.getItem('token');
      if (!token) {
        setLoading(false);
        return;
      }

      try {
        const response = await apiService.getHistory(token);
        const data = await response.json();
        const payload = data.data || data;

        if (response.ok) {
          setHistory(payload.predictions || []);
        } else {
          console.error('Error fetching history:', payload.message || data.message);
        }
      } catch (err) {
        console.error('Error fetching history:', err);
      } finally {
        setLoading(false);
      }
    };
    fetchHistory();
  }, []);

  useEffect(() => {
    if (filter === 'all') {
      setFiltered(history);
    } else {
      setFiltered(history.filter((item) => item.model === filter));
    }
  }, [filter, history]);

  const summary = useMemo(() => {
    const total = history.length;
    const xgb = history.filter((item) => item.model === 'xgb').length;
    const lstm = history.filter((item) => item.model === 'lstm').length;
    return { total, xgb, lstm };
  }, [history]);

  const formattedHistory = filtered.map((item) => ({
    ...item,
    timestampLabel: item.timestamp ? new Date(item.timestamp).toLocaleString() : 'Unknown'
  }));

  return (
    <div className="space-y-6 text-slate-100">
      <div className="grid gap-4 md:grid-cols-3">
        <div className="rounded-[1.75rem] bg-slate-900/95 p-5 shadow-xl shadow-slate-950/30 ring-1 ring-slate-700/40">
          <p className="text-sm uppercase tracking-[0.25em] text-slate-400">Total Predictions</p>
          <p className="mt-4 text-3xl font-semibold text-white">{summary.total}</p>
        </div>
        <div className="rounded-[1.75rem] bg-slate-900/95 p-5 shadow-xl shadow-slate-950/30 ring-1 ring-slate-700/40">
          <p className="text-sm uppercase tracking-[0.25em] text-slate-400">XGBoost</p>
          <p className="mt-4 text-3xl font-semibold text-white">{summary.xgb}</p>
        </div>
        <div className="rounded-[1.75rem] bg-slate-900/95 p-5 shadow-xl shadow-slate-950/30 ring-1 ring-slate-700/40">
          <p className="text-sm uppercase tracking-[0.25em] text-slate-400">LSTM</p>
          <p className="mt-4 text-3xl font-semibold text-white">{summary.lstm}</p>
        </div>
      </div>

      <div className="rounded-[1.75rem] bg-slate-900/95 p-6 shadow-xl shadow-slate-950/30 ring-1 ring-slate-700/40">
        <div className="flex flex-wrap items-center justify-between gap-4 pb-4">
          <div>
            <h2 className="text-2xl font-semibold text-white">Prediction History</h2>
            <p className="mt-1 text-sm text-slate-400">Review your recent energy predictions and filter by model.</p>
          </div>
          <div className="flex items-center gap-3 text-sm">
            <label className="font-medium text-slate-300">Filter:</label>
            <select
              value={filter}
              onChange={(e) => setFilter(e.target.value)}
              className="rounded-2xl border border-slate-700 bg-slate-950 px-3 py-2 text-slate-100 outline-none"
            >
              <option value="all">All</option>
              <option value="xgb">XGBoost</option>
              <option value="lstm">LSTM</option>
            </select>
          </div>
        </div>

        {loading ? (
          <p className="text-center py-10 text-slate-500">Loading...</p>
        ) : filtered.length === 0 ? (
          <p className="text-center py-10 text-slate-500">No predictions found.</p>
        ) : (
          <>
            <div className="h-80">
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={formattedHistory.slice().reverse()} margin={{ top: 20, right: 30, left: 0, bottom: 0 }}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="timestampLabel" fontSize={10} interval={0} angle={-45} textAnchor="end" height={70} />
                  <YAxis domain={['auto', 'auto']} label={{ value: 'kWh', angle: -90, position: 'insideLeft' }} />
                  <Tooltip />
                  <Legend />
                  <Line type="monotone" dataKey="prediction" stroke="#6366f1" name="Predicted kWh" />
                </LineChart>
              </ResponsiveContainer>
            </div>

            <div className="overflow-x-auto rounded-3xl border border-slate-700 bg-slate-950">
              <table className="min-w-full text-left text-sm text-slate-200">
                <thead className="border-b border-slate-700 bg-slate-900 text-slate-300">
                  <tr>
                    <th className="px-4 py-3">Model</th>
                    <th className="px-4 py-3">Prediction</th>
                    <th className="px-4 py-3">Time</th>
                    <th className="px-4 py-3">Inputs</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800 bg-slate-950">
                  {formattedHistory.map((item, i) => (
                    <tr key={i} className="border-b border-slate-800">
                      <td className="px-4 py-3 font-medium text-slate-100">{item.model.toUpperCase()}</td>
                      <td className="px-4 py-3 text-slate-200">{item.prediction?.toFixed(2)}</td>
                      <td className="px-4 py-3 text-slate-400">{item.timestampLabel}</td>
                      <td className="px-4 py-3 text-xs text-slate-400">
                        <pre className="whitespace-pre-wrap">{JSON.stringify(item.input, null, 2)}</pre>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </>
        )}
      </div>
    </div>
  );
}

export { History };
export default History;
