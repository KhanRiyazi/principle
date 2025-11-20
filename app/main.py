from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import os
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any

app = FastAPI(title="EduAI Principal Dashboard", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure templates directory exists
current_dir = Path(__file__).parent
templates_dir = current_dir / "templates"
static_dir = current_dir / "static"

# Create directories if they don't exist
templates_dir.mkdir(exist_ok=True)
static_dir.mkdir(exist_ok=True)

# Setup templates
templates = Jinja2Templates(directory=str(templates_dir))

# Mount static files
app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

class Database:
    def __init__(self):
        self.students: List[Dict[str, Any]] = []
        self.staff: List[Dict[str, Any]] = []
        self.baseline_assessments: List[Dict[str, Any]] = []
        self.midline_assessments: List[Dict[str, Any]] = []
        self.endline_assessments: List[Dict[str, Any]] = []
        self._initialize_data()
    
    def _initialize_data(self):
        """Initialize with sample data"""
        print("Initializing database...")
        # Clear any existing data
        self.students.clear()
        self.staff.clear()
        self.baseline_assessments.clear()
        self.midline_assessments.clear()
        self.endline_assessments.clear()
        
        # Initialize students
        students_data = [
            {"id": 1, "name": "John Smith", "grade": "10", "email": "john@school.edu", "overall_score": 85.5, "attendance": 92.0},
            {"id": 2, "name": "Emma Wilson", "grade": "11", "email": "emma@school.edu", "overall_score": 92.3, "attendance": 95.5},
            {"id": 3, "name": "Michael Brown", "grade": "10", "email": "michael@school.edu", "overall_score": 78.2, "attendance": 88.0},
            {"id": 4, "name": "Sophia Garcia", "grade": "11", "email": "sophia@school.edu", "overall_score": 88.7, "attendance": 94.5},
        ]
        self.students.extend(students_data)
        
        # Initialize staff
        staff_data = [
            {"id": 1, "name": "Dr. Sarah Johnson", "role": "Math Teacher", "department": "Mathematics", "email": "sarah@school.edu"},
            {"id": 2, "name": "Mr. David Chen", "role": "Science Teacher", "department": "Science", "email": "david@school.edu"},
            {"id": 3, "name": "Mrs. Lisa Wong", "role": "English Teacher", "department": "English", "email": "lisa@school.edu"},
        ]
        self.staff.extend(staff_data)
        
        # Initialize assessments
        baseline_data = [
            {"id": 1, "student_id": 1, "subject": "Mathematics", "score": 72.0, "completed": True},
            {"id": 2, "student_id": 1, "subject": "Science", "score": 68.5, "completed": True},
            {"id": 3, "student_id": 2, "subject": "Mathematics", "score": 85.0, "completed": True},
            {"id": 4, "student_id": 2, "subject": "Science", "score": 79.0, "completed": True},
            {"id": 5, "student_id": 3, "subject": "Mathematics", "score": 65.0, "completed": True},
            {"id": 6, "student_id": 3, "subject": "Science", "score": 71.0, "completed": True},
            {"id": 7, "student_id": 4, "subject": "Mathematics", "score": 80.0, "completed": True},
            {"id": 8, "student_id": 4, "subject": "Science", "score": 76.0, "completed": True},
        ]
        self.baseline_assessments.extend(baseline_data)
        
        midline_data = [
            {"id": 1, "student_id": 1, "subject": "Mathematics", "score": 78.0, "completed": True},
            {"id": 2, "student_id": 1, "subject": "Science", "score": 72.0, "completed": True},
            {"id": 3, "student_id": 2, "subject": "Mathematics", "score": 88.0, "completed": True},
            {"id": 4, "student_id": 2, "subject": "Science", "score": 82.0, "completed": True},
            {"id": 5, "student_id": 3, "subject": "Mathematics", "score": 70.0, "completed": True},
            {"id": 6, "student_id": 3, "subject": "Science", "score": 75.0, "completed": True},
            {"id": 7, "student_id": 4, "subject": "Mathematics", "score": 84.0, "completed": True},
            {"id": 8, "student_id": 4, "subject": "Science", "score": 80.0, "completed": True},
        ]
        self.midline_assessments.extend(midline_data)
        
        endline_data = [
            {"id": 1, "student_id": 1, "subject": "Mathematics", "score": 85.5, "completed": True},
            {"id": 2, "student_id": 1, "subject": "Science", "score": 79.0, "completed": True},
            {"id": 3, "student_id": 2, "subject": "Mathematics", "score": 92.3, "completed": True},
            {"id": 4, "student_id": 2, "subject": "Science", "score": 87.0, "completed": True},
            {"id": 5, "student_id": 3, "subject": "Mathematics", "score": 78.2, "completed": True},
            {"id": 6, "student_id": 3, "subject": "Science", "score": 82.0, "completed": True},
            {"id": 7, "student_id": 4, "subject": "Mathematics", "score": 88.7, "completed": True},
            {"id": 8, "student_id": 4, "subject": "Science", "score": 85.0, "completed": True},
        ]
        self.endline_assessments.extend(endline_data)
        print(f"Database initialized with {len(self.students)} students, {len(self.staff)} staff")
    
    def get_next_student_id(self) -> int:
        """Get next available student ID"""
        if not self.students:
            return 1
        return max(student['id'] for student in self.students) + 1
    
    def get_next_staff_id(self) -> int:
        """Get next available staff ID"""
        if not self.staff:
            return 1
        return max(staff['id'] for staff in self.staff) + 1
    
    def student_exists(self, student_id: int) -> bool:
        """Check if student exists"""
        return any(student['id'] == student_id for student in self.students)
    
    def staff_exists(self, staff_id: int) -> bool:
        """Check if staff exists"""
        return any(staff['id'] == staff_id for staff in self.staff)

# Initialize database
db = Database()

@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    print("FastAPI application starting up...")
    print(f"Database status: {len(db.students)} students, {len(db.staff)} staff")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(
        "index.html", 
        {
            "request": request, 
            "db_type": "In-Memory Sample Data"
        }
    )

# API endpoints
@app.get("/api/stats")
async def get_stats():
    total_students = len(db.students)
    total_staff = len(db.staff)
    
    if total_students > 0:
        avg_attendance = sum(student['attendance'] for student in db.students) / total_students
        avg_performance = sum(student['overall_score'] for student in db.students) / total_students
    else:
        avg_attendance = 0
        avg_performance = 0
    
    return {
        "total_students": total_students,
        "total_staff": total_staff,
        "attendance_rate": round(avg_attendance, 1),
        "academic_performance": round(avg_performance, 1),
        "last_updated": datetime.now().isoformat()
    }

@app.get("/api/students")
async def get_students():
    return db.students

@app.get("/api/students/with-progress")
async def get_students_with_progress():
    return db.students

@app.get("/api/staff")
async def get_staff():
    return db.staff

@app.get("/api/progress/overview")
async def get_progress_overview():
    if not db.students:
        return {
            "average_grade": 0.0,
            "completion_rate": 0.0,
            "top_performer": "No data",
            "improvement_rate": 0.0
        }
    
    avg_grade = sum(student['overall_score'] for student in db.students) / len(db.students)
    avg_attendance = sum(student['attendance'] for student in db.students) / len(db.students)
    top_student = max(db.students, key=lambda x: x['overall_score'])
    
    return {
        "average_grade": round(avg_grade, 1),
        "completion_rate": round(avg_attendance, 1),
        "top_performer": top_student['name'],
        "improvement_rate": 5.7
    }

@app.get("/api/progress/chart")
async def get_progress_chart():
    return {
        "labels": ["Math", "Science", "English", "History", "Art", "Physics"],
        "datasets": [{
            "label": "Average Scores",
            "data": [85.2, 78.5, 92.1, 81.3, 76.8, 88.4],
            "backgroundColor": "rgba(99, 102, 241, 0.8)",
            "borderColor": "rgba(99, 102, 241, 1)",
            "borderWidth": 2
        }]
    }

@app.get("/api/progress/subjects")
async def get_progress_subjects():
    return [
        {"name": "Mathematics", "teacher": "Dr. Sarah Johnson", "average": 85.2, "improvement": 3.2},
        {"name": "Science", "teacher": "Mr. David Chen", "average": 78.5, "improvement": -1.2},
        {"name": "English", "teacher": "Mrs. Lisa Wong", "average": 92.1, "improvement": 5.7},
        {"name": "History", "teacher": "Mr. Robert Kim", "average": 81.3, "improvement": 2.1},
        {"name": "Art", "teacher": "Ms. Maria Rodriguez", "average": 76.8, "improvement": 4.5},
    ]

# ASSESSMENT ENDPOINTS
@app.get("/api/assessments/baseline")
async def get_baseline_assessments():
    return db.baseline_assessments

@app.get("/api/assessments/midline")
async def get_midline_assessments():
    return db.midline_assessments

@app.get("/api/assessments/endline")
async def get_endline_assessments():
    return db.endline_assessments

@app.get("/api/assessments/student-progress")
async def get_student_progress():
    student_progress = []
    
    for student in db.students:
        # Calculate average scores for each assessment type
        baseline_scores = [a['score'] for a in db.baseline_assessments if a['student_id'] == student['id']]
        midline_scores = [a['score'] for a in db.midline_assessments if a['student_id'] == student['id']]
        endline_scores = [a['score'] for a in db.endline_assessments if a['student_id'] == student['id']]
        
        baseline_avg = sum(baseline_scores) / len(baseline_scores) if baseline_scores else 0
        midline_avg = sum(midline_scores) / len(midline_scores) if midline_scores else 0
        endline_avg = sum(endline_scores) / len(endline_scores) if endline_scores else 0
        
        student_progress.append({
            "id": student['id'],
            "name": student['name'],
            "grade": student['grade'],
            "baseline_score": round(baseline_avg, 1),
            "midline_score": round(midline_avg, 1),
            "endline_score": round(endline_avg, 1),
            "improvement": round(endline_avg - baseline_avg, 1)
        })
    
    return student_progress

@app.post("/api/student")
async def create_student(
    name: str = Form(...),
    email: str = Form(...),
    grade: str = Form(...)
):
    try:
        new_id = db.get_next_student_id()
        new_student = {
            "id": new_id,
            "name": name,
            "email": email,
            "grade": grade,
            "overall_score": 75.0,  # Default score
            "attendance": 90.0      # Default attendance
        }
        db.students.append(new_student)
        return new_student
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error creating student: {str(e)}")

@app.post("/api/staff")
async def create_staff(
    name: str = Form(...),
    email: str = Form(...),
    role: str = Form(...),
    department: str = Form(...)
):
    try:
        new_id = db.get_next_staff_id()
        new_staff = {
            "id": new_id,
            "name": name,
            "email": email,
            "role": role,
            "department": department
        }
        db.staff.append(new_staff)
        return new_staff
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error creating staff: {str(e)}")

@app.delete("/api/students/{student_id}")
async def delete_student(student_id: int):
    try:
        if not db.student_exists(student_id):
            raise HTTPException(status_code=404, detail=f"Student {student_id} not found")
        
        # Remove student
        db.students = [s for s in db.students if s["id"] != student_id]
        
        # Remove associated assessments
        db.baseline_assessments = [a for a in db.baseline_assessments if a["student_id"] != student_id]
        db.midline_assessments = [a for a in db.midline_assessments if a["student_id"] != student_id]
        db.endline_assessments = [a for a in db.endline_assessments if a["student_id"] != student_id]
            
        return {"message": f"Student {student_id} deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error deleting student: {str(e)}")

@app.delete("/api/staff/{staff_id}")
async def delete_staff(staff_id: int):
    try:
        if not db.staff_exists(staff_id):
            raise HTTPException(status_code=404, detail=f"Staff {staff_id} not found")
        
        db.staff = [s for s in db.staff if s["id"] != staff_id]
        return {"message": f"Staff {staff_id} deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error deleting staff: {str(e)}")

@app.post("/api/reset")
async def reset_database():
    """Reset database to initial state"""
    try:
        db._initialize_data()
        return {"message": "Database reset successfully"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error resetting database: {str(e)}")

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "students_count": len(db.students),
        "staff_count": len(db.staff),
        "baseline_assessments": len(db.baseline_assessments),
        "midline_assessments": len(db.midline_assessments),
        "endline_assessments": len(db.endline_assessments)
    }

# Error handlers
@app.exception_handler(404)
async def not_found_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=404,
        content={"detail": "Resource not found"}
    )

@app.exception_handler(500)
async def internal_error_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )

# This allows running the app directly with python app/main.py
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)