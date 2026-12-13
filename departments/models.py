from django.db import models


class Department(models.Model):
    """One department record. Django turns this class into a MySQL table."""

    # The ID is added automatically by Django (an auto-increasing number),
    # so we don't need to write it here.

    name = models.CharField(max_length=100, unique=True)  # no two departments can share a name
    description = models.TextField(blank=True)  # optional, can be left empty
    contact_email = models.EmailField()  # Django checks it looks like a real email
    contact_phone = models.CharField(max_length=20)  # text, so "+234..." and leading zeros are kept
    date_created = models.DateTimeField(auto_now_add=True)  # set once, when the record is first saved
    date_updated = models.DateTimeField(auto_now=True)  # refreshed every time the record is saved

    class Meta:
        ordering = ["name"]  # show departments in alphabetical order

    def __str__(self):
        # What a department is called when Django displays it (e.g. in the admin panel)
        return self.name
