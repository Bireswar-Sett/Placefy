# Placefy

A web-based Placement Portal built using Flask that simulates a real-world placement management system for students, companies, and administrators.

---

## 🚀 Features

### 👨‍💼 Admin Module

* Dashboard with total counts of:

  * Companies
  * Students
  * Placement Drives
  * Applications
* Approve / Reject company registrations
* Approve / Reject job postings (drives)
* View and manage:

  * Students
  * Companies
  * Drives (Active, Expired, Cancelled)
  * Applications
* Search:

  * Students (by name)
  * Companies (by name)
* Blacklist users (students or companies)

---

### 🏢 Company Module

* Dashboard showing:

  * Active drives
  * Past drives
* Create placement drives
* View applications per drive
* Review student applications
* Accept / Reject applications

---

### 🎓 Student Module

* Register and login
* View available drives
* Apply to drives
* Track application status

---

## 🧱 Tech Stack

* **Backend:** Flask (Python)
* **Database:** SQLite
* **Frontend:** HTML, Bootstrap
* **Architecture:** Modular (Routes, Services, Queries)

---

## 🗂️ Project Structure

```
app/
│
├── db/
│   ├── connection.py
│   ├── schema.sql
│
├── modules/
│   ├── admin/
│   ├── auth/
│   ├── company/
│   ├── students/
│
├── templates/
├── static/
│
run.py
```

---

## 🗄️ Database Design

Key tables:

* `users` → common authentication & roles
* `students` → student details
* `company` → company info
* `jobPosting` → placement drives
* `applications` → student applications
* `placements` → final selected students (optional)

---

## ⚙️ Setup Instructions

1. Clone the repository:

```
git clone <repo-url>
cd <repo-folder>
```

2. Create virtual environment:

```
python -m venv venv
venv\Scripts\activate   # Windows
```

3. Install dependencies:

```
pip install flask
```

4. Initialize database:

```
python scripts/init_db.py
python scripts/seed_db.py
```

5. Run the application:

```
python run.py
```

6. Open in browser:

```
http://127.0.0.1:5000
```

---

## 🧠 Design Approach

* Separation of concerns:

  * Queries → database logic
  * Services → business logic
  * Routes → request handling
* Clean and minimal schema design
* Focus on functional MVP before optimization

---

## ⚡ Future Improvements

* Resume upload & parsing
* Advanced search filters
* Analytics dashboard
* Notifications system
* Role-based access enhancements

---

## 📌 Notes

* Designed as part of an academic project milestone
* Focused on functionality, clarity, and modular structure

---

## 🧑‍💻 Author

Bireswar Sett

---

## 🧨 Fun Fact

There *may or may not* be a hidden cat somewhere in the UI 👀
