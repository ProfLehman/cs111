# Program: project_4_stacked_bar.py
# Author: Prof. Lehman (and AI prompts)
# Date: December 2026
# Description: Read assessment scores from a CSV file,
#              count letter grades, and create a stacked bar chart.
#
# Code developed with chat GPT prompt, Medium thinking level, paid model

"""
I am working on another example for project 4.  I want create a demonstration
for creating a matplotlib stacked bar chart for nine assessments that are 
stored in the attached CSV file (CSV of all student scores).  Use the approach shown in the attached
sample Python file (uploaded project_4.py demo code) to create the stacked bar chart.
The Python code will need to process the data into A's B's C's D's and F's
for each of the 9 assessments.
Ask questions if needed before you write the code.
"""
# Added code to display lists of grades that were summarized
# Used AI to fix the legend location

import csv
import matplotlib.pyplot as plt

# ==================================================
# 1. READ CSV FILE
# ==================================================

with open("Current_Assessements.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.reader(file)
    data = list(reader)

# Use the first nine column headings (ignore the trailing empty column).
assessment_labels = data[0][0:9]

# ==================================================
# 2. SUMMARIZE GRADES FOR EACH ASSESSMENT
# ==================================================

# Parallel lists: each position represents one assessment.
a_counts = []
b_counts = []
c_counts = []
d_counts = []
f_counts = []

# Process one assessment (column) at a time.
j = 0
while j < len(assessment_labels):
    a = 0
    b = 0
    c = 0
    d = 0
    f = 0

    # Process each student (row), skipping the headings.
    i = 1
    while i < len(data):
        score = float(data[i][j])

        # Each assessment is worth 50 points.
        if score >= 45:
            a = a + 1
        elif score >= 40:
            b = b + 1
        elif score >= 35:
            c = c + 1
        elif score >= 30:
            d = d + 1
        else:
            f = f + 1

        i = i + 1

    # Save the grade counts for this assessment.
    a_counts.append(a)
    b_counts.append(b)
    c_counts.append(c)
    d_counts.append(d)
    f_counts.append(f)

    j = j + 1

# ==================================================
print("Debugging Information - counts lists")
print( "a_counts", a_counts )
print( "b_counts", b_counts )
print( "c_counts", c_counts )
print( "d_counts", d_counts )
print( "f_counts", f_counts )
print()

# ==================================================
# 3. DISPLAY SUMMARY TABLE
# ==================================================

print("ASSESSMENT GRADE DISTRIBUTION")
print(f"{'Assessment':<12}{'A':>5}{'B':>5}{'C':>5}{'D':>5}{'F':>5}{'Total':>7}")

i = 0
while i < len(assessment_labels):
    total = a_counts[i] + b_counts[i] + c_counts[i] + d_counts[i] + f_counts[i]
    print(f"{assessment_labels[i]:<12}{a_counts[i]:>5}{b_counts[i]:>5}"
          f"{c_counts[i]:>5}{d_counts[i]:>5}{f_counts[i]:>5}{total:>7}")
    i = i + 1

# ==================================================
# 4. CALCULATE BOTTOM POSITIONS FOR STACKED BARS
# ==================================================

# Each grade starts where the previous grade ends.
d_bottom = []
c_bottom = []
b_bottom = []
a_bottom = []

i = 0
while i < len(assessment_labels):
    d_bottom.append(f_counts[i])
    c_bottom.append(d_bottom[i] + d_counts[i])
    b_bottom.append(c_bottom[i] + c_counts[i])
    a_bottom.append(b_bottom[i] + b_counts[i])
    i = i + 1

# ==================================================
# 5. DISPLAY STACKED BAR CHART
# ==================================================

plt.figure(num="Assessment Grade Distribution", figsize=(10, 6))

# Draw the F's first, then stack the D's, C's, B's, and A's.
plt.bar(assessment_labels, f_counts, label="F", color="#d62728", edgecolor="black")
plt.bar(assessment_labels, d_counts, bottom=d_bottom,
        label="D", color="#ff7f0e", edgecolor="black")
plt.bar(assessment_labels, c_counts, bottom=c_bottom,
        label="C", color="#f1c40f", edgecolor="black")
plt.bar(assessment_labels, b_counts, bottom=b_bottom,
        label="B", color="#8bc34a", edgecolor="black")
plt.bar(assessment_labels, a_counts, bottom=a_bottom,
        label="A", color="#2e7d32", edgecolor="black")

plt.title("Assessment Grade Distribution", fontsize=20, fontweight="bold")
plt.xlabel("Assessment")
plt.ylabel("Number of Students")
plt.ylim(0, len(data) - 1 + 2)

handles, labels = plt.gca().get_legend_handles_labels()

plt.legend(handles[::-1], labels[::-1],
           loc="upper left",
           bbox_to_anchor=(1.02, 1),
           title="Grades")

plt.tight_layout()
plt.show()





