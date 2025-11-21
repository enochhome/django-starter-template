from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.forms import UserCreationForm
from django.utils.translation import gettext_lazy as _

User = get_user_model()


class UserCreateAdminForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['email', 'password1', 'password2', 'name']


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['email', 'name', 'is_active']
    list_filter = ['is_active']
    ordering = ['id']
    search_fields = ['email', 'name']
    add_form = UserCreateAdminForm
    add_fieldsets = (
        (_('계정정보'), {'fields': ['email', 'password1', 'password2']}),
        (_('개인정보'), {'fields': ['name']}),
    )
    fieldsets = [
        (_('계정정보'), {'fields': ['email', 'password']}),
        (_('개인정보'), {'fields': ['name']}),
        (
            _('권한'),
            {
                'fields': (
                    'is_active',
                    'is_staff',
                    'is_superuser',
                )
            },
        ),
    ]
