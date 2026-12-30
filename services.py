from typing import Dict, List
from exceptions import (
    ValidationError, ClassroomCapacityError,
    PrerequisiteNotSatisfiedError, IneligibleForCertificateError
)
from models import (
    TrainingCourse, TraineeProfile, TraineeEnrollment, EnrollmentState
)


class TuitionFeeCalculator:
    EARLY_BIRD_DISCOUNT_PERCENT = 15.0
    ALUMNI_DISCOUNT_PERCENT = 10.0
    CORPORATE_DISCOUNT_PERCENT = 20.0
    
    @classmethod
    def compute_tuition(
        cls,
        course: TrainingCourse,
        is_early_bird: bool,
        is_alumni: bool,
        is_corporate: bool = False
    ) -> float:

        fee = course.tuition_fee
        discount_percent = 0.0
        if is_early_bird:
            discount_percent += cls.EARLY_BIRD_DISCOUNT_PERCENT
        if is_alumni:
            discount_percent += cls.ALUMNI_DISCOUNT_PERCENT
        if is_corporate:
            discount_percent += cls.CORPORATE_DISCOUNT_PERCENT
        discount_amount = fee * (discount_percent / 100.0)
        net_fee = fee - discount_amount

        return round(max(0.0, net_fee), 2)


class AcademyEnrollmentManager:
    MIN_ATTENDANCE_FOR_CERTIFICATE = 0.85  # 85%
    MIN_EXAM_SCORE_FOR_CERTIFICATE = 75.0  # 75/100

    def __init__(self):
        self.courses: Dict[str, TrainingCourse] = {}
        self.trainees: Dict[str, TraineeProfile] = {}
        self.enrollments: List[TraineeEnrollment] = []

    def register_course(self, course: TrainingCourse) -> None:
        self.courses[course.id] = course

    def register_trainee(self, trainee: TraineeProfile) -> None:
        self.trainees[trainee.id] = trainee

    def enroll_trainee(self, course_id: str, trainee_id: str, paid_fee: float) -> TraineeEnrollment:
        course = self.courses.get(course_id)
        trainee = self.trainees.get(trainee_id)
        if not course or not trainee:
            raise ValidationError("Course or trainee reference does not exist.")

        if len(course.enrolled_student_ids) >= course.classroom_capacity:
            raise ClassroomCapacityError(f"Course '{course.title}' has reached maximum classroom capacity.")

        # Prerequisite validation
        for prereq in course.prerequisite_course_ids:
            if prereq not in trainee.completed_course_ids:
                raise PrerequisiteNotSatisfiedError(f"Trainee has not satisfied required prerequisite: {prereq}.")

        course.enrolled_student_ids.append(trainee.id)
        enrollment = TraineeEnrollment(
            course_id=course.id,
            trainee_id=trainee.id,
            tuition_paid=paid_fee,
            state=EnrollmentState.ENROLLED
        )
        self.enrollments.append(enrollment)
        return enrollment

    def award_completion_certificate(self, enrollment_id: str) -> None:
        enrollment = next((e for e in self.enrollments if e.id == enrollment_id), None)
        if not enrollment:
            raise ValidationError("Enrollment record not found.")

        if enrollment.attendance_rate < self.MIN_ATTENDANCE_FOR_CERTIFICATE:
            raise IneligibleForCertificateError("Attendance percentage below required 80% benchmark.")

        if enrollment.final_exam_score < self.MIN_EXAM_SCORE_FOR_CERTIFICATE:
            raise IneligibleForCertificateError("Exam score below required 70 points pass threshold.")

        enrollment.certificate_issued = True
        enrollment.state = EnrollmentState.COMPLETED
        
        # Add to completed courses
        trainee = self.trainees[enrollment.trainee_id]
        if enrollment.course_id not in trainee.completed_course_ids:
            trainee.completed_course_ids.append(enrollment.course_id)

