// Loaded without `defer` so the saved theme applies before the first paint.
(() => {
	const systemDark = matchMedia('(prefers-color-scheme: dark)');
	// Django admin keeps its own setting under the key `theme`.
	const storageKey = 'site-theme';
	const preferences = ['light', 'system', 'dark'];
	const savedPreference = () => localStorage.getItem(storageKey) ?? 'system';

	function apply() {
		const preference = savedPreference();
		const isDark = preference === 'dark' || (preference === 'system' && systemDark.matches);
		document.documentElement.dataset.theme = isDark ? 'dark' : 'light';
	}

	apply();
	systemDark.addEventListener('change', apply);

	document.addEventListener('alpine:init', () => {
		Alpine.store('theme', {
			preference: savedPreference(),

			advance() {
				this.preference = preferences[(preferences.indexOf(this.preference) + 1) % preferences.length];
				localStorage.setItem(storageKey, this.preference);
				apply();
			},
		});
	});
})();
