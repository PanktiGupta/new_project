from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth import get_user_model
User = get_user_model()
# Create your models here.

class Department(models.Model):
    department = models.CharField(max_length=100)
    
    def __str__(self) -> str:
        return self.department
    
    class Meta:
        ordering = ['department']


class StudentID(models.Model):
    student_id = models.CharField(max_length=100)
    
    def __str__(self) -> str:
        return self.student_id

class StudentManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_deleted = False)
class Student(models.Model):
    student_name = models.CharField(max_length=100)
    student_email = models.EmailField(unique=True)
    student_age = models.IntegerField(default=18)
    student_address = models.TextField()
    department = models.ForeignKey(Department, related_name="depart", on_delete=models.CASCADE)
    student_id = models.OneToOneField(StudentID, related_name="studentid", on_delete=models.CASCADE)
    is_deleted = models.BooleanField(default=False)
    objects = StudentManager()
    admin_objects = models.Manager()
    def __str__(self) -> str:
        return self.student_name
    
    class Meta:
        ordering = ['student_name']
        verbose_name = "student"
    


class SubjectMarks(models.Model):
    student = models.ForeignKey(Student, related_name="subjectmarks", on_delete=models.CASCADE)
    subject_name = models.CharField(
    max_length=100,
    null=False,
    blank=False
    )
    marks = models.IntegerField()

    def __str__(self):
        return f"{self.student.student_name} - {self.subject_name}"
   
class ReceipesManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_deleted = False)
class Receipe(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    receipe_name = models.CharField(max_length=100)
    receipe_image = models.ImageField(upload_to='receipe/', null=True, blank=True)
    receipe_description = models.TextField(null=True, blank=True)
    receipe_view_count = models.IntegerField(default=0)
    is_deleted = models.BooleanField(default=False)
    objects = ReceipesManager()
    admin_objects = models.Manager()


class ReportCard(models.Model):
    student = models.ForeignKey(Student, related_name="studentreportcard", on_delete=models.CASCADE)
    student_rank = models.IntegerField()
    date_of_report_card = models.DateField(auto_created=True, auto_now_add=True)
    def __str__(self):
        return f"{self.student.student_name} - Rank: {self.student_rank}"
    class meta:
        unique_together = ['student_rank' ,'date_of_report_card']
