from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth import get_user_model
from django.utils.translation import gettext_lazy as _

User = get_user_model()


@admin.register(User)
class CustomUserAdmin(BaseUserAdmin):
    """
    Admin configuration for CustomUser model.
    Extends Django's default UserAdmin to include custom fields.
    """
    # Fields to display in the list view
    list_display = ('username', 'email', 'first_name', 'last_name', 'tipo', 'is_staff', 'is_active', 'date_joined')
    list_filter = ('tipo', 'is_staff', 'is_active', 'is_superuser', 'date_joined')
    search_fields = ('username', 'email', 'first_name', 'last_name', 'telefone')
    ordering = ('-date_joined',)
    
    # Fieldsets for the detail/edit view
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        (_('Personal info'), {'fields': ('first_name', 'last_name', 'email', 'telefone')}),
        (_('Permissions'), {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
        }),
        (_('Custom fields'), {'fields': ('tipo',)}),
        (_('Important dates'), {'fields': ('last_login', 'date_joined')}),
    )
    
    # Fieldsets for the add user view
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'tipo'),
        }),
    )
