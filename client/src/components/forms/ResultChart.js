import React from 'react';
import {
    LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer
} from 'recharts';

function ResultChart({ data, title = 'Prediction Results' }) {
    if (!data || data.length === 0) {
        return <div className="text-center text-slate-400">No data available</div>;
    }

    return (
        <div className="w-full h-96 bg-slate-900 p-4 rounded-3xl shadow-xl shadow-slate-950/40 ring-1 ring-slate-700/40">
            <h3 className="text-lg font-semibold mb-4 text-center text-white">{title}</h3>
            <ResponsiveContainer width="100%" height="100%">
                <LineChart data={data}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                    <XAxis dataKey="name" stroke="#cbd5e1" tick={{ fill: '#cbd5e1' }} />
                    <YAxis stroke="#cbd5e1" tick={{ fill: '#cbd5e1' }} />
                    <Tooltip contentStyle={{ backgroundColor: '#0b1227', border: '1px solid #334155', color: '#e2e8f0' }} />
                    <Legend wrapperStyle={{ color: '#cbd5e1' }} />
                    <Line
                        type="monotone"
                        dataKey="value"
                        stroke="#38bdf8"
                        dot={{ fill: '#38bdf8', r: 5 }}
                        activeDot={{ r: 7 }}
                    />
                </LineChart>
            </ResponsiveContainer>
        </div>
    );
}

export default ResultChart;
