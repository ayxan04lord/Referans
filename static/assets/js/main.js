/**
 * Referans Dərman Şirkəti — Əsas JavaScript
 */

// ── Hero Swiper — DOMContentLoaded-dan kənarda, skriptlər yüklənəndən sonra ──
(function initHeroSwiper() {
    const el = document.querySelector('.hero-swiper');
    if (!el) return;

    new Swiper('.hero-swiper', {
        loop: true,
        speed: 900,
        autoplay: {
            delay: 5000,
            disableOnInteraction: false,
            pauseOnMouseEnter: true,
        },
        effect: 'fade',
        fadeEffect: { crossFade: true },
        parallax: true,
        pagination: {
            el: '.hero-pagination',
            clickable: true,
            dynamicBullets: true,
        },
        navigation: {
            prevEl: '.hero-ctrl-prev',
            nextEl: '.hero-ctrl-next',
        },
        on: {
            init: function() {
                // Анимация контента при загрузке
                const activeSlide = this.slides[this.activeIndex];
                if (activeSlide) {
                    const content = activeSlide.querySelector('.hero-content');
                    if (content) {
                        content.style.opacity = '0';
                        setTimeout(() => {
                            content.style.transition = 'opacity 0.8s ease';
                            content.style.opacity = '1';
                        }, 300);
                    }
                }
            },
            slideChange: function() {
                // Анимация при смене слайда
                const activeSlide = this.slides[this.activeIndex];
                if (activeSlide) {
                    const content = activeSlide.querySelector('.hero-content');
                    if (content) {
                        const elements = content.querySelectorAll('.hero-title, .hero-subtitle, .hero-description, .hero-buttons');
                        elements.forEach((el, index) => {
                            el.style.opacity = '0';
                            el.style.transform = 'translateY(30px)';
                            setTimeout(() => {
                                el.style.transition = 'all 0.6s ease';
                                el.style.opacity = '1';
                                el.style.transform = 'translateY(0)';
                            }, index * 150);
                        });
                    }
                }
            }
        }
    });
})();


document.addEventListener('DOMContentLoaded', () => {

    // ── Flash mesajlarını 5 saniyə sonra bağla ───────────────
    document.querySelectorAll('.alert.alert-dismissible').forEach(alert => {
        setTimeout(() => {
            bootstrap.Alert.getOrCreateInstance(alert).close();
        }, 5000);
    });

    // ── Aktiv nav linkini URL-ə görə işarələ ────────────────
    const currentPath = window.location.pathname;
    document.querySelectorAll('.nav-link').forEach(link => {
        const href = link.getAttribute('href');
        if (!href) return;
        if (href !== '/' && currentPath.startsWith(href)) {
            link.classList.add('active');
            link.setAttribute('aria-current', 'page');
        } else if (href === '/' && currentPath === '/') {
            link.classList.add('active');
            link.setAttribute('aria-current', 'page');
        }
    });

    // ── Smooth scroll ────────────────────────────────────────
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', (e) => {
            const target = document.querySelector(anchor.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // ── Scroll-to-top ────────────────────────────────────────
    const scrollBtn = document.getElementById('scrollToTop');
    if (scrollBtn) {
        window.addEventListener('scroll', () => {
            scrollBtn.classList.toggle('d-none', window.scrollY < 300);
        }, { passive: true });
        scrollBtn.addEventListener('click', () => {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    // ── Məhsul kateqoriya filtri ─────────────────────────────
    const urlParams = new URLSearchParams(window.location.search);
    const activeCategory = urlParams.get('category');
    if (activeCategory) {
        document.querySelectorAll('.category-filter-link').forEach(link => {
            const linkCategory = new URLSearchParams(
                link.href.split('?')[1] || ''
            ).get('category');
            if (linkCategory === activeCategory) {
                link.classList.add('fw-bold', 'text-primary');
            }
        });
    }

    // ══════════════════════════════════════════════════════════
    // THEME TOGGLE — Переключатель темы (auto/light/dark)
    // ══════════════════════════════════════════════════════════
    
    const themeToggle = document.getElementById('themeToggle');
    const themeIcon = themeToggle?.querySelector('i');
    
    // Возможные темы
    const themes = ['auto', 'light', 'dark'];
    let currentThemeIndex = 0;
    
    // Получаем сохраненную тему из localStorage
    function getSavedTheme() {
        const saved = localStorage.getItem('theme');
        return saved || 'auto';
    }
    
    // Получаем предпочтение системы
    function getSystemTheme() {
        return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    }
    
    // Применяем тему
    function applyTheme(theme) {
        const actualTheme = theme === 'auto' ? getSystemTheme() : theme;
        
        if (actualTheme === 'dark') {
            document.documentElement.setAttribute('data-theme', 'dark');
        } else {
            document.documentElement.removeAttribute('data-theme');
        }
        
        // Обновляем иконку
        if (themeIcon) {
            if (theme === 'auto') {
                themeIcon.className = 'fa-solid fa-circle-half-stroke';
                themeToggle.title = 'Tema: Avto';
            } else if (theme === 'light') {
                themeIcon.className = 'fa-solid fa-sun';
                themeToggle.title = 'Tema: İşıqlı';
            } else {
                themeIcon.className = 'fa-solid fa-moon';
                themeToggle.title = 'Tema: Qaranlıq';
            }
        }
        
        // Сохраняем в localStorage
        localStorage.setItem('theme', theme);
    }
    
    // Инициализация темы
    const savedTheme = getSavedTheme();
    currentThemeIndex = themes.indexOf(savedTheme);
    applyTheme(savedTheme);
    
    // Переключение темы по клику
    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            currentThemeIndex = (currentThemeIndex + 1) % themes.length;
            const newTheme = themes[currentThemeIndex];
            applyTheme(newTheme);
            
            // Анимация кнопки
            themeToggle.style.transform = 'rotate(360deg)';
            setTimeout(() => {
                themeToggle.style.transform = '';
            }, 600);
        });
    }
    
    // Слушаем изменения системной темы для режима auto
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => {
        const currentTheme = localStorage.getItem('theme') || 'auto';
        if (currentTheme === 'auto') {
            applyTheme('auto');
        }
    });

    // Language is now handled server-side via /set-lang/ view + cookie.
    // No client-side language switching needed.

    console.log('✅ Theme switcher initialized');

});


    // ── Language switcher — simple redirect ──────────────────
    // The server sets the language cookie via /set-lang/?lang=xx&next=...
    // No JS magic needed — just let the <a> href do its job.
    // Only close the dropdown visually before navigating (cosmetic).
    const langDropdownEl = document.getElementById('languageDropdown');
    if (langDropdownEl) {
        document.querySelectorAll('.language-option').forEach(option => {
            option.addEventListener('click', function() {
                // No preventDefault — let the browser follow the href normally.
                // The dropdown will close itself as the page navigates away.
            });
        });
    }