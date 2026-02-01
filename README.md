# School Timetable Management System

This system is designed to manage school schedules, similar to the "Urania" system. It allows for the management of teachers, subjects, classrooms, and assignments, and generates an optimized timetable based on specific constraints.

## Architecture

- **Backend**: FastAPI (Python)
- **Frontend**: Vanilla JavaScript / HTML / CSS
- **Algorithm**: Backtracking-based scheduler with support for hard and soft constraints.

## Project Structure

- `app/`: Contains the backend logic.
    - `main.py`: FastAPI endpoints.
    - `models.py`: Pydantic data models.
    - `scheduler.py`: Scheduling algorithm.
- `static/`: Contains the frontend files.
    - `index.html`: UI structure.
    - `script.js`: Frontend logic.
- `tests/`: Contains unit and integration tests.

## Constraints Handled

1. **Hard Overlap**: A teacher cannot be in two classrooms at the same time, and a classroom cannot have two subjects at the same time.
2. **Double Periods (Geminadas)**: If a subject has multiple periods for a classroom, the system attempts to schedule them consecutively.
3. **Subject Separation**: Certain subjects (e.g., Physical Education, English) are spread across different days to improve student focus.
4. **Teacher Qualification**: Only assigned teachers can teach specific subjects to specific classrooms.
