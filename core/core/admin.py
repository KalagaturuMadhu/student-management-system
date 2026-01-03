from django.contrib import admin
from .models import StudentProfile, Attendance, AcademicRecord

admin.site.register(StudentProfile)
admin.site.register(Attendance)
admin.site.register(AcademicRecord)
