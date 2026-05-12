import React, { useState } from 'react';
import { apiService } from '../../services/api';

function LoginForm({ onLogin }) {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [isRegistering, setIsRegistering] = useState(false);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      const credentials = { username, password };
      const response = isRegistering ? await apiService.register(credentials) : await apiService.login(credentials);
      const data = await response.json();
      const payload = data.data || data;
      const token = payload?.access_token;

      if (response.ok && token) {
        onLogin(token);
      } else {
        alert(payload?.message || data.message || data.msg || 'Something went wrong');
      }
    } catch (err) {
      alert(
        'Network error: ' +
        err.message +
        '. Please make sure the backend is running on http://localhost:5000.'
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="mx-auto max-w-sm rounded-[2rem] border border-slate-700/60 bg-slate-900/95 p-8 shadow-2xl shadow-slate-950/40 backdrop-blur-md">
      <div className="mb-6 text-center">
        <h2 className="text-3xl font-semibold text-white">{isRegistering ? 'Create Account' : 'Welcome Back'}</h2>
        <p className="mt-2 text-sm text-slate-400">
          {isRegistering
            ? 'Register a new account to start predicting energy usage.'
            : 'Login to access XGBoost and LSTM energy predictions.'}
        </p>
      </div>

      <form onSubmit={handleSubmit} className="space-y-4">
        <div>
          <label className="mb-2 block text-sm font-medium text-slate-200">Username or Email</label>
          <input
            type="text"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            className="w-full rounded-2xl border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none transition focus:border-indigo-400 focus:ring-2 focus:ring-indigo-400/50"
            autoComplete="username"
            required
          />
        </div>

        <div>
          <label className="mb-2 block text-sm font-medium text-slate-200">Password</label>
          <input
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            className="w-full rounded-2xl border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none transition focus:border-indigo-400 focus:ring-2 focus:ring-indigo-400/50"
            autoComplete={isRegistering ? 'new-password' : 'current-password'}
            required
          />
        </div>

        <button
          type="submit"
          disabled={loading}
          className="w-full rounded-2xl bg-gradient-to-r from-indigo-500 to-cyan-500 px-5 py-3 text-sm font-semibold text-white shadow-lg shadow-indigo-500/20 transition hover:opacity-95 disabled:cursor-not-allowed disabled:opacity-60"
        >
          {loading ? 'Please wait...' : isRegistering ? 'Create Account' : 'Login'}
        </button>
      </form>

      <div className="mt-6 text-center text-sm text-slate-400">
        {isRegistering ? 'Already have an account?' : "Don't have an account?"}{' '}
        <button
          type="button"
          onClick={() => setIsRegistering(!isRegistering)}
          className="font-semibold text-indigo-300 transition hover:text-indigo-200"
        >
          {isRegistering ? 'Sign in' : 'Register'}
        </button>
      </div>
    </div>
  );
}

export default LoginForm;
