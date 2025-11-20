from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional, List
from datetime import datetime

# Pydantic models for data validation
class StudentBase(BaseModel):
    name: str
    email: str
    grade: str

class StudentCreate(StudentBase):
    pass

class Student(StudentBase):
    id: int
    overall_score: float
    attendance: float
    
    model_config = ConfigDict(from_attributes=True)

class StaffBase(BaseModel):
    name: str
    email: str
    role: str
    department: str

class StaffCreate(StaffBase):
    pass

class Staff(StaffBase):
    id: int
    
    model_config = ConfigDict(from_attributes=True)

class StatsResponse(BaseModel):
    total_students: int
    total_staff: int
    attendance_rate: float
    academic_performance: float
    last_updated: str

class ProgressOverview(BaseModel):
    average_grade: float
    completion_rate: float
    top_performer: str
    improvement_rate: float

class ChartDataset(BaseModel):
    label: str
    data: List[float]
    backgroundColor: str
    borderColor: str
    borderWidth: int

class ChartResponse(BaseModel):
    labels: List[str]
    datasets: List[ChartDataset]

class SubjectProgress(BaseModel):
    name: str
    teacher: str
    average: float
    improvement: float

# Assessment Models
class AssessmentBase(BaseModel):
    student_id: int
    subject: str
    score: float
    completed: bool

class AssessmentCreate(AssessmentBase):
    pass

class Assessment(AssessmentBase):
    id: int
    
    model_config = ConfigDict(from_attributes=True)

class StudentProgress(BaseModel):
    id: int
    name: str
    grade: str
    baseline_score: float
    midline_score: float
    endline_score: float
    improvement: float

class AssessmentSummary(BaseModel):
    total_assessments: int
    completed_assessments: int
    average_score: float
    completion_rate: float

# Response models for API endpoints
class StudentListResponse(BaseModel):
    students: List[Student]

class StaffListResponse(BaseModel):
    staff: List[Staff]

class AssessmentResponse(BaseModel):
    baseline: List[Assessment]
    midline: List[Assessment]
    endline: List[Assessment]

class StudentProgressResponse(BaseModel):
    students: List[StudentProgress]

# Health check response
class HealthResponse(BaseModel):
    status: str
    timestamp: str
    students_count: int
    staff_count: int
    baseline_assessments: int
    midline_assessments: int
    endline_assessments: int

# Error response model
class ErrorResponse(BaseModel):
    detail: str

# Success response model
class SuccessResponse(BaseModel):
    message: str
    id: Optional[int] = None