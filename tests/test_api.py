"""
API Tests for CloudNetMonitor

"""

import requests
import pytest

API_URL = "http://localhost:8000"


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
        response = requests.post(f"{API_URL}/metrics", json=metric_data)
        
        # Verify response
        assert response.status_code == 200
        data = response.json()
        assert "alerts" in data


class TestNodesEndpoint:
    """Test GET /nodes endpoint"""
    
    def test_get_nodes_list(self):
        """Test retrieving list of nodes"""
        # Sending GET request
        response = requests.get(f"{API_URL}/nodes")
        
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
        requests.post(f"{API_URL}/metrics", json=metric_data)
        
        # Get history for the node
        response = requests.get(f"{API_URL}/history/history-test-node")
        

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)


class TestAlertsEndpoint:
    """Test GET /alerts endpoint"""
    
    def test_get_alerts_list(self):
        """Test retrieving alerts list"""
        # Sending GET request
        response = requests.get(f"{API_URL}/alerts")
        

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
