from django.views.generic import TemplateView

from website.home_content import (
	ABROAD_PACKAGES, DEPARTURE_CITIES, INDIA_PACKAGES, OTHER_DESTINATIONS, REVIEWS,
)


class HomeView(TemplateView):
	template_name = 'website/home.html'
	extra_context = {
		'india_packages': INDIA_PACKAGES,
		'abroad_packages': ABROAD_PACKAGES,
		'other_destinations': OTHER_DESTINATIONS,
		'departure_cities': DEPARTURE_CITIES,
		'reviews': REVIEWS,
	}
