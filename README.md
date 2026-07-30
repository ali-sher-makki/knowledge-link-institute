# Knowledge Link Institute

A Django-based educational platform that connects students and teachers — built with a clean navy & gold interface, role-based accounts, and searchable directories.

> ✅ **Status:** Live demo available — actively being expanded.
> 
> 🔗 **Live demo:** [alishermakki.pythonanywhere.com](https://alishermakki.pythonanywhere.com)

---

## Overview

Knowledge Link Institute is designed to bridge the gap between students and teachers by providing a simple, professional platform where:

- **Students** can create profiles, search for teachers, and connect based on subject and expertise.
- **Teachers** can showcase their profiles, subjects taught, and be discovered by students looking for guidance.
- **Admins** get real-time notifications when new users register on the platform.

---
## Screenshots
**Home Page**
<img width="1349" height="630" alt="Home" src="https://github.com/user-attachments/assets/b959b617-acf5-4bc5-87a0-2e40a3bc3dbf" />

**Student / Teacher Directory**
<img width="1360" height="628" alt="teacher-or-student directory" src="https://github.com/user-attachments/assets/dd21615a-1602-4b15-bb22-fc6c381472be" />

**Login Page**
<img width="1353" height="628" alt="login" src="https://github.com/user-attachments/assets/d11a4660-78b8-4a08-a0e2-ffea38a23492" />

**register Page (three types of registration Teacher, Student and Basic user)**
<img width="1347" height="630" alt="register" src="https://github.com/user-attachments/assets/efda27ad-bd95-4cdb-87ee-6511a2947312" />




## Features

- 🔐 **Custom User Roles** — separate `STUDENT` and `TEACHER` account types with role-specific profiles
- 👤 **Profile Management** — editable profiles with photo upload and cropping (via Cropper.js)
- 🔍 **Searchable Directory** — browse and search both student and teacher listings
- 📊 **Animated Stat Counters** — engaging homepage stats on load
- 🔔 **Web Push Notifications** — real-time admin alerts for new registrations (via VAPID + pywebpush + service workers)
- 🎨 **Custom Branding** — navy & gold theme with logo processing handled via PIL
- 📱 **Responsive Design** — built on Bootstrap 5 with a sticky navbar and clean auth pages

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Django (Python) |
| Frontend | Bootstrap 5, HTML, CSS, JavaScript |
| Image Handling | Pillow (PIL), Cropper.js |
| Notifications | Web Push API, pywebpush, VAPID |
| Database | SQLite (development) |
| Config | python-decouple (`.env`-based settings) |

---

## Getting Started

### Prerequisites
- Python 3.10+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/ali-sher-makki/knowledge-link-institute.git
cd knowledge-link-institute

# Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt
```

### Environment Setup

Create a `.env` file in the project root with the following:

```
SECRET_KEY=your-django-secret-key-here
DEBUG=True
```

Generate a secret key with:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### Run the project

```bash
python manage.py migrate
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

---


## Project Status
This project is under active development. Planned next steps include:
- Custom domain setup
- Expanded teacher/student matching features

---

## Author

**Ali Sher Makki**
BS Computer Science Graduate, The Islamia University of Bahawalpur
[GitHub Profile](https://github.com/ali-sher-makki)
