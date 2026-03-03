from datetime import datetime

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.alerts import check_alert
from backend.database import SessionLocal, engine
from backend.models import Base, Metric

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/metrics")
def receive_metrics(data: dict):
    """
    Endpoint called by the lightweight agent running on each node.
    Stores a single metric sample and returns any alerts that fired.
    """
    db = SessionLocal()
    try:
        metric = Metric(
            node=data["node"],
            cpu=data["cpu"],
            memory=data["memory"],
            network=data["network"],
        )

        db.add(metric)
        db.commit()
        db.refresh(metric)
    finally:
        db.close()

    alerts = check_alert(metric)
    return {"alerts": alerts}


@app.get("/history/{node}")
def history(node: str):
    """
    Return recent metric history for a single node (for charts).
    """
    db = SessionLocal()
    try:
        data = (
            db.query(Metric)
            .filter(Metric.node == node)
            .order_by(Metric.timestamp.desc())
            .limit(100)
            .all()
        )
    finally:
        db.close()

    # Reverse so the oldest is first for nicer charting
    return list(reversed(data))


@app.get("/nodes")
def list_nodes():
    """
    Return the latest metric per node with a simple online/offline flag.
    """
    db = SessionLocal()
    try:
        # Grab a chunk of recent metrics and pick the newest per node in Python.
        recent = (
            db.query(Metric)
            .order_by(Metric.timestamp.desc())
            .limit(500)
            .all()
        )
    finally:
        db.close()

    latest_by_node = {}
    for m in recent:
        # Because we ordered by timestamp desc, the first time we see a node
        # is already its latest metric.
        if m.node not in latest_by_node:
            latest_by_node[m.node] = m

    now = datetime.utcnow()
    nodes = []
    for node_name, metric in latest_by_node.items():
        seconds_since = (now - metric.timestamp).total_seconds()
        online = seconds_since < 10  # seen in the last 10 seconds

        nodes.append(
            {
                "name": node_name,
                "last_seen": metric.timestamp,
                "cpu": metric.cpu,
                "memory": metric.memory,
                "network": metric.network,
                "online": online,
            }
        )

    return nodes


@app.get("/alerts")
def list_alerts():
    """
    Build a simple alert list from the most recent metrics.
    We don't store alerts separately, we just compute them on the fly.
    """
    db = SessionLocal()
    try:
        recent = (
            db.query(Metric)
            .order_by(Metric.timestamp.desc())
            .limit(200)
            .all()
        )
    finally:
        db.close()

    alerts = []
    for metric in recent:
        labels = check_alert(metric)
        for label in labels:
            alerts.append(
                {
                    "node": metric.node,
                    "message": label,
                    "timestamp": metric.timestamp,
                }
            )

    return alerts