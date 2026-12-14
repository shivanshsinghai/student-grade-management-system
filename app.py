print('='*50)
print('Student Grade Management System'.center(50))
print('='*50)

students = []


# STUDENT DATA ENTRY

n = int(input('Enter the number of students : '))

for i in range(n):

    print(f'\n Student {i+1}')

    name = input(f'Enter the name: ').strip().title()
    roll = input(f'Enter the roll no: ')

    marks1 = float(input('Enter the marks of subject 1: '))
    marks2 = float(input('Enter the marks of subject 2: '))
    marks3 = float(input('Enter the marks of subject 3: '))
    marks4 = float(input('Enter the marks of subject 4: '))
    marks5 = float(input('Enter the marks of subject 5: '))

    marks = [marks1, marks2, marks3, marks4, marks5]

    total = sum(marks)
    percentage = total/5

    grade = ''

    if percentage >= 90:
        grade += "A+"
    elif percentage >= 80:
        grade += 'A'
    elif percentage >= 70:
        grade += 'B'
    elif percentage >= 60:
        grade += 'C '
    elif percentage >= 50:
        grade += 'D'
    elif percentage >= 40:
        grade += 'E'
    else:
        grade += 'F'

    status =  'Fail' if grade == 'F' else 'Pass'

    student = {
        'name': name,
        'roll': roll,
        'marks': marks,
        'total': total,
        'percentage': percentage,
        'grade': grade,
        'status': status
    }

    students.append(student)


print('\n' + '='*50)
print('GRADE REPORT'.center(50))
print('='*50)

for student in students:
    print(f'\nName: {student['name']}')
    print(f'Roll No: {student['roll']}')
    print(f'Marks: {student['marks']}')
    print(f'Total: {student['total']}')
    print(f'Percantage: {student['percentage']:.2f}')
    print(f'Grade: {student['grade']}')
    print(f'Status: {student['status']}')


print('\n' + '='*50)
print('CLASS STATISTICS'.center(50))
print('='*50)

total_students = len(students)

passed = 0
failed = 0

for student in students:
    if student['status'] == 'Pass':
        passed += 1
    else:
        failed += 1

total_percentage = 0

for student in students:
    total_percentage + student['percentage']

if total_students > 0:
    class_average = total_percentage/total_students

    highest = max(students)







print('=' * 40)
print('STUDENT GRADE MANAGEMENT'.center(40))
print('=' * 40)

students = []

# 1. STUDENT DATA ENTRY

n = int(input('\nHow many students? '))

for i in range(n):

    print(f'\nStudent {i + 1}:')

    name = input('Name: ').strip().title()
    roll = input('Roll Number: ')

    marks = []

    print('Enter marks (out of 100):')

    for j in range(5):
        mark = float(input(f'  Subject {j + 1}: '))
        marks.append(mark)

    # Calculate total and percentage

    total = sum(marks)
    average = total / 5
    percentage = (total / 500) * 100

    # Calculate grade

    if percentage >= 90:
        grade = 'A+'
    elif percentage >= 80:
        grade = 'A'
    elif percentage >= 70:
        grade = 'B'
    elif percentage >= 60:
        grade = 'C'
    elif percentage >= 50:
        grade = 'D'
    elif percentage >= 40:
        grade = 'E'
    else:
        grade = 'F'

    # Pass or Fail

    if percentage >= 40:
        status = 'Pass'
    else:
        status = 'Fail'

    # Store student details

    student = {
        'name': name,
        'roll': roll,
        'marks': marks,
        'total': total,
        'average': average,
        'percentage': percentage,
        'grade': grade,
        'status': status
    }

    students.append(student)


# 2. GRADE REPORT

print('\n' + '=' * 80)
print('GRADE REPORT')
print('=' * 80)

for student in students:

    print(f"\nName: {student['name']}")
    print(f"Roll No: {student['roll']}")
    print(f"Marks: {student['marks']}")

    print(
        f"Total: {student['total']:.2f} | "
        f"Average: {student['average']:.2f} | "
        f"Percentage: {student['percentage']:.2f}%"
    )

    print(f"Grade: {student['grade']} | Status: {student['status']}")

    print('-' * 80)


# 3. CLASS STATISTICS

print('\n' + '=' * 80)
print('CLASS STATISTICS')
print('=' * 80)

total_students = len(students)

passed = 0
failed = 0
total_percentage = 0

percentages = []

for student in students:

    total_percentage += student['percentage']
    percentages.append(student['percentage'])

    if student['status'] == 'Pass':
        passed += 1
    else:
        failed += 1

if total_students > 0:

    class_average = total_percentage / total_students

    highest = max(percentages)
    lowest = min(percentages)

    print(f'Total Students: {total_students}')
    print(f'Passed: {passed}')
    print(f'Failed: {failed}')

    print(f'\nClass Average: {class_average:.2f}%')
    print(f'Highest Percentage: {highest:.2f}%')
    print(f'Lowest Percentage: {lowest:.2f}%')

else:
    print('No student records available.')


# 4. TOP 3 PERFORMERS

print('\n' + '=' * 80)
print('TOP PERFORMERS')
print('=' * 80)

# Create a copy of students

top_students = students.copy()

# Sort students manually using nested loops

for i in range(len(top_students)):

    for j in range(i + 1, len(top_students)):

        if top_students[i]['percentage'] < top_students[j]['percentage']:

            top_students[i], top_students[j] = top_students[j], top_students[i]

# Display top 3 students

for i in range(min(3, len(top_students))):

    print(
        f"{i + 1}. {top_students[i]['name']} - "
        f"{top_students[i]['percentage']:.2f}%"
    )


# 5. SUBJECT-WISE ANALYSIS

print('\n' + '=' * 80)
print('SUBJECT WISE ANALYSIS')
print('=' * 80)

if total_students > 0:

    for i in range(5):

        subject_total = 0

        for student in students:
            subject_total += student['marks'][i]

        subject_average = subject_total / total_students

        print(f'Subject {i + 1}: Average = {subject_average:.2f}')

else:
    print('No student records available.')


# 6. SEARCH STUDENT

print('\n' + '=' * 80)

choice = input('\nSearch for a student? (y/n): ').lower()

if choice == 'y':

    search = input('Enter name or roll number: ').strip()

    found = False

    for student in students:

        if (search.lower() == student['name'].lower()
                or search == student['roll']):

            print('\nFound!')
            print(f"Name: {student['name']}")
            print(f"Roll: {student['roll']}")
            print(f"Percentage: {student['percentage']:.2f}%")
            print(f"Grade: {student['grade']}")

            found = True
            break

    if found == False:
        print('Student not found!')


# 7. END

print('\n' + '=' * 80)
print('Thank you for using the system!')
print('=' * 80)
