from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm

from apps.core.forms import BootstrapFormMixin


class LoginForm(BootstrapFormMixin, AuthenticationForm):
    pass


class LibraryPasswordChangeForm(BootstrapFormMixin, PasswordChangeForm):
    pass
