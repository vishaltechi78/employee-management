from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.db.models.deletion import ProtectedError
from .models import Department
from .forms import DepartmentForm


# Get one record or raise DoesNotExist
# Department.objects.get(pk=1)

# Get one record or return HTTP 404
# get_object_or_404(Department, pk=1)

# Get all matching records (QuerySet)
# Department.objects.filter(status=True)

# Create your views here.
@login_required
def department_list(request):
    search_query = request.GET.get('q', '').strip()
    departments = Department.objects.all()
    # Search Departments
    if search_query:
        departments = departments.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    # Pagination
    paginator = Paginator(departments, 3)  # Show 3 departments per page
    page_obj = paginator.get_page(request.GET.get('page'))
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
    }
    return render(request, 'departments/department_list.html', context)

@login_required
def department_create(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Department created successfully.')
            return redirect('department_list')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = DepartmentForm()
    return render(request, 'departments/department_form.html', {'form': form, 'title': 'Add Department'})

@login_required
def department_update(request, pk):
    department = get_object_or_404(Department, pk=pk)
    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=department)
        if form.is_valid():
            form.save()
            messages.success(request, 'Department updated successfully.')
            return redirect('department_list')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = DepartmentForm(instance=department)
    return render(request, 'departments/department_form.html', {'form': form, 'title': 'Update Department'})

@login_required
def department_delete(request, pk):
    department = get_object_or_404(Department, pk=pk)
    if request.method == 'POST':
        try:
            department.delete()
            messages.success(request, 'Department deleted successfully.')

        except ProtectedError:
            messages.error(request, 'Cannot delete department because it has associated employees.')
        return redirect('department_list')
    return render(request, 'departments/department_confirm_delete.html', {'department': department, 'title': 'Delete Department'})

@login_required
def department_toggle_status(request, pk):

    if request.method == 'POST':
        department = get_object_or_404(Department, pk=pk)

        department.status = not department.status
        department.save(update_fields=['status', 'updated_at'])

        if department.status:
            messages.success(request, 'Department activated successfully!')
        else:
            messages.success(request, 'Department deactivated successfully!')

    return redirect('department_list')