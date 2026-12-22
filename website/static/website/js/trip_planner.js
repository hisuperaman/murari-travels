document.addEventListener('alpine:init', () => {
	Alpine.store('trip', {
		match: '',
		details: '',

		addDetailsTo(link) {
			const enquiry = [link.dataset.enquiry, this.details].filter(Boolean).join('. ');
			link.href = `${link.href.split('?')[0]}?text=${encodeURIComponent(enquiry)}`;
		},
	});

	Alpine.data('tripPlanner', () => ({
		origin: '',
		destination: '',
		departure: '',
		travellers: 2,

		get details() {
			const from = this.origin ? `From ${this.origin}, ` : '';
			const date = this.departure ? `leaving on ${this.departure}, ` : '';
			return `${from}${date}${this.travellers} ${this.travellers === 1 ? 'person' : 'people'}`;
		},

		get message() {
			return `Hi, I'd like to plan a trip${this.destination && ` to ${this.destination}`}. ${this.details}`;
		},

		packageCard() {
			return document.querySelector(`[data-package="${CSS.escape(this.destination)}"]`);
		},

		// A destination without a package has nothing to show, so the form goes on to WhatsApp.
		search(event) {
			const card = this.packageCard();
			if (this.destination && !card) return;

			event.preventDefault();
			this.$store.trip.match = this.destination;
			this.$store.trip.details = this.details;
			if (card) {
				card.scrollIntoView({ block: 'center', inline: 'center' });
				card.focus({ preventScroll: true });
			} else {
				document.getElementById('india').scrollIntoView();
			}
		},
	}));
});
