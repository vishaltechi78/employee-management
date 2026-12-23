from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Employee

# Create your views here.
def employee_list(request):
    search_query = request.GET.get('q', '').strip()
    employees = Employee.objects.all()
    #search Employees
    if search_query:
        employees = employees.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(phone__icontains=search_query)
        )

    #pagination
    paginator = Paginator(employees, 3)  # Show 3 employees per page
    page_obj = paginator.get_page(request.GET.get('page'))
    context = {
        'page_obj': page_obj,
        'search_query': search_query
    }
    return render(request, 'employees/employee_list.html', context)

