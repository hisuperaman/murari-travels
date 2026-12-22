document.addEventListener('alpine:init', () => {
	Alpine.data('contactForm', () => ({
		name: '',
		phone: '',
		email: '',
		message: '',
		errors: { name: '', phone: '', email: '', message: '' },

		get enquiry() {
			const lines = [`Hi, I'm ${this.name.trim()}. ${this.message.trim()}`, `Phone: ${this.phone.trim()}`];
			if (this.email) lines.push(`Email: ${this.email.trim()}`);
			return lines.join('\n');
		},

		reject(field, error) {
			this.errors[field] = error;
			// Cancelling the browser's own error popup also cancels its focus on the first invalid field.
			if (this.$root.querySelector('input:invalid, textarea:invalid') === this.$el) this.$el.focus();
		},
	}));
});
