from config.database import get_connection
from models.course import Course

class Course_repo:

    def create_course(self,course):
        conn = get_connection()

        cursor = conn.cursor()

        query = """
        INSERT INTO tblcourses(
        c_name ,duration ,package
        )
        VALUES(
        ?,?,?)

        """

        cursor.execute(query,
            (
            course.c_name,
            course.duration,
            course.package))

        conn.commit()

        cursor.close()
        conn.close()