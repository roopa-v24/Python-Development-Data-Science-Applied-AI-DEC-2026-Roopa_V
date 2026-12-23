"""
Unit 5.14 — SQLAlchemy ORM and Database Operations
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • Define SQLAlchemy models and Pydantic schemas
  • Create, read, update and delete with a Session
  • Filter and page with select()
  • Use relationships between tables

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]" sqlalchemy "psycopg[binary]" email-validator
  2. Create the PostgreSQL database 'upsynz_api' in pgAdmin, then set
     DATABASE_URL if your user/password differ from the default below.
     (Practising without PostgreSQL? set DATABASE_URL=sqlite:///./practice.db)
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

import os
from contextlib import asynccontextmanager
from datetime import datetime

from fastapi import Depends, FastAPI, HTTPException, Response
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from sqlalchemy import ForeignKey, String, create_engine, func, select
from sqlalchemy.orm import (DeclarativeBase, Mapped, Session, mapped_column, relationship,
                            sessionmaker)

# ============================================================================
# PART A — GUIDED EXAMPLES
# ============================================================================

# A1. Database setup (normally database.py)
DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql+psycopg://postgres:postgres@localhost:5432/upsynz_api")
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# A2. Models = database tables (normally models.py). Table names are prefixed
#     orm_ so they don't clash with the 5.13 'courses' table.
class Base(DeclarativeBase):
    pass


class Course(Base):
    __tablename__ = "orm_courses"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(80), unique=True)
    level: Mapped[str] = mapped_column(String(20), default="beginner")
    price: Mapped[float]
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    enrollments: Mapped[list["Enrollment"]] = relationship(back_populates="course", cascade="all, delete-orphan")


class Enrollment(Base):
    __tablename__ = "orm_enrollments"
    id: Mapped[int] = mapped_column(primary_key=True)
    student_email: Mapped[str] = mapped_column(String(120))
    course_id: Mapped[int] = mapped_column(ForeignKey("orm_courses.id"))
    course: Mapped["Course"] = relationship(back_populates="enrollments")


# A3. Schemas = API shapes (normally schemas.py).
class CourseCreate(BaseModel):
    title: str = Field(min_length=3, max_length=80)
    level: str = "beginner"
    price: float = Field(gt=0)


class CourseUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=80)
    level: str | None = None
    price: float | None = Field(default=None, gt=0)


class CourseOut(CourseCreate):
    model_config = ConfigDict(from_attributes=True)    # build from ORM objects
    id: int


class EnrollmentIn(BaseModel):
    student_email: EmailStr


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)                    # create tables if missing
    yield


app = FastAPI(title="Course API — SQLAlchemy ORM", lifespan=lifespan)


# A4. CRUD with the ORM
@app.post("/courses", response_model=CourseOut, status_code=201)
def create_course(data: CourseCreate, db: Session = Depends(get_db)):
    if db.scalar(select(Course).where(func.lower(Course.title) == data.title.lower())):
        raise HTTPException(409, "A course with this title already exists")
    course = Course(**data.model_dump())
    db.add(course)
    db.commit()
    db.refresh(course)
    return course


@app.get("/courses", response_model=list[CourseOut])
def list_courses(level: str | None = None, max_price: float | None = None,
                 skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    stmt = select(Course).order_by(Course.id)
    if level:
        stmt = stmt.where(Course.level == level)
    if max_price:
        stmt = stmt.where(Course.price <= max_price)
    return db.scalars(stmt.offset(skip).limit(limit)).all()


@app.get("/courses/{course_id}", response_model=CourseOut)
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = db.get(Course, course_id)
    if course is None:
        raise HTTPException(404, "Course not found")
    return course


@app.patch("/courses/{course_id}", response_model=CourseOut)
def update_course(course_id: int, changes: CourseUpdate, db: Session = Depends(get_db)):
    course = get_course(course_id, db)
    for field, value in changes.model_dump(exclude_unset=True).items():
        setattr(course, field, value)
    db.commit()
    db.refresh(course)
    return course


@app.delete("/courses/{course_id}", status_code=204)
def delete_course(course_id: int, db: Session = Depends(get_db)):
    db.delete(get_course(course_id, db))
    db.commit()
    return Response(status_code=204)


# A5. Relationships: enrollments belong to a course.
@app.post("/courses/{course_id}/enrollments", status_code=201)
def enroll(course_id: int, data: EnrollmentIn, db: Session = Depends(get_db)):
    course = get_course(course_id, db)
    if any(e.student_email == data.student_email for e in course.enrollments):
        raise HTTPException(409, "Already enrolled")
    course.enrollments.append(Enrollment(student_email=data.student_email))
    db.commit()
    return {"course": course.title, "student": data.student_email, "total_enrolled": len(course.enrollments)}


@app.get("/courses/{course_id}/students")
def course_students(course_id: int, db: Session = Depends(get_db)):
    return [e.student_email for e in get_course(course_id, db).enrollments]


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: GET /stats — number of courses and average price (SQL functions).
@app.get("/stats")
def stats(db: Session = Depends(get_db)):
    count, avg = db.execute(select(func.count(Course.id), func.avg(Course.price))).one()
    return {"courses": count, "average_price": round(float(avg or 0), 2)}


# Exercise 2: GET /popular — courses ordered by number of enrollments.
@app.get("/popular")
def popular(db: Session = Depends(get_db)):
    stmt = (select(Course.title, func.count(Enrollment.id).label("students"))
            .outerjoin(Enrollment).group_by(Course.id).order_by(func.count(Enrollment.id).desc(), Course.title))
    return [{"title": t, "students": n} for t, n in db.execute(stmt)]

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. What is the difference between a model and a schema here?
# Answer: The SQLAlchemy model maps a table; the Pydantic schema defines API
# input/output.
#
# Q2. What does from_attributes=True allow?
# Answer: Building a Pydantic schema directly from an ORM object, so routes
# can return models.
#
# Q3. Why call db.refresh(course) after commit?
# Answer: To load values generated by the database, such as id and created_at.
#
# Q4. How does PATCH update only some fields?
# Answer: Loop over model_dump(exclude_unset=True) and setattr each one, then
# commit.
#
# Q5. What does cascade='all, delete-orphan' do?
# Answer: Deleting a course also deletes its enrollments.
#
# ============================================================================
# SUMMARY
#   • Models map tables; schemas map JSON.
#   • add → commit → refresh to create; get / scalars(select()) to read.
#   • setattr + commit to update; delete + commit to remove.
#   • Relationships connect related rows; functions like count and avg summarise.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('POST', '/courses', {'json': {'title': 'Python Basics', 'price': 2999}}),
    ('POST', '/courses', {'json': {'title': 'SQL Basics', 'price': 1999}}),
    ('POST', '/courses', {'json': {'title': 'FastAPI Essentials', 'level': 'intermediate', 'price': 3499}}),
    ('POST', '/courses', {'json': {'title': 'sql basics', 'price': 500}}),
    ('GET', '/courses', {'params': {'level': 'beginner'}}),
    ('GET', '/courses', {'params': {'max_price': 3000, 'limit': 1}}),
    ('PATCH', '/courses/2', {'json': {'price': 2199}}),
    ('GET', '/courses/99', {}),
    ('POST', '/courses/3/enrollments', {'json': {'student_email': 'asha@upsynz.com'}}),
    ('POST', '/courses/3/enrollments', {'json': {'student_email': 'ravi@upsynz.com'}}),
    ('POST', '/courses/1/enrollments', {'json': {'student_email': 'asha@upsynz.com'}}),
    ('POST', '/courses/3/enrollments', {'json': {'student_email': 'asha@upsynz.com'}}),
    ('GET', '/courses/3/students', {}),
    ('GET', '/popular', {}),
    ('GET', '/stats', {}),
    ('DELETE', '/courses/3', {}),
    ('GET', '/popular', {}),
]


def demo():
    from fastapi.testclient import TestClient
    Base.metadata.drop_all(engine); Base.metadata.create_all(engine)
    token = None
    with TestClient(app, raise_server_exceptions=False) as client:
        for method, url, options in DEMO_CALLS:
            options = dict(options)
            if options.pop("auth", False) and token:
                options.setdefault("headers", {})["Authorization"] = f"Bearer {token}"
            response = client.request(method, url, **options)
            print(f"{method} {url}  ->  {response.status_code}")
            if response.content:
                text = response.text if len(response.text) <= 300 else response.text[:300] + " ..."
                print("    " + text)
            try:
                token = response.json().get("access_token", token)
            except Exception:
                pass


# Expected output of:  python <this file> demo
#   POST /courses  ->  201
#       {"title":"Python Basics","level":"beginner","price":2999.0,"id":1}
#   POST /courses  ->  201
#       {"title":"SQL Basics","level":"beginner","price":1999.0,"id":2}
#   POST /courses  ->  201
#       {"title":"FastAPI Essentials","level":"intermediate","price":3499.0,"id":3}
#   POST /courses  ->  409
#       {"detail":"A course with this title already exists"}
#   GET /courses  ->  200
#       [{"title":"Python Basics","level":"beginner","price":2999.0,"id":1},{"title":"SQL Basics","level":"beginner","price":1999.0,"id":2}]
#   GET /courses  ->  200
#       [{"title":"Python Basics","level":"beginner","price":2999.0,"id":1}]
#   PATCH /courses/2  ->  200
#       {"title":"SQL Basics","level":"beginner","price":2199.0,"id":2}
#   GET /courses/99  ->  404
#       {"detail":"Course not found"}
#   POST /courses/3/enrollments  ->  201
#       {"course":"FastAPI Essentials","student":"asha@upsynz.com","total_enrolled":1}
#   POST /courses/3/enrollments  ->  201
#       {"course":"FastAPI Essentials","student":"ravi@upsynz.com","total_enrolled":2}
#   POST /courses/1/enrollments  ->  201
#       {"course":"Python Basics","student":"asha@upsynz.com","total_enrolled":1}
#   POST /courses/3/enrollments  ->  409
#       {"detail":"Already enrolled"}
#   GET /courses/3/students  ->  200
#       ["asha@upsynz.com","ravi@upsynz.com"]
#   GET /popular  ->  200
#       [{"title":"FastAPI Essentials","students":2},{"title":"Python Basics","students":1},{"title":"SQL Basics","students":0}]
#   GET /stats  ->  200
#       {"courses":3,"average_price":2899.0}
#   DELETE /courses/3  ->  204
#   GET /popular  ->  200
#       [{"title":"Python Basics","students":1},{"title":"SQL Basics","students":0}]


if __name__ == "__main__":
    import sys
    modes = globals().get("MODES", {})
    if sys.argv[1:2] == ["demo"]:
        demo()
    elif sys.argv[1:2] and sys.argv[1] in modes:
        modes[sys.argv[1]]()
    else:
        import uvicorn
        print("API running — open http://127.0.0.1:8000/docs  (press Ctrl+C to stop)")
        uvicorn.run(app, host="127.0.0.1", port=8000)
