# Python Data Analysis and Visualization with Matplotlib

**CS 111 – Introduction to Computer Science | Project 4 Overview**

Matplotlib is a Python library for creating charts and other data visualizations. Creating the chart is often the easiest part of the program. Most of the programming effort involves reading, processing, and summarizing the data.

## 1. The Data Analysis Process

```mermaid
flowchart TD
    A[Read CSV data] --> B[Process data using loops and decisions]
    B --> C[Summarize results in lists]
    C --> D[Create charts using Matplotlib]
    D --> E[Interpret results]
```

This is an application of the **Input–Process–Output (IPO)** model.

| IPO | Data Analysis |
| --- | --- |
| Input | Read data from a CSV file |
| Process | Count, categorize, calculate, and summarize data |
| Output | Display results as text and charts |

## 2. Reading Data from a CSV File

Python provides a `csv` module for reading comma-separated values (CSV) files.

```python
import csv

with open("my_data.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.reader(file)
    data = list(reader)
```

- Store the CSV file in the same folder as your Python program and run the program with that folder as the working directory.
- Each row becomes a list. The variable `data` is a list of lists.
- `data[0]` typically contains the column headings.
- `data[1]` contains the first row of actual data.
- `data[i][j]` accesses row `i`, column `j`. Both indices start at zero.
- Values read from a CSV file are strings. Use `int()` or `float()` to convert numeric values as needed.

For example, consider the following CSV data:

| Year | Sports | Study Hours |
| --- | --- | ---: |
| Freshman | Yes | 12 |
| Sophomore | No | 15 |
| Junior | Yes | 10 |

```python
data[0][2]          # "Study Hours"
data[1][0]          # "Freshman"
data[1][2]          # "12" (string)
float(data[1][2])   # 12.0 (number)
```

The first sample program copies the columns into parallel lists:

```python
years = []
sports = []
study_hours = []

i = 1
while i < len(data):
    years.append(data[i][0])
    sports.append(data[i][1])
    study_hours.append(float(data[i][2]))
    i = i + 1
```

## 3. Processing and Summarizing Data

Determine what information you want to display before writing the code to create a chart.

| Type of Analysis | Python Approach | Example |
| --- | --- | --- |
| Frequency | Counter | Number of students who play sports |
| Total | Accumulator | Total study hours |
| Average | Total divided by count | Average study hours by class year |
| Categorization | `if/elif/else` | Convert scores to letter grades |
| Minimum | `min()` | Lowest score |
| Maximum | `max()` | Highest score |
| Percentage | Count divided by total times 100 | Percentage earning an A |

### Example: Counting Responses in Each Category

The outer loop selects a category. The inner loop examines each response and counts matches. Reset the counter for each category.

```python
year_labels = ["Freshman", "Sophomore", "Junior", "Senior"]
year_counts = []

j = 0
while j < len(year_labels):
    count = 0
    i = 0
    while i < len(years):
        if years[i] == year_labels[j]:
            count = count + 1
        i = i + 1

    year_counts.append(count)
    j = j + 1
```

### Example: Calculating Averages by Category

Use both a counter and an accumulator. Reset both for each category.

```python
year_averages = []

j = 0
while j < len(year_labels):
    total = 0
    count = 0
    i = 0
    while i < len(years):
        if years[i] == year_labels[j]:
            total = total + study_hours[i]
            count = count + 1
        i = i + 1

    if count > 0:
        average = total / count
    else:
        average = 0

    year_averages.append(average)
    j = j + 1
```

The sample uses zero as a placeholder when a category has no responses. This avoids division by zero, but does not represent a measured average. Consider how missing categories should be represented in your own charts.

### Example: Categorizing Numeric Data

In the assessment example, each assessment is worth 50 points. The program counts the number of A's, B's, C's, D's, and F's using the following decisions:

```python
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
```

The program repeats this process for each assessment, resetting the counters and storing the results in lists.

## 4. Organizing Data into Parallel Lists

Matplotlib commonly uses lists of labels and corresponding numeric values. For example, the following lists contain illustrative results:

```python
year_labels = ["Freshman", "Sophomore", "Junior", "Senior"]
year_counts = [8, 6, 5, 3]
```

| Index | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| `year_labels` | Freshman | Sophomore | Junior | Senior |
| `year_counts` | 8 | 6 | 5 | 3 |

**The order and length of the lists must match.** Each label corresponds to the value at the same index.

In Project 4, calculate the numeric values from the CSV file rather than manually entering the results into lists.

## 5. Selecting an Appropriate Chart Type

| Chart Type | Matplotlib Function | Purpose | Example |
| --- | --- | --- | --- |
| Pie | `plt.pie()` | Show parts of a whole | Sports participation |
| Bar / Column | `plt.bar()` | Compare categories | Number of students by class year |
| Line | `plt.plot()` | Show trends across ordered values | Average study hours by class year |
| Stacked Bar | `plt.bar()` with `bottom` | Compare totals and their composition | Letter grades by assessment |

Use line charts when the order of the categories is meaningful, such as time or class year. Use bar charts when comparing unrelated categories.

## 6. Creating Charts with Matplotlib

Import Matplotlib at the beginning of your program:

```python
import matplotlib.pyplot as plt
```

If Matplotlib is not installed, install it using your IDE's package manager or `python -m pip install matplotlib` at a terminal.

The alias `plt` allows you to access the plotting functions without typing the full module name.

### Pie Chart

```python
plt.figure(num="Sports Participation")
plt.pie(sports_counts, labels=sports_labels,
        autopct="%1.1f%%", colors=["limegreen", "tomato"])
plt.title("Sports Participation")
```

Matplotlib calculates the percentage of the total for each slice. The `autopct` parameter displays those percentages with one decimal place.

### Bar (Column) Chart

```python
plt.figure(num="Student Classification")
plt.bar(year_labels, year_counts,
        color="skyblue", edgecolor="black")
plt.title("Student Classification")
plt.xlabel("Class Year")
plt.ylabel("Number of Students")
```

The first list contains the horizontal axis labels and the second contains the bar heights.

### Line Chart

```python
plt.figure(num="Average Study Hours")
plt.plot(year_labels, year_averages,
         marker="o", color="orange", linewidth=3)
plt.title("Average Weekly Study Hours by Class Year")
plt.xlabel("Class Year")
plt.ylabel("Average Hours Per Week")
plt.grid(True)
```

The first list contains the horizontal axis values and the second contains the vertical axis values.

### Stacked Bar Chart

The assessment example uses six parallel lists: the assessment labels and one list of counts for each letter grade.

To place A's at the top, draw F's first, followed by D's, C's, B's, and A's. The `bottom` parameter specifies the starting height for each segment.

For example, one assessment might have the following distribution:

| Grade (bottom to top) | Count | Starting Height (`bottom`) |
| --- | ---: | ---: |
| F | 2 | 0 |
| D | 1 | 2 |
| C | 3 | 3 |
| B | 4 | 6 |
| A | 10 | 10 |
| **Total** | **20** | |

Calculate the bottom positions for each assessment using lists:

```python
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
```

Then create the stacked bars:

```python
plt.figure(num="Assessment Grade Distribution", figsize=(10, 6))

plt.bar(assessment_labels, f_counts,
        label="F", color="tomato", edgecolor="black")
plt.bar(assessment_labels, d_counts, bottom=d_bottom,
        label="D", color="orange", edgecolor="black")
plt.bar(assessment_labels, c_counts, bottom=c_bottom,
        label="C", color="gold", edgecolor="black")
plt.bar(assessment_labels, b_counts, bottom=b_bottom,
        label="B", color="skyblue", edgecolor="black")
plt.bar(assessment_labels, a_counts, bottom=a_bottom,
        label="A", color="limegreen", edgecolor="black")

plt.title("Assessment Grade Distribution")
plt.xlabel("Assessment")
plt.ylabel("Number of Students")
plt.legend(loc="upper left", bbox_to_anchor=(1.02, 1))
plt.tight_layout()
```

The `bbox_to_anchor` option moves the legend outside the chart so that it does not overlap the bars. To reverse the legend order so that A appears first, replace the `plt.legend()` line with:

```python
handles, labels = plt.gca().get_legend_handles_labels()
plt.legend(handles[::-1], labels[::-1],
           loc="upper left", bbox_to_anchor=(1.02, 1),
           title="Grade")
```

## 7. Formatting Charts

Charts should be easy to read and understand without looking at the Python code.

| Function or Parameter | Purpose |
| --- | --- |
| `plt.figure()` | Start a new figure |
| `figsize=(10, 6)` | Figure width and height in inches |
| `plt.title()` | Chart title |
| `plt.xlabel()` | Horizontal axis label |
| `plt.ylabel()` | Vertical axis label |
| `plt.legend()` | Display a legend |
| `plt.grid(True)` | Display grid lines |
| `plt.ylim()` | Set the vertical axis range |
| `plt.tight_layout()` | Adjust spacing to help prevent clipping |
| `color=` | Set colors |
| `edgecolor=` | Set border colors |
| `linewidth=` | Set line or border width |
| `fontsize=` | Set text size |
| `fontweight="bold"` | Display bold text |
| `marker="o"` | Display circular markers |
| `autopct="%1.1f%%"` | Display percentages on a pie chart |
| `bottom=` | Starting heights for stacked bars |
| `plt.show()` | Display the figures |

Use descriptive titles, meaningful axis labels (including units when appropriate), readable text, and distinguishable colors. Bar charts should normally start at zero. You do not need to memorize all of the formatting options.

## 8. Creating Multiple Charts

Use `plt.figure()` before creating each new chart. Otherwise, plotting commands may add data to the current chart.

```python
# Chart 1
plt.figure(num="Sports Participation")
plt.pie(sports_counts, labels=sports_labels)

# Chart 2
plt.figure(num="Student Classification")
plt.bar(year_labels, year_counts)

# Chart 3
plt.figure(num="Average Study Hours")
plt.plot(year_labels, year_averages)

# Display all three charts
plt.show()
```

You can use one `plt.show()` statement at the end of the program to display all three figures.

## 9. Testing and Verifying Results

Print the summarized data before creating a chart.

```python
print(year_labels)
print(year_counts)
```

Or display the results using a loop:

```python
i = 0
while i < len(year_labels):
    print(f"{year_labels[i]}: {year_counts[i]}")
    i = i + 1
```

- Verify that category counts add up to the number of relevant responses.
- Check that averages and percentages are reasonable.
- Verify that column headings are skipped and numeric strings are converted.
- Check for blank or invalid values before performing calculations; do not automatically treat missing values as zeros.
- Make sure the labels and corresponding numeric lists have matching lengths.
- Compare your Python results with the results from Excel (Project 2) and your charts from Project 3.

Develop your program **one chart at a time**. Read the data, calculate the results for the first chart, print and verify those results, and then create the chart. Once that works, move on to the next chart.

## 10. Creating Data-Driven Charts

An important goal of Project 4 is to create charts based on the data in a CSV file.

**Do not hard-code the calculated results:**

```python
# Manually entered results -- not data-driven
year_counts = [8, 6, 5, 3]
```

**Calculate the results from the CSV data:**

```python
year_counts = []
# Process the CSV data using loops and decisions.
# Append each calculated count to year_counts.
```

It is OK to hard-code category names, chart titles, colors, and formatting options. However, the results being graphed must be calculated by your Python program.

**Test this:** Change a value or add a valid row to a copy of your CSV file. Run the program again and verify that the relevant results and charts reflect the updated data.

## Project 4 – Student Checklist

- [ ] Include the required program comments: file name, author, date, and description.
- [ ] Read the data directly from a CSV file.
- [ ] Convert strings to numeric values as needed.
- [ ] Use loops, decisions, counters, and accumulators to process data.
- [ ] Store calculated results in lists for each chart.
- [ ] Print results to verify your calculations.
- [ ] Create the required charts using Matplotlib.
- [ ] Include appropriate titles, axis labels, and legends.
- [ ] Make sure the charts are readable and appropriately formatted.
- [ ] Compare results with Projects 2 and 3.
- [ ] Verify that changing the CSV data updates the relevant results when the program is rerun.
- [ ] Be able to explain how your Python program works.

## Resources

- [Matplotlib Home Page](https://matplotlib.org/)
- [Matplotlib Plot Types](https://matplotlib.org/stable/plot_types/index.html)
- [Matplotlib Examples](https://matplotlib.org/stable/gallery/index.html)
- [Python CSV Module](https://docs.python.org/3/library/csv.html)

---

**Key takeaway:** Matplotlib visualizes data. Your Python code is responsible for reading, processing, and summarizing the data that Matplotlib will display.
