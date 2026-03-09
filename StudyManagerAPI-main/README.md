# StudyManager API

RESTful API for managing users, courses, and enrollments using **FastAPI + SQLAlchemy**, focusing on Clean Architecture, Clean Code, and consistent error handling.

## Folder Structure

```text
app/
├── controllers/
│   ├── course_controller.py
│   ├── enrollment_controller.py
│   └── user_controller.py
├── core/
│   ├── exceptions.py
│   └── responses.py
├── entities/
│   ├── course.py
│   ├── enrollment.py
│   └── user.py
├── infrastructure/
│   └── database.py
├── repositories/
│   ├── course_repository.py
│   ├── enrollment_repository.py
│   └── user_repository.py
├── schemas/
│   ├── course.py
│   ├── enrollment.py
│   └── user.py
├── usecases/
│   ├── course_usecase.py
│   ├── enrollment_usecase.py
│   └── user_usecase.py
└── main.py
```

The organization clearly separates responsibilities: `controllers` handle HTTP only, `usecases` concentrate business rules, `repositories` abstract data access, `entities` represent domain/models ORM, and `infrastructure` centralizes technical database and session configuration; this reduces coupling, facilitates testing and maintenance, and avoids business logic in interface layers.

### Clean Code

The project adopts method and variable names primarily in English, clear and meaningful, with `snake_case` pattern (underscores), to maintain readability and consistency between layers.

## How to Run

1. Create virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
uvicorn app.main:app --reload
```

4. Default: http://127.0.0.1:8000/

## Endpoints

### Users
- `POST /users`
- `GET /users`
- `GET /users/{id}`
- `PUT /users/{id}`
- `DELETE /users/{id}`

### Courses
- `POST /courses`
- `GET /courses`
- `GET /courses/{id}`
- `PUT /courses/{id}`
- `DELETE /courses/{id}`

### Enrollments
- `POST /enrollments`
- `GET /users/{id}/courses`

## Response Pattern

### Success

```json
{
  "success": true,
  "message": "User created successfully",
  "data": {
    "id": 1,
    "name": "Ana",
    "email": "ana@email.com",
    "created_at": "2026-03-09T12:00:00"
  }
}
```

### Error

```json
{
  "success": false,
  "message": "User not found",
  "data": null
}
```
