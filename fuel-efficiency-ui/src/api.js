import axios from "axios";

const API = axios.create({
  baseURL: "http://localhost:5000"
});

export const predictEfficiency = (data) =>
  API.post("/predict", data);
