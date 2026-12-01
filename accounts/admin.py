from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    # This adds your custom fields to the user edit form
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Profile', {'fields': ('role', 'contact_number')}),
    )
    # This shows the role in the user list
    list_display = ['username', 'email', 'role', 'is_staff']

admin.site.register(CustomUser, CustomUserAdmin)