import pytest
from exceptions import ClassroomCapacityError, PrerequisiteNotSatisfiedError, IneligibleForCertificateError
from models import TraineeEnrollment, EnrollmentState
from services import TuitionFeeCalculator, AcademyEnrollmentManager

@pytest.mark.parametrize("base_fee,early_bird,alumni,expected_fee", [
    (1000.0, False, False, 1000.0), # No discount
    (1000.0, True, False, 850.0),   # 15% early-bird
    (1000.0, True, True, 750.0),    # 15% + 10% = 25% discount
])
def test_tuition_discounts(base_fee, early_bird, alumni, expected_fee, python_course):
    python_course.tuition_fee = base_fee
    tuition = TuitionFeeCalculator.compute_tuition(python_course, early_bird, alumni)
    assert tuition == expected_fee

def test_classroom_capacity_limit_enforced(python_course, ambitious_trainee):
    manager = AcademyEnrollmentManager()
    manager.register_course(python_course)
    manager.register_trainee(ambitious_trainee)

    manager.enroll_trainee(python_course.id, ambitious_trainee.id, 600.0)
    manager.enroll_trainee(python_course.id, ambitious_trainee.id, 600.0)

    # 3rd enrollment exceeds capacity of 2
    with pytest.raises(ClassroomCapacityError):
        manager.enroll_trainee(python_course.id, ambitious_trainee.id, 600.0)

def test_prerequisite_blocks_enrollment(python_course, advanced_django_course, ambitious_trainee):
    manager = AcademyEnrollmentManager()
    manager.register_course(python_course)
    manager.register_course(advanced_django_course)
    manager.register_trainee(ambitious_trainee)

    # Has not completed python_course
    with pytest.raises(PrerequisiteNotSatisfiedError):
        manager.enroll_trainee(advanced_django_course.id, ambitious_trainee.id, 1000.0)

def test_certificate_eligibility_success_and_failure(python_course, ambitious_trainee):
    manager = AcademyEnrollmentManager()
    manager.register_course(python_course)
    manager.register_trainee(ambitious_trainee)

    enrollment = manager.enroll_trainee(python_course.id, ambitious_trainee.id, 600.0)
    enrollment.attendance_rate = 0.85
    enrollment.final_exam_score = 65.0 # Fails score threshold of 70

    with pytest.raises(IneligibleForCertificateError):
        manager.award_completion_certificate(enrollment.id)

    enrollment.final_exam_score = 88.0 # Now qualifies
    manager.award_completion_certificate(enrollment.id)
    assert enrollment.certificate_issued is True
    assert python_course.id in ambitious_trainee.completed_course_ids
