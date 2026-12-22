from allauth.account.adapter import DefaultAccountAdapter
from allauth.core import context as allauth_context
from django.contrib.sites.shortcuts import get_current_site
from django.db.transaction import on_commit


class AccountAdapter(DefaultAccountAdapter):

	def send_mail(self, template_prefix: str, email: str, context: dict) -> None:
		"""Sends an account email once the request's changes are saved."""
		request = allauth_context.request
		message = self.render_mail(template_prefix, email, {
			'request': request,
			'email': email,
			'current_site': get_current_site(request),
			**context,
		})
		on_commit(message.send)
