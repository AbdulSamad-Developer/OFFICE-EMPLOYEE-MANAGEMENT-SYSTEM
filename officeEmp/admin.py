from django.contrib import admin
from .models import Role,Department,Employee
admin.site.register(Employee)
admin.site.register(Role)
admin.site.register(Department)
