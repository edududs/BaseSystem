from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.translation import gettext_lazy as _

from .models import User


class CustomUserAdmin(UserAdmin):
    fieldsets = list(UserAdmin.fieldsets) + [
        (_("Informações Adicionais"), {"fields": ("bio", "birth_date")})
    ]


admin.site.register(User, CustomUserAdmin)
