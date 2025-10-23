import re # Regular expression module for email validation
# Student class definition
class Student: # Student class to manage student information and grades
    def __init__(self, name, email, grades): # Constructor to initialize student attributes
        self.name = name
        self.email = email
        self.grades = grades 
    # Method to add a grade to the student's grade list
    def add_grade(self, grade): # Add a new grade to the grades list
        self.grades.append(grade) # Append the new grade to the grades list
    # Method to calculate the average of the student's grades
    
    def get_average(self): # Calculate and return the average grade
        return sum(self.grades) / len(self.grades) # Return the average of the grades
    # Method to display student information
    
    def display_info(self): # Display the student's information
        print(f"Name:", self.name) # Print the student's name
        print(f"Email:", self.email) # Print the student's email
        print(f"Grades:",self.grades) # Print the student's grades
    # Method to return grades as a tuple
    
    def grades_tuple(self): # Return the grades as an immutable tuple
        return tuple(self.grades) # Convert the grades list to a tuple and return it
# Creating student instances and demonstrating functionality
student1 = Student("Alice", "alice@example.com", [85, 90, 78]) # Create first student instance
student1.add_grade(92) # Add a new grade
student1.add_grade(88) # Add another new grade
average = student1.get_average() # Calculate average grade
print(f"Average Grade:", average) # Print average grade
student1.display_info() # Display student information
# Creating second student instance
student2 = Student("Bob", "Bob@example.com", [75, 80, 72])
student2.add_grade(82)
student2.add_grade(78)
average = student2.get_average()
print(f"Average Grade:", average)
student2.display_info()
# Creating third student instance
student3 = Student("Tyson", "Tyson@example.com", [95, 88, 92])
student3.add_grade(90)
student3.add_grade(94)
average = student3.get_average()
print(f"Average Grade:", average)
student3.display_info()
# Storing students in a dictionary for easy lookup by email
student_dict = {
    student1.email: student1,
    student2.email: student2,
    student3.email: student3
}
# Function to get student by email
def get_student_by_email(email):
    return student_dict.get(email, None)
# Demonstrating lookup functionality
email_to_lookup = ["alice@example.com", "Bob@example.com", "Tyson@example.com"] # Emails to lookup
for email in email_to_lookup: # Loop through each email
    student = get_student_by_email(email) # Get student by email
    if student:
        print(f"Student found: {student.name}")
    else:
        print("Student not found.")
# Finding unique grades across all students
unique_grades = set() # Initialize an empty set to store unique grades
for student in student_dict.values(): # Loop through each student in the dictionary
    unique_grades.update(student.grades) # Update the set with the student's grades
print("Unique Grades across all students:", unique_grades) # Print the unique grades
# Demonstrating tuple immutability and various tuple operations

try:
    grades1 = student1.grades_tuple() # Get grades as a tuple for student1
    grades2 = student2.grades_tuple() # Get grades as a tuple for student2
    grades3 = student3.grades_tuple() # Get grades as a tuple for student3
    print(f"Grades Tuple for {student1.name}:", grades1)
    print(f"Grades Tuple for {student2.name}:", grades2)
    print(f"Grades Tuple for {student3.name}:", grades3)
    grades1[0] = 100  # Attempting to modify the first element of the tuple (to show immutability)
except Exception as e:
    print("Error:", e) # Catch and print the error message
    print("Tuples are immutable; cannot modify elements.") # Inform about tuple immutability
    student1.grades.pop(2) # Remove the third grade from student1's grades list
    student2.grades.pop(2) # Remove the third grade from student2's grades list
    student3.grades.pop(2) # Remove the third grade from student3's grades list
    print(student1.grades[-1], student2.grades[-1], student3.grades[-1]) # Print the last grade of each student
    print(student1.grades[0], student2.grades[0], student3.grades[0]) # Print the first grade of each student
    print(len(student1.grades), len(student2.grades), len(student3.grades())) # Print the number of grades for each student
    print(sum(1 for grade in student1.grades if grade > 90)) # Count grades > 90 for student1
    print(sum(1 for grade in student2.grades if grade > 90)) # Count grades > 90 for student2
    print(sum(1 for grade in student3.grades if grade > 90)) # Count grades > 90 for student3
# Email validation using regular expressions
emails = [
    "alice@example.com",
    "Bob@example.com",
    "Tyson@example.com"
]
for email in emails: # Loop through each email to validate
    if re.search(r"[\w.-]+@[\w-]+\.[a-z]{2,3}", email): # Regex pattern to validate email format
        print(f"{email} is a valid email address.")
    else:
        print(f"{email} is NOT a valid email address.")