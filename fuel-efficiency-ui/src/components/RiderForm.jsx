import { useState } from "react";
import { predictEfficiency } from "../api";

export default function RiderForm({ setResult }) {
  const [form, setForm] = useState({});

  const handleChange = (e) =>
    setForm({ ...form, [e.target.name]: e.target.value });

  const submit = async () => {
    const res = await predictEfficiency(form);
    setResult(res.data);
  };

  const fields = [
    "avg_speed",
    "avg_rpm",
    "gear_changes",
    "sudden_brakes",
    "idle_time",
    "throttle_variance",
    "distance",
    "ride_time"
  ];

  return (
    <>
      <div className="grid">
        {fields.map((f) => (
          <input
            key={f}
            name={f}
            placeholder={f.replace("_", " ")}
            onChange={handleChange}
          />
        ))}
      </div>
      <button onClick={submit}>Analyze Ride</button>
    </>
  );
}
