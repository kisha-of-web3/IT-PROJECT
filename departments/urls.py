from django.urls import path

from . import views

urlpatterns = [
    path("", views.department_list, name="department_list"),               # home page = list of departments
    path("add/", views.department_add, name="department_add"),             # add a new department
    path("<int:pk>/edit/", views.department_edit, name="department_edit"), # edit department with this ID
    path("<int:pk>/delete/", views.department_delete, name="department_delete"),  # delete department with this ID
]
