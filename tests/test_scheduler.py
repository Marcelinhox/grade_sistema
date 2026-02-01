from app.scheduler import Scheduler
from app.models import Teacher, Subject, Classroom, Assignment

def test_basic_scheduling():
    teachers = [Teacher(id="T1", name="Prof 1", subjects=["S1"])]
    subjects = [Subject(id="S1", name="Math")]
    classrooms = [Classroom(id="C1", name="Class 1")]
    assignments = [Assignment(id="A1", teacher_id="T1", subject_id="S1", classroom_id="C1", periods_per_week=2)]

    scheduler = Scheduler(teachers, subjects, classrooms, assignments, days=5, periods_per_day=6)
    assert scheduler.solve() == True
    assert len(scheduler.schedule) == 2
    # Check if they are geminadas (consecutive)
    s1 = scheduler.schedule[0]
    s2 = scheduler.schedule[1]
    assert s1.day == s2.day
    assert abs(s1.period - s2.period) == 1

def test_teacher_overlap():
    teachers = [Teacher(id="T1", name="Prof 1", subjects=["S1"])]
    subjects = [Subject(id="S1", name="Math")]
    classrooms = [Classroom(id="C1", name="Class 1"), Classroom(id="C2", name="Class 2")]
    assignments = [
        Assignment(id="A1", teacher_id="T1", subject_id="S1", classroom_id="C1", periods_per_week=20),
        Assignment(id="A2", teacher_id="T1", subject_id="S1", classroom_id="C2", periods_per_week=20)
    ]
    # Total periods = 40. Available slots = 30.
    scheduler = Scheduler(teachers, subjects, classrooms, assignments, days=5, periods_per_day=6)
    assert scheduler.solve() == False

def test_separation():
    teachers = [Teacher(id="T1", name="Prof 1", subjects=["ingles"])]
    subjects = [Subject(id="ingles", name="English", separate=True)]
    classrooms = [Classroom(id="C1", name="Class 1")]
    assignments = [Assignment(id="A1", teacher_id="T1", subject_id="ingles", classroom_id="C1", periods_per_week=2)]

    scheduler = Scheduler(teachers, subjects, classrooms, assignments, days=5, periods_per_day=6)
    assert scheduler.solve() == True
    assert len(scheduler.schedule) == 2
    assert scheduler.schedule[0].day != scheduler.schedule[1].day
