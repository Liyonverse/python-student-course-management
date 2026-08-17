from config.database import get_connection
from models.student import Student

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


    def show_all_students(self):
        conn = get_connection()
        cursor = conn.cursor()

        query = """

                SELECT * FROM tblstudent

                """

        cursor.execute(query)

        rows =  cursor.fetchall()

        cursor.close()
        conn.close()

        for row in rows:
            student = Student(
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                row[5],
                row[6]
            )

            print(f" Student ID : {student.stu_id}\n Name : {student.firstname} {student.lastname}\n DOB : {student.dob}\n Email : {student.email}\n Course : {student.course}\n Phone Number : {student.phone} \n\n  ")


    def show_thestudent(self,slt_id):
        conn = get_connection()
        cursor = conn.cursor()

        query = """

                SELECT stu_id,firstname, lastname, dob, email, course, phone
                FROM tblstudent
                WHERE stu_id = ?

                """

        cursor.execute(query,slt_id)
        rows = cursor.fetchall()

        conn.close()
        cursor.close()

        for row in rows:
            student = Student(
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                row[5],
                row[6]
            )

        print(f" Student ID : {student.stu_id}\n Name : {student.firstname} {student.lastname}\n DOB : {student.dob}\n Email : {student.email}\n Course : {student.course}\n Phone Number : {student.phone}  ")



    def update_students(self,student,uid):
        conn = get_connection()
        cursor = conn.cursor()

        query = """
                UPDATE tblstudent
                    SET
                        firstname = ?,
                        lastname = ?,
                        dob = ?,
                        email = ?,
                        course = ?,
                        phone =  ?
                WHERE stu_id = ?

                """

        cursor.execute(query,
            (
            student.firstname,
            student.lastname,
            student.dob,
            student.email,
            student.course,
            student.phone,uid))
        cursor.commit()
        

        cursor.close()
        conn.close()

        print("Updated Successfully!")


    def delete_student(self,del_id):
        conn = get_connection()
        cursor = conn.cursor()

        query = """
                DELETE FROM tblstudent
                WHERE stu_id = ?

                """

        cursor.execute(query,del_id)
        cursor.commit()

        conn.close()
        cursor.close()

        print("Deleted Successfully!")
