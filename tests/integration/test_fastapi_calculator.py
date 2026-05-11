# tests/integration/test_fastapi_calculator.py

import pytest
from fastapi.testclient import TestClient
from main import app


@pytest.fixture
def client():
    with TestClient(app) as client:
        yield client


# ---------------------------------------------
# Root Endpoint
# ---------------------------------------------

def test_root_returns_200(client):
    response = client.get('/')
    assert response.status_code == 200


def test_root_returns_html(client):
    response = client.get('/')
    assert 'text/html' in response.headers['content-type']


def test_root_contains_calculator_heading(client):
    response = client.get('/')
    assert b'Calculator' in response.content


# ---------------------------------------------
# Add Endpoint
# ---------------------------------------------

@pytest.mark.parametrize("a, b, expected", [
    (10, 5, 15.0),
    (0, 0, 0.0),
    (-5, -5, -10.0),
    (2.5, 2.5, 5.0),
    (1_000_000, 1, 1_000_001.0),
    (-10, 10, 0.0),
])
def test_add_api(client, a, b, expected):
    response = client.post('/add', json={'a': a, 'b': b})
    assert response.status_code == 200
    assert response.json()['result'] == expected


def test_add_api_response_schema(client):
    response = client.post('/add', json={'a': 3, 'b': 4})
    assert response.status_code == 200
    data = response.json()
    assert 'result' in data
    assert isinstance(data['result'], (int, float))


# ---------------------------------------------
# Subtract Endpoint
# ---------------------------------------------

@pytest.mark.parametrize("a, b, expected", [
    (10, 5, 5.0),
    (0, 0, 0.0),
    (-5, -3, -2.0),
    (5.5, 2.5, 3.0),
    (100, 200, -100.0),
])
def test_subtract_api(client, a, b, expected):
    response = client.post('/subtract', json={'a': a, 'b': b})
    assert response.status_code == 200
    assert response.json()['result'] == expected


def test_subtract_api_response_schema(client):
    response = client.post('/subtract', json={'a': 10, 'b': 3})
    assert response.status_code == 200
    data = response.json()
    assert 'result' in data
    assert isinstance(data['result'], (int, float))


# ---------------------------------------------
# Multiply Endpoint
# ---------------------------------------------

@pytest.mark.parametrize("a, b, expected", [
    (10, 5, 50.0),
    (0, 999, 0.0),
    (-3, -3, 9.0),
    (2.5, 4.0, 10.0),
    (-2, 5, -10.0),
    (1, 42, 42.0),
])
def test_multiply_api(client, a, b, expected):
    response = client.post('/multiply', json={'a': a, 'b': b})
    assert response.status_code == 200
    assert response.json()['result'] == expected


def test_multiply_api_response_schema(client):
    response = client.post('/multiply', json={'a': 6, 'b': 7})
    assert response.status_code == 200
    data = response.json()
    assert 'result' in data
    assert isinstance(data['result'], (int, float))


# ---------------------------------------------
# Divide Endpoint
# ---------------------------------------------

@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5.0),
    (0, 5, 0.0),
    (-6, 3, -2.0),
    (7.5, 2.5, 3.0),
    (-9, -3, 3.0),
])
def test_divide_api(client, a, b, expected):
    response = client.post('/divide', json={'a': a, 'b': b})
    assert response.status_code == 200
    assert response.json()['result'] == expected


def test_divide_api_response_schema(client):
    response = client.post('/divide', json={'a': 10, 'b': 2})
    assert response.status_code == 200
    data = response.json()
    assert 'result' in data
    assert isinstance(data['result'], float)


def test_divide_by_zero_api(client):
    response = client.post('/divide', json={'a': 10, 'b': 0})
    assert response.status_code == 400
    data = response.json()
    assert 'error' in data
    assert "Cannot divide by zero!" in data['error']


def test_divide_by_zero_float_api(client):
    response = client.post('/divide', json={'a': 5.5, 'b': 0.0})
    assert response.status_code == 400
    assert 'error' in response.json()


# ---------------------------------------------
# Invalid Input Tests
# ---------------------------------------------

@pytest.mark.parametrize("endpoint", ['/add', '/subtract', '/multiply', '/divide'])
def test_missing_field_a(client, endpoint):
    response = client.post(endpoint, json={'b': 5})
    assert response.status_code == 400


@pytest.mark.parametrize("endpoint", ['/add', '/subtract', '/multiply', '/divide'])
def test_missing_field_b(client, endpoint):
    response = client.post(endpoint, json={'a': 5})
    assert response.status_code == 400


@pytest.mark.parametrize("endpoint", ['/add', '/subtract', '/multiply', '/divide'])
def test_missing_both_fields(client, endpoint):
    response = client.post(endpoint, json={})
    assert response.status_code == 400


@pytest.mark.parametrize("endpoint", ['/add', '/subtract', '/multiply', '/divide'])
def test_string_value_for_a(client, endpoint):
    response = client.post(endpoint, json={'a': 'not_a_number', 'b': 5})
    assert response.status_code == 400


@pytest.mark.parametrize("endpoint", ['/add', '/subtract', '/multiply', '/divide'])
def test_string_value_for_b(client, endpoint):
    response = client.post(endpoint, json={'a': 5, 'b': 'not_a_number'})
    assert response.status_code == 400


@pytest.mark.parametrize("endpoint", ['/add', '/subtract', '/multiply', '/divide'])
def test_error_response_has_error_field(client, endpoint):
    response = client.post(endpoint, json={})
    data = response.json()
    assert 'error' in data
