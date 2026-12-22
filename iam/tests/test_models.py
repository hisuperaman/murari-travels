from django.contrib.auth import authenticate
from django.db import IntegrityError
from django.test import TestCase

from iam.models import User


class UserTest(TestCase):

	def test_signs_in_with_email_in_any_case(self):
		user = User.objects.create_user('Asha@Example.com', 'a-long-passphrase')

		self.assertEqual(authenticate(username='asha@example.com', password='a-long-passphrase'), user)

	def test_email_is_unique_ignoring_case(self):
		User.objects.create_user('asha@example.com')

		with self.assertRaises(IntegrityError):
			User.objects.create_user('ASHA@example.com')

	def test_email_is_required(self):
		with self.assertRaises(ValueError):
			User.objects.create_user('')

	def test_phone_must_be_digits(self):
		with self.assertRaises(IntegrityError):
			User.objects.create_user('asha@example.com', phone='call me')

	def test_new_user_has_no_admin_access(self):
		user = User.objects.create_user('asha@example.com')

		self.assertFalse(user.is_staff or user.is_superuser)

	def test_superuser_has_admin_access(self):
		user = User.objects.create_superuser('admin@example.com', 'a-long-passphrase')

		self.assertTrue(user.is_staff and user.is_superuser)
