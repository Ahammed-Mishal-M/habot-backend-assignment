# Employee Management API (Habot Assignment)

A RESTful API built with **Django REST Framework** to manage employee records. This system allows authenticated users to create, read, update, and delete (CRUD) employee data with strict validation and security.

### 🚀 Live Demo
**Base URL:** [https://ahmeddev24.pythonanywhere.com/api/employees/](https://ahmeddev24.pythonanywhere.com/api/employees/)

---

## 🛠 Features
* **JWT Authentication:** Secure stateless authentication using SimpleJWT.
* **CRUD Operations:** Full Create, Read, Update, Delete functionality.
* **Data Validation:** Prevents duplicate emails and ensures required fields are present.
* **Filtering:** Filter employees by Department (e.g., `?department=Engineering`).
* **Pagination:** Responses are paginated (10 records per page) for scalability.
* **Security:** Only authenticated users can access modification endpoints.

## 💻 Tech Stack
* **Language:** Python 3.10
* **Framework:** Django 5.2 & Django REST Framework
* **Database:** SQLite (Production compatible for this scope)
* **Deployment:** PythonAnywhere

---

## 🧪 How to Test (Reviewer Instructions)

The API is deployed and live. You can test it using **Postman** or **cURL**.

### 1. Get Access (Login)
The API is secured. You must obtain a token first.
* **Endpoint:** `POST /api/token/`
* **Username:** `admin`
* **Password:** `admin123`

**Response:**
```json
{
    "access": "eyJhbGciOiJIUzI1NiIsInR...",
    "refresh": "eyJhbGciOiJIUzI1NiIsInR..."
}
