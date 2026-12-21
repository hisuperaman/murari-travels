from django.test import TestCase
from django.urls import reverse

from iam.models import User


class UserAdminTest(TestCase):

	def setUp(self):
		self.admin = User.objects.create_superuser('admin@example.com', 'a-long-passphrase')
		self.client.force_login(self.admin)

	def _add_user(self, email: str):
		return self.client.post(reverse('admin:iam_user_add'), {
			'email': email,
			'usable_password': 'true',
			'password1': 'a-long-passphrase',
			'password2': 'a-long-passphrase',
		})

	def test_adds_a_user(self):
		response = self._add_user('asha@example.com')

		user = User.objects.get(email='asha@example.com')
		self.assertRedirects(response, reverse('admin:iam_user_change', args=[user.pk]))

	def test_rejects_an_email_already_used_in_another_case(self):
		response = self._add_user('ADMIN@example.com')

		self.assertContains(response, 'An account with this email address already exists.')
		self.assertEqual(User.objects.count(), 1)

	def test_lists_users(self):
		response = self.client.get(reverse('admin:iam_user_changelist'), {'q': 'admin'})

		self.assertContains(response, 'admin@example.com')
