/**
 * Team Page — частицы, 3D hover, ripple, scroll reveal
 * Swiper не нужен — используем CSS Grid
 */

(function () {
    'use strict';

    /* ────────────────────────────────────────
       PARTICLES
    ──────────────────────────────────────── */
    function initParticles() {
        const page = document.querySelector('.team-page');
        if (!page) return;

        const wrap = document.createElement('div');
        wrap.className = 'team-particles-container';
        page.insertBefore(wrap, page.firstChild);

        for (let i = 0; i < 16; i++) {
            const p = document.createElement('div');
            p.className = 'team-particle';
            const size = Math.random() * 8 + 4;
            p.style.cssText = `
                width:${size}px; height:${size}px;
                left:${Math.random() * 100}%;
                top:${Math.random() * 100}%;
                animation-duration:${(Math.random() * 18 + 14).toFixed(1)}s;
                animation-delay:${(Math.random() * 6).toFixed(1)}s;
                opacity:${(Math.random() * 0.35 + 0.15).toFixed(2)};
            `;
            wrap.appendChild(p);
        }
    }

    /* ────────────────────────────────────────
       3D HOVER — делегирование на страницу
    ──────────────────────────────────────── */
    function init3D() {
        if (window.innerWidth < 992) return;

        const page = document.querySelector('.team-page');
        if (!page) return;

        page.addEventListener('mousemove', e => {
            const card = e.target.closest('.team-card');
            if (!card) return;
            const r  = card.getBoundingClientRect();
            const rx = ((e.clientY - r.top  - r.height / 2) / (r.height / 2)) * 5;
            const ry = ((r.width  / 2 - (e.clientX - r.left)) / (r.width  / 2)) * 5;
            card.style.transform =
                `perspective(900px) rotateX(${rx}deg) rotateY(${ry}deg) translateY(-12px)`;
        });

        page.addEventListener('mouseout', e => {
            const card = e.target.closest('.team-card');
            if (card && !card.contains(e.relatedTarget)) {
                card.style.transform = '';
            }
        });
    }

    /* ────────────────────────────────────────
       RIPPLE
    ──────────────────────────────────────── */
    function initRipple() {
        const page = document.querySelector('.team-page');
        if (!page) return;

        page.addEventListener('click', e => {
            const card = e.target.closest('.team-card');
            if (!card) return;
            const span = document.createElement('span');
            span.className = 'ripple';
            const r    = card.getBoundingClientRect();
            const size = Math.max(r.width, r.height);
            span.style.cssText = `
                width:${size}px; height:${size}px;
                left:${e.clientX - r.left - size / 2}px;
                top:${e.clientY - r.top  - size / 2}px;
            `;
            card.appendChild(span);
            setTimeout(() => span.remove(), 650);
        });
    }

    /* ────────────────────────────────────────
       SCROLL REVEAL — карточки появляются при скролле
    ──────────────────────────────────────── */
    function initScrollReveal() {
        const wraps = document.querySelectorAll('.team-card-wrap');
        if (!wraps.length) return;

        const io = new IntersectionObserver((entries) => {
            entries.forEach(en => {
                if (en.isIntersecting) {
                    en.target.style.animationPlayState = 'running';
                    io.unobserve(en.target);
                }
            });
        }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });

        wraps.forEach(w => {
            w.style.animationPlayState = 'paused';
            io.observe(w);
        });
    }

    /* ────────────────────────────────────────
       INIT
    ──────────────────────────────────────── */
    function init() {
        initParticles();
        init3D();
        initRipple();
        initScrollReveal();
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

}());
