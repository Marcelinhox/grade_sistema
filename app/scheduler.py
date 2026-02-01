from typing import List, Dict, Optional, Set
from .models import Teacher, Subject, Classroom, Assignment, ScheduleEntry

class Scheduler:
    def __init__(self, teachers: List[Teacher], subjects: List[Subject],
                 classrooms: List[Classroom], assignments: List[Assignment],
                 days: int = 5, periods_per_day: int = 6):
        self.teachers_data = {t.id: t for t in teachers}
        self.subjects_data = {s.id: s for s in subjects}
        self.classrooms_data = {c.id: c for c in classrooms}
        self.assignments = assignments
        self.days = days
        self.periods_per_day = periods_per_day

        self.schedule: List[ScheduleEntry] = []
        # Use dicts for busy mapping to avoid fixed-size array issues
        self.teacher_busy_map = [[{} for _ in range(periods_per_day)] for _ in range(days)]
        self.classroom_busy_map = [[{} for _ in range(periods_per_day)] for _ in range(days)]

        # classroom_day_subjects[classroom_id][day] = set of subject_ids
        self.classroom_day_subjects: Dict[str, List[Set[str]]] = {
            c_id: [set() for _ in range(days)] for c_id in self.classrooms_data
        }

    def is_valid(self, day, period, assign: Assignment, allow_same_day_subject=False):
        if self.teacher_busy_map[day][period].get(assign.teacher_id):
            return False
        if self.classroom_busy_map[day][period].get(assign.classroom_id):
            return False

        # Check if subject should be separated
        subject = self.subjects_data.get(assign.subject_id)
        if subject and subject.separate and not allow_same_day_subject:
            if assign.subject_id in self.classroom_day_subjects[assign.classroom_id][day]:
                return False

        return True

    def solve(self):
        # Pre-checks
        teacher_periods = {}
        classroom_periods = {}
        for a in self.assignments:
            teacher_periods[a.teacher_id] = teacher_periods.get(a.teacher_id, 0) + a.periods_per_week
            classroom_periods[a.classroom_id] = classroom_periods.get(a.classroom_id, 0) + a.periods_per_week

        max_slots = self.days * self.periods_per_day
        for t_id, count in teacher_periods.items():
            if count > max_slots: return False
        for c_id, count in classroom_periods.items():
            if count > max_slots: return False

        self.schedule = []
        return self._backtrack(0)

    def _backtrack(self, assign_idx: int):
        if assign_idx == len(self.assignments):
            return True

        assign = self.assignments[assign_idx]
        return self._fill_assignment_periods(assign_idx, assign.periods_per_week, 0, 0)

    def _fill_assignment_periods(self, assign_idx: int, remaining: int, start_day: int, start_period: int):
        if remaining == 0:
            return self._backtrack(assign_idx + 1)

        assign = self.assignments[assign_idx]
        subject = self.subjects_data.get(assign.subject_id)
        is_separate = subject.separate if subject else False

        for day in range(start_day, self.days):
            p_start = start_period if day == start_day else 0
            for period in range(p_start, self.periods_per_day):
                # Try geminada (2 periods)
                if not is_separate and remaining >= 2 and period < self.periods_per_day - 1:
                    if self.is_valid(day, period, assign) and self.is_valid(day, period + 1, assign, allow_same_day_subject=True):
                        self._place(day, period, assign)
                        self._place(day, period + 1, assign)
                        if self._fill_assignment_periods(assign_idx, remaining - 2, day, period + 2):
                            return True
                        self._unplace(day, period + 1, assign)
                        self._unplace(day, period, assign)

                # Try single period
                if self.is_valid(day, period, assign):
                    self._place(day, period, assign)
                    next_day = day + 1 if is_separate else day
                    next_period = 0 if is_separate else period + 1

                    if self._fill_assignment_periods(assign_idx, remaining - 1, next_day, next_period):
                        return True
                    self._unplace(day, period, assign)

        return False

    def _place(self, day, period, assign):
        self.teacher_busy_map[day][period][assign.teacher_id] = True
        self.classroom_busy_map[day][period][assign.classroom_id] = True
        self.classroom_day_subjects[assign.classroom_id][day].add(assign.subject_id)
        self.schedule.append(ScheduleEntry(
            classroom_id=assign.classroom_id,
            day=day,
            period=period,
            subject_id=assign.subject_id,
            teacher_id=assign.teacher_id
        ))

    def _unplace(self, day, period, assign):
        for i in range(len(self.schedule) - 1, -1, -1):
            entry = self.schedule[i]
            if entry.day == day and entry.period == period and entry.classroom_id == assign.classroom_id:
                self.schedule.pop(i)
                break

        self.teacher_busy_map[day][period][assign.teacher_id] = False
        self.classroom_busy_map[day][period][assign.classroom_id] = False

        still_has = False
        for entry in self.schedule:
            if entry.day == day and entry.classroom_id == assign.classroom_id and entry.subject_id == assign.subject_id:
                still_has = True
                break
        if not still_has:
            self.classroom_day_subjects[assign.classroom_id][day].remove(assign.subject_id)
