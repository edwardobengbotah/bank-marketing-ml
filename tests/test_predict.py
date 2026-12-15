from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
VALID_PAYLOAD = {
    'age': 42, 'job': 'management', 'marital': 'married',
    'education': 'tertiary', 'default': 'no', 'balance': 3500,
    'housing': 'yes', 'loan': 'no', 'contact': 'cellular',
    'day': 15, 'month': 'may', 'campaign': 2, 'pdays': -1,
    'previous': 0, 'poutcome': 'unknown'
}

def test_prediction_contract():
    response = client.post('/predict', json=VALID_PAYLOAD)
    assert response.status_code == 200
    body = response.json()
    assert 0.0 <= body['subscription_probability'] <= 1.0
    assert body['prediction'] in [0, 1]
    assert body['model_version'] == '1.0.0'

def test_invalid_age_is_rejected():
    payload = VALID_PAYLOAD | {'age': -5}
    response = client.post('/predict', json=payload)
    assert response.status_code == 422