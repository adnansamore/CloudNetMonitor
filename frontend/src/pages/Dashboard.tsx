import { useEffect, useState } from "react";
import axios from "axios";
import Navbar from "../components/Navbar";
import Panel from "../components/Panel";
import NodeGraph from "../components/NodeGraph";

type NodeSummary = {
  name: string;
  last_seen: string;
  cpu: number;
  memory: number;
  online: boolean;
};

type AlertItem = {
  node: string;
  message: string;
  timestamp: string;
};

const API_URL = "http://localhost:8000";

export default function Dashboard() {
  const [nodes, setNodes] = useState<NodeSummary[]>([]);
  const [alerts, setAlerts] = useState<AlertItem[]>([]);
  const [selectedNode, setSelectedNode] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    // load nodes and alerts when the dashboard mounts
    const loadData = async () => {
      try {
        const [nodesRes, alertsRes] = await Promise.all([
          axios.get<NodeSummary[]>(`${API_URL}/nodes`),
          axios.get<AlertItem[]>(`${API_URL}/alerts`),
        ]);

        setNodes(nodesRes.data);
        setAlerts(alertsRes.data);

        // Only change the selected node if there is none yet,
        // or if the previously selected node disappeared.
        setSelectedNode((prev) => {
          if (!prev) {
            return nodesRes.data.length > 0 ? nodesRes.data[0].name : null;
          }

          const stillExists = nodesRes.data.some((n) => n.name === prev);
          if (stillExists) {
            return prev;
          }

          return nodesRes.data.length > 0 ? nodesRes.data[0].name : null;
        });
      } catch (err) {
        console.error(err);
        setError("Failed to load data from backend. Is it running on port 8000?");
      } finally {
        setLoading(false);
      }
    };

    loadData();
    const interval = setInterval(loadData, 5000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="dashboard-root">
      <Navbar />
      <main className="dashboard-main">
        <h2 style={{ marginBottom: 8 }}>Cluster overview</h2>
        <p style={{ marginTop: 0, opacity: 0.7, fontSize: 14 }}>
          Monitoring dashboard for CPU / memory usage across nodes.
        </p>

        {loading && <p>Loading data...</p>}
        {error && <p style={{ color: "#f97373" }}>{error}</p>}

        <div className="dashboard-grid">
          {/* Nodes list */}
          <Panel>
            <h3 style={{ marginTop: 0, marginBottom: 12 }}>Nodes</h3>
            {nodes.length === 0 && <p>No nodes reported yet.</p>}
            <div className="dashboard-nodes-list">
              {nodes.map((node) => (
                <button
                  key={node.name}
                  onClick={() => setSelectedNode(node.name)}
                  style={{
                    textAlign: "left",
                    padding: "8px 10px",
                    borderRadius: 8,
                    border:
                      selectedNode === node.name
                        ? "1px solid #38bdf8"
                        : "1px solid rgba(148, 163, 184, 0.4)",
                    backgroundColor:
                      selectedNode === node.name
                        ? "rgba(56, 189, 248, 0.15)"
                        : "rgba(15, 23, 42, 0.9)",
                    color: "inherit",
                    cursor: "pointer",
                  }}
                >
                  <div
                    style={{
                      display: "flex",
                      justifyContent: "space-between",
                      alignItems: "center",
                      marginBottom: 4,
                    }}
                  >
                    <span style={{ fontWeight: 600 }}>{node.name}</span>
                    <span
                      style={{
                        display: "inline-flex",
                        alignItems: "center",
                        gap: 6,
                        fontSize: 12,
                        color: node.online ? "#4ade80" : "#f97373",
                      }}
                    >
                      <span
                        style={{
                          width: 8,
                          height: 8,
                          borderRadius: "50%",
                          backgroundColor: node.online ? "#4ade80" : "#f97373",
                        }}
                      />
                      {node.online ? "online" : "offline"}
                    </span>
                  </div>
                  <div style={{ fontSize: 12, opacity: 0.8 }}>
                    CPU: {node.cpu.toFixed(1)}% &nbsp;|&nbsp; MEM:{" "}
                    {node.memory.toFixed(1)}%
                  </div>
                </button>
              ))}
            </div>
          </Panel>

          {/* Chart */}
          <Panel>
            <h3 style={{ marginTop: 0, marginBottom: 12 }}>CPU / memory history</h3>
            {!selectedNode && <p>Select a node on the left to see its graph.</p>}
            {selectedNode && <NodeGraph node={selectedNode} />}
          </Panel>

          {/* Alerts */}
          <Panel>
            <h3 style={{ marginTop: 0, marginBottom: 12 }}>Recent alerts</h3>
            {alerts.length === 0 && <p>No alerts so far.</p>}
            <div className="dashboard-alerts-scroll">
              {alerts.map((a, index) => (
                <div
                  key={index}
                  style={{
                    padding: "8px 10px",
                    borderRadius: 8,
                    border: "1px solid rgba(239, 68, 68, 0.4)",
                    background:
                      "linear-gradient(90deg, rgba(127, 29, 29, 0.9), rgba(15, 23, 42, 0.9))",
                    fontSize: 13,
                  }}
                >
                  <div
                    style={{
                      display: "flex",
                      justifyContent: "space-between",
                      marginBottom: 4,
                    }}
                  >
                    <span style={{ fontWeight: 600 }}>{a.message}</span>
                    <span style={{ opacity: 0.7 }}>{a.node}</span>
                  </div>
                  <div style={{ opacity: 0.7 }}>
                    {new Date(a.timestamp).toLocaleTimeString()}
                  </div>
                </div>
              ))}
            </div>
          </Panel>
        </div>
      </main>
    </div>
  );
}