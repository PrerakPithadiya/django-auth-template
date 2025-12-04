# accounts/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .forms import CustomUserCreationForm, CustomUserChangeForm
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = CustomUser
    list_display = ['username', 'is_staff', 'is_active',]
    fieldsets = UserAdmin.fieldsets + (
            (None, {'fields': ()}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
            (None, {'fields': ('username',)}),
    )


admin.site.register(CustomUser, CustomUserAdmin)