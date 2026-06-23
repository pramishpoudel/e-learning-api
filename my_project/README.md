# E-Learning Platform

A Django-based Learning Management System (LMS) that enables instructors to create and manage courses, and students to enroll and access educational content.

---

##  Features

- **User Management**: Support for Students, Instructors, and Admin roles with extended user profiles
- **Course Management**: Create courses with categories, pricing, and difficulty levels
- **Module Organization**: Structure courses into modules for better content organization
- **Lesson Content**: Rich lesson content with text and video support
- **Student Enrollment**: Students can enroll in courses with automatic enrollment tracking
- **RESTful API**: Complete REST API for all operations using Django REST Framework

---

##  Project Structure

```
my_project/
├── e_learning/              # Main Django project
│   ├── settings.py         # Project settings & configuration
│   ├── urls.py             # Main URL routing
│   └── wsgi.py             # WSGI configuration
├── course/                 # Course management app
│   ├── models.py           # Category, Course, Module models
│   ├── views.py            # Course viewsets
│   ├── serializers.py      # API serializers
│   └── urls.py             # Course routes
├── enrollments/            # Enrollment management app
│   ├── models.py           # Enrollment model
│   ├── views.py            # Enrollment viewsets
│   └── serializers.py      # Enrollment serializers
├── info/                   # User management app
│   ├── models.py           # UserInfo extended user model
│   ├── views.py            # User viewsets
│   └── serializers.py      # User serializers
├── lesson/                 # Lesson management app
│   ├── models.py           # Lesson model
│   ├── views.py            # Lesson viewsets
│   └── serializers.py      # Lesson serializers
└── tests/                  # Test suite
```

---

##  Core Models

### UserInfo
- Extended Django User model
- **Fields**: username, email, phone_number, address, role
- **Roles**: Student, Instructor, Admin
- **Features**: Unique phone number validation, role-based access control

### Category
- Course categories for organization
- **Fields**: category_id, category_name, category_slug

### Course
- Main course entity
- **Fields**: course_title, instructor_id (ForeignKey), category_id, course_price, course_level
- **Features**: Slug-based URLs, instructor assignment, pricing support

### Module
- Course modules/sections
- **Fields**: module_title, module_description, course_id (ForeignKey)

### Lesson
- Individual lesson content
- **Fields**: title, content, video_url, module_id (ForeignKey)
- **Features**: Rich text content, video embedding support

### Enrollment
- Student course enrollment records
- **Fields**: user_id (ForeignKey), course_id (ForeignKey), enrollment_date
- **Features**: Automatic timestamp tracking for enrollments

---

##  Tech Stack

- **Framework**: Django 6.0.6+
- **API**: Django REST Framework 3.17.1+
- **Database**: PostGresql (default)
- **Language**: Python 3.13+
- **Package Manager**: Poetry

---

##  Installation & Setup

### Prerequisites
- Python 3.13 or higher
- Poetry package manager

### Steps

1. **Navigate to project directory**
   ```bash
   cd my_project
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   poetry install
   ```

4. **Run migrations**
   ```bash
   python e_learning/manage.py migrate
   ```

5. **Create superuser (Admin)**
   ```bash
   python e_learning/manage.py createsuperuser
   ```

6. **Start development server**
   ```bash
   python e_learning/manage.py runserver
   ```

7. **Access the application**
   - Admin Panel: `http://localhost:8000/admin/`
   - API Root: `http://localhost:8000/api/`

---

## 🔗 API Endpoints

### User Management (`/api/users/`)
- `GET /api/users/` - List all users
- `POST /api/users/` - Create new user
- `GET /api/users/{id}/` - User details
- `PUT/PATCH /api/users/{id}/` - Update user

### Courses (`/api/courses/`)
- `GET /api/courses/` - List all courses
- `POST /api/courses/` - Create course
- `GET /api/courses/{id}/` - Course details
- `PUT/PATCH /api/courses/{id}/` - Update course
- `DELETE /api/courses/{id}/` - Delete course

### Categories (`/api/categories/`)
- `GET /api/categories/` - List all categories
- `POST /api/categories/` - Create category

### Modules (`/api/modules/`)
- `GET /api/modules/` - List all modules
- `POST /api/modules/` - Create module

### Lessons (`/api/lessons/`)
- `GET /api/lessons/` - List all lessons
- `POST /api/lessons/` - Create lesson

### Enrollments (`/api/enrollments/`)
- `GET /api/enrollments/` - List all enrollments
- `POST /api/enrollments/` - Enroll student in course
- `GET /api/enrollments/{id}/` - Enrollment details

---

## 📋 Usage Examples

### Create an Instructor Account
```json
{
  "username": "john_instructor",
  "email": "john@example.com",
  "password": "securepass123",
  "phone_number": "+1234567890",
  "role": "instructor"
}
```

### Create a Course
```json
{
  "course_title": "Python Basics",
  "course_slug": "python-basics",
  "instructor_id": 1,
  "category_id": 1,
  "course_price": "29.99",
  "course_level": "Beginner"
}
```

### Enroll a Student
```json
{
  "user_id": 2,
  "course_id": 1
}
```

---

##  User Roles & Permissions

| Role | Capabilities |
|------|-------------|
| **Student** | View courses, enroll, access lessons |
| **Instructor** | Create/edit courses, create modules & lessons |
| **Admin** | Full system access, user management |

---

## Notes

- All timestamps use Django's `auto_now_add=True` for automatic creation tracking
- Phone numbers are unique and required for non-admin users
- Courses are linked to instructors via ForeignKey relationship
- Slug fields enable SEO-friendly URLs

---------------

##  Author

**Pramish Poudel**  
Email: pramishpoudel502@gmail.com

-----------------
Installing Poetry:
step 1: past the following command in powershell
 (Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | python -

step 2:create the project
 poetry new my_project

step 3:creating virtual env
 poetry run python

 
