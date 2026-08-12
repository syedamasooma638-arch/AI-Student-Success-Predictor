import pandas as pd
import random

data = []

for i in range(200):
    study_hours = random.randint(1, 10)
    attendance = random.randint(50, 100)
    previous_marks = random.randint(40, 95)
    assignment_score = random.randint(40, 100)
    quiz_score = random.randint(40, 100)

    final_marks = (
        study_hours * 2
        + attendance * 0.2
        + previous_marks * 0.3
        + assignment_score * 0.15
        + quiz_score * 0.15
    )

    final_marks = round(min(final_marks, 100), 2)

    if final_marks >= 70:
        performance = "Good"
    elif final_marks >= 50:
        performance = "Average"
    else:
        performance = "Poor"

    data.append([
        study_hours,
        attendance,
        previous_marks,
        assignment_score,
        quiz_score,
        final_marks,
        performance
    ])

df = pd.DataFrame(data, columns=[
    "Study_Hours",
    "Attendance",
    "Previous_Marks",
    "Assignment_Score",
    "Quiz_Score",
    "Final_Marks",
    "Performance"
])

df.to_csv("data/student_data.csv", index=False)

print("Dataset created successfully!")
print(df.head())