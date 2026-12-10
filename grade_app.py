
import streamlit as st

# Page title
st.title("Student Grade Manager")

st.write("Add students and calculate their grades.")

# Same grading function from Day 2
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Store students using session_state
if "students" not in st.session_state:
    st.session_state.students = []


# Student input form
st.subheader("Add a Student")

with st.form("add_student"):

    name = st.text_input("Student Name")

    mark = st.number_input(
        "Student Mark",
        min_value=0,
        max_value=100,
        step=1
    )

    submitted = st.form_submit_button("Add Student")

    if submitted:

        if name.strip() == "":
            st.error("Please enter the student name.")

        elif mark < 0 or mark > 100:
            st.error("Marks must be between 0 and 100.")

        else:
            student = {
                "Name": name,
                "Mark": int(mark),
                "Grade": get_grade(int(mark))
            }

            st.session_state.students.append(student)

            st.success("Student added successfully!")


# Display student table
st.subheader("Student Results")

if st.session_state.students:

    st.table(st.session_state.students)

    # Calculate class statistics
    marks = [
        student["Mark"]
        for student in st.session_state.students
    ]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    # Display metrics
    st.subheader("Class Statistics")

    col1, col2, col3 = st.columns(3)

    col1.metric("Average", round(average, 2))
    col2.metric("Highest", highest)
    col3.metric("Lowest", lowest)

else:
    st.info("No students added yet. Please add a student.")
