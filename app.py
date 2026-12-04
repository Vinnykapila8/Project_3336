
import streamlit as st
import sqlite3
import pandas as pd

# ---------------- DATABASE CONNECTION ----------------

conn = sqlite3.connect("students.db", check_same_thread=False)
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    course TEXT NOT NULL,
    email TEXT NOT NULL
)
""")

conn.commit()

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Record Management System")
st.write("Manage student records using SQLite Database")

# ---------------- SIDEBAR ----------------

st.sidebar.title("Navigation")

menu = st.sidebar.selectbox(
    "Choose Operation",
    ["Add Student", "View Students", "Update Student", "Delete Student"]
)

# ---------------- CREATE ----------------

if menu == "Add Student":

    st.header("➕ Add New Student")

    with st.form("add_student"):

        name = st.text_input("Student Name")
        age = st.number_input("Age", min_value=1, max_value=100)
        course = st.text_input("Course")
        email = st.text_input("Email")

        submit = st.form_submit_button("Add Student")

        if submit:

            if name and course and email:

                cursor.execute("""
                INSERT INTO students (name, age, course, email)
                VALUES (?, ?, ?, ?)
                """, (name, age, course, email))

                conn.commit()

                st.success("Student added successfully!")

            else:
                st.error("Please fill all fields.")

# ---------------- READ ----------------

elif menu == "View Students":

    st.header("📋 Student Records")

    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    if data:

        df = pd.DataFrame(
            data,
            columns=["ID", "Name", "Age", "Course", "Email"]
        )

        st.dataframe(df, use_container_width=True)

        st.info(f"Total Students: {len(data)}")

    else:
        st.warning("No student records found.")

# ---------------- UPDATE ----------------

elif menu == "Update Student":

    st.header("✏️ Update Student Details")

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if students:

        student_ids = [student[0] for student in students]

        selected_id = st.selectbox(
            "Select Student ID",
            student_ids
        )

        cursor.execute(
            "SELECT * FROM students WHERE id = ?",
            (selected_id,)
        )

        student = cursor.fetchone()

        with st.form("update_student"):

            name = st.text_input("Student Name", value=student[1])
            age = st.number_input(
                "Age",
                min_value=1,
                max_value=100,
                value=student[2]
            )
            course = st.text_input("Course", value=student[3])
            email = st.text_input("Email", value=student[4])

            submit = st.form_submit_button("Update Student")

            if submit:

                cursor.execute("""
                UPDATE students
                SET name = ?, age = ?, course = ?, email = ?
                WHERE id = ?
                """, (name, age, course, email, selected_id))

                conn.commit()

                st.success("Student updated successfully!")

    else:
        st.warning("No students available to update.")

# ---------------- DELETE ----------------

elif menu == "Delete Student":

    st.header("🗑️ Delete Student Record")

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if students:

        student_ids = [student[0] for student in students]

        selected_id = st.selectbox(
            "Select Student ID to Delete",
            student_ids
        )

        cursor.execute(
            "SELECT * FROM students WHERE id = ?",
            (selected_id,)
        )

        student = cursor.fetchone()

        st.write("### Student Details")
        st.write("Name:", student[1])
        st.write("Age:", student[2])
        st.write("Course:", student[3])
        st.write("Email:", student[4])

        if st.button("Delete Student"):

            cursor.execute(
                "DELETE FROM students WHERE id = ?",
                (selected_id,)
            )

            conn.commit()

            st.success("Student deleted successfully!")

    else:
        st.warning("No students available to delete.")

# ---------------- FOOTER ----------------

st.sidebar.markdown("---")
st.sidebar.caption("Student Management System | SQLite3")

