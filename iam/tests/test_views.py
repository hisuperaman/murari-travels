import re
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

from allauth.account.models import EmailAddress
from allauth.socialaccount.models import SocialAccount
from allauth.socialaccount.providers.google.views import GoogleOAuth2Adapter
from allauth.socialaccount.providers.oauth2.client import OAuth2Client
from django.core import mail
from django.core.cache import cache
from django.test import TestCase, override_settings
from django.urls import reverse

from iam.models import User

PASSWORD = 'a-long-passphrase'
GOOGLE_CONFIGURED = {'google': {'APPS': [{'client_id': 'test-client', 'secret': 'test-secret'}]}}


class AccountTestCase(TestCase):

	def setUp(self):
		# Rate limits are counted in the cache.
		cache.clear()

	def _create_user(self, verified: bool = True) -> User:
		user = User.objects.create_user('asha@example.com', PASSWORD, first_name='Asha')
		EmailAddress.objects.create(user=user, email=user.email, primary=True, verified=verified)
		return user

	def _sign_in(self, password: str = PASSWORD, **extra):
		return self.client.post(reverse('account_login'), {'login': 'asha@example.com', 'password': password, **extra})

	def assertSignedIn(self, user: User):
		self.assertEqual(self.client.session.get('_auth_user_id'), str(user.pk))

	def assertSignedOut(self):
		self.assertNotIn('_auth_user_id', self.client.session)


class SignupTest(AccountTestCase):

	def _sign_up(self):
		with self.captureOnCommitCallbacks(execute=True):
			return self.client.post(reverse('account_signup'), {
				'first_name': 'Asha',
				'last_name': 'Thakur',
				'email': 'asha@example.com',
				'phone': '6280206441',
				'password1': PASSWORD,
			})

	def test_signs_in_after_confirming_the_email(self):
		response = self._sign_up()

		self.assertRedirects(response, reverse('account_email_verification_sent'))
		self.assertSignedOut()

		confirm_url = re.search(r'https?://\S+', mail.outbox[0].body).group()
		self.assertContains(self.client.get(confirm_url), 'Confirm')
		self.client.post(confirm_url)

		self.assertSignedIn(User.objects.get(email='asha@example.com'))

	def test_does_not_reveal_that_an_email_is_taken(self):
		self._create_user()

		response = self._sign_up()

		self.assertRedirects(response, reverse('account_email_verification_sent'))
		self.assertEqual(User.objects.count(), 1)
		self.assertIn('already exists', mail.outbox[0].body)

	def test_ignores_submitted_permissions(self):
		self.client.post(reverse('account_signup'), {
			'first_name': 'Asha', 'email': 'asha@example.com', 'phone': '6280206441', 'password1': PASSWORD,
			'is_staff': 'on', 'is_superuser': 'on',
		})

		user = User.objects.get(email='asha@example.com')
		self.assertFalse(user.is_staff or user.is_superuser)


class LoginTest(AccountTestCase):

	def test_signs_in(self):
		user = self._create_user()

		self.assertRedirects(self._sign_in(), reverse('website:home'))
		self.assertSignedIn(user)

	def test_rejects_a_wrong_password(self):
		self._create_user()

		self.assertContains(self._sign_in('wrong'), 'not correct')
		self.assertSignedOut()

	def test_unconfirmed_email_cannot_sign_in(self):
		self._create_user(verified=False)

		self.assertRedirects(self._sign_in(), reverse('account_email_verification_sent'))
		self.assertSignedOut()

	def test_does_not_redirect_to_another_site(self):
		self._create_user()

		self.assertRedirects(self._sign_in(next='https://evil.example/'), reverse('website:home'))


class LogoutTest(AccountTestCase):

	def test_signs_out_on_post_only(self):
		user = self._create_user()
		self.client.force_login(user)

		self.client.get(reverse('account_logout'))
		self.assertSignedIn(user)

		self.assertRedirects(self.client.post(reverse('account_logout')), reverse('website:home'))
		self.assertSignedOut()


class PasswordResetTest(AccountTestCase):

	def test_sets_a_new_password_from_the_emailed_link(self):
		user = self._create_user()
		with self.captureOnCommitCallbacks(execute=True):
			self.client.post(reverse('account_reset_password'), {'email': user.email})
		reset_url = re.search(r'https?://\S+', mail.outbox[0].body).group()

		form_url = self.client.get(reset_url, follow=True).redirect_chain[-1][0]
		self.client.post(form_url, {'password1': 'another-passphrase', 'password2': 'another-passphrase'})

		user.refresh_from_db()
		self.assertTrue(user.check_password('another-passphrase'))


class GoogleLoginTest(AccountTestCase):

	def _sign_in_with_google(self, email_verified: bool = True):
		profile = {
			'sub': '1234', 'email': 'asha@example.com', 'email_verified': email_verified, 'given_name': 'Asha',
		}

		def complete_login(adapter, request, app, token, **kwargs):
			return adapter.get_provider().sociallogin_from_response(request, profile)

		with (
			override_settings(SOCIALACCOUNT_PROVIDERS=GOOGLE_CONFIGURED),
			patch.object(OAuth2Client, 'get_access_token', return_value={'access_token': 'token'}),
			patch.object(GoogleOAuth2Adapter, 'complete_login', complete_login),
		):
			google_url = self.client.post(reverse('google_login')).url
			state = parse_qs(urlsplit(google_url).query)['state'][0]
			return self.client.get(reverse('google_callback'), {'code': 'code', 'state': state})

	def test_creates_an_account(self):
		self.assertRedirects(self._sign_in_with_google(), reverse('website:home'))

		user = User.objects.get(email='asha@example.com')
		self.assertEqual(user.first_name, 'Asha')
		self.assertSignedIn(user)

	def test_joins_the_account_that_has_the_same_email(self):
		user = self._create_user()

		self._sign_in_with_google()

		self.assertSignedIn(user)
		self.assertTrue(SocialAccount.objects.filter(user=user).exists())
		user.refresh_from_db()
		self.assertTrue(user.check_password(PASSWORD))

	def test_drops_the_password_of_an_unconfirmed_account(self):
		user = self._create_user(verified=False)

		self._sign_in_with_google()

		user.refresh_from_db()
		self.assertFalse(user.has_usable_password())

	def test_unverified_google_email_does_not_open_an_account(self):
		self._create_user()

		self._sign_in_with_google(email_verified=False)

		self.assertSignedOut()

	@override_settings(SOCIALACCOUNT_PROVIDERS={'google': {'APPS': []}})
	def test_button_is_hidden_until_google_is_configured(self):
		self.assertNotContains(self.client.get(reverse('account_login')), 'Continue with Google')

	@override_settings(SOCIALACCOUNT_PROVIDERS=GOOGLE_CONFIGURED)
	def test_login_and_signup_offer_google(self):
		for page in ('account_login', 'account_signup'):
			with self.subTest(page=page):
				self.assertContains(self.client.get(reverse(page)), 'Continue with Google')


class HeaderTest(AccountTestCase):

	def test_offers_sign_in_to_visitors(self):
		response = self.client.get(reverse('website:home'))

		self.assertContains(response, reverse('account_login'))
		self.assertNotContains(response, reverse('account_logout'))

	def test_offers_sign_out_to_customers(self):
		self.client.force_login(self._create_user())

		response = self.client.get(reverse('website:home'))

		self.assertContains(response, reverse('account_logout'))
		self.assertNotContains(response, reverse('account_login'))
