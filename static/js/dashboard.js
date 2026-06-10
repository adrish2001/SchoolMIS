const API_BASE = 'http://localhost:5000/api';

document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.getElementById('login-form');
    const logoutBtn = document.getElementById('logout-btn');
    const testApiBtn = document.getElementById('test-api-btn');

    // 1. Handle Login
    loginForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const email = document.getElementById('email').value;
        const password = document.getElementById('password').value;

        try {
            const response = await fetch(`${API_BASE}/login`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email, password })
            });
            const data = await response.json();

            if (data.success) {
                localStorage.setItem('auth_token', data.token);
                showDashboard();
            } else {
                alert('Login failed');
            }
        } catch (err) {
            console.error('Login error:', err);
        }
    });

    // 2. Fetch Protected Route Example
    testApiBtn.addEventListener('click', async () => {
        const token = localStorage.getItem('auth_token');
        const response = await fetch(`${API_BASE}/analytics/dashboard`, {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        const result = await response.json();
        document.getElementById('data-display').textContent = JSON.stringify(result, null, 2);
    });

    // 3. Handle Logout
    logoutBtn.addEventListener('click', () => {
        localStorage.removeItem('auth_token');
        location.reload();
    });
});

function showDashboard() {
    document.getElementById('login-screen').style.display = 'none';
    document.getElementById('dashboard').style.display = 'flex';
}

// Auto-show if logged in
if (localStorage.getItem('auth_token')) {
    showDashboard();
}