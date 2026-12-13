from django.contrib import admin

from .models import Department


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    """Lets us view and manage departments in Django's built-in admin panel (/admin)."""

    list_display = ("name", "contact_email", "contact_phone", "date_created", "date_updated")
    search_fields = ("name",)
