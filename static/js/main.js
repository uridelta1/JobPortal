// JobPortal — Main JS

// Toggle user dropdown
function toggleUserMenu() {
    const dd = document.getElementById('userDropdown');
    if (dd) dd.classList.toggle('open');
}

// Toggle mobile menu
function toggleMobileMenu() {
    const m = document.getElementById('mobileMenu');
    if (m) m.classList.toggle('open');
}

// Close dropdowns when clicking outside
document.addEventListener('click', function(e) {
    const dd = document.getElementById('userDropdown');
    const btn = document.querySelector('.user-avatar-btn');
    if (dd && btn && !btn.contains(e.target)) {
        dd.classList.remove('open');
    }
});

// Auto-dismiss messages after 5 seconds
document.addEventListener('DOMContentLoaded', function () {
    const msgs = document.querySelectorAll('.message');
    msgs.forEach((msg, i) => {
        setTimeout(() => {
            msg.style.opacity = '0';
            msg.style.transform = 'translateX(110%)';
            msg.style.transition = 'all 0.4s ease';
            setTimeout(() => msg.remove(), 400);
        }, 4000 + i * 500);
    });

    // Animate stats numbers on scroll
    const statNums = document.querySelectorAll('.stat-number, .stat-card-num');
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                animateNumber(entry.target);
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.5 });
    statNums.forEach(el => observer.observe(el));

    // Job cards fade-in
    const cards = document.querySelectorAll('.job-card, .stat-card, .location-card, .category-card');
    const cardObserver = new IntersectionObserver((entries) => {
        entries.forEach((entry, i) => {
            if (entry.isIntersecting) {
                setTimeout(() => {
                    entry.target.style.opacity = '1';
                    entry.target.style.transform = 'translateY(0)';
                }, i * 50);
                cardObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1 });
    cards.forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        card.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
        cardObserver.observe(card);
    });
});

function animateNumber(el) {
    const text = el.textContent;
    const num = parseInt(text.replace(/[^0-9]/g, ''));
    if (isNaN(num)) return;
    const suffix = text.replace(/[0-9]/g, '').trim();
    let current = 0;
    const duration = 1200;
    const step = num / (duration / 16);
    const timer = setInterval(() => {
        current = Math.min(current + step, num);
        el.textContent = Math.floor(current).toLocaleString() + suffix;
        if (current >= num) clearInterval(timer);
    }, 16);
}

// CSRF token helper
function getCookie(name) {
    let val = null;
    document.cookie.split(';').forEach(c => {
        if (c.trim().startsWith(name + '=')) val = decodeURIComponent(c.trim().split('=')[1]);
    });
    return val;
}
