import { useState } from "react";
import RiderForm from "./components/RiderForm";
import ResultCard from "./components/ResultCard";
import FeatureChart from "./components/FeatureChart";
import "./components/styles.css";

export default function App() {
  const [result, setResult] = useState(null);

  return (
    <div className="container">
      <div className="header">
        <h1>Fuel Efficiency Analyzer</h1>
        <p>Analyze riding behavior using machine learning</p>
      </div>

      <div className="card">
        <RiderForm setResult={setResult} />
      </div>

      {result && (
        <>
          <ResultCard result={result} />
          <FeatureChart data={result.feature_importance} />
        </>
      )}
    </div>
  );
}
