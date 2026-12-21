from django.test import TestCase
from django.urls import reverse


class HomeViewTest(TestCase):

	def test_renders(self):
		response = self.client.get(reverse('website:home'))

		self.assertTemplateUsed(response, 'website/home.html')
		self.assertContains(response, '<title>Murari Travels')
