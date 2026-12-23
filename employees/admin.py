from django.contrib import admin
from .models import Employee

# Register your models here.
@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email', 'department', 'salary', 'status', 'created_at')
    list_filter = ('department', 'status',)
    search_fields = ('first_name', 'last_name', 'email')
    ordering = ('first_name',)