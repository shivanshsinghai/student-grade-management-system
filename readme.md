

# 🎓 Student Grade Management System

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![Platform](https://img.shields.io/badge/Platform-CLI-orange)
![Level](https://img.shields.io/badge/Level-Beginner_to_Intermediate-yellow)
![Domain](https://img.shields.io/badge/Domain-Data_Analytics-purple)

## 📌 Project Overview

The Student Grade Management System is a terminal-based Python application designed to manage, analyse, and evaluate students' academic performance.

The system collects student information and subject-wise marks, calculates total marks, averages, percentages, grades, and pass/fail status. It also performs class-level statistical analysis, identifies the top three performers, calculates subject-wise averages, and allows users to search for individual student records.

This project demonstrates the practical implementation of Python programming fundamentals, data structures, sorting algorithms, searching techniques, and basic data analytics.

---

## ✨ Features

- 📝 Multiple student data entry
- 📚 Marks entry for five subjects
- 🧮 Automatic total and average calculation
- 📊 Percentage calculation
- 🏅 Automatic grade assignment
- ✅ Pass and fail classification
- 📋 Individual student grade reports
- 📈 Class performance statistics
- 🥇 Top three performers identification
- 📉 Highest and lowest percentage calculation
- 📖 Subject-wise performance analysis
- 🔍 Student search using name or roll number
- 🔠 Automatic student name formatting
- 💻 Interactive terminal-based interface

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3.x | Core programming language |
| VS Code | Recommended development environment |
| Git | Version control |
| GitHub | Project hosting |
| CLI | User interaction |

No external Python libraries are required.

---

## 🧠 Python Concepts Implemented

- Variables and data types
- Lists and dictionaries
- Nested data structures
- Conditional statements
- For loops and nested loops
- String methods
- F-strings and string formatting
- Type conversion
- Arithmetic operations
- Built-in functions
- List copying
- Manual sorting
- Linear search
- Boolean variables
- Tuple unpacking
- Data aggregation
- Basic statistical analysis

---

## 📂 Project Structure

```text
Student-Grade-Management-System/
│
├── student_grade_management.py
└── README.md
```

---

## 🚀 Installation and Setup

### Step 1: Install Python

Download and install Python 3 from the official website:

https://www.python.org/downloads/

Verify the installation:

```bash
python --version
```

### Step 2: Clone the Repository

Make sure Git is installed on your system.

Open your terminal or command prompt and execute:

```bash
git clone https://github.com/shivanshsinghai/Student-Grade-Management-System.git
```

### Step 3: Navigate to the Project Directory

```bash
cd Student-Grade-Management-System
```

### Step 4: Run the Application

```bash
python student_grade_management.py
```

Alternatively, if your system uses Python 3:

```bash
python3 student_grade_management.py
```

> No additional packages or dependencies need to be installed.

---

## 📖 User Guide

### 1️⃣ Enter the Number of Students

After running the application, enter the total number of students whose academic records you want to manage.

```text
========================================
        STUDENT GRADE MANAGEMENT
========================================

How many students? 3
```

### 2️⃣ Enter Student Information

Enter the student's name, roll number, and marks obtained in five subjects.

Each subject is expected to have a maximum of 100 marks.

```text
Student 1:

Name: Rahul Sharma
Roll Number: 101

Enter marks (out of 100):

Subject 1: 90
Subject 2: 85
Subject 3: 95
Subject 4: 80
Subject 5: 90
```

Repeat the process for all students.

### 3️⃣ View Individual Grade Reports

The system automatically calculates and displays the academic performance of each student.

```text
==================================================
GRADE REPORT
==================================================

Name: Rahul Sharma
Roll No: 101
Marks: [90.0, 85.0, 95.0, 80.0, 90.0]

Total: 440.00 | Average: 88.00 | Percentage: 88.00%

Grade: A | Status: Pass
```

### 4️⃣ View Class Statistics

The application analyses the academic performance of the entire class.

The report includes:

- Total number of students
- Number of passed students
- Number of failed students
- Class average percentage
- Highest percentage
- Lowest percentage

Example output:

```text
==================================================
CLASS STATISTICS
==================================================

Total Students: 3
Passed: 3
Failed: 0

Class Average: 80.00%
Highest Percentage: 92.00%
Lowest Percentage: 60.00%
```

### 5️⃣ View Top Performers

The system sorts students in descending order based on their percentages using nested loops and displays up to three top-performing students.

```text
==================================================
TOP PERFORMERS
==================================================

1. Priya Singh - 92.00%
2. Rahul Sharma - 88.00%
3. Aman Verma - 60.00%
```

### 6️⃣ View Subject-Wise Analysis

The system calculates the average marks obtained by all students in each subject.

```text
==================================================
SUBJECT WISE ANALYSIS
==================================================

Subject 1: Average = 81.67
Subject 2: Average = 78.33
Subject 3: Average = 83.33
Subject 4: Average = 76.67
Subject 5: Average = 80.00
```

This feature helps identify subjects in which students are performing well or may require improvement.

### 7️⃣ Search for a Student

The application allows users to search for a student using their name or roll number.

```text
Search for a student? (y/n): y

Enter name or roll number: 101

Found!

Name: Rahul Sharma
Roll: 101
Percentage: 88.00%
Grade: A
```

If no matching student is found:

```text
Student not found!
```

Enter `n` to skip the search operation.

### 8️⃣ Exit the Application

After completing the analysis and optional search, the application terminates automatically.

```text
==================================================
Thank you for using the system!
==================================================
```

---

## 🏅 Grading System

The system assigns grades based on the overall percentage obtained by each student.

| Percentage | Grade | Status |
|------------|-------|--------|
| 90% and above | A+ | Pass |
| 80% to below 90% | A | Pass |
| 70% to below 80% | B | Pass |
| 60% to below 70% | C | Pass |
| 50% to below 60% | D | Pass |
| 40% to below 50% | E | Pass |
| Below 40% | F | Fail |

> Pass or fail status is determined by the overall percentage, not individual subject marks.

---

## 🧮 Calculation Formulas

### Total Marks

```text
Total = Subject 1 + Subject 2 + Subject 3
        + Subject 4 + Subject 5
```

### Average Marks

```text
Average = Total Marks / Number of Subjects
```

### Percentage

```text
Percentage = (Total Marks / Maximum Marks) × 100
```

For five subjects of 100 marks each:

```text
Percentage = (Total Marks / 500) × 100
```

### Class Average

```text
Class Average = Sum of Student Percentages
                / Total Number of Students
```

### Subject Average

```text
Subject Average = Total Marks in a Subject
                  / Total Number of Students
```

---

## 🗃️ Data Structure

The application uses a list of dictionaries to store and manage student records.

Each dictionary represents an individual student.

```python
student = {
    'name': 'Rahul Sharma',
    'roll': '101',
    'marks': [90, 85, 95, 80, 90],
    'total': 440,
    'average': 88.0,
    'percentage': 88.0,
    'grade': 'A',
    'status': 'Pass'
}
```

All student dictionaries are stored inside a list:

```python
students = []
```

New student records are added using:

```python
students.append(student)
```

### Data Dictionary

| Field | Data Type | Description |
|-------|-----------|-------------|
| name | String | Student's full name |
| roll | String | Student's roll number |
| marks | List | Marks obtained in five subjects |
| total | Float | Total marks obtained |
| average | Float | Average marks obtained |
| percentage | Float | Overall percentage |
| grade | String | Assigned academic grade |
| status | String | Pass or fail status |

---

## ⚙️ Program Modules

| Module | Description |
|--------|-------------|
| Student Data Entry | Collects student information and subject marks |
| Grade Calculation | Calculates total, average, percentage, and grade |
| Grade Report | Displays individual academic records |
| Class Statistics | Analyses overall class performance |
| Top Performers | Sorts and identifies the top three students |
| Subject-Wise Analysis | Calculates average marks for each subject |
| Student Search | Searches records by name or roll number |

These modules are implemented as logical sections within a single Python script.

---

## 🔄 Application Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Enter Number of Students]
    B --> C[Enter Student Details]
    C --> D[Enter Five Subject Marks]
    D --> E[Calculate Total and Percentage]
    E --> F[Assign Grade and Status]
    F --> G[Store Student Record]

    G --> H{More Students?}

    H -->|Yes| C
    H -->|No| I[Generate Grade Report]

    I --> J[Calculate Class Statistics]
    J --> K[Sort and Display Top Performers]
    K --> L[Perform Subject-Wise Analysis]
    L --> M{Search Student?}

    M -->|Yes| N[Enter Name or Roll Number]
    N --> O{Student Found?}

    O -->|Yes| P[Display Student Details]
    O -->|No| Q[Display Not Found Message]

    P --> R([End])
    Q --> R
    M -->|No| R
```

---

## 📊 Algorithms Used

### 1. Manual Sorting

The application uses nested loops to arrange students in descending order based on their percentages.

```python
top_students = students.copy()

for i in range(len(top_students)):
    for j in range(i + 1, len(top_students)):
        if top_students[i]['percentage'] < top_students[j]['percentage']:
            top_students[i], top_students[j] = (
                top_students[j], top_students[i]
            )
```

- Sorting technique: Exchange-based sorting
- Time complexity: O(n²)
- Purpose: Identify the top three performers
- The original student list order is preserved.

### 2. Linear Search

The application searches student records sequentially using the student's name or roll number.

```python
for student in students:

    if (search.lower() == student['name'].lower()
            or search == student['roll']):

        print('Student Found')
        break
```

- Searching technique: Linear search
- Best-case time complexity: O(1)
- Worst-case time complexity: O(n)
- Student name searches are case-insensitive.
- The search stops after the first matching record.

---

## ⏱️ Time Complexity Analysis

| Operation | Time Complexity |
|-----------|-----------------|
| Student data entry | O(n) |
| Grade calculation per student | O(1) |
| Grade report generation | O(n) |
| Class statistics | O(n) |
| Highest and lowest percentage | O(n) |
| Manual sorting | O(n²) |
| Top three performers display | O(1) |
| Subject-wise analysis | O(n) |
| Student search | O(n) |
| Overall time complexity | O(n²) |
| Overall space complexity | O(n) |

Where `n` represents the total number of students, and the number of subjects is fixed at five.

---

## 📈 Data Analytics Features

This project implements basic descriptive analytics techniques to transform raw student marks into meaningful academic insights.

| Analytical Technique | Application |
|----------------------|-------------|
| Data Collection | Collecting student information and marks |
| Data Formatting | Standardising student names |
| Data Aggregation | Calculating total marks |
| Descriptive Statistics | Calculating averages |
| Classification | Assigning grades and pass/fail status |
| Ranking | Identifying top performers |
| Performance Analysis | Comparing subject-wise averages |
| Data Retrieval | Searching individual student records |
| Report Generation | Presenting academic performance summaries |

---

## 🎯 Real-World Applications

The project can serve as a foundation for:

- School management systems
- College examination systems
- Academic performance monitoring
- Student result processing
- Educational data analytics
- Classroom performance evaluation
- Academic reporting systems

---

## ⚠️ Current Limitations

- Student records are stored temporarily in memory.
- All records are lost when the application closes.
- Only five subjects are supported.
- Marks outside the range of 0 to 100 are not validated.
- Non-numeric inputs may cause runtime exceptions.
- Duplicate roll numbers are not prevented.
- Empty student names are not validated.
- Only one optional search operation is supported.
- Search returns only the first matching student.
- Individual subject passing criteria are not implemented.
- Manual sorting has quadratic time complexity.
- No graphical user interface or database integration.

---

## 🔮 Future Enhancements

- [ ] Implement Object-Oriented Programming
- [ ] Organise the program using reusable functions
- [ ] Add exception handling
- [ ] Validate student marks between 0 and 100
- [ ] Prevent duplicate roll numbers
- [ ] Support dynamic subject selection
- [ ] Add individual subject passing criteria
- [ ] Implement permanent storage using file handling
- [ ] Export student reports to CSV and Excel
- [ ] Integrate SQLite or MySQL database
- [ ] Add update and delete student operations
- [ ] Implement repeated student search
- [ ] Improve sorting efficiency using sorted()
- [ ] Perform advanced analysis using NumPy and Pandas
- [ ] Create visualisations using Matplotlib and Seaborn
- [ ] Develop an interactive Streamlit dashboard
- [ ] Create a Power BI academic performance dashboard
- [ ] Implement student performance prediction using Machine Learning

---

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Applying Python fundamentals to real-world problems.
- Managing structured data using lists and dictionaries.
- Implementing sorting and searching algorithms.
- Performing mathematical and statistical calculations.
- Transforming raw data into meaningful insights.
- Generating structured academic performance reports.
- Understanding time and space complexity.
- Developing logical and analytical problem-solving skills.
- Building a foundation for Data Science and Data Analytics projects.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork this repository.
2. Create a new feature branch.

```bash
git checkout -b feature/improvement
```

3. Stage and commit your changes.

```bash
git add .
git commit -m "Add new improvement"
```

4. Push your changes.

```bash
git push origin feature/improvement
```

5. Open a Pull Request.

---

## 👨‍💻 Author

### Shivansh Singh

Aspiring AI/ML Engineer | Python Developer | Data Science Enthusiast

Passionate about Artificial Intelligence, Machine Learning, Data Science, Data Analytics, and solving real-world problems through technology.

[![GitHub](https://img.shields.io/badge/GitHub-shivanshsinghai-181717?style=for-the-badge&logo=github)](https://github.com/shivanshsinghai)

---

## ⭐ Support

If you found this project useful, consider giving this repository a star.

Your support motivates me to build more Python, Data Science, Machine Learning, and Artificial Intelligence projects.

---

<div align="center">

**Developed with ❤️ and Python by Shivansh Singh**

**Learn • Build • Analyse • Innovate**

</div>
