# Student class implementation

class Student:
    def __init__(self, rollno, name, student_class):
        self.rollno = rollno
        self.name = name
        self.student_class = student_class

    def display(self):
        print("\n--- Student Details ---")
        print(f"Roll Number : {self.rollno}")
        print(f"Name        : {self.name}")
        print(f"Class       : {self.student_class}")


# Taking input from user
rollno = int(input("Enter Roll Number: "))
name = input("Enter Name: ")
student_class = input("Enter Class: ")

# Creating object of Student class
student1 = Student(rollno, name, student_class)

# Display details
student1.display()
