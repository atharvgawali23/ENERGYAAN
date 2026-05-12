import React, { useState } from 'react';
import PredictionForm from './components/forms/PredictionForm';
import LSTMForm from './components/forms/LSTMForm';
import LoginForm from './components/forms/LoginForm';
import { History } from './pages/HistoryPage';

function App() {
  const [mode, setMode] = useState('xgb');
  const [token, setToken] = useState(localStorage.getItem('token'));

  const handleLogin = (authToken) => {
    localStorage.setItem('token', authToken);
    setToken(authToken);
  };

  const handleLogout = () => {
    localStorage.removeItem('token');
    setToken(null);
  };

  return (
    <div className="min-h-screen bg-[radial-gradient(circle_at_top,_rgba(99,102,241,0.18),transparent_25%),linear-gradient(180deg,#040610_0%,#0b1227_100%)] text-slate-100">
      <div className="mx-auto max-w-6xl px-4 py-8">
        <header className="rounded-[2rem] border border-slate-700/70 bg-slate-900/90 p-8 shadow-2xl shadow-slate-950/50 backdrop-blur-md ring-1 ring-slate-700/40">
          <div className="flex flex-col gap-6 md:flex-row md:items-center md:justify-between">
            <div className="space-y-4">
              <p className="text-sm uppercase tracking-[0.28em] text-cyan-300/90">EnerGyaan Dashboard</p>
              <h1 className="text-4xl font-semibold tracking-tight text-white">Energy Prediction & Analytics</h1>
              <p className="max-w-3xl text-slate-300">
                Use XGBoost and LSTM forecasting tools, track prediction history, and explore energy usage through a refined dark interface.
              </p>
            </div>
            {token && (
              <button
                onClick={handleLogout}
                className="inline-flex rounded-full bg-gradient-to-r from-cyan-500 to-indigo-500 px-5 py-3 text-sm font-semibold text-white shadow-lg shadow-cyan-500/20 transition hover:brightness-110"
              >
                Logout
              </button>
            )}
          </div>
        </header>

        <main className="mt-8">
          {!token ? (
            <LoginForm onLogin={handleLogin} />
          ) : (
            <div className="space-y-6">
              <div className="flex flex-wrap items-center justify-center gap-3 rounded-3xl bg-slate-900/80 p-4 text-sm text-slate-300 shadow-xl shadow-slate-950/30">
                {['xgb', 'lstm', 'history'].map((item) => (
                  <button
                    key={item}
                    onClick={() => setMode(item)}
                    className={`rounded-full px-5 py-3 transition ${mode === item ? 'bg-indigo-500 text-white shadow-lg shadow-indigo-500/20' : 'bg-slate-800 text-slate-300 hover:bg-slate-700'}`}
                  >
                    {item === 'xgb' ? 'XGBoost' : item === 'lstm' ? 'LSTM' : 'History'}
                  </button>
                ))}
              </div>

              <div className="rounded-[2rem] bg-slate-900/90 p-6 shadow-2xl shadow-slate-950/20">
                {mode === 'xgb' ? <PredictionForm /> : mode === 'lstm' ? <LSTMForm /> : <History />}
              </div>
            </div>
          )}
        </main>
      </div>
    </div>
  );
}

export default App;