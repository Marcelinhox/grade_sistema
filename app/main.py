from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from .models import Teacher, Subject, Classroom, Assignment, ScheduleEntry
from .scheduler import Scheduler
from typing import List

app = FastAPI()

# In-memory storage
teachers = {}
subjects = {}
classrooms = {}
assignments = {}

@app.post("/teachers")
def create_teacher(teacher: Teacher):
    teachers[teacher.id] = teacher
    return teacher

@app.get("/teachers", response_model=List[Teacher])
def list_teachers():
    return list(teachers.values())

@app.post("/subjects")
def create_subject(subject: Subject):
    subjects[subject.id] = subject
    return subject

@app.get("/subjects", response_model=List[Subject])
def list_subjects():
    return list(subjects.values())

@app.post("/classrooms")
def create_classroom(classroom: Classroom):
    classrooms[classroom.id] = classroom
    return classroom

@app.get("/classrooms", response_model=List[Classroom])
def list_classrooms():
    return list(classrooms.values())

@app.post("/assignments")
def create_assignment(assignment: Assignment):
    assignments[assignment.id] = assignment
    return assignment

@app.get("/assignments", response_model=List[Assignment])
def list_assignments():
    return list(assignments.values())

@app.get("/generate-schedule", response_model=List[ScheduleEntry])
def generate_schedule():
    scheduler = Scheduler(
        list(teachers.values()),
        list(subjects.values()),
        list(classrooms.values()),
        list(assignments.values())
    )
    if scheduler.solve():
        return scheduler.schedule
    else:
        raise HTTPException(status_code=400, detail="Could not generate a valid schedule with given constraints.")

# Static files for frontend
app.mount("/static", StaticFiles(directory="static"), name="static")
