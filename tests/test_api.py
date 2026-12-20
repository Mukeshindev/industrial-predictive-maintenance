from fastapi.testclient import TestClient
from src.api.main import app
from src.api.dependencies import get_model

class FakeModel:
    def predict_proba(self, frame):
        return [[0.8, 0.2] for _ in range(len(frame))]

def test_home():
    # Startup normally loads the saved model. Override dependency for prediction routes.
    app.dependency_overrides[get_model] = lambda: FakeModel()
    with TestClient(app) as client:
        response = client.get("/")
        assert response.status_code == 200
    app.dependency_overrides.clear()
