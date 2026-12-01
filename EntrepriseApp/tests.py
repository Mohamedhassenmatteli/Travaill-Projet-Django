from django.test import TestCase

from .models import Utilisatuer


class AdminLoginTests(TestCase):
    def test_admin_role_remains_valid_when_login_updates_last_login(self):
        Utilisatuer.objects.create_superuser(
            username="admin-login-test",
            email="admin-login-test@gmail.com",
            password="test-password",
            role="admin",
        )

        self.assertTrue(
            self.client.login(
                username="admin-login-test",
                password="test-password",
            )
        )
