// accounts/static/accounts/main.js
document.addEventListener('DOMContentLoaded', function () {
    // --- Password Toggle ---
    const passwordInputs = document.querySelectorAll('input[type="password"]');
    const togglePasswordCheckbox = document.getElementById('togglePassword');

    if (togglePasswordCheckbox && passwordInputs.length > 0) {
        togglePasswordCheckbox.addEventListener('change', function () {
            const type = this.checked ? 'text' : 'password';
            passwordInputs.forEach(input => {
                input.type = type;
            });
        });
    }

    // --- Theme Switcher ---
    const themeSwitcher = document.getElementById('theme-switcher');

    function setTheme(theme) {
        if (theme === 'dark') {
            document.body.classList.add('dark-theme');
        } else {
            document.body.classList.remove('dark-theme');
        }
        localStorage.setItem('theme', theme);
        if (themeSwitcher) {
            themeSwitcher.value = theme;
        }
    }

    if (themeSwitcher) {
        themeSwitcher.addEventListener('change', function() {
            setTheme(this.value);
        });
    }

    // Initial theme is set by a script in the HTML head to avoid FOUC.
    // This just ensures the switcher is in the correct state.
    const savedTheme = localStorage.getItem('theme') || 'light';
    if (themeSwitcher) {
        themeSwitcher.value = savedTheme;
    }
});
