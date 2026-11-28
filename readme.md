# Online Examination System

## Project Description
The Online Examination System is a Python desktop application developed using Tkinter and MySQL. It allows students to register, attend timed multiple-choice examinations, and view their results. Administrators can manage examinations, questions, students, and results.

## Technologies Used
- Python
- Tkinter
- MySQL
- MySQL Connector
- SQL

## Features

### Student Module
- Student registration and login
- View available examinations
- Attend timed MCQ examinations
- View examination results
- View examination history

### Admin Module
- Admin login
- Add, edit, and delete examinations
- Add, edit, and delete questions
- View registered students
- Search students and examinations
- View examination results

## Database
The project uses MySQL with the following tables:
- students
- exams
- questions
- results

The database setup script is available in `online_exam.sql`.

## Installation and Setup

1. Clone the repository:
   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Open the project folder:
   ```bash
   cd Online_Exam_System
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create the MySQL database by executing `online_exam.sql` in MySQL Workbench.

5. Create a `.env` file and configure your database credentials.

6. Run the application:
   ```bash
   python main.py
   ```

## Project Type
Python Desktop Application

## Author
Jithina.K