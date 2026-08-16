from config.database import get_connection
from models.student import Student
from repositories.student_repository import Student_repo

# student = Student(
#     None,
#     "Liyon",
#     "S",
#     "2005-05-30",
#     "liyon@sample.com",
#     "SE",
#     "0712345678"
# )

repository = Student_repo()

# repository.create_student(student)

# print("Student added successfully!")

repository.show_all_students()



