from django.contrib.auth.models import AbstractUser
from django.db.models import EmailField, UniqueConstraint
from django.db.models.functions import Lower

from iam.querysets import UserManager


class User(AbstractUser):
	"""A customer or staff member, who signs in with their email address."""
	username = None
	email = EmailField('email address', unique=True)

	USERNAME_FIELD = 'email'
	REQUIRED_FIELDS = []

	objects = UserManager()

	class Meta(AbstractUser.Meta):
		constraints = [
			UniqueConstraint(
				Lower('email'),
				name='unique_user_email_ignoring_case',
				violation_error_message='An account with this email address already exists.',
			),
		]
