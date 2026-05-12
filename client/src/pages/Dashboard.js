import React, { useState } from 'react';
import PredictionForm from '../components/forms/PredictionForm';
import EnergyChart from '../components/charts/EnergyChart';

const Dashboard = () => {
  const [predictions, setPredictions] = useState([]);

  const handlePredictionSubmit = (data) => {
    // Handle prediction logic
    setPredictions([...predictions, data]);
  };

  return (
    <div className=\"dashboard\">
      <h1>Energy Prediction Dashboard</h1>
      <PredictionForm onSubmit={handlePredictionSubmit} />
      <EnergyChart data={predictions} />
    </div>
  );
};

export default Dashboard;
