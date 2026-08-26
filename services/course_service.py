from repositories.course_repositary import Course_repo

class Course_services:
    def __init__(self):
        self.course_repo = Course_repo()


    def check_creating_c(self,course):

        if not course.c_name:
            raise ValueError("Name is required!")

        if not course.duration:
            raise ValueError("Duration is required!")
            
        if course.package < 0:
            raise ValueError("Amount must be positive!")


        self.course_repo.create_course(course)


    def check_all_view_c(self):
        return self.course_repo.show_all_courses()


    def check_show_thescourse(self,m_id):
        if m_id <= 0 :
            raise ValueError("Give a Valid ID!")
        self.course_repo.show_thescourse(m_id)


    def check_update_c(self,course,m_id):
        if m_id <= 0:
            raise ValueError("Give a valid ID!")

        if not course.c_name:
            raise ValueError("Name is required!")
        
        if not course.duration:
            raise ValueError("Duration is required!")
                    
        if course.package < 0:
            raise ValueError("Amount must be positive!")
        
        
        self.course_repo.update_courses(course,m_id)


    def check_delete_c(self,m_id):
        if m_id <= 0 :
            raise ValueError("Give a valid ID!")
        self.course_repo.delete_course(m_id)