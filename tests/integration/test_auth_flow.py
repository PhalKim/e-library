from django.test import TestCase
from django.urls import reverse

from apps.accounts.models import User

PASSWORD = "a-strong-pass-123"


class AuthenticationFlowTests(TestCase):
    def setUp(self):
        self.member = User.objects.create_user("reader", password=PASSWORD, first_name="Dara")

    def test_anonymous_visitor_is_sent_to_sign_in(self):
        for name in ("dashboard:home", "accounts:profile", "accounts:password_change"):
            url = reverse(name)
            with self.subTest(url=url):
                self.assertRedirects(self.client.get(url), f"{reverse('accounts:login')}?next={url}")

    def test_sign_in_opens_dashboard(self):
        response = self.client.post(reverse("accounts:login"), {"username": "reader", "password": PASSWORD}, follow=True)
        self.assertEqual(response.redirect_chain[-1][0], reverse("dashboard:home"))
        self.assertContains(response, "Welcome, Dara")
        self.assertContains(response, "Member")

    def test_wrong_password_shows_error_and_stays_signed_out(self):
        response = self.client.post(reverse("accounts:login"), {"username": "reader", "password": "wrong-password"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'role="alert"')
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_sign_out_requires_post(self):
        self.client.force_login(self.member)
        self.assertEqual(self.client.get(reverse("accounts:logout")).status_code, 405)
        self.assertIn("_auth_user_id", self.client.session)

        response = self.client.post(reverse("accounts:logout"))
        self.assertRedirects(response, reverse("accounts:login"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_password_change(self):
        self.client.force_login(self.member)
        response = self.client.post(
            reverse("accounts:password_change"),
            {"old_password": PASSWORD, "new_password1": "another-strong-pass-456", "new_password2": "another-strong-pass-456"},
        )
        self.assertRedirects(response, reverse("accounts:password_change_done"))
        self.member.refresh_from_db()
        self.assertTrue(self.member.check_password("another-strong-pass-456"))

    def test_profile_shows_account_details(self):
        self.client.force_login(self.member)
        response = self.client.get(reverse("accounts:profile"))
        self.assertContains(response, "reader")
        self.assertContains(response, "Member")


class RoleAccessTests(TestCase):
    def test_member_cannot_open_admin_or_see_its_link(self):
        member = User.objects.create_user("reader", password=PASSWORD)
        self.client.force_login(member)
        self.assertRedirects(self.client.get(reverse("admin:index")), f"{reverse('admin:login')}?next=/admin/")
        self.assertNotContains(self.client.get(reverse("dashboard:home")), reverse("admin:index"))

    def test_superuser_sees_administration(self):
        admin = User.objects.create_superuser("root", "root@example.com", PASSWORD)
        self.client.force_login(admin)
        self.assertContains(self.client.get(reverse("dashboard:home")), reverse("admin:index"))
        self.assertEqual(self.client.get(reverse("admin:index")).status_code, 200)


class PlatformPageTests(TestCase):
    def test_health_check_reports_database(self):
        response = self.client.get(reverse("healthz"))
        self.assertEqual(response.json(), {"status": "ok", "database": "ok"})

    def test_unknown_page_uses_library_404(self):
        response = self.client.get("/no-such-page/")
        self.assertEqual(response.status_code, 404)
        self.assertContains(response, "We could not find that page", status_code=404)
