from main import app

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_user ():
    response = client.post("/user/",params={"name":"pedro","departament":"TI","position":"Analista","age":"21"})
    assert response.status_code == 201
    assert response.json()

def test_get_users():
    response= client.get("/user/")
    assert response.status_code==200
    data = response.json()
