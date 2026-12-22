from django.contrib.staticfiles.finders import find
from django.test import TestCase
from django.urls import reverse

from website.home_content import ABROAD_PACKAGES, INDIA_PACKAGES


class HomeViewTest(TestCase):

	def test_renders(self):
		response = self.client.get(reverse('website:home'))

		self.assertTemplateUsed(response, 'website/home.html')
		self.assertContains(response, '<title>Murari Travels')

	def test_lists_every_package(self):
		response = self.client.get(reverse('website:home'))

		for package in INDIA_PACKAGES + ABROAD_PACKAGES:
			self.assertContains(response, f'>{package.name}</h3>')

	def test_prices_use_indian_digit_grouping(self):
		response = self.client.get(reverse('website:home'))

		self.assertContains(response, '₹1,89,000')

	def test_package_enquiry_opens_whatsapp_with_its_name(self):
		response = self.client.get(reverse('website:home'))

		self.assertContains(
			response,
			'https://wa.me/916280206441?text=Hi%2C%20I%20want%20to%20know%20more%20about%20this%20package%3A%20Delhi%20and%20Agra',
		)

	def test_package_images_exist(self):
		for package in INDIA_PACKAGES + ABROAD_PACKAGES:
			with self.subTest(package=package.name):
				self.assertIsNotNone(find(package.image))

	def test_offers_light_dark_and_system_themes(self):
		response = self.client.get(reverse('website:home'))

		for theme in ('light', 'dark', 'system'):
			self.assertContains(response, f"$store.theme.preference === '{theme}'")

	def test_search_can_find_every_package(self):
		response = self.client.get(reverse('website:home'))

		for package in INDIA_PACKAGES + ABROAD_PACKAGES:
			with self.subTest(package=package.name):
				self.assertContains(response, f'data-package="{package.name}"', count=1)
				self.assertContains(response, f'data-value="{package.name}"', count=1)

	def test_contact_form_opens_whatsapp(self):
		response = self.client.get(reverse('website:home'))

		self.assertTemplateUsed(response, 'website/partials/contact_form.html')
		self.assertContains(response, 'action="https://wa.me/916280206441"')

	def test_contact_form_asks_for_every_detail(self):
		response = self.client.get(reverse('website:home'))

		for field in ('name', 'phone', 'email', 'message'):
			with self.subTest(field=field):
				self.assertContains(response, f'id="contact-{field}"', count=1)
