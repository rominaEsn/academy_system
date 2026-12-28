import pytest

from exceptions import (
    ClassroomCapacityError,
    PrerequisiteNotSatisfiedError,
    IneligibleForCertificateError
)
from models import TraineeProfile
from services import TuitionFeeCalculator, AcademyEnrollmentManager


# 1. Parametric tuition discount tests
@pytest.mark.parametrize("base_fee,early_bird,alumni,expected_fee", [
    (1000.0, False, False, 1000.0),
    (1000.0, True, False, 850.0),
    (1000.0, False, True, 900.0),
    (1000.0, True, True, 750.0),
])
def test_tuition_discounts(
    base_fee, early_bird, alumni, expected_fee, python_course
):
    python_course.tuition_fee = base_fee

    tuition = TuitionFeeCalculator.compute_tuition(
        python_course, early_bird, alumni
    )

    assert tuition == expected_fee


# 2. Classroom capacity test
def test_classroom_capacity_limit_enforced(python_course):
    manager = AcademyEnrollmentManager()
    manager.register_course(python_course)

    trainees = [
        TraineeProfile(full_name="Trainee 1"),
        TraineeProfile(full_name="Trainee 2"),
        TraineeProfile(full_name="Trainee 3"),
    ]

    for trainee in trainees:
        manager.register_trainee(trainee)

    manager.enroll_trainee(
        python_course.id, trainees[0].id, 600.0
    )
    manager.enroll_trainee(
        python_course.id, trainees[1].id, 600.0
    )

    with pytest.raises(ClassroomCapacityError):
        manager.enroll_trainee(
            python_course.id, trainees[2].id, 600.0
        )


# 3. Prerequisite test
def test_prerequisite_blocks_enrollment(
    python_course, advanced_django_course, ambitious_trainee
):
    manager = AcademyEnrollmentManager()

    manager.register_course(python_course)
    manager.register_course(advanced_django_course)
    manager.register_trainee(ambitious_trainee)

    with pytest.raises(PrerequisiteNotSatisfiedError):
        manager.enroll_trainee(
            advanced_django_course.id,
            ambitious_trainee.id,
            1000.0
        )


# 4. Certificate eligibility tests
@pytest.mark.parametrize(
    "attendance,score,eligible",
    [
        (0.89, 80.0, False),  # Attendance below 90%
        (0.95, 74.0, False),  # Score below 75
        (0.85, 70.0, False),  # Both conditions fail
        (0.90, 75.0, True),   # Exact minimum requirements
    ]
)
def test_certificate_eligibility(
    python_course, ambitious_trainee, attendance, score, eligible
):
    manager = AcademyEnrollmentManager()

    manager.register_course(python_course)
    manager.register_trainee(ambitious_trainee)

    enrollment = manager.enroll_trainee(
        python_course.id, ambitious_trainee.id, 600.0
    )

    enrollment.attendance_rate = attendance
    enrollment.final_exam_score = score

    if eligible:
        manager.award_completion_certificate(enrollment.id)

        assert enrollment.certificate_issued is True
    else:
        with pytest.raises(IneligibleForCertificateError):
            manager.award_completion_certificate(enrollment.id)


# 5. Installment payment test (not implemented yet)
@pytest.mark.xfail(
    reason="Installment payment feature has not been implemented yet"
)
def test_installment_payment(python_course, ambitious_trainee):
    manager = AcademyEnrollmentManager()

    manager.register_course(python_course)
    manager.register_trainee(ambitious_trainee)

    enrollment = manager.enroll_trainee(
        python_course.id, ambitious_trainee.id, 600.0
    )

    # Expected future functionality
    result = manager.pay_installment(enrollment.id, 200.0)

    assert result is True
