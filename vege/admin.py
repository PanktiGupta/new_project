from django.contrib import admin
from .models import *
from django.db.models import Sum
admin.site.register(Receipe)
# Register your models here.
admin.site.register(Student)
admin.site.register(StudentID)
admin.site.register(Department)

class StudentMarkAdmin(admin.ModelAdmin):
    list_display = ['student','subject_name','marks']
admin.site.register(SubjectMarks, StudentMarkAdmin)

class ReportCardAdmin(admin.ModelAdmin):
    list_display = ['student','student_rank', 'total_marks', 'date_of_report_card']
    ordering = ['student_rank']
    def total_marks(self, obj):
        subject_marks = SubjectMarks.objects.filter(student=obj.student)
        marks = (subject_marks.aggregate(marks=Sum('marks')))
        return marks['marks'] if marks['marks'] is not None else 0
        # return subject_marks.aggregate(marks=Sum('marks'))['total_marks']
admin.site.register(ReportCard, ReportCardAdmin)





