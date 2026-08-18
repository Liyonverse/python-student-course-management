from config.database import get_connection
from models.student import Student
from repositories.student_repository import Student_repo
from services.student_service import Student_services
from ui.menu import Menu
import os
import time 


uid = 2
slt_id = 3
del_id = 3


menu = Menu()

service = Student_services()

repository = Student_repo()


while(True):

    os.system("cls")
    menu.display()
    ans = menu.get_choice()

    if ans == "1":
        menu.ask_student(service)
        print("\nStudent added successfully")
        time.sleep(3)

    elif ans == "2":
        service.check_all_view()
        exit_view = input("Press any key to Exit...")

    elif ans == "3":
        m_id = int(input("ID : "))
        service.check_show_thestudent(m_id)
        exit_view = input("Press any key to Exit...")

    elif ans == "4":
        m_id = int(input("ID : "))
        menu.ask_student_for_update(m_id,service)
        print("\nStudent updated successfully")
        time.sleep(3)

    elif ans == "5":
        m_id = int(input("ID : "))
        service.check_delete(m_id)
        print("\nStudent deleted successfully")
        time.sleep(3)

    elif ans == "0":
        exit

    else:
        print(f"Your choice '{ans}' is Invalid!")


