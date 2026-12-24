# Quick Note App

## Project Description
Quick Note App is a simple web application that allows users to write and save notes. It stores notes permanently using an SQLite database.

## Technologies Used
- Python
- Flask
- HTML
- CSS
- JavaScript
- SQLite

## Features
- Write and save notes.
- View all saved notes.
- Notes remain saved after refreshing the page.
- Newest notes appear first.
- Prevents saving empty notes.
- Simple and user-friendly interface.

## Project Structure
```text
quick-note-app/
│
├── app.py
├── requirements.txt
├── README.md
└── templates/
    └── index.html
```

## How to Run
1. Install Python.
2. Install Flask using:
   `pip install Flask`
3. Run the application:
   `python app.py`
4. Open the browser and visit:
   `http://127.0.0.1:5000`

## Database
SQLite is used to store notes. The database is automatically created when the application starts.

## Conclusion
This project provides a simple way to create and store notes using Python Flask and SQLite.