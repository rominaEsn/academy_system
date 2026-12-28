# Training Academy & Vocational Course Management System

A standalone educational software platform for managing classroom capacities, prerequisite competencies, course tuition installment plans, and professional certificate validations.

## Architecture
* `models.py`: Instructors, courses, enrollments, and academic certificate records.
* `exceptions.py`: Prerequisite locks, capacity violations, and certificate ineligibility exceptions.
* `services.py`: Early-bird tuition calculator and trainee enrollment coordinator.
* `tests/`: Automated unit, boundary criteria, and parameterized test suite.

## Quick Start
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest
