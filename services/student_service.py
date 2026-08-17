from repositories.student_repository import Student_repo
from models.student import Student
import datetime

class Student_services:
    def __init__(self,student):
        self.student_repo = Student_repo()
        self.student = student


    def check_creating(self,student):

        if not self.student.firstname:
            raise ValueError("First name is required!")

        if not self.student.lastname:
            raise ValueError("Last name is required!")

        if not self.student.dob :
            raise ValueError("DOB must be this format (yyyy-mm-dd)")

        if not self.student.email:
            raise ValueError("Email is required!")

        if not self.student.course:
            raise ValueError("Course is required!")

        if not self.student.phone:
            raise ValueError("Valid phone number is required!")

        self.student_repo.create_student(student)


    def check_all_view(self):
        return self.student_repo.show_all_students()


    def check_show_thestudent(self,slt_id):
        if slt_id <= 0 :
            raise ValueError("Give a Valid ID!")
        self.student_repo.show_thestudent(slt_id)


    def check_update(self,student):
        if not self.student.firstname:
            raise ValueError("First name is required!")
        
        if not self.student.lastname:
            raise ValueError("Last name is required!")
        
        if self.student.dob is not datetime:
            raise ValueError("DOB must be this format (yyyy-mm-dd)")
        
        if not self.student.email:
            raise ValueError("Email is required!")
        
        if not self.student.course:
            raise ValueError("Course is required!")
        
        if not self.student.phone:
            raise ValueError("Valid phone number is required!")
        
        self.student_repo.update_students(student)


    def check_delete(self,del_id):
        if del_id <= 0 :
            raise ValueError("Give a valid ID!")
        self.student_repo.delete_student(del_id)
        