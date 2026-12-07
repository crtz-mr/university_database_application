from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["University"]

students = db.students.find()

courses = db.courses.find()

grades = db.grades.find()

print("Welcome to University Database Application!")

print()

def print_commands():
    print("Student Commands:")
    print("\t1) Enroll a student")
    print("\t2) Edit student information")
    print("\t3) Remove a student")
    print("Course Commands:")
    print("\t4) Add course")
    print("\t5) Edit course information")
    print("\t6) Remove course")
    print("Grade Commands:")
    print("\t7) Add student grade")
    print("\t8) Edit student grade")
    print("\t9) Remove student grade")

def enroll_student():
    pass

def edit_student():
    pass

def remove_student():
    pass

def add_course():
    pass

def edit_course():
    pass

def remove_course():
    pass

def add_grade():
    pass

def edit_grade():
    pass

def remove_grade():
    pass

print_commands()

while True:
    
    command = input("Type in the command number:")

    if command == "1":
        enroll_student()
    elif command == "2":
        edit_student()
    elif command == "3":
        remove_student()
    elif command == "4":
        add_course()
    elif command == "5":
        edit_course()
    elif command == "6":
        remove_course()
    elif command == "7":
        add_grade()
    elif command == "8":
        edit_grade()
    elif command == "9":
        remove_grade()
    else:
        print("Command does not exist")

print("Goodbye!")

