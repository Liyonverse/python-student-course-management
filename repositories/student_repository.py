from config.database import get_connection

class Student_repo:

    def create_student(self,student):
        conn = get_connection()

        cursor = conn.cursor()

        query = """

        INSERT INTO tblstudent (
        firstname, lastname, dob, email, course, phone
        )
        VALUES (
        ?,?,?,?,?,?
        )
        """

        cursor.execute(query,
            (
            student.firstname,
            student.lastname,
            student.dob,
            student.email,
            student.course,
            student.phone))

        conn.commit()

        cursor.close()
        conn.close()
