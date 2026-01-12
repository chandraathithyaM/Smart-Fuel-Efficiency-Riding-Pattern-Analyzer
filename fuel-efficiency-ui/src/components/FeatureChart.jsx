import { BarChart, Bar, XAxis, YAxis, Tooltip } from "recharts";

export default function FeatureChart({ data }) {
  if (!data) return null;

  const chartData = Object.keys(data).map((k) => ({
    feature: k,
    value: data[k]
  }));

  return (
    <div className="chart-box">
      <h3>Feature Importance</h3>
      <BarChart width={600} height={300} data={chartData}>
        <XAxis dataKey="feature" />
        <YAxis />
        <Tooltip />
        <Bar dataKey="value" />
      </BarChart>
    </div>
  );
}
