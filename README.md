# Knowledge Link Institute

A Django-based educational platform that connects students and teachers — built with a clean navy & gold interface, role-based accounts, and searchable directories.

> ⚠️ **Status:** In active development. Not yet publicly launched.

---

## Overview

Knowledge Link Institute is designed to bridge the gap between students and teachers by providing a simple, professional platform where:

- **Students** can create profiles, search for teachers, and connect based on subject and expertise.
- **Teachers** can showcase their profiles, subjects taught, and be discovered by students looking for guidance.
- **Admins** get real-time notifications when new users register on the platform.

---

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

This project is under active development as part of an ongoing build. Planned next steps include:
- Production deployment configuration
- Custom domain setup
- Expanded teacher/student matching features

---

## Author

**Ali Sher Makki**
BS Computer Science Graduate, The Islamia University of Bahawalpur
[GitHub Profile](https://github.com/ali-sher-makki)
