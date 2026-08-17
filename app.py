from config.database import get_connection
from models.student import Student
from repositories.student_repository import Student_repo

# student = Student(
#     None,
#     "Spider",
#     "man",
#     "2005-05-10",
#     "spidy@sample.com",
#     "CS",
#     "0712345678"
# )
# uid = 2
# slt_id = 2
del_id = 2

repository = Student_repo()

# repository.create_student(student)

# print("Student added successfully!")

# repository.show_all_students()

# repository.update_students(student,uid)

# repository.show_thestudent(slt_id)

repository.delete_student(del_id)

