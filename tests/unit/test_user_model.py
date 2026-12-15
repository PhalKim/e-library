from django.db import IntegrityError, transaction
from django.test import TestCase

from apps.accounts.models import User


class UserRoleTests(TestCase):
    def test_superuser_gets_administrator_role(self):
        user = User.objects.create_superuser("root", "root@example.com", "a-strong-pass-123")
        self.assertEqual(user.role, User.Role.ADMIN)
        self.assertTrue(user.is_library_staff)

    def test_new_user_defaults_to_member_without_staff_access(self):
        user = User.objects.create_user("reader", password="a-strong-pass-123")
        self.assertEqual(user.role, User.Role.MEMBER)
        self.assertFalse(user.is_library_staff)

    def test_librarian_is_library_staff(self):
        user = User.objects.create_user("librarian", password="a-strong-pass-123", role=User.Role.LIBRARIAN)
        self.assertTrue(user.is_library_staff)

    def test_admin_access_follows_role(self):
        user = User.objects.create_user("sokha", password="a-strong-pass-123", role=User.Role.ADMIN)
        self.assertTrue(user.is_staff)

        user.role = User.Role.LIBRARIAN
        user.save()
        user.refresh_from_db()
        self.assertFalse(user.is_staff)

    def test_usernames_are_unique_regardless_of_case(self):
        User.objects.create_user("reader", password="a-strong-pass-123")
        with self.assertRaises(IntegrityError), transaction.atomic():
            User.objects.create_user("Reader", password="a-strong-pass-123")

    def test_database_rejects_unknown_role(self):
        user = User.objects.create_user("reader", password="a-strong-pass-123")
        with self.assertRaises(IntegrityError), transaction.atomic():
            User.objects.filter(pk=user.pk).update(role="wizard")
