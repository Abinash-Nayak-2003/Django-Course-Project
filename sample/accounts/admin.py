from django.contrib import admin
from .models import CustomUser

# Register your models here.
"""
a file that connects with the admin owner page built in django admin site
where we can register this specific apps tables(models) to be handled in the admin site
"""


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ("email", "full_name", "is_staff", "is_active")
    search_fields = ("email", "full_name")
    ordering = ("email",)
    list_filter = ("is_staff", "is_active")
