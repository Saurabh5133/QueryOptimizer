import express from "express";
import cors from "cors";
import axios from "axios";
import dotenv from "dotenv";

dotenv.config();

const app = express();

app.use(cors());
app.use(express.json());

const PORT = process.env.PORT || 5001;
const ML_SERVICE_URL = "http://127.0.0.1:5000";

// Health Check
app.get("/health", (req, res) => {
  res.json({
    status: "Backend healthy",
    service: "Node Optimizer Gateway",
  });
});

// Proxy ML Health
app.get("/ml-health", async (req, res) => {
  try {
    const response = await axios.get(`${ML_SERVICE_URL}/health`, {
      timeout: 2000,
    });
    res.json(response.data);
  } catch (err) {
    res.status(500).json({
      status: "ML service unreachable",
    });
  }
});

// Optimize Route
app.post("/optimize", async (req, res) => {
  try {
    const { query, use_llm } = req.body;

    if (!query || typeof query !== "string") {
      return res.status(400).json({
        success: false,
        message: "Valid query string is required",
      });
    }

    const response = await axios.post(
      `${ML_SERVICE_URL}/optimize`,
      { query, use_llm },
      { timeout: 7000 }
    );

    return res.status(200).json({
      success: true,
      data: response.data,
    });

  } catch (error) {
    console.error("ML Service Error:", error.message);

    return res.status(500).json({
      success: false,
      message: "Optimizer service temporarily unavailable",
    });
  }
});

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});