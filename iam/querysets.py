from django.contrib.auth.models import BaseUserManager


class UserManager(BaseUserManager):

	def create_user(self, email: str, password: str | None = None, **extra_fields):
		"""Creates a customer account."""
		if not email:
			raise ValueError('An email address is required.')

		user = self.model(email=self.normalize_email(email), **extra_fields)
		user.set_password(password)
		user.save(using=self._db)
		return user

	def create_superuser(self, email: str, password: str | None = None, **extra_fields):
		"""Creates an account with full access to the admin."""
		return self.create_user(email, password, **{**extra_fields, 'is_staff': True, 'is_superuser': True})

	def get_by_natural_key(self, email: str):
		"""Finds the account for a login email, ignoring case."""
		return self.get(email__iexact=email)
