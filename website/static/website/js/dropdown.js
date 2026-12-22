document.addEventListener('alpine:init', () => {
	Alpine.data('dropdown', () => ({
		open: false,
		value: '',
		activeId: null,

		options() {
			return [...this.$refs.list.querySelectorAll('[role=option]')];
		},

		show() {
			const options = this.options();
			const selected = this.value && options.find(option => option.dataset.value === this.value);
			this.open = true;
			this.$nextTick(() => {
				this.$refs.panel.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
				this.activate(selected || options[0]);
			});
		},

		activate(option) {
			this.activeId = option.id;
			option.scrollIntoView({ block: 'nearest' });
		},

		choose(option) {
			this.value = option.dataset.value;
			this.open = false;
		},

		onKeydown(event) {
			const steps = { ArrowDown: 1, ArrowUp: -1, Home: -Infinity, End: Infinity };
			const opensList = event.key in steps || event.key === 'Enter' || event.key === ' ';
			if (!this.open) {
				if (opensList) {
					event.preventDefault();
					this.show();
				}
				return;
			}

			const options = this.options();
			const index = options.findIndex(option => option.id === this.activeId);
			if (event.key === 'Tab') {
				this.open = false;
			} else if (event.key === 'Escape') {
				event.preventDefault();
				this.open = false;
			} else if (event.key in steps) {
				event.preventDefault();
				this.activate(options[Math.min(Math.max(index + steps[event.key], 0), options.length - 1)]);
			} else if (opensList) {
				event.preventDefault();
				this.choose(options[index]);
			} else if (event.key.length === 1) {
				const typed = event.key.toLowerCase();
				const following = [...options.slice(index + 1), ...options.slice(0, index + 1)];
				const match = following.find(option => option.dataset.value.toLowerCase().startsWith(typed));
				if (match) this.activate(match);
			}
		},
	}));
});
