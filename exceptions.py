class AcademyException(Exception):
    """Base domain exception for training academy platform."""
    pass

class ValidationError(AcademyException):
    pass

class ClassroomCapacityError(AcademyException):
    pass

class PrerequisiteNotSatisfiedError(AcademyException):
    pass

class IneligibleForCertificateError(AcademyException):
    pass

class ScheduleCollisionError(AcademyException):
    pass
