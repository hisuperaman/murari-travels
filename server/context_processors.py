CONTACT = {
	'phone': '+91 62802 06441',
	'phone_link': '+916280206441',
	'whatsapp_url': 'https://wa.me/916280206441',
	'email': 'info@muraritravels.com',
}


def contact(request):
	"""Expose the agency's contact details to every template."""
	return {'contact': CONTACT}
