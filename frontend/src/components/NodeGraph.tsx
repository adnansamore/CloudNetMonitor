import { Line } from "react-chartjs-2";
import { useEffect, useState } from "react";
import axios from "axios";

type MetricPoint = {
  timestamp: string;
  cpu: number;
  memory: number;
};

const API_URL = "http://localhost:8000";

export default function NodeGraph({ node }: { node: string }) {
  const [points, setPoints] = useState<MetricPoint[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const loadHistory = async () => {
      try {
        setError(null);
        const res = await axios.get<MetricPoint[]>(
          `${API_URL}/history/${node}`
        );
        setPoints(res.data);
        setLoading(false);
      } catch (err) {
        console.error(err);
        setError("Could not load history.");
        setLoading(false);
      }
    };

    loadHistory();

    const id = setInterval(loadHistory, 3000);
    return () => clearInterval(id);
  }, [node]);

  if (loading) {
    return <p>Loading chart...</p>;
  }

  if (error) {
    return <p style={{ color: "#f97373" }}>{error}</p>;
  }

  if (points.length === 0) {
    return <p>No metrics for this node yet.</p>;
  }

  const labels = points.map((p) =>
    new Date(p.timestamp).toLocaleTimeString()
  );

  return (
    <Line
      data={{
        labels,
        datasets: [
          {
            label: "CPU (%)",
            data: points.map((p) => p.cpu),
            borderColor: "#38bdf8",
            backgroundColor: "rgba(56, 189, 248, 0.25)",
            tension: 0.25,
          },
          {
            label: "Memory (%)",
            data: points.map((p) => p.memory),
            borderColor: "#f97373",
            backgroundColor: "rgba(248, 113, 113, 0.2)",
            tension: 0.25,
          },
        ],
      }}
      options={{
        responsive: true,
        plugins: {
          legend: {
            labels: {
              color: "#e5e7eb",
            },
          },
        },
        scales: {
          x: {
            ticks: {
              color: "#9ca3af",
            },
          },
          y: {
            ticks: {
              color: "#9ca3af",
            },
            suggestedMin: 0,
            suggestedMax: 100,
          },
        },
      }}
    />
  );
}