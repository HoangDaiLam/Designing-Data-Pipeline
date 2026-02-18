#Requirements (Class Variables vs Instance Variables) - Task: Student Grade Tracker
"""
Create a Student class that:
- Tracks individual student grades (instance variable)
- Tracks the total number of students created (class variable)
- Tracks all students in a class list (class variable)

Instance Attributes:
- student_id (unique)
- name
- grades (list of scores)

Instance Methods:
- add_grade(score) - adds a grade (0-100)
- get_average() - returns average grade
- get_letter_grade() - returns A/B/C/D/F based on average
- is_passing() - returns True if average >= 60

Class Methods:
- get_total_students() - returns count of all students
- get_class_average() - returns average across all students
- get_top_student() - returns student with highest average
- get_failing_students() - returns list of students below 60

Test with at least 15 students.
"""
#Test case
'''
# 1. Create students
student1 = Student(1, "Alice")
student2 = Student(2, "Bob")
student3 = Student(3, "Charlie")
# ... create 12 more

# 2. Add grades
student1.add_grade(85)
student1.add_grade(90)
student1.add_grade(78)

# 3. Check individual stats
print(student1.get_average())
print(student1.get_letter_grade())

# 4. Check class stats
print(Student.get_total_students())  # Should be 15
print(Student.get_class_average())

# 5. Get top student
top = Student.get_top_student()
print(f"Top student: {top.name} with {top.get_average()}")

# 6. Get failing students
failing = Student.get_failing_students()
'''
#Challenge
'''
What happens if you delete a student object? Does the count decrease?
Create a reset_class() method to clear all students
Add weighted grades (tests worth more than homework)
Track grade trends (improving vs declining)
'''
#Success Criteria
'''
Understands difference between class and instance variables
Can access class variables properly
Class methods work on ALL instances
Each instance maintains separate data
'''