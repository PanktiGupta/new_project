from home.models import Student
import time
def run_this_fun():
    print("This function is running...")
    students = Student.objects.all()
    for student in students:
        print(student.name)
    time.sleep(5)  # Simulate a long-running task
    print("Function has completed.")