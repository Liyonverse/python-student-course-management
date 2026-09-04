from models.student import Student
from models.course import Course
from repositories.course_repositary import Course_repo
import os

class Menu:

    def main_view(self):
        print("\n================================")
        print("     STUDENT MANAGEMENT SYSTEM")
        print("================================")
        print()
        print("1. Student Operations")
        print("2. Course Operations")
    
    def display(self):
        print("\n================================")
        print("     STUDENT MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("0. Exit")


    def display_course(self):
        print("\n================================")
        print("     STUDENT MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Course")
        print("2. View Course")
        print("3. Search Course")
        print("4. Update Course")
        print("5. Delete Course")
        print("0. Exit")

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
        no = input("Phone number : ").strip()

        Course_repo.Show_course_id()

        stream = int(input("Course ID : "))

        student = Student(
            None,
            f_name,
            l_name,
            date_B,
            mail,
            no,
            stream
        )

        service.check_creating(student)

    def ask_course(self,service):
        os.system("cls")
    
    
        print("\n------------------------------")
        print("       Add new Student")
        print("--------------------------------")
        c_name = input("Course Name : ").strip()
        duration = input("Course duration : ").strip()
        payment = float(input("Total course fee : Rs. "))
        
    
        course = Course(
            None,
            c_name,
            duration,
            payment
        )
        service.check_creating_c(course)
        


    def ask_student_for_update(self,m_id,service):
        os.system("cls")

    
        print("\n------------------------------")
        print("       Add new Student")
        print("--------------------------------")
        f_name = input("First Name : ").strip().title()
        l_name = input("Last Name : ").strip().title()       
        date_B = input("DOB : ").strip()
        mail = input("Email : ").strip()
        no = input("Phone number : ").strip()
        stream = int(input("Course ID : "))
    
        student = Student(
            None,
            f_name,                
            l_name,
            date_B,
            mail,
            no,
            stream,
                )

        service.check_update(student,m_id)


    def ask_course_for_update(self,m_id,service):
        os.system("cls")
    
        
        print("\n------------------------------")
        print("       Add new Student")
        print("--------------------------------")
        c_name = input("Course Name : ").strip()
        duration = input("Course duration : ").strip()
        payment = input("Total course fee : Rs. ")
        
        course = Course(
            None,
            c_name,
            duration,
            payment)

        service.check_update_c(course,m_id)
            
    
        
        