import tkinter as tk
from tkinter import messagebox
import time
from database import get_connection


def register_student(name, email, password):
    if name == "":
        return False, "Name cannot be empty."

    if email == "":
        return False, "Email cannot be empty."

    if "@" not in email or "." not in email:
        return False, "Please enter a valid email."

    if password == "":
        return False, "Password cannot be empty."

    if len(password) < 5:
        return False, "Password must contain at least 5 characters."

    connect = None
    cursor = None

    try:
        connect = get_connection()
        cursor = connect.cursor()

        query = """
        SELECT student_id
        FROM students
        WHERE email = %s
        """

        cursor.execute(query, (email,))
        student = cursor.fetchone()

        if student:
            return False, "Email already registered."

        query = """
        INSERT INTO students(name, email, password)
        VALUES (%s, %s, %s)
        """

        cursor.execute(query, (name, email, password))
        connect.commit()

        return True, "Registration successful."

    except Exception as e:
        return False, "Database error: " + str(e)

    finally:
        if cursor:
            cursor.close()

        if connect:
            connect.close()


def student_login(email, password):
    if email == "":
        messagebox.showerror(
            "Login Error",
            "Email cannot be empty."
        )
        return None

    if password == "":
        messagebox.showerror(
            "Login Error",
            "Password cannot be empty."
        )
        return None

    connect = None
    cursor = None

    try:
        connect = get_connection()
        cursor = connect.cursor()

        query = """
        SELECT *
        FROM students
        WHERE email = %s AND password = %s
        """

        cursor.execute(query, (email, password))
        student = cursor.fetchone()

        if student:
            return student

        messagebox.showerror(
            "Login Error",
            "Invalid email or password."
        )

        return None

    except Exception as e:
        messagebox.showerror(
            "Database Error",
            str(e)
        )
        return None

    finally:
        if cursor:
            cursor.close()

        if connect:
            connect.close()


def admin_login(username, password):
    if username == "":
        messagebox.showerror(
            "Login Error",
            "Username cannot be empty."
        )
        return False

    if password == "":
        messagebox.showerror(
            "Login Error",
            "Password cannot be empty."
        )
        return False

    if username == "admin" and password == "admin123":
        return True

    messagebox.showerror(
        "Login Error",
        "Invalid admin username or password."
    )

    return False


def open_student_registration():
    window = tk.Toplevel(root)
    window.title("Student Registration")
    window.geometry("450x500")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Student Registration",
        font=("Arial", 22, "bold")
    ).pack(pady=30)

    tk.Label(
        window,
        text="Name",
        font=("Arial", 12)
    ).pack()

    name_entry = tk.Entry(
        window,
        width=35,
        font=("Arial", 12)
    )
    name_entry.pack(pady=8)

    tk.Label(
        window,
        text="Email",
        font=("Arial", 12)
    ).pack()

    email_entry = tk.Entry(
        window,
        width=35,
        font=("Arial", 12)
    )
    email_entry.pack(pady=8)

    tk.Label(
        window,
        text="Password",
        font=("Arial", 12)
    ).pack()

    password_entry = tk.Entry(
        window,
        width=35,
        font=("Arial", 12),
        show="*"
    )
    password_entry.pack(pady=8)

    def register():
        name = name_entry.get().strip()
        email = email_entry.get().strip()
        password = password_entry.get()

        success, message = register_student(
            name,
            email,
            password
        )

        if success:
            messagebox.showinfo(
                "Registration",
                message
            )
            window.destroy()
        else:
            messagebox.showerror(
                "Registration Error",
                message
            )

    tk.Button(
        window,
        text="Register",
        width=20,
        font=("Arial", 12, "bold"),
        command=register
    ).pack(pady=30)


def open_student_login():
    window = tk.Toplevel(root)
    window.title("Student Login")
    window.geometry("450x400")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Student Login",
        font=("Arial", 22, "bold")
    ).pack(pady=30)

    tk.Label(
        window,
        text="Email",
        font=("Arial", 12)
    ).pack()

    email_entry = tk.Entry(
        window,
        width=35,
        font=("Arial", 12)
    )
    email_entry.pack(pady=8)

    tk.Label(
        window,
        text="Password",
        font=("Arial", 12)
    ).pack()

    password_entry = tk.Entry(
        window,
        width=35,
        font=("Arial", 12),
        show="*"
    )
    password_entry.pack(pady=8)

    def login():
        email = email_entry.get().strip()
        password = password_entry.get()

        student = student_login(
            email,
            password
        )

        if student:
            window.destroy()
            open_student_dashboard(
                student[0],
                student[1]
            )

    tk.Button(
        window,
        text="Login",
        width=20,
        font=("Arial", 12, "bold"),
        command=login
    ).pack(pady=30)


def open_admin_login():
    window = tk.Toplevel(root)
    window.title("Admin Login")
    window.geometry("450x400")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Admin Login",
        font=("Arial", 22, "bold")
    ).pack(pady=30)

    tk.Label(
        window,
        text="Username",
        font=("Arial", 12)
    ).pack()

    username_entry = tk.Entry(
        window,
        width=35,
        font=("Arial", 12)
    )
    username_entry.pack(pady=8)

    tk.Label(
        window,
        text="Password",
        font=("Arial", 12)
    ).pack()

    password_entry = tk.Entry(
        window,
        width=35,
        font=("Arial", 12),
        show="*"
    )
    password_entry.pack(pady=8)

    def login():
        username = username_entry.get().strip()
        password = password_entry.get()

        if admin_login(username, password):
            window.destroy()
            open_admin_dashboard()

    tk.Button(
        window,
        text="Login",
        width=20,
        font=("Arial", 12, "bold"),
        command=login
    ).pack(pady=30)


def view_exams_gui():
    window = tk.Toplevel(root)
    window.title("Available Exams")
    window.geometry("600x500")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Available Exams",
        font=("Arial", 22, "bold")
    ).pack(pady=20)

    connect = None
    cursor = None

    try:
        connect = get_connection()
        cursor = connect.cursor()

        query = """
        SELECT exam_id, exam_name, duration
        FROM exams
        ORDER BY exam_id
        """

        cursor.execute(query)
        exams = cursor.fetchall()

        if not exams:
            tk.Label(
                window,
                text="No exams available.",
                font=("Arial", 13)
            ).pack(pady=20)
            return

        for exam in exams:
            text = (
                f"Exam ID: {exam[0]}\n"
                f"Exam: {exam[1]}\n"
                f"Duration: {exam[2]} minutes"
            )

            tk.Label(
                window,
                text=text,
                font=("Arial", 12),
                justify="left",
                relief="solid",
                padx=20,
                pady=10
            ).pack(
                fill="x",
                padx=30,
                pady=8
            )

    except Exception as e:
        messagebox.showerror(
            "Database Error",
            str(e)
        )

    finally:
        if cursor:
            cursor.close()

        if connect:
            connect.close()


def view_results_gui(student_id):
    window = tk.Toplevel(root)
    window.title("My Results")
    window.geometry("600x500")
    window.resizable(False, False)

    tk.Label(
        window,
        text="My Results",
        font=("Arial", 22, "bold")
    ).pack(pady=20)

    connect = None
    cursor = None

    try:
        connect = get_connection()
        cursor = connect.cursor()

        query = """
        SELECT exams.exam_name,
               results.score,
               results.percentage
        FROM results
        JOIN exams
        ON results.exam_id = exams.exam_id
        WHERE results.student_id = %s
        ORDER BY results.exam_date DESC
        """

        cursor.execute(
            query,
            (student_id,)
        )

        results = cursor.fetchall()

        if not results:
            tk.Label(
                window,
                text="No results found.",
                font=("Arial", 13)
            ).pack(pady=30)
            return

        for result in results:
            text = (
                f"Exam: {result[0]}\n"
                f"Score: {result[1]}\n"
                f"Percentage: {result[2]}%"
            )

            tk.Label(
                window,
                text=text,
                font=("Arial", 12),
                justify="left",
                relief="solid",
                padx=20,
                pady=10
            ).pack(
                fill="x",
                padx=30,
                pady=8
            )

    except Exception as e:
        messagebox.showerror(
            "Database Error",
            str(e)
        )

    finally:
        if cursor:
            cursor.close()

        if connect:
            connect.close()


def exam_history_gui(student_id):
    window = tk.Toplevel(root)
    window.title("Exam History")
    window.geometry("650x550")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Exam History",
        font=("Arial", 22, "bold")
    ).pack(pady=20)

    connect = None
    cursor = None

    try:
        connect = get_connection()
        cursor = connect.cursor()

        query = """
        SELECT exams.exam_name,
               results.score,
               results.percentage,
               results.exam_date
        FROM results
        JOIN exams
        ON results.exam_id = exams.exam_id
        WHERE results.student_id = %s
        ORDER BY results.exam_date DESC
        """

        cursor.execute(
            query,
            (student_id,)
        )

        history = cursor.fetchall()

        if not history:
            tk.Label(
                window,
                text="No exam history found.",
                font=("Arial", 13)
            ).pack(pady=30)
            return

        for result in history:
            text = (
                f"Exam: {result[0]}\n"
                f"Score: {result[1]}\n"
                f"Percentage: {result[2]}%\n"
                f"Date: {result[3]}"
            )

            tk.Label(
                window,
                text=text,
                font=("Arial", 12),
                justify="left",
                relief="solid",
                padx=20,
                pady=10
            ).pack(
                fill="x",
                padx=30,
                pady=8
            )

    except Exception as e:
        messagebox.showerror(
            "Database Error",
            str(e)
        )

    finally:
        if cursor:
            cursor.close()

        if connect:
            connect.close()


def take_exam_gui(student_id):
    window = tk.Toplevel(root)
    window.title("Take Exam")
    window.geometry("400x250")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Enter Exam ID",
        font=("Arial", 18, "bold")
    ).pack(pady=30)

    exam_entry = tk.Entry(
        window,
        width=20,
        font=("Arial", 14)
    )
    exam_entry.pack()

    def start_exam():
        try:
            exam_id = int(exam_entry.get())
        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter a valid Exam ID."
            )
            return

        window.destroy()

        start_tkinter_exam(
            student_id,
            exam_id
        )

    tk.Button(
        window,
        text="Start Exam",
        width=20,
        font=("Arial", 12, "bold"),
        command=start_exam
    ).pack(pady=30)


def start_tkinter_exam(student_id, exam_id):
    connect = None
    cursor = None

    try:
        connect = get_connection()
        cursor = connect.cursor()

        query = """
        SELECT result_id
        FROM results
        WHERE student_id = %s
        AND exam_id = %s
        """

        cursor.execute(
            query,
            (student_id, exam_id)
        )

        previous_result = cursor.fetchone()

        if previous_result:
            messagebox.showinfo(
                "Exam",
                "You have already attempted this exam."
            )
            return

        query = """
        SELECT exam_name, duration
        FROM exams
        WHERE exam_id = %s
        """

        cursor.execute(
            query,
            (exam_id,)
        )

        exam = cursor.fetchone()

        if not exam:
            messagebox.showerror(
                "Error",
                "Invalid Exam ID."
            )
            return

        query = """
        SELECT question_id,
               question,
               option_a,
               option_b,
               option_c,
               option_d,
               correct_answer
        FROM questions
        WHERE exam_id = %s
        ORDER BY question_id
        """

        cursor.execute(
            query,
            (exam_id,)
        )

        questions = cursor.fetchall()

    except Exception as e:
        messagebox.showerror(
            "Database Error",
            str(e)
        )
        return

    finally:
        if cursor:
            cursor.close()

        if connect:
            connect.close()

    if not questions:
        messagebox.showinfo(
            "Exam",
            "No questions available."
        )
        return

    exam_window = tk.Toplevel(root)
    exam_window.title(exam[0])
    exam_window.geometry("750x650")
    exam_window.resizable(False, False)

    current_question = 0
    score = 0
    exam_submitted = False

    duration = int(exam[1]) * 60
    start_time = time.time()

    timer_label = tk.Label(
        exam_window,
        text="Time Left: 00:00",
        font=("Arial", 16, "bold")
    )

    timer_label.pack(pady=10)

    question_label = tk.Label(
        exam_window,
        text="",
        font=("Arial", 16, "bold"),
        wraplength=650,
        justify="left"
    )

    question_label.pack(
        pady=20,
        padx=30
    )

    answer_var = tk.StringVar()

    option_a = tk.Radiobutton(
        exam_window,
        text="",
        variable=answer_var,
        value="A",
        font=("Arial", 13),
        anchor="w",
        width=50
    )

    option_a.pack(pady=8)

    option_b = tk.Radiobutton(
        exam_window,
        text="",
        variable=answer_var,
        value="B",
        font=("Arial", 13),
        anchor="w",
        width=50
    )

    option_b.pack(pady=8)

    option_c = tk.Radiobutton(
        exam_window,
        text="",
        variable=answer_var,
        value="C",
        font=("Arial", 13),
        anchor="w",
        width=50
    )

    option_c.pack(pady=8)

    option_d = tk.Radiobutton(
        exam_window,
        text="",
        variable=answer_var,
        value="D",
        font=("Arial", 13),
        anchor="w",
        width=50
    )

    option_d.pack(pady=8)

    next_button = tk.Button(
        exam_window,
        text="Next",
        width=20,
        font=("Arial", 12, "bold")
    )

    next_button.pack(pady=25)

    def show_question():
        question = questions[current_question]

        question_label.config(
            text=(
                f"Question {current_question + 1} "
                f"of {len(questions)}\n\n"
                f"{question[1]}"
            )
        )

        option_a.config(
            text="A. " + question[2]
        )

        option_b.config(
            text="B. " + question[3]
        )

        option_c.config(
            text="C. " + question[4]
        )

        option_d.config(
            text="D. " + question[5]
        )

        answer_var.set("")

        if current_question == len(questions) - 1:
            next_button.config(
                text="Submit Exam"
            )
        else:
            next_button.config(
                text="Next"
            )

    def submit_exam():
        nonlocal exam_submitted

        if exam_submitted:
            return

        exam_submitted = True

        percentage = (
            score / len(questions)
        ) * 100

        connect = None
        cursor = None

        try:
            connect = get_connection()
            cursor = connect.cursor()

            query = """
            INSERT INTO results
            (student_id, exam_id, score, percentage)
            VALUES (%s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (
                    student_id,
                    exam_id,
                    score,
                    percentage
                )
            )

            connect.commit()

            messagebox.showinfo(
                "Exam Completed",
                f"Score: {score}/{len(questions)}\n"
                f"Percentage: {percentage:.2f}%"
            )

            exam_window.destroy()

        except Exception as e:
            exam_submitted = False

            messagebox.showerror(
                "Database Error",
                str(e)
            )

        finally:
            if cursor:
                cursor.close()

            if connect:
                connect.close()

    def next_question():
        nonlocal current_question
        nonlocal score

        if exam_submitted:
            return

        answer = answer_var.get()

        if answer == "":
            messagebox.showwarning(
                "Answer",
                "Please select an answer."
            )
            return

        question = questions[current_question]

        if answer == question[6]:
            score += 1

        if current_question == len(questions) - 1:
            submit_exam()
            return

        current_question += 1
        show_question()

    def update_timer():
        if exam_submitted:
            return

        elapsed_time = time.time() - start_time
        remaining_time = duration - int(elapsed_time)

        if remaining_time <= 0:
            timer_label.config(
                text="Time Left: 00:00"
            )

            messagebox.showinfo(
                "Time Up",
                "Time is over. Your exam will be submitted."
            )

            submit_exam()
            return

        minutes = remaining_time // 60
        seconds = remaining_time % 60

        timer_label.config(
            text=f"Time Left: {minutes:02d}:{seconds:02d}"
        )

        exam_window.after(
            1000,
            update_timer
        )

    next_button.config(
        command=next_question
    )

    show_question()
    update_timer()


def open_student_dashboard(student_id, student_name):
    window = tk.Toplevel(root)
    window.title("Student Dashboard")
    window.geometry("600x600")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Student Dashboard",
        font=("Arial", 24, "bold")
    ).pack(pady=25)

    tk.Label(
        window,
        text=f"Welcome, {student_name}",
        font=("Arial", 14)
    ).pack(pady=5)

    buttons = [
        (
            "View Available Exams",
            view_exams_gui
        ),
        (
            "Take Exam",
            lambda: take_exam_gui(student_id)
        ),
        (
            "View My Results",
            lambda: view_results_gui(student_id)
        ),
        (
            "Exam History",
            lambda: exam_history_gui(student_id)
        )
    ]

    for text, function in buttons:
        tk.Button(
            window,
            text=text,
            width=30,
            height=2,
            font=("Arial", 12),
            command=function
        ).pack(pady=10)

    tk.Button(
        window,
        text="Logout",
        width=30,
        height=2,
        font=("Arial", 12, "bold"),
        command=window.destroy
    ).pack(pady=20)


def add_exam_gui():
    window = tk.Toplevel(root)
    window.title("Add Exam")
    window.geometry("450x350")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Add Exam",
        font=("Arial", 22, "bold")
    ).pack(pady=25)

    tk.Label(
        window,
        text="Exam Name"
    ).pack()

    exam_name_entry = tk.Entry(
        window,
        width=35
    )
    exam_name_entry.pack(pady=8)

    tk.Label(
        window,
        text="Duration in Minutes"
    ).pack()

    duration_entry = tk.Entry(
        window,
        width=35
    )
    duration_entry.pack(pady=8)

    def save_exam():
        exam_name = exam_name_entry.get().strip()
        duration = duration_entry.get().strip()

        if exam_name == "":
            messagebox.showerror(
                "Error",
                "Exam name cannot be empty."
            )
            return

        try:
            duration = int(duration)
        except ValueError:
            messagebox.showerror(
                "Error",
                "Duration must be a number."
            )
            return

        if duration <= 0:
            messagebox.showerror(
                "Error",
                "Duration must be greater than 0."
            )
            return

        connect = None
        cursor = None

        try:
            connect = get_connection()
            cursor = connect.cursor()

            query = """
            INSERT INTO exams(exam_name, duration)
            VALUES (%s, %s)
            """

            cursor.execute(
                query,
                (exam_name, duration)
            )

            connect.commit()

            messagebox.showinfo(
                "Success",
                "Exam added successfully."
            )

            window.destroy()

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                str(e)
            )

        finally:
            if cursor:
                cursor.close()

            if connect:
                connect.close()

    tk.Button(
        window,
        text="Add Exam",
        width=20,
        font=("Arial", 12, "bold"),
        command=save_exam
    ).pack(pady=25)


def edit_exam_gui():
    window = tk.Toplevel(root)
    window.title("Edit Exam")
    window.geometry("450x400")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Edit Exam",
        font=("Arial", 22, "bold")
    ).pack(pady=25)

    tk.Label(
        window,
        text="Exam ID"
    ).pack()

    exam_id_entry = tk.Entry(
        window,
        width=35
    )
    exam_id_entry.pack(pady=8)

    tk.Label(
        window,
        text="New Exam Name"
    ).pack()

    name_entry = tk.Entry(
        window,
        width=35
    )
    name_entry.pack(pady=8)

    tk.Label(
        window,
        text="New Duration"
    ).pack()

    duration_entry = tk.Entry(
        window,
        width=35
    )
    duration_entry.pack(pady=8)

    def update_exam():
        try:
            exam_id = int(
                exam_id_entry.get()
            )
        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter a valid Exam ID."
            )
            return

        exam_name = name_entry.get().strip()

        if exam_name == "":
            messagebox.showerror(
                "Error",
                "Exam name cannot be empty."
            )
            return

        try:
            duration = int(
                duration_entry.get()
            )
        except ValueError:
            messagebox.showerror(
                "Error",
                "Duration must be a number."
            )
            return

        if duration <= 0:
            messagebox.showerror(
                "Error",
                "Duration must be greater than 0."
            )
            return

        connect = None
        cursor = None

        try:
            connect = get_connection()
            cursor = connect.cursor()

            query = """
            UPDATE exams
            SET exam_name = %s,
                duration = %s
            WHERE exam_id = %s
            """

            cursor.execute(
                query,
                (
                    exam_name,
                    duration,
                    exam_id
                )
            )

            connect.commit()

            if cursor.rowcount > 0:
                messagebox.showinfo(
                    "Success",
                    "Exam updated successfully."
                )
                window.destroy()
            else:
                messagebox.showerror(
                    "Error",
                    "Exam ID not found."
                )

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                str(e)
            )

        finally:
            if cursor:
                cursor.close()

            if connect:
                connect.close()

    tk.Button(
        window,
        text="Update Exam",
        width=20,
        font=("Arial", 12, "bold"),
        command=update_exam
    ).pack(pady=25)


def delete_exam_gui():
    window = tk.Toplevel(root)
    window.title("Delete Exam")
    window.geometry("400x250")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Delete Exam",
        font=("Arial", 22, "bold")
    ).pack(pady=30)

    tk.Label(
        window,
        text="Exam ID"
    ).pack()

    exam_id_entry = tk.Entry(
        window,
        width=25
    )
    exam_id_entry.pack(pady=10)

    def delete():
        try:
            exam_id = int(
                exam_id_entry.get()
            )
        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter a valid Exam ID."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this exam?"
        )

        if not confirm:
            return

        connect = None
        cursor = None

        try:
            connect = get_connection()
            cursor = connect.cursor()

            query = """
            DELETE FROM exams
            WHERE exam_id = %s
            """

            cursor.execute(
                query,
                (exam_id,)
            )

            connect.commit()

            if cursor.rowcount > 0:
                messagebox.showinfo(
                    "Success",
                    "Exam deleted successfully."
                )
                window.destroy()
            else:
                messagebox.showerror(
                    "Error",
                    "Exam ID not found."
                )

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                str(e)
            )

        finally:
            if cursor:
                cursor.close()

            if connect:
                connect.close()

    tk.Button(
        window,
        text="Delete Exam",
        width=20,
        font=("Arial", 12, "bold"),
        command=delete
    ).pack(pady=25)


def add_question_gui():
    window = tk.Toplevel(root)
    window.title("Add Question")
    window.geometry("550x650")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Add Question",
        font=("Arial", 22, "bold")
    ).pack(pady=20)

    fields = {}

    labels = [
        "Exam ID",
        "Question",
        "Option A",
        "Option B",
        "Option C",
        "Option D"
    ]

    for label in labels:
        tk.Label(
            window,
            text=label
        ).pack()

        entry = tk.Entry(
            window,
            width=55
        )

        entry.pack(pady=5)
        fields[label] = entry

    tk.Label(
        window,
        text="Correct Answer (A/B/C/D)"
    ).pack(pady=5)

    answer_entry = tk.Entry(
        window,
        width=55
    )
    answer_entry.pack(pady=5)

    def save_question():
        try:
            exam_id = int(
                fields["Exam ID"].get()
            )
        except ValueError:
            messagebox.showerror(
                "Error",
                "Exam ID must be a number."
            )
            return

        question = fields["Question"].get().strip()
        option_a = fields["Option A"].get().strip()
        option_b = fields["Option B"].get().strip()
        option_c = fields["Option C"].get().strip()
        option_d = fields["Option D"].get().strip()
        correct_answer = (
            answer_entry.get()
            .strip()
            .upper()
        )

        if question == "":
            messagebox.showerror(
                "Error",
                "Question cannot be empty."
            )
            return

        if option_a == "":
            messagebox.showerror(
                "Error",
                "Option A cannot be empty."
            )
            return

        if option_b == "":
            messagebox.showerror(
                "Error",
                "Option B cannot be empty."
            )
            return

        if option_c == "":
            messagebox.showerror(
                "Error",
                "Option C cannot be empty."
            )
            return

        if option_d == "":
            messagebox.showerror(
                "Error",
                "Option D cannot be empty."
            )
            return

        if correct_answer not in [
            "A",
            "B",
            "C",
            "D"
        ]:
            messagebox.showerror(
                "Error",
                "Correct answer must be A, B, C or D."
            )
            return

        connect = None
        cursor = None

        try:
            connect = get_connection()
            cursor = connect.cursor()

            query = """
            SELECT exam_id
            FROM exams
            WHERE exam_id = %s
            """

            cursor.execute(
                query,
                (exam_id,)
            )

            exam = cursor.fetchone()

            if not exam:
                messagebox.showerror(
                    "Error",
                    "Invalid Exam ID."
                )
                return

            query = """
            INSERT INTO questions
            (
                exam_id,
                question,
                option_a,
                option_b,
                option_c,
                option_d,
                correct_answer
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (
                    exam_id,
                    question,
                    option_a,
                    option_b,
                    option_c,
                    option_d,
                    correct_answer
                )
            )

            connect.commit()

            messagebox.showinfo(
                "Success",
                "Question added successfully."
            )

            window.destroy()

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                str(e)
            )

        finally:
            if cursor:
                cursor.close()

            if connect:
                connect.close()

    tk.Button(
        window,
        text="Add Question",
        width=20,
        font=("Arial", 12, "bold"),
        command=save_question
    ).pack(pady=20)


def view_questions_gui():
    window = tk.Toplevel(root)
    window.title("View Questions")
    window.geometry("750x650")
    window.resizable(False, False)

    tk.Label(
        window,
        text="View Questions",
        font=("Arial", 22, "bold")
    ).pack(pady=15)

    top_frame = tk.Frame(window)
    top_frame.pack(pady=10)

    tk.Label(
        top_frame,
        text="Exam ID"
    ).pack(side="left")

    exam_id_entry = tk.Entry(
        top_frame,
        width=15
    )
    exam_id_entry.pack(
        side="left",
        padx=10
    )

    questions_frame = tk.Frame(window)
    questions_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    def load_questions():
        for widget in questions_frame.winfo_children():
            widget.destroy()

        try:
            exam_id = int(
                exam_id_entry.get()
            )
        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter a valid Exam ID."
            )
            return

        connect = None
        cursor = None

        try:
            connect = get_connection()
            cursor = connect.cursor()

            query = """
            SELECT question_id,
                   question,
                   option_a,
                   option_b,
                   option_c,
                   option_d,
                   correct_answer
            FROM questions
            WHERE exam_id = %s
            ORDER BY question_id
            """

            cursor.execute(
                query,
                (exam_id,)
            )

            questions = cursor.fetchall()

            if not questions:
                tk.Label(
                    questions_frame,
                    text="No questions found.",
                    font=("Arial", 12)
                ).pack(pady=20)
                return

            for q in questions:
                text = (
                    f"Question ID: {q[0]}\n"
                    f"Question: {q[1]}\n"
                    f"A. {q[2]}\n"
                    f"B. {q[3]}\n"
                    f"C. {q[4]}\n"
                    f"D. {q[5]}\n"
                    f"Correct Answer: {q[6]}"
                )

                tk.Label(
                    questions_frame,
                    text=text,
                    font=("Arial", 11),
                    justify="left",
                    anchor="w",
                    relief="solid",
                    padx=15,
                    pady=10
                ).pack(
                    fill="x",
                    pady=5
                )

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                str(e)
            )

        finally:
            if cursor:
                cursor.close()

            if connect:
                connect.close()

    tk.Button(
        top_frame,
        text="View",
        command=load_questions
    ).pack(side="left")

    load_questions()


def edit_question_gui():
    window = tk.Toplevel(root)
    window.title("Edit Question")
    window.geometry("550x700")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Edit Question",
        font=("Arial", 22, "bold")
    ).pack(pady=20)

    tk.Label(
        window,
        text="Question ID"
    ).pack()

    question_id_entry = tk.Entry(
        window,
        width=50
    )
    question_id_entry.pack(pady=5)

    labels = [
        "Question",
        "Option A",
        "Option B",
        "Option C",
        "Option D"
    ]

    fields = {}

    for label in labels:
        tk.Label(
            window,
            text=label
        ).pack()

        entry = tk.Entry(
            window,
            width=50
        )
        entry.pack(pady=5)

        fields[label] = entry

    tk.Label(
        window,
        text="Correct Answer (A/B/C/D)"
    ).pack()

    answer_entry = tk.Entry(
        window,
        width=50
    )
    answer_entry.pack(pady=5)

    def update_question():
        try:
            question_id = int(
                question_id_entry.get()
            )
        except ValueError:
            messagebox.showerror(
                "Error",
                "Question ID must be a number."
            )
            return

        question = fields["Question"].get().strip()
        option_a = fields["Option A"].get().strip()
        option_b = fields["Option B"].get().strip()
        option_c = fields["Option C"].get().strip()
        option_d = fields["Option D"].get().strip()
        correct_answer = (
            answer_entry.get()
            .strip()
            .upper()
        )

        if question == "":
            messagebox.showerror(
                "Error",
                "Question cannot be empty."
            )
            return

        if option_a == "":
            messagebox.showerror(
                "Error",
                "Option A cannot be empty."
            )
            return

        if option_b == "":
            messagebox.showerror(
                "Error",
                "Option B cannot be empty."
            )
            return

        if option_c == "":
            messagebox.showerror(
                "Error",
                "Option C cannot be empty."
            )
            return

        if option_d == "":
            messagebox.showerror(
                "Error",
                "Option D cannot be empty."
            )
            return

        if correct_answer not in [
            "A",
            "B",
            "C",
            "D"
        ]:
            messagebox.showerror(
                "Error",
                "Correct answer must be A, B, C or D."
            )
            return

        connect = None
        cursor = None

        try:
            connect = get_connection()
            cursor = connect.cursor()

            query = """
            UPDATE questions
            SET question = %s,
                option_a = %s,
                option_b = %s,
                option_c = %s,
                option_d = %s,
                correct_answer = %s
            WHERE question_id = %s
            """

            cursor.execute(
                query,
                (
                    question,
                    option_a,
                    option_b,
                    option_c,
                    option_d,
                    correct_answer,
                    question_id
                )
            )

            connect.commit()

            if cursor.rowcount > 0:
                messagebox.showinfo(
                    "Success",
                    "Question updated successfully."
                )
                window.destroy()
            else:
                messagebox.showerror(
                    "Error",
                    "Question ID not found."
                )

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                str(e)
            )

        finally:
            if cursor:
                cursor.close()

            if connect:
                connect.close()

    tk.Button(
        window,
        text="Update Question",
        width=20,
        font=("Arial", 12, "bold"),
        command=update_question
    ).pack(pady=20)


def delete_question_gui():
    window = tk.Toplevel(root)
    window.title("Delete Question")
    window.geometry("400x250")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Delete Question",
        font=("Arial", 22, "bold")
    ).pack(pady=30)

    tk.Label(
        window,
        text="Question ID"
    ).pack()

    question_id_entry = tk.Entry(
        window,
        width=25
    )
    question_id_entry.pack(pady=10)

    def delete():
        try:
            question_id = int(
                question_id_entry.get()
            )
        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter a valid Question ID."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this question?"
        )

        if not confirm:
            return

        connect = None
        cursor = None

        try:
            connect = get_connection()
            cursor = connect.cursor()

            query = """
            DELETE FROM questions
            WHERE question_id = %s
            """

            cursor.execute(
                query,
                (question_id,)
            )

            connect.commit()

            if cursor.rowcount > 0:
                messagebox.showinfo(
                    "Success",
                    "Question deleted successfully."
                )
                window.destroy()
            else:
                messagebox.showerror(
                    "Error",
                    "Question ID not found."
                )

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                str(e)
            )

        finally:
            if cursor:
                cursor.close()

            if connect:
                connect.close()

    tk.Button(
        window,
        text="Delete Question",
        width=20,
        font=("Arial", 12, "bold"),
        command=delete
    ).pack(pady=25)


def view_students_gui():
    window = tk.Toplevel(root)
    window.title("Students")
    window.geometry("650x550")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Registered Students",
        font=("Arial", 22, "bold")
    ).pack(pady=20)

    connect = None
    cursor = None

    try:
        connect = get_connection()
        cursor = connect.cursor()

        query = """
        SELECT student_id, name, email
        FROM students
        ORDER BY student_id
        """

        cursor.execute(query)
        students = cursor.fetchall()

        if not students:
            tk.Label(
                window,
                text="No students found."
            ).pack()
            return

        for student in students:
            text = (
                f"ID: {student[0]}\n"
                f"Name: {student[1]}\n"
                f"Email: {student[2]}"
            )

            tk.Label(
                window,
                text=text,
                font=("Arial", 12),
                justify="left",
                relief="solid",
                padx=20,
                pady=10
            ).pack(
                fill="x",
                padx=30,
                pady=5
            )

    except Exception as e:
        messagebox.showerror(
            "Database Error",
            str(e)
        )

    finally:
        if cursor:
            cursor.close()

        if connect:
            connect.close()


def admin_view_results_gui():
    window = tk.Toplevel(root)
    window.title("All Results")
    window.geometry("700x600")
    window.resizable(False, False)

    tk.Label(
        window,
        text="All Results",
        font=("Arial", 22, "bold")
    ).pack(pady=20)

    connect = None
    cursor = None

    try:
        connect = get_connection()
        cursor = connect.cursor()

        query = """
        SELECT students.name,
               exams.exam_name,
               results.score,
               results.percentage,
               results.exam_date
        FROM results
        JOIN students
        ON results.student_id = students.student_id
        JOIN exams
        ON results.exam_id = exams.exam_id
        ORDER BY results.exam_date DESC
        """

        cursor.execute(query)
        results = cursor.fetchall()

        if not results:
            tk.Label(
                window,
                text="No results found."
            ).pack()
            return

        for result in results:
            text = (
                f"Student: {result[0]}\n"
                f"Exam: {result[1]}\n"
                f"Score: {result[2]}\n"
                f"Percentage: {result[3]}%\n"
                f"Date: {result[4]}"
            )

            tk.Label(
                window,
                text=text,
                font=("Arial", 12),
                justify="left",
                relief="solid",
                padx=20,
                pady=10
            ).pack(
                fill="x",
                padx=30,
                pady=5
            )

    except Exception as e:
        messagebox.showerror(
            "Database Error",
            str(e)
        )

    finally:
        if cursor:
            cursor.close()

        if connect:
            connect.close()


def admin_view_exams_gui():
    window = tk.Toplevel(root)
    window.title("All Exams")
    window.geometry("600x500")
    window.resizable(False, False)

    tk.Label(
        window,
        text="All Exams",
        font=("Arial", 22, "bold")
    ).pack(pady=20)

    connect = None
    cursor = None

    try:
        connect = get_connection()
        cursor = connect.cursor()

        query = """
        SELECT exam_id, exam_name, duration
        FROM exams
        ORDER BY exam_id
        """

        cursor.execute(query)
        exams = cursor.fetchall()

        if not exams:
            tk.Label(
                window,
                text="No exams found."
            ).pack()
            return

        for exam in exams:
            text = (
                f"Exam ID: {exam[0]}\n"
                f"Exam Name: {exam[1]}\n"
                f"Duration: {exam[2]} minutes"
            )

            tk.Label(
                window,
                text=text,
                font=("Arial", 12),
                justify="left",
                relief="solid",
                padx=20,
                pady=10
            ).pack(
                fill="x",
                padx=30,
                pady=5
            )

    except Exception as e:
        messagebox.showerror(
            "Database Error",
            str(e)
        )

    finally:
        if cursor:
            cursor.close()

        if connect:
            connect.close()


def search_student_gui():
    window = tk.Toplevel(root)
    window.title("Search Student")
    window.geometry("500x350")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Search Student",
        font=("Arial", 22, "bold")
    ).pack(pady=25)

    tk.Label(
        window,
        text="Student Email"
    ).pack()

    email_entry = tk.Entry(
        window,
        width=35
    )
    email_entry.pack(pady=10)

    result_label = tk.Label(
        window,
        text="",
        font=("Arial", 12),
        justify="left"
    )
    result_label.pack(pady=20)

    def search():
        email = email_entry.get().strip()

        if email == "":
            messagebox.showerror(
                "Error",
                "Email cannot be empty."
            )
            return

        connect = None
        cursor = None

        try:
            connect = get_connection()
            cursor = connect.cursor()

            query = """
            SELECT student_id, name, email
            FROM students
            WHERE email = %s
            """

            cursor.execute(
                query,
                (email,)
            )

            student = cursor.fetchone()

            if student:
                result_label.config(
                    text=(
                        f"Student ID: {student[0]}\n"
                        f"Name: {student[1]}\n"
                        f"Email: {student[2]}"
                    )
                )
            else:
                result_label.config(
                    text="Student not found."
                )

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                str(e)
            )

        finally:
            if cursor:
                cursor.close()

            if connect:
                connect.close()

    tk.Button(
        window,
        text="Search",
        width=20,
        command=search
    ).pack()


def search_exam_gui():
    window = tk.Toplevel(root)
    window.title("Search Exam")
    window.geometry("600x450")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Search Exam",
        font=("Arial", 22, "bold")
    ).pack(pady=25)

    tk.Label(
        window,
        text="Exam Name"
    ).pack()

    exam_entry = tk.Entry(
        window,
        width=35
    )
    exam_entry.pack(pady=10)

    result_frame = tk.Frame(window)
    result_frame.pack(
        fill="both",
        expand=True,
        padx=30
    )

    def search():
        for widget in result_frame.winfo_children():
            widget.destroy()

        exam_name = exam_entry.get().strip()

        if exam_name == "":
            messagebox.showerror(
                "Error",
                "Exam name cannot be empty."
            )
            return

        connect = None
        cursor = None

        try:
            connect = get_connection()
            cursor = connect.cursor()

            query = """
            SELECT exam_id, exam_name, duration
            FROM exams
            WHERE exam_name LIKE %s
            """

            cursor.execute(
                query,
                ("%" + exam_name + "%",)
            )

            exams = cursor.fetchall()

            if not exams:
                tk.Label(
                    result_frame,
                    text="Exam not found.",
                    font=("Arial", 12)
                ).pack(pady=20)
                return

            for exam in exams:
                text = (
                    f"Exam ID: {exam[0]}\n"
                    f"Exam Name: {exam[1]}\n"
                    f"Duration: {exam[2]} minutes"
                )

                tk.Label(
                    result_frame,
                    text=text,
                    font=("Arial", 12),
                    justify="left",
                    relief="solid",
                    padx=20,
                    pady=10
                ).pack(
                    fill="x",
                    pady=5
                )

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                str(e)
            )

        finally:
            if cursor:
                cursor.close()

            if connect:
                connect.close()

    tk.Button(
        window,
        text="Search",
        width=20,
        command=search
    ).pack(pady=15)


def search_questions_gui():
    window = tk.Toplevel(root)
    window.title("Search Questions")
    window.geometry("750x650")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Search Questions",
        font=("Arial", 22, "bold")
    ).pack(pady=20)

    top_frame = tk.Frame(window)
    top_frame.pack()

    tk.Label(
        top_frame,
        text="Exam ID"
    ).pack(side="left")

    exam_id_entry = tk.Entry(
        top_frame,
        width=15
    )
    exam_id_entry.pack(
        side="left",
        padx=10
    )

    result_frame = tk.Frame(window)
    result_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    def search():
        for widget in result_frame.winfo_children():
            widget.destroy()

        try:
            exam_id = int(
                exam_id_entry.get()
            )
        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter a valid Exam ID."
            )
            return

        connect = None
        cursor = None

        try:
            connect = get_connection()
            cursor = connect.cursor()

            query = """
            SELECT question_id,
                   question,
                   option_a,
                   option_b,
                   option_c,
                   option_d
            FROM questions
            WHERE exam_id = %s
            ORDER BY question_id
            """

            cursor.execute(
                query,
                (exam_id,)
            )

            questions = cursor.fetchall()

            if not questions:
                tk.Label(
                    result_frame,
                    text="No questions found."
                ).pack(pady=20)
                return

            for q in questions:
                text = (
                    f"Question ID: {q[0]}\n"
                    f"Question: {q[1]}\n"
                    f"A. {q[2]}\n"
                    f"B. {q[3]}\n"
                    f"C. {q[4]}\n"
                    f"D. {q[5]}"
                )

                tk.Label(
                    result_frame,
                    text=text,
                    font=("Arial", 11),
                    justify="left",
                    relief="solid",
                    padx=15,
                    pady=10
                ).pack(
                    fill="x",
                    pady=5
                )

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                str(e)
            )

        finally:
            if cursor:
                cursor.close()

            if connect:
                connect.close()

    tk.Button(
        top_frame,
        text="Search",
        command=search
    ).pack(side="left")


def open_admin_dashboard():
    window = tk.Toplevel(root)
    window.title("Admin Dashboard")
    window.geometry("700x750")
    window.resizable(False, False)

    tk.Label(
        window,
        text="Admin Dashboard",
        font=("Arial", 24, "bold")
    ).pack(pady=25)

    buttons = [
        ("Add Exam", add_exam_gui),
        ("Add Questions", add_question_gui),
        ("View Students", view_students_gui),
        ("View Results", admin_view_results_gui),
        ("Delete Exam", delete_exam_gui),
        ("Edit Exam", edit_exam_gui),
        ("Delete Question", delete_question_gui),
        ("View Questions", view_questions_gui),
        ("Edit Questions", edit_question_gui),
        ("View All Exams", admin_view_exams_gui),
        ("Search Student", search_student_gui),
        ("Search Exam", search_exam_gui),
        ("Search Questions", search_questions_gui)
    ]

    for text, function in buttons:
        tk.Button(
            window,
            text=text,
            width=30,
            height=1,
            font=("Arial", 11),
            command=function
        ).pack(pady=4)

    tk.Button(
        window,
        text="Logout",
        width=30,
        font=("Arial", 11, "bold"),
        command=window.destroy
    ).pack(pady=15)


root = tk.Tk()
root.title("Online Examination System")
root.geometry("700x600")
root.resizable(False, False)

tk.Label(
    root,
    text="ONLINE EXAMINATION SYSTEM",
    font=("Arial", 26, "bold")
).pack(pady=50)

tk.Label(
    root,
    text="Test Your Knowledge • Learn • Improve",
    font=("Arial", 13)
).pack(pady=5)

tk.Button(
    root,
    text="Student Registration",
    width=30,
    height=2,
    font=("Arial", 13, "bold"),
    command=open_student_registration
).pack(pady=15)

tk.Button(
    root,
    text="Student Login",
    width=30,
    height=2,
    font=("Arial", 13, "bold"),
    command=open_student_login
).pack(pady=10)

tk.Button(
    root,
    text="Admin Login",
    width=30,
    height=2,
    font=("Arial", 13, "bold"),
    command=open_admin_login
).pack(pady=10)

tk.Button(
    root,
    text="Exit",
    width=30,
    height=2,
    font=("Arial", 13, "bold"),
    command=root.destroy
).pack(pady=20)

root.mainloop()