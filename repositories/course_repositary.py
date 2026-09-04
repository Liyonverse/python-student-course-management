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


    def show_all_courses(self):
        conn = get_connection()
        cursor = conn.cursor()
    
        query = """
    
                SELECT * FROM tblcourses

                """
    
        cursor.execute(query)
    
        rows =  cursor.fetchall()
    
        cursor.close()
        conn.close()
    
        for row in rows:
            course = Course(
                row[0],
                row[1],
                row[2],
                row[3]
             )
    
            print(f" \n Cousre ID : {course.c_id}\n Cousre : {course.c_name}\n Duration : {course.duration}\n Total fee : {course.package:,} ")


    def show_thescourse(self,m_id):
        conn = get_connection()
        cursor = conn.cursor()

        query = """    
                SELECT *
                FROM tblcourses
                WHERE course_id = ?
    
                """
    
        cursor.execute(query,m_id)
        rows = cursor.fetchall()
    
        conn.close()
        cursor.close()
    
        for row in rows:
            course = Course(
                row[0],
                row[1],
                row[2],
                row[3]
            )
    
        print(f" \n Cousre ID : {course.c_id}\n Cousre : {course.c_name}\n Duration : {course.duration}\n Total fee : {course.package:,} ")


    def update_courses(self,course,m_id):
        conn = get_connection()
        cursor = conn.cursor()
    
        query = """
                UPDATE tblcourses
                    SET
                        c_name = ?,
                        duration = ?,
                        package = ?
                WHERE course_id = ?
                """
    
        cursor.execute(query,
            (
            course.c_name,
            course.duration,
            course.package,
            m_id))
        cursor.commit()
            
    
        cursor.close()
        conn.close()
    
        print("Updated Successfully!")


    def delete_course(self,m_id):
        conn = get_connection()
        cursor = conn.cursor()
    
        query = """
                DELETE FROM tblcourses
                WHERE course_id = ?
    
                """
    
        cursor.execute(query,m_id)
        cursor.commit()
    
        conn.close()
        cursor.close()
    
        print("Deleted Successfully!")


    def Show_course_id():
        conn = get_connection()
        cursor = conn.cursor()
            
        query = """
            
                SELECT * FROM tblcourses
    
                """
            
        cursor.execute(query)
            
        rows =  cursor.fetchall()
            
        cursor.close()
        conn.close()
            
        for row in rows:
            
            print(f" Cousre : {row[1]} ==>  Cousre ID : {row[0]} ")