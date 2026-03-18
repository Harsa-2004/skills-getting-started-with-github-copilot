from fastapi.testclient import TestClient
from src.app import app, activities

client = TestClient(app)


def setup_function():
    # Arrange: restore known state for each test so tests don't leak
    activities["Chess Club"]["participants"] = ["michael@mergington.edu", "daniel@mergington.edu"]


def test_get_activities():
    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    payload = response.json()
    assert "Chess Club" in payload
    assert "participants" in payload["Chess Club"]


def test_signup_for_activity():
    # Arrange
    email = "newstudent@mergington.edu"

    # Act
    response = client.post("/activities/Chess Club/signup", params={"email": email})

    # Assert
    assert response.status_code == 200
    assert email in activities["Chess Club"]["participants"]


def test_signup_activity_duplicate():
    # Arrange
    duplicate = "michael@mergington.edu"

    # Act
    response = client.post("/activities/Chess Club/signup", params={"email": duplicate})

    # Assert
    assert response.status_code == 400
    assert "already signed up" in response.json().get("detail", "").lower()


def test_remove_participant_success():
    # Arrange
    target = "daniel@mergington.edu"

    # Act
    response = client.delete("/activities/Chess Club/participants", params={"email": target})

    # Assert
    assert response.status_code == 200
    assert target not in activities["Chess Club"]["participants"]


def test_remove_participant_not_found():
    # Act
    response = client.delete("/activities/Chess Club/participants", params={"email": "ghost@mergington.edu"})

    # Assert
    assert response.status_code == 404
