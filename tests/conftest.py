import pytest
from models import TrainingCourse, TraineeProfile, SkillLevel

@pytest.fixture
def python_course():
    return TrainingCourse(
        code="CS-101",
        title="Python Fundamentals",
        level=SkillLevel.FOUNDATION,
        tuition_fee=600.0,
        classroom_capacity=2
    )

@pytest.fixture
def advanced_django_course(python_course):
    return TrainingCourse(
        code="CS-201",
        title="Advanced Django Architecture",
        level=SkillLevel.ADVANCED,
        tuition_fee=1000.0,
        classroom_capacity=10,
        prerequisite_course_ids=[python_course.id]
    )

@pytest.fixture
def ambitious_trainee():
    return TraineeProfile(full_name="Fatemeh", email="fatemeh@example.com")
