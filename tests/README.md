# CloudNetMonitor - API & Dashboard Tests

Simple student-level tests using Pytest and Robot Framework.

## Setup

### Python dependencies

* Backend and tests:
```bash
cd tests
pip install -r requirements.txt
```

* Agent (if you run the standalone agent):
```bash
cd agent
pip install -r requirements.txt
```

The agent now uses `python-dotenv` to load configuration from the same
`.env` file as the backend.

## Running Tests

### Pytest (API Tests) - `test_api.py`

Run all pytest tests:
```bash
cd tests
pytest test_api.py -v
```

Run specific test:
```bash
pytest test_api.py::TestMetricsEndpoint::test_receive_metrics_endpoint -v
```

### Robot Framework - API Tests - `metrics_api.robot`

Run all API robot tests:
```bash
cd tests
robot metrics_api.robot
```

Run specific test:
```bash
robot --test "Post Metrics To API" metrics_api.robot
```

### Robot Framework - UI Tests - `ui.robot`

Run all dashboard UI tests:
```bash
cd tests
robot ui.robot
```

Run specific test:
```bash
robot --test "Dashboard Login And Display" ui.robot
```

### Run All Robot Tests

```bash
robot .
```

View test report:
```bash
# After running tests, open in browser
open report.html
```

## Test Files

### `test_api.py` - Pytest API Tests
1. Receive Metrics Endpoint - POST /metrics
2. Get Nodes List - GET /nodes  
3. Get Node History - GET /history/{node}
4. Get Alerts List - GET /alerts

### `test_api_robot.robot` - Robot Framework API Tests
1. Post Metrics To API
2. Get Nodes From API
3. Get Node History From API
4. Get Alerts From API

### `ui.robot` - Robot Framework Dashboard Tests
1. Dashboard Login And Display
2. Dashboard Navigate To Main Page
3. Dashboard Display Nodes List

## Prerequisites

Make sure both services are running:

**Backend:**
```bash
cd backend
python -m uvicorn main:app --reload
```

If you attempt to start the agent or run the tests before the backend is
listening you will get repeated `Connection reset by peer` errors from the
agent; it is simply trying to reach `http://localhost:8000` and nothing is
there.  Start the API first and verify `curl http://localhost:8000/nodes`
returns `[]` or similar before launching other components.

**Frontend (for UI tests):**
```bash
cd frontend
npm run dev
```

The backend runs on `http://localhost:8000` and frontend on `http://localhost:5173`
