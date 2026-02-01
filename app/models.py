from pydantic import BaseModel
from typing import List, Optional

class Subject(BaseModel):
    id: str
    name: str
    separate: bool = False  # If True, periods should be on different days

class Teacher(BaseModel):
    id: str
    name: str
    subjects: List[str]  # List of subject IDs they can teach

class Classroom(BaseModel):
    id: str
    name: str

class Assignment(BaseModel):
    id: str
    teacher_id: str
    subject_id: str
    classroom_id: str
    periods_per_week: int

class TimeSlot(BaseModel):
    day: int  # 0-4 for Monday-Friday
    period: int  # 0-5 for periods in a day

class ScheduleEntry(BaseModel):
    classroom_id: str
    day: int
    period: int
    subject_id: str
    teacher_id: str
