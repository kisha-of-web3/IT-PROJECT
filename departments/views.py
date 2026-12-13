from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import DepartmentForm
from .models import Department


def department_list(request):
    """READ: show all departments. If the user typed something in the search box, show only matches."""
    query = request.GET.get("q", "").strip()  # the text from the search box ("" if empty)

    departments = Department.objects.all()
    if query:
        # icontains = "name contains this text", ignoring capital/small letters
        departments = departments.filter(name__icontains=query)

    return render(request, "departments/department_list.html", {
        "departments": departments,
        "query": query,
    })


def department_add(request):
    """CREATE: show an empty form; when it is submitted and valid, save a new department."""
    if request.method == "POST":  # the form was submitted
        form = DepartmentForm(request.POST)
        if form.is_valid():
            department = form.save()  # INSERT into MySQL
            messages.success(request, f'"{department.name}" was added successfully.')
            return redirect("department_list")
    else:  # first visit: show an empty form
        form = DepartmentForm()

    return render(request, "departments/department_form.html", {
        "form": form,
        "page_title": "Add department",
        "button_text": "Save department",
    })


def department_edit(request, pk):
    """UPDATE: show the form filled with the department's current details; save the changes."""
    department = get_object_or_404(Department, pk=pk)  # shows "page not found" if the ID doesn't exist

    if request.method == "POST":
        form = DepartmentForm(request.POST, instance=department)
        if form.is_valid():
            form.save()  # UPDATE in MySQL (date_updated refreshes automatically)
            messages.success(request, f'"{department.name}" was updated successfully.')
            return redirect("department_list")
    else:
        form = DepartmentForm(instance=department)

    return render(request, "departments/department_form.html", {
        "form": form,
        "page_title": f"Edit {department.name}",
        "button_text": "Save changes",
        "department": department,
    })


def department_delete(request, pk):
    """DELETE: show an "Are you sure?" page; only delete when the user confirms (POST)."""
    department = get_object_or_404(Department, pk=pk)

    if request.method == "POST":  # the user clicked "Yes, delete"
        name = department.name
        department.delete()  # DELETE from MySQL
        messages.success(request, f'"{name}" was deleted.')
        return redirect("department_list")

    return render(request, "departments/department_confirm_delete.html", {
        "department": department,
    })
