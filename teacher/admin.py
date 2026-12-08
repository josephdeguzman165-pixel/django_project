from django.contrib import admin

from .models import Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['teacher_id', 'first_name', 'last_name', 'email', 'subject', 'department']
    search_fields = ['first_name', 'last_name', 'email']
    readonly_fields = ['teacher_id']
