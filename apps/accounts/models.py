from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import UserManager as DjangoUserManager
from django.db import models
from django.db.models.functions import Lower


class Role(models.TextChoices):
    ADMIN = "admin", "Administrator"
    LIBRARIAN = "librarian", "Librarian"
    MEMBER = "member", "Member"


class UserManager(DjangoUserManager):
    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault("role", Role.ADMIN)
        return super().create_superuser(username, email, password, **extra_fields)


class User(AbstractUser):
    """A person who signs in to the system.

    Library patrons get a separate Member record in Phase 2; a Member may link
    to a User for self-service, but staff accounts never need one.
    """

    Role = Role

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.MEMBER,
        help_text="Administrators manage accounts in Administration; librarians run the library; members borrow.",
    )

    objects = UserManager()

    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(role__in=Role.values), name="accounts_user_role_valid"),
            models.UniqueConstraint(Lower("username"), name="accounts_user_username_ci_unique"),
        ]

    def save(self, *args, **kwargs):
        # The role is the single source of truth for Django admin access.
        self.is_staff = self.is_superuser or self.role == Role.ADMIN
        super().save(*args, **kwargs)

    @property
    def is_library_staff(self):
        """Administrators and librarians run the library; members only use it."""
        return self.is_superuser or self.role in {Role.ADMIN, Role.LIBRARIAN}
