"""
API Tests for CloudNetMonitor

"""

import os
import sys
# make sure project root is on path so we can import backend module
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# use an in-memory sqlite database for tests
os.environ["DB_URL"] = "sqlite:///:memory:"

from fastapi.testclient import TestClient
import pytest

from backend.main import app

client = TestClient(app)


def setup_module(module):
    """Initialize the database schema for in-memory sqlite before any tests run."""
    from backend.database import Base, engine
    Base.metadata.create_all(bind=engine)


class TestMetricsEndpoint:
    """Test POST /metrics endpoint"""
    
    def test_receive_metrics_endpoint(self):
        """Test sending metrics to the /metrics endpoint"""
        # Preparing metric data
        metric_data = {
            "node": "test-node-1",
            "cpu": 45.5,
            "memory": 60.2,
            "network": 125.8
        }
        
        # Send POST request
        response = client.post("/metrics", json=metric_data)
        
        # Verify response
        assert response.status_code == 200
        data = response.json()
        assert "alerts" in data


class TestNodesEndpoint:
    """Test GET /nodes endpoint"""
    
    def test_get_nodes_list(self):
        """Test retrieving list of nodes"""
        # Sending GET request
        response = client.get("/nodes")
        
        # Verify response
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)


class TestHistoryEndpoint:
    """Test GET /history/{node} endpoint"""
    
    def test_get_node_history(self):
        """Test retrieving node history"""

        metric_data = {
            "node": "history-test-node",
            "cpu": 50.0,
            "memory": 55.0,
            "network": 100.0
        }
        client.post("/metrics", json=metric_data)
        # Get history for the node
        response = client.get("/history/history-test-node")
        

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)


class TestAlertsEndpoint:
    """Test GET /alerts endpoint"""
    
    def test_get_alerts_list(self):
        """Test retrieving alerts list"""
        # Sending GET request
        response = client.get("/alerts")
        

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
