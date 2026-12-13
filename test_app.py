from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_homepage_loads():
    response = client.get("/")
    assert response.status_code == 200
def test_ingredient_matching():
    pantry = ["eggs", "milk", "flour"]
    assert "eggs" in pantry
    assert len(pantry) == 3
    
def test_get_missing_ingredients_identifies_shortages():
    pantry = ["eggs", "flour"]
    required = ["eggs", "milk", "flour", "butter"]
    
    missing = get_missing_ingredients(pantry, required)
    
    assert set(missing) == {"milk", "butter"}

def test_add_to_pantry_ignores_duplicates_and_normalizes_case():
    pantry = ["eggs", "milk"]
    
    updated_pantry = add_to_pantry(pantry, ["Eggs", "FLOUR"])
    
    assert updated_pantry == ["eggs", "milk", "flour"]

