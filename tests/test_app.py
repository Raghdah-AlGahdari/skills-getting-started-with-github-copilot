from fastapi.testclient import TestClient

from src.app import app


client = TestClient(app)


def test_duplicate_signup_returns_error_and_does_not_add_duplicate():
    activity_name = "Chess Club"
    email = "michael@mergington.edu"

    response = client.post(f"/activities/{activity_name}/signup?email={email}")

    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up for this activity"

    activities = client.get("/activities").json()
    assert activities[activity_name]["participants"].count(email) == 1


def test_unregister_participant_removes_email_from_activity():
    activity_name = "Chess Club"
    email = "daniel@mergington.edu"

    response = client.post(f"/activities/{activity_name}/unregister?email={email}")

    assert response.status_code == 200
    assert response.json()["message"] == f"Unregistered {email} from {activity_name}"

    activities = client.get("/activities").json()
    assert email not in activities[activity_name]["participants"]
