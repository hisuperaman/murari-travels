document.addEventListener('alpine:init', () => {
	const dayStart = date => new Date(date.getFullYear(), date.getMonth(), date.getDate());
	const addDays = (date, days) => new Date(date.getFullYear(), date.getMonth(), date.getDate() + days);

	Alpine.data('datePicker', () => ({
		open: false,
		value: '',
		selected: null,
		focused: null,
		month: null,
		today: dayStart(new Date()),

		init() {
			this.focused = this.today;
			this.showMonth(this.today);
		},

		get lastDay() {
			return new Date(this.today.getFullYear() + 1, this.today.getMonth(), this.today.getDate());
		},

		get heading() {
			return this.month.toLocaleDateString('en-IN', { month: 'long', year: 'numeric' });
		},

		get days() {
			const count = new Date(this.month.getFullYear(), this.month.getMonth() + 1, 0).getDate();
			return Array.from({ length: count }, (_, index) => addDays(this.month, index));
		},

		get canGoBack() {
			return this.month > this.today;
		},

		get canGoForward() {
			return new Date(this.month.getFullYear(), this.month.getMonth() + 1, 1) <= this.lastDay;
		},

		label(date) {
			return date.toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric' });
		},

		isSame(one, other) {
			return one?.getTime() === other?.getTime();
		},

		isAllowed(date) {
			return date >= this.today && date <= this.lastDay;
		},

		showMonth(date) {
			this.month = new Date(date.getFullYear(), date.getMonth(), 1);
		},

		changeMonth(step) {
			this.showMonth(new Date(this.month.getFullYear(), this.month.getMonth() + step, 1));
			this.focused = this.days.find(day => this.isAllowed(day));
		},

		show() {
			this.focused = this.selected ?? this.today;
			this.showMonth(this.focused);
			this.open = true;
			this.$nextTick(() => {
				this.$refs.panel.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
				this.focusDay();
			});
		},

		close() {
			this.open = false;
			this.$refs.trigger.focus();
		},

		focusDay() {
			this.$refs.grid.querySelector('[tabindex="0"]').focus({ preventScroll: true });
		},

		choose(date) {
			this.selected = date;
			this.value = date ? this.label(date) : '';
			this.close();
		},

		onGridKeydown(event) {
			const step = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -7, ArrowDown: 7 }[event.key];
			if (!step) return;
			event.preventDefault();
			const target = addDays(this.focused, step);
			if (!this.isAllowed(target)) return;
			this.focused = target;
			this.showMonth(target);
			this.$nextTick(() => this.focusDay());
		},
	}));
});
