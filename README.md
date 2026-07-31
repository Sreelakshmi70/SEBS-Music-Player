# SEBS-Music-Player

A web-based music player application built with Django, featuring playback controls, language-based song categorization, and a personalized favorites system.
# Overview

SEBS Music Player allows users to browse and listen to songs categorized by language, control playback with a music bar, and maintain a list of favorite tracks. Song management is handled exclusively through the admin panel to ensure content control.

# Features

- **Playback Controls** — Play, Pause, Next, Previous
- **Favorites** — Add and manage favorite songs
- **Language Categorization** — Songs organized under Hindi, English, Malayalam, and Tamil
- **User Authentication** — Secure login and logout
- **Admin-Controlled Uploads** — Only admin users can add new songs to the platform

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Backend   | Django (Python) |
| Frontend  | HTML, CSS, JavaScript |
| Database  | SQLite |

## Setup Instructions

1. **Clone the repository**
```bash
   git clone https://github.com/Sreelakshmi70/SEBS-Music-Player.git
   cd SEBS-Music-Player
```

2. **Create a virtual environment and install dependencies**
```bash
   python -m venv env
   source env/bin/activate
   pip install -r requirements.txt
```

3. **Run database migrations**
```bash
   python manage.py migrate
```

4. **Create an admin account** (required to add songs)
```bash
   python manage.py createsuperuser
```

5. **Start the development server**
```bash
   python manage.py runserver
```

## Note

The song library currently includes a small set of royalty-free tracks (sourced from Pixabay Music) added for demonstration purposes, in order to avoid copyright issues.

## Author

Developed by Sreelakshmi
