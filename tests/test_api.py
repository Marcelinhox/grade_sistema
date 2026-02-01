import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_api_flow():
    # 1. Add Subject
    client.post("/subjects", json={"id": "MATH", "name": "Mathematics"})
    # 2. Add Teacher
    client.post("/teachers", json={"id": "T1", "name": "John Doe", "subjects": ["MATH"]})
    # 3. Add Classroom
    client.post("/classrooms", json={"id": "C1", "name": "Room 101"})
    # 4. Add Assignment
    client.post("/assignments", json={"id": "A1", "teacher_id": "T1", "subject_id": "MATH", "classroom_id": "C1", "periods_per_week": 2})

    # 5. Generate Schedule
    response = client.get("/generate-schedule")
    assert response.status_code == 200
    schedule = response.json()
    assert len(schedule) == 2
    assert schedule[0]["subject_id"] == "MATH"
