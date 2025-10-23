# Python Object Assignment

This project demonstrates fundamental Python object-oriented programming concepts, data structures, and error handling through a Student management system.

## Overview

The assignment showcases the implementation of a `Student` class with various methods to manage student information, grades, and demonstrate Python's core features including:

- Object-oriented programming (OOP)
- Data structures (lists, dictionaries, sets, tuples)
- Exception handling
- Regular expressions for email validation
- Data manipulation and analysis

## Features

### Student Class

The `Student` class includes the following functionality:

- **Initialization**: Create a student with name, email, and initial grades
- **Grade Management**: Add new grades to a student's record
- **Grade Analysis**: Calculate average grades
- **Information Display**: Show student details in a formatted way
- **Data Conversion**: Convert grades list to an immutable tuple

### Core Methods

| Method                          | Description                                    |
| ------------------------------- | ---------------------------------------------- |
| `__init__(name, email, grades)` | Initialize a new student object                |
| `add_grade(grade)`              | Add a grade to the student's grades list       |
| `get_average()`                 | Calculate and return the average of all grades |
| `display_info()`                | Print formatted student information            |
| `grades_tuple()`                | Return grades as an immutable tuple            |

### Data Structure Demonstrations

1. **Dictionary Storage**: Students are stored in a dictionary with email as the key
2. **Set Operations**: Unique grades across all students are collected using sets
3. **Tuple Immutability**: Demonstrates that tuples cannot be modified after creation
4. **List Manipulation**: Shows various list operations (append, pop, indexing, length)

## Sample Data

The program creates three sample students:

- **Alice** (alice@example.com): Grades [85, 90, 78, 92, 88]
- **Bob** (Bob@example.com): Grades [75, 80, 72, 82, 78]
- **Tyson** (Tyson@example.com): Grades [95, 88, 92, 90, 94]

## Key Programming Concepts Demonstrated

### 1. Object-Oriented Programming

- Class definition with constructor
- Instance methods and attributes
- Encapsulation of data and behavior

### 2. Data Structures

- **Lists**: Mutable sequences for storing grades
- **Dictionaries**: Key-value pairs for student lookup
- **Sets**: Unique collections for grade analysis
- **Tuples**: Immutable sequences for data protection

### 3. Error Handling

- Try-except blocks to handle tuple modification errors
- Graceful error handling with informative messages

### 4. Regular Expressions

- Email validation using regex patterns
- Pattern matching for data validation

### 5. List Comprehensions and Generators

- Counting grades above threshold using generator expressions
- Efficient data processing techniques

## Code Execution Flow

1. **Student Creation**: Three student objects are instantiated
2. **Grade Addition**: Additional grades are added to each student
3. **Average Calculation**: Grade averages are computed and displayed
4. **Information Display**: Student details are printed
5. **Dictionary Operations**: Students are stored and retrieved by email
6. **Data Analysis**: Unique grades are collected and displayed
7. **Immutability Demo**: Tuple modification is attempted to show immutability
8. **List Operations**: Various list manipulations are performed
9. **Email Validation**: Email addresses are validated using regex

## Running the Program

To run this program:

```bash
python Assignment.py
```

### Prerequisites

- Python 3.x
- No external dependencies required (uses only built-in modules)

## Expected Output

The program will display:

- Average grades for each student
- Student information (name, email, grades)
- Unique grades across all students
- Tuple conversion results
- Error message demonstrating tuple immutability
- List operation results (last element, first element, length, high grade counts)
- Email validation results

## Educational Value

This assignment effectively demonstrates:

- **Beginner Concepts**: Basic OOP, data types, control structures
- **Intermediate Concepts**: Exception handling, regular expressions, data structure operations
- **Best Practices**: Code organization, error handling, data validation

## File Structure

```
PythonObjectAssignment/
├── Assignment.py    # Main program file
└── README.md       # This documentation file
```

## Author

Python Object Assignment - Demonstrating core Python programming concepts through a student management system.
