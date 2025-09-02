import pandas as pd
import streamlit as st

# ------------------------
# 1. Load Data
# ------------------------
students = pd.read_csv("students.csv")
courses = pd.read_csv("courses.csv")
grades = pd.read_csv("grades.csv")

# Standardize column names
courses.rename(columns={"CourseId": "CourseID"}, inplace=True)

st.set_page_config(page_title="Student Performance Dashboard", layout="wide")
st.title("🎓 Student Academic Performance Dashboard")

# ------------------------
# 2. Data Cleaning
# ------------------------
grades["Grade"] = grades["Grade"].fillna(0)  # Replace NaN with 0
students = students.drop_duplicates()
grades = grades.drop_duplicates()
courses = courses.drop_duplicates()

# ------------------------
# 3. Merge Data
# ------------------------
# Merge grades with students
student_grades = pd.merge(grades, students, on="StudentID", how="left")

# Merge with courses
student_grades = pd.merge(student_grades, courses, on="CourseID", how="left")

# Rename so both are clear
student_grades.rename(columns={
    "Department_x": "Student_Department",
    "Department_y": "Course_Department"
}, inplace=True)

# Keep student department (or both if you want)
student_grades = student_grades[
    ["StudentID", "Name", "Student_Department", "CourseID", "Grade", "CourseName", "Course_Department"]
]


st.subheader("📂 Combined Student Data")
st.dataframe(student_grades)

# ------------------------
# 4. Performance Calculation
# ------------------------
performance = student_grades.groupby("Name").agg(
    Total_Marks=("Grade", "sum"),
    Average_Marks=("Grade", "mean")
).reset_index()

# Pass/Fail
performance["Result"] = performance["Average_Marks"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

# Grade Assignment
def assign_grade(x):
    if x >= 90:
        return "A"
    elif x >= 75:
        return "B"
    elif x >= 60:
        return "C"
    elif x >= 40:
        return "D"
    else:
        return "F"

performance["Grade"] = performance["Average_Marks"].apply(assign_grade)

st.subheader("📊 Student Performance Summary")
st.dataframe(performance)

# ------------------------
# 5. Insights
# ------------------------
# Top 3 performers
top_students = performance.sort_values(by="Average_Marks", ascending=False).head(3)

# Pass/Fail counts
result_counts = performance["Result"].value_counts()

# Subject-wise statistics
subject_stats = student_grades.groupby("CourseName").agg(
    Highest=("Grade", "max"),
    Lowest=("Grade", "min"),
    Average=("Grade", "mean")
).reset_index()

# ------------------------
# 6. Display Insights
# ------------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("🏆 Top 3 Performers")
    st.table(top_students)

with col2:
    st.subheader("✅ Pass/Fail Counts")
    st.bar_chart(result_counts)

st.subheader("📚 Subject-wise Statistics")
st.dataframe(subject_stats)

# ------------------------
# 7. Filters & Ranking
# ------------------------
st.subheader("🔍 Explore by Subject")
subject_filter = st.selectbox(
    "Select Subject", student_grades["CourseName"].dropna().unique()
)
filtered = student_grades[student_grades["CourseName"] == subject_filter]
st.write(filtered[["Name", "CourseName", "Grade"]])

st.subheader("📈 Student Ranking")
ranked = performance.sort_values(by="Average_Marks", ascending=False).reset_index(drop=True)
ranked.index += 1  # start ranking from 1
st.dataframe(ranked)
