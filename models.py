from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime, date
from typing import List, Optional
import uuid

class SkillLevel(Enum):
    FOUNDATION = "foundation"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"

class EnrollmentState(Enum):
    ENROLLED = "enrolled"
    ATTENDING = "attending"
    COMPLETED = "completed"
    DROPPED = "dropped"

@dataclass
class InstructorProfile:
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    full_name: str = ""
    expertise_area: str = "DevOps"
    hourly_rate: float = 75.0

@dataclass
class TrainingCourse:
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    code: str = "ACAD-101"
    title: str = "Full-Stack Web Development"
    level: SkillLevel = SkillLevel.FOUNDATION
    tuition_fee: float = 800.0
    classroom_capacity: int = 15
    prerequisite_course_ids: List[str] = field(default_factory=list)
    enrolled_student_ids: List[str] = field(default_factory=list)

@dataclass
class TraineeProfile:
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    full_name: str = ""
    email: str = ""
    completed_course_ids: List[str] = field(default_factory=list)

@dataclass
class TraineeEnrollment:
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    course_id: str = ""
    trainee_id: str = ""
    tuition_paid: float = 0.0
    attendance_rate: float = 0.0  # From 0.0 to 1.0
    final_exam_score: float = 0.0  # Out of 100
    state: EnrollmentState = EnrollmentState.ENROLLED
    certificate_issued: bool = False
