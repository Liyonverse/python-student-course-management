from models.student import Student
import os

class Menu:

    def display(self):
        print("\n================================")
        print("     STUDENT MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

    def get_choice(self):
        return input("Enter your choice: ")

    def ask_student(self,service):
        os.system("cls")


        print("\n------------------------------")
        print("       Add new Student")
        print("--------------------------------")
        f_name = input("First Name : ").strip().title()
        l_name = input("Last Name : ").strip().title()
        date_B = input("DOB : ").strip()
        mail = input("Email : ").strip()
        stream = input("Course : ").strip().title()
        no = input("Phone number : ").strip()

        student = Student(
            None,
            f_name,
            l_name,
            date_B,
            mail,
            stream,
            no
        )

        service.check_creating(student)


    def ask_student_for_update(self,m_id,service):
        os.system("cls")

    
        print("\n------------------------------")
        print("       Add new Student")
        print("--------------------------------")
        f_name = input("First Name : ").strip().title()
        l_name = input("Last Name : ").strip().title()       
        date_B = input("DOB : ").strip()
        mail = input("Email : ").strip()
        stream = input("Course : ").strip()
        no = input("Phone number : ").strip()
    
        student = Student(
            None,
            f_name,                
            l_name,
            date_B,
            mail,
            stream,
            no
                )

        service.check_update(student,m_id)
    
        
        