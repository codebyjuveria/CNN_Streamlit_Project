# ---------------------------------------
# STUDENT MARKS CALCULATOR
# Streamlit Minor Project - Part B
# ---------------------------------------

# STEP 1: Import Streamlit
import streamlit as st


# STEP 2: Configure the webpage
st.set_page_config(
    page_title="Student Marks Calculator",
    page_icon="📚",
    layout="centered"
)


# STEP 3: Display the title
st.title("📚 Student Marks Calculator")

# Display instructions
st.write("Enter your details and subject marks below.")


# STEP 4: Get student details
name = st.text_input("Enter Student Name")

st.subheader("Enter Subject Marks")

# STEP 5: Accept marks for five subjects
with st.form("marks_form"):

    subject1 = st.number_input(
        "Mathematics",
        min_value=0,
        max_value=100,
        value=0,
        step=1
    )

    subject2 = st.number_input(
        "Physics",
        min_value=0,
        max_value=100,
        value=0,
        step=1
    )

    subject3 = st.number_input(
        "Chemistry",
        min_value=0,
        max_value=100,
        value=0,
        step=1
    )

    subject4 = st.number_input(
        "Programming",
        min_value=0,
        max_value=100,
        value=0,
        step=1
    )

    subject5 = st.number_input(
        "English",
        min_value=0,
        max_value=100,
        value=0,
        step=1
    )

    # STEP 6: Calculate button
    submit = st.form_submit_button("Calculate Results")


# STEP 7: Calculate total and percentage
if submit:

    if name.strip() == "":
        st.error("Please enter the student name.")

    else:

        marks = [
            subject1,
            subject2,
            subject3,
            subject4,
            subject5
        ]

        total = sum(marks)

        maximum_marks = 500

        average = total / 5

        percentage = (total / maximum_marks) * 100


        # STEP 8: Calculate grade
        if percentage >= 90:
            grade = "A+"

        elif percentage >= 80:
            grade = "A"

        elif percentage >= 70:
            grade = "B"

        elif percentage >= 60:
            grade = "C"

        elif percentage >= 50:
            grade = "D"

        else:
            grade = "F"


        # STEP 9: Display results
        st.success("Results Calculated Successfully!")

        st.subheader("Student Result")

        st.write("Student Name:", name)

        st.metric("Total Marks", str(total) + " / 500")

        st.metric("Average", round(average, 2))

        st.metric("Percentage", str(round(percentage, 2)) + "%")

        st.metric("Grade", grade)

        # STEP 10: Display progress
        st.write("Overall Performance")

        st.progress(percentage / 100)

        st.write("Thank you for using the Student Marks Calculator!")