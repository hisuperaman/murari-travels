from allauth.account.forms import SignupForm as BaseSignupForm
from django.contrib.auth.forms import AdminUserCreationForm, UserChangeForm as BaseUserChangeForm
from django.forms import CharField, TextInput

from iam.models import User, validate_phone


class UserCreationForm(AdminUserCreationForm):
	class Meta:
		model = User
		fields = ['email']


class UserChangeForm(BaseUserChangeForm):
	class Meta:
		model = User
		fields = '__all__'


class SignupForm(BaseSignupForm):
	"""Creates a customer account from an email address and password."""
	first_name = CharField(max_length=150, widget=TextInput(attrs={'autocomplete': 'given-name'}))
	last_name = CharField(
		label='Last name (optional)', max_length=150, required=False,
		widget=TextInput(attrs={'autocomplete': 'family-name'}),
	)
	phone = CharField(
		label='Phone number (optional)', max_length=30, required=False,
		widget=TextInput(attrs={'type': 'tel', 'autocomplete': 'tel'}),
	)

	field_order = ['first_name', 'last_name', 'email', 'phone', 'password1']

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.fields['password1'].help_text = 'At least 8 characters, and not only numbers.'

	def clean_phone(self):
		phone = self.cleaned_data['phone'].replace(' ', '').replace('-', '')
		if phone:
			validate_phone(phone)
		return phone

	def save(self, request):
		user = super().save(request)
		user.phone = self.cleaned_data['phone']
		user.save(update_fields=['phone'])
		return user
