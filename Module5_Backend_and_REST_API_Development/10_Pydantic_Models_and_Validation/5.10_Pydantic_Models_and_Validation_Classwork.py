"""
Unit 5.10 — Pydantic Models and Data Validation
CLASSWORK (with solutions)
Upsynz · An initiative by Xoptooz · Module 5: Backend Development and REST API Development · Week 5

Learning objectives
  • Build models with Field constraints
  • Write custom field validators
  • Nest models and validate emails
  • Separate Create, Update and Out schemas

How to use this file
  1. Activate your virtual environment and install the packages:
       pip install "fastapi[standard]" email-validator
  •  Start the API:      python <this file>     then open http://127.0.0.1:8000/docs
  •  See every response:  python <this file> demo
  •  Read Part A, try Part B yourself before reading the solutions, then Part C.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field, field_validator

# ============================================================================
# PART A — GUIDED EXAMPLES
# ============================================================================

app = FastAPI(title="Pydantic Validation Demo")


# A1. Field constraints: lengths, number ranges, defaults, docs.
class CourseCreate(BaseModel):
    title: str = Field(min_length=3, max_length=80, examples=["SQL Basics"])
    level: str = Field(default="beginner", pattern="^(beginner|intermediate|advanced)$")
    price: float = Field(gt=0, description="Price in INR")
    weeks: int = Field(default=4, ge=1, le=52)
    description: str | None = None
    tags: list[str] = []


# A2. Separate schemas: Update (all optional) and Out (adds id).
class CourseUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=80)
    price: float | None = Field(default=None, gt=0)
    weeks: int | None = Field(default=None, ge=1, le=52)


class CourseOut(CourseCreate):
    id: int


DB: dict[int, CourseOut] = {}


@app.post("/courses", response_model=CourseOut, status_code=201)
def create_course(data: CourseCreate):
    course = CourseOut(id=len(DB) + 1, **data.model_dump())
    DB[course.id] = course
    return course


@app.patch("/courses/{course_id}", response_model=CourseOut)
def update_course(course_id: int, changes: CourseUpdate):
    if course_id not in DB:
        raise HTTPException(404, "Course not found")
    # exclude_unset=True -> only the fields the client actually sent
    DB[course_id] = DB[course_id].model_copy(update=changes.model_dump(exclude_unset=True))
    return DB[course_id]


# A3. Custom validators: clean and check values.
class StudentIn(BaseModel):
    name: str
    email: EmailStr
    mobile: str

    @field_validator("name")
    @classmethod
    def tidy_name(cls, v: str) -> str:
        return " ".join(v.split()).title()

    @field_validator("mobile")
    @classmethod
    def indian_mobile(cls, v: str) -> str:
        if not (len(v) == 10 and v.isdigit() and v[0] in "6789"):
            raise ValueError("must be a 10-digit Indian mobile number")
        return v


@app.post("/students", status_code=201)
def register(student: StudentIn):
    return student


# A4. Nested models: each level is validated.
class Mentor(BaseModel):
    name: str
    email: EmailStr


class Lesson(BaseModel):
    title: str
    minutes: int = Field(gt=0)


class CourseWithLessons(BaseModel):
    title: str
    mentor: Mentor
    lessons: list[Lesson] = []


@app.post("/course-plans")
def course_plan(plan: CourseWithLessons):
    return {"title": plan.title, "mentor": plan.mentor.name,
            "total_minutes": sum(l.minutes for l in plan.lessons)}


# ============================================================================
# PART B — PRACTICE EXERCISES (solutions)
# ============================================================================

# Exercise 1: A model_validator-free check: discount_price must be below price.
class Offer(BaseModel):
    price: float = Field(gt=0)
    discount_price: float = Field(gt=0)

    @field_validator("discount_price")
    @classmethod
    def below_price(cls, v, info):
        if "price" in info.data and v >= info.data["price"]:
            raise ValueError("discount_price must be lower than price")
        return v


@app.post("/offers")
def create_offer(offer: Offer):
    return {"saving": round(offer.price - offer.discount_price, 2)}


# Exercise 2: Validate a plain dictionary with model_validate (e.g. from a file).
@app.get("/validate-sample")
def validate_sample():
    raw = {"title": "Docker Basics", "price": "2499", "weeks": "6"}
    course = CourseCreate.model_validate(raw)       # strings converted to numbers
    return course.model_dump()

# ============================================================================
# PART C — QUICK CHECK (cover the answers, then check yourself)
# ============================================================================
# Q1. What does Field(gt=0) mean?
# Answer: The value must be greater than 0.
#
# Q2. How do you make a field optional?
# Answer: Give it a default, e.g. description: str | None = None.
#
# Q3. What does a field_validator return?
# Answer: The (possibly cleaned) value; it raises ValueError to reject it.
#
# Q4. Why use separate Create, Update and Out schemas?
# Answer: Inputs, partial updates and outputs need different required fields,
# and outputs must not leak secrets.
#
# Q5. What does model_dump(exclude_unset=True) give you?
# Answer: Only the fields the client actually sent — ideal for PATCH.
#
# ============================================================================
# SUMMARY
#   • BaseModel + type hints describe data.
#   • Field() adds constraints; validators add custom rules.
#   • Nested models validate nested JSON.
#   • Use Create / Update / Out schemas.
# ============================================================================

# ----------------------------------------------------------------------------
# DEMO — calls the endpoints above with FastAPI's TestClient (no server needed)
#   python <this file> demo
# ----------------------------------------------------------------------------
DEMO_CALLS = [
    ('POST', '/courses', {'json': {'title': 'Python for Automation', 'price': 3999, 'weeks': 8, 'tags': ['python']}}),
    ('POST', '/courses', {'json': {'title': 'Py', 'price': -5, 'level': 'expert'}}),
    ('PATCH', '/courses/1', {'json': {'price': 3499}}),
    ('POST', '/students', {'json': {'name': '  asha   devi ', 'email': 'asha@upsynz.com', 'mobile': '9876543210'}}),
    ('POST', '/students', {'json': {'name': 'Ravi', 'email': 'ravi-at-upsynz', 'mobile': '12345'}}),
    ('POST', '/course-plans', {'json': {'title': 'SQL', 'mentor': {'name': 'Asha', 'email': 'asha@upsynz.com'}, 'lessons': [{'title': 'SELECT', 'minutes': 30}, {'title': 'JOIN', 'minutes': 45}]}}),
    ('POST', '/course-plans', {'json': {'title': 'SQL', 'mentor': {'name': 'Asha', 'email': 'bad'}, 'lessons': [{'title': 'SELECT', 'minutes': 0}]}}),
    ('POST', '/offers', {'json': {'price': 2999, 'discount_price': 3500}}),
    ('POST', '/offers', {'json': {'price': 2999, 'discount_price': 2499}}),
    ('GET', '/validate-sample', {}),
]


def demo():
    from fastapi.testclient import TestClient
    pass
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
#       {"title":"Python for Automation","level":"beginner","price":3999.0,"weeks":8,"description":null,"tags":["python"],"id":1}
#   POST /courses  ->  422
#       {"detail":[{"type":"string_too_short","loc":["body","title"],"msg":"String should have at least 3 characters","input":"Py","ctx":{"min_length":3}},{"type":"string_pattern_mismatch","loc":["body","level"],"msg":"String should match pattern '^(beginner|intermediate|advanced)$'","input":"expert","ctx": ...
#   PATCH /courses/1  ->  200
#       {"title":"Python for Automation","level":"beginner","price":3499.0,"weeks":8,"description":null,"tags":["python"],"id":1}
#   POST /students  ->  201
#       {"name":"Asha Devi","email":"asha@upsynz.com","mobile":"9876543210"}
#   POST /students  ->  422
#       {"detail":[{"type":"value_error","loc":["body","email"],"msg":"value is not a valid email address: An email address must have an @-sign.","input":"ravi-at-upsynz","ctx":{"reason":"An email address must have an @-sign."}},{"type":"value_error","loc":["body","mobile"],"msg":"Value error, must be a 10- ...
#   POST /course-plans  ->  200
#       {"title":"SQL","mentor":"Asha","total_minutes":75}
#   POST /course-plans  ->  422
#       {"detail":[{"type":"value_error","loc":["body","mentor","email"],"msg":"value is not a valid email address: An email address must have an @-sign.","input":"bad","ctx":{"reason":"An email address must have an @-sign."}},{"type":"greater_than","loc":["body","lessons",0,"minutes"],"msg":"Input should b ...
#   POST /offers  ->  422
#       {"detail":[{"type":"value_error","loc":["body","discount_price"],"msg":"Value error, discount_price must be lower than price","input":3500,"ctx":{"error":{}}}]}
#   POST /offers  ->  200
#       {"saving":500.0}
#   GET /validate-sample  ->  200
#       {"title":"Docker Basics","level":"beginner","price":2499.0,"weeks":6,"description":null,"tags":[]}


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
