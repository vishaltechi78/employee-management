from django.contrib import admin
from .models import Department

# Register your models here.
@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('id','name', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('name',)
    ordering = ('name',)