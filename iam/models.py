from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.db.models import CharField, CheckConstraint, EmailField, Q, UniqueConstraint
from django.db.models.functions import Lower

from iam.querysets import UserManager

PHONE_PATTERN = r'^\+?[0-9]{10,15}$'
validate_phone = RegexValidator(PHONE_PATTERN, 'This phone number is not valid. Enter 10 to 15 digits.')


class User(AbstractUser):
	"""A customer or staff member, who signs in with their email address."""
	username = None
	email = EmailField('email address', unique=True)
	phone = CharField('phone number', max_length=16, blank=True, validators=[validate_phone])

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
			CheckConstraint(
				condition=Q(phone='') | Q(phone__regex=PHONE_PATTERN),
				name='user_phone_is_valid',
				violation_error_message=validate_phone.message,
			),
		]
