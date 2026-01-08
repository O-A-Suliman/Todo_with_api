# 📝 Todo App with Django API

![Project Status](https://img.shields.io/badge/status-active-success)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![Django](https://img.shields.io/badge/Django-5.x-green)
![DRF](https://img.shields.io/badge/Django_REST_Framework-3.x-red)

A full-stack To-Do List application built with **Django** and **Django REST Framework (DRF)**. It features a RESTful API backend and a responsive frontend using HTML, CSS (Bootstrap), and pure JavaScript.

تطبيق قائمة مهام متكامل مبني باستخدام **Django** و **Django REST Framework**. يتميز بخلفية برمجية (Backend) توفر REST API وواجهة أمامية (Frontend) تفاعلية باستخدام JavaScript.

---

## ✨ Features | المميزات

* **Frontend:**
    * **Interactive UI:** A clean interface using Bootstrap with a gradient background.
    * **AJAX Requests:** Uses JavaScript `fetch` API to interact with the backend without reloading the page.
    * **CRUD Operations:** Create, Read, Update, and Delete tasks directly from the UI.
    * **Task Completion:** Click on a task title to strike it through (mark as completed).
    * **CSRF Protection:** Handles Django's CSRF tokens securely in JS requests.

* **Backend API:**
    * **List API:** Fetch all tasks ordered by newest first.
    * **Detail API:** View a specific task.
    * **Create API:** Add new tasks.
    * **Update API:** Edit task titles or completion status.
    * **Delete API:** Remove tasks.

---

## 🛠️ Tech Stack | التقنيات المستخدمة

* **Backend:** Python, Django, Django REST Framework.
* **Frontend:** HTML5, CSS3, Bootstrap 4, JavaScript (Vanilla).
* **Database:** SQLite (Default Django DB).

---

## 🚀 Getting Started | طريقة التشغيل

Follow these steps to run the project locally.

### Prerequisites | المتطلبات
* Python 3.x installed.

### Installation | التثبيت

1.  **Clone the repository | استنسخ المستودع**
    ```bash
    git clone [https://github.com/O-A-Suliman/Todo_with_api.git](https://github.com/O-A-Suliman/Todo_with_api.git)
    cd Todo_with_api
    ```

2.  **Create a Virtual Environment (Optional) | إنشاء بيئة وهمية**
    ```bash
    python -m venv venv
    # Windows:
    .\venv\Scripts\activate
    # Mac/Linux:
    source venv/bin/activate
    ```

3.  **Install Dependencies | تثبيت المكتبات**
    ```bash
    pip install django djangorestframework
    ```

4.  **Run Migrations | تهيئة قاعدة البيانات**
    ```bash
    python manage.py migrate
    ```

5.  **Run the Server | تشغيل السيرفر**
    ```bash
    python manage.py runserver
    ```

6.  **Open the App | فتح التطبيق**
    * Go to: `http://127.0.0.1:8000/` to see the Interface.
    * Go to: `http://127.0.0.1:8000/api/` to see the API Overview.

---

## 🔗 API Endpoints | روابط الـ API

Base URL: `/api/`

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/task-list/` | Get all tasks (JSON) |
| `GET` | `/task-detail/<id>/` | Get a specific task |
| `POST` | `/task-create/` | Create a new task |
| `PATCH` | `/task-update/<id>/` | Update task (Title or Completed status) |
| `DELETE` | `/task-delete/<id>/` | Delete a task |

---

## 📂 Project Structure | هيكلية المشروع

* `Todo_api/`: Main project configuration (settings, urls).
* `api/`: Django app handling the REST API (models, views, serializers).
* `frontend/`: Django app serving the HTML template and static assets.
* `db.sqlite3`: Database file.

---

## 👤 Author

**O-A-Suliman**
* Github: [@O-A-Suliman](https://github.com/O-A-Suliman)
