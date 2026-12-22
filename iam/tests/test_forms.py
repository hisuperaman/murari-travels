from django.test import RequestFactory, TestCase

from iam.forms import SignupForm

DETAILS = {
	'first_name': 'Asha',
	'last_name': '',
	'email': 'asha@example.com',
	'phone': '+91 62802-06441',
	'password1': 'a-long-passphrase',
}


class SignupFormTest(TestCase):

	def test_saves_the_customers_details(self):
		form = SignupForm(DETAILS)
		self.assertTrue(form.is_valid(), form.errors)

		request = RequestFactory().post('/')
		request.session = {}
		user = form.save(request)

		user.refresh_from_db()
		self.assertEqual((user.first_name, user.email, user.phone), ('Asha', 'asha@example.com', '+916280206441'))
		self.assertTrue(user.check_password('a-long-passphrase'))

	def test_phone_number_is_optional(self):
		form = SignupForm({**DETAILS, 'phone': ''})

		self.assertTrue(form.is_valid(), form.errors)
		self.assertEqual(form.cleaned_data['phone'], '')

	def test_rejects_an_invalid_phone_number(self):
		for phone in ('12345', 'call me please', '1' * 16):
			with self.subTest(phone=phone):
				self.assertIn('phone', SignupForm({**DETAILS, 'phone': phone}).errors)

	def test_rejects_a_weak_password(self):
		for password in ('short', '8402759163', 'password123'):
			with self.subTest(password=password):
				self.assertIn('password1', SignupForm({**DETAILS, 'password1': password}).errors)
