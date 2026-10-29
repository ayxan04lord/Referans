/**
 * Micro-interactions and UX Enhancements
 * Микроинтеракции и улучшения пользовательского опыта
 */

(function() {
    'use strict';

    // ── helpers ────────────────────────────────────────────────
    function getLang() {
        const match = document.cookie.match(/(?:^|;\s*)django_language=([^;]+)/);
        return match ? match[1] : 'ru';
    }
    function t(ru, en) { return getLang() === 'en' ? en : ru; }

    // ═══════════════════════════════════════════════════════════
    // RIPPLE EFFECT на кликабельных элементах
    // ═══════════════════════════════════════════════════════════
    
    function createRipple(event) {
        const button = event.currentTarget;
        
        // Удаляем предыдущие ripple эффекты
        const existingRipples = button.querySelectorAll('.ripple');
        existingRipples.forEach(ripple => ripple.remove());
        
        const circle = document.createElement('span');
        const diameter = Math.max(button.clientWidth, button.clientHeight);
        const radius = diameter / 2;
        
        const rect = button.getBoundingClientRect();
        circle.style.width = circle.style.height = `${diameter}px`;
        circle.style.left = `${event.clientX - rect.left - radius}px`;
        circle.style.top = `${event.clientY - rect.top - radius}px`;
        circle.classList.add('ripple');
        
        button.appendChild(circle);
        
        // Удаляем эффект после анимации
        setTimeout(() => circle.remove(), 600);
    }
    
    function setupRippleEffect() {
        const style = document.createElement('style');
        style.textContent = `
            .ripple-container {
                position: relative;
                overflow: hidden;
            }
            
            .ripple {
                position: absolute;
                border-radius: 50%;
                background: rgba(255, 255, 255, 0.5);
                transform: scale(0);
                animation: ripple-animation 0.6s ease-out;
                pointer-events: none;
            }
            
            @keyframes ripple-animation {
                to {
                    transform: scale(4);
                    opacity: 0;
                }
            }
        `;
        document.head.appendChild(style);
        
        const cards = document.querySelectorAll('.stat-card, .mission-vision-card, .certificate-card');
        cards.forEach(card => {
            card.classList.add('ripple-container');
            card.addEventListener('click', createRipple);
        });
    }

    // ═══════════════════════════════════════════════════════════
    // READING PROGRESS BAR
    // ═══════════════════════════════════════════════════════════
    
    function setupReadingProgress() {
        const progressBar = document.createElement('div');
        progressBar.id = 'reading-progress';
        progressBar.style.cssText = `
            position: fixed;
            top: 0;
            left: 0;
            width: 0%;
            height: 4px;
            background: linear-gradient(90deg, var(--primary) 0%, var(--primary-dark) 100%);
            z-index: 9999;
            transition: width 0.15s ease-out;
            box-shadow: 0 2px 4px rgba(26, 111, 196, 0.3);
        `;
        document.body.appendChild(progressBar);
        
        let ticking = false;
        
        function updateProgress() {
            const scrollHeight = document.documentElement.scrollHeight - window.innerHeight;
            const scrolled = window.pageYOffset;
            const progress = (scrolled / scrollHeight) * 100;
            
            progressBar.style.width = `${Math.min(progress, 100)}%`;
            ticking = false;
        }
        
        window.addEventListener('scroll', () => {
            if (!ticking) {
                requestAnimationFrame(updateProgress);
                ticking = true;
            }
        }, { passive: true });
    }

    // ═══════════════════════════════════════════════════════════
    // SMOOTH SECTION NAVIGATION
    // ═══════════════════════════════════════════════════════════
    
    function setupSectionNav() {
        const sections = document.querySelectorAll('section[class*="section"]');
        if (sections.length < 2) return;
        
        const nav = document.createElement('nav');
        nav.id = 'section-nav';
        nav.style.cssText = `
            position: fixed;
            right: 30px;
            top: 50%;
            transform: translateY(-50%);
            z-index: 1000;
            display: flex;
            flex-direction: column;
            gap: 12px;
            opacity: 0;
            transition: opacity 0.3s ease;
        `;
        
        sections.forEach((section, index) => {
            const dot = document.createElement('button');
            dot.className = 'nav-dot';
            dot.setAttribute('aria-label', `Перейти к секции ${index + 1}`);
            dot.style.cssText = `
                width: 12px;
                height: 12px;
                border-radius: 50%;
                border: 2px solid var(--primary);
                background: transparent;
                cursor: pointer;
                transition: all 0.3s ease;
                padding: 0;
            `;
            
            dot.addEventListener('click', () => {
                section.scrollIntoView({ behavior: 'smooth', block: 'start' });
            });
            
            dot.addEventListener('mouseenter', () => {
                dot.style.transform = 'scale(1.5)';
                dot.style.background = 'var(--primary)';
            });
            
            dot.addEventListener('mouseleave', () => {
                dot.style.transform = 'scale(1)';
                if (!dot.classList.contains('active')) {
                    dot.style.background = 'transparent';
                }
            });
            
            nav.appendChild(dot);
        });
        
        document.body.appendChild(nav);
        
        // Показываем навигацию после небольшого скролла
        let visible = false;
        window.addEventListener('scroll', () => {
            if (window.pageYOffset > 300 && !visible) {
                nav.style.opacity = '1';
                visible = true;
            } else if (window.pageYOffset <= 300 && visible) {
                nav.style.opacity = '0';
                visible = false;
            }
            
            // Определяем активную секцию
            sections.forEach((section, index) => {
                const rect = section.getBoundingClientRect();
                const dot = nav.children[index];
                
                if (rect.top <= 200 && rect.bottom >= 200) {
                    dot.classList.add('active');
                    dot.style.background = 'var(--primary)';
                    dot.style.transform = 'scale(1.5)';
                } else {
                    dot.classList.remove('active');
                    if (dot !== document.querySelector('.nav-dot:hover')) {
                        dot.style.background = 'transparent';
                        dot.style.transform = 'scale(1)';
                    }
                }
            });
        }, { passive: true });
        
        // Скрываем на мобильных
        if (window.innerWidth < 768) {
            nav.style.display = 'none';
        }
    }

    // ═══════════════════════════════════════════════════════════
    // TOOLTIP HOVER EFFECTS
    // ═══════════════════════════════════════════════════════════
    
    function setupTooltips() {
        const elements = document.querySelectorAll('[data-tooltip]');
        
        const style = document.createElement('style');
        style.textContent = `
            .custom-tooltip {
                position: fixed;
                background: rgba(30, 45, 61, 0.95);
                color: #fff;
                padding: 8px 14px;
                border-radius: 6px;
                font-size: 0.85rem;
                font-weight: 500;
                pointer-events: none;
                z-index: 10000;
                opacity: 0;
                transform: translateY(10px);
                transition: opacity 0.2s ease, transform 0.2s ease;
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
                white-space: nowrap;
            }
            
            .custom-tooltip.show {
                opacity: 1;
                transform: translateY(0);
            }
            
            .custom-tooltip::before {
                content: '';
                position: absolute;
                top: -4px;
                left: 50%;
                transform: translateX(-50%);
                width: 0;
                height: 0;
                border-left: 6px solid transparent;
                border-right: 6px solid transparent;
                border-bottom: 4px solid rgba(30, 45, 61, 0.95);
            }
        `;
        document.head.appendChild(style);
        
        const tooltip = document.createElement('div');
        tooltip.className = 'custom-tooltip';
        document.body.appendChild(tooltip);
        
        elements.forEach(element => {
            element.addEventListener('mouseenter', (e) => {
                const text = element.getAttribute('data-tooltip');
                tooltip.textContent = text;
                
                const rect = element.getBoundingClientRect();
                tooltip.style.left = `${rect.left + rect.width / 2}px`;
                tooltip.style.top = `${rect.bottom + 10}px`;
                tooltip.style.transform = 'translateX(-50%) translateY(10px)';
                
                setTimeout(() => {
                    tooltip.classList.add('show');
                    tooltip.style.transform = 'translateX(-50%) translateY(0)';
                }, 10);
            });
            
            element.addEventListener('mouseleave', () => {
                tooltip.classList.remove('show');
            });
        });
    }

    // ═══════════════════════════════════════════════════════════
    // LAZY LOAD IMAGES with blur effect
    // ═══════════════════════════════════════════════════════════
    
    function setupLazyLoad() {
        const images = document.querySelectorAll('img[data-src]');
        
        const imageObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.style.filter = 'blur(10px)';
                    img.style.transition = 'filter 0.5s ease';
                    
                    img.src = img.dataset.src;
                    img.onload = () => {
                        img.style.filter = 'blur(0)';
                        img.removeAttribute('data-src');
                    };
                    
                    imageObserver.unobserve(img);
                }
            });
        });
        
        images.forEach(img => imageObserver.observe(img));
    }

    // ═══════════════════════════════════════════════════════════
    // COPY TO CLIPBOARD с уведомлением
    // ═══════════════════════════════════════════════════════════
    
    function setupCopyButtons() {
        const copyButtons = document.querySelectorAll('[data-copy]');
        
        copyButtons.forEach(button => {
            button.addEventListener('click', async () => {
                const textToCopy = button.getAttribute('data-copy');
                
                try {
                    await navigator.clipboard.writeText(textToCopy);
                    showNotification(t('Скопировано!', 'Copied!'), 'success');
                } catch (err) {
                    showNotification(t('Ошибка копирования', 'Copy failed'), 'error');
                }
            });
        });
    }
    
    function showNotification(message, type = 'success') {
        const notification = document.createElement('div');
        notification.style.cssText = `
            position: fixed;
            bottom: 30px;
            right: 30px;
            background: ${type === 'success' ? 'linear-gradient(135deg, #10b981 0%, #059669 100%)' : '#ef4444'};
            color: #fff;
            padding: 14px 20px;
            border-radius: 12px;
            font-size: 0.9rem;
            font-weight: 600;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.3);
            z-index: 10001;
            animation: slideInUp 0.3s ease forwards;
        `;
        
        const style = document.createElement('style');
        style.textContent = `
            @keyframes slideInUp {
                from {
                    transform: translateY(100px);
                    opacity: 0;
                }
                to {
                    transform: translateY(0);
                    opacity: 1;
                }
            }
            
            @keyframes slideOutDown {
                from {
                    transform: translateY(0);
                    opacity: 1;
                }
                to {
                    transform: translateY(100px);
                    opacity: 0;
                }
            }
        `;
        document.head.appendChild(style);
        
        notification.innerHTML = `
            <i class="fa-solid fa-${type === 'success' ? 'check' : 'times'}-circle" style="margin-right: 8px;"></i>
            ${message}
        `;
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.style.animation = 'slideOutDown 0.3s ease forwards';
            setTimeout(() => notification.remove(), 300);
        }, 2000);
    }

    // ═══════════════════════════════════════════════════════════
    // KEYBOARD NAVIGATION
    // ═══════════════════════════════════════════════════════════
    
    function setupKeyboardNav() {
        document.addEventListener('keydown', (e) => {
            // Стрелка вверх - скролл наверх
            if (e.key === 'Home' && e.ctrlKey) {
                e.preventDefault();
                window.scrollTo({ top: 0, behavior: 'smooth' });
            }
            
            // Стрелка вниз - скролл вниз
            if (e.key === 'End' && e.ctrlKey) {
                e.preventDefault();
                window.scrollTo({ top: document.body.scrollHeight, behavior: 'smooth' });
            }
        });
    }

    // ═══════════════════════════════════════════════════════════
    // PERFORMANCE MONITORING (опционально)
    // ═══════════════════════════════════════════════════════════
    
    function logPerformance() {
        if (window.performance && window.performance.timing) {
            window.addEventListener('load', () => {
                setTimeout(() => {
                    const perfData = window.performance.timing;
                    const pageLoadTime = perfData.loadEventEnd - perfData.navigationStart;
                    const connectTime = perfData.responseEnd - perfData.requestStart;
                    const renderTime = perfData.domComplete - perfData.domLoading;
                    
                    console.log('📊 Performance Metrics:');
                    console.log(`⏱️ Page Load Time: ${pageLoadTime}ms`);
                    console.log(`🔌 Connection Time: ${connectTime}ms`);
                    console.log(`🎨 Render Time: ${renderTime}ms`);
                }, 0);
            });
        }
    }

    // ═══════════════════════════════════════════════════════════
    // ИНИЦИАЛИЗАЦИЯ
    // ═══════════════════════════════════════════════════════════
    
    function init() {
        setupRippleEffect();
        setupReadingProgress();
        setupTooltips();
        setupLazyLoad();
        setupCopyButtons();
        setupKeyboardNav();
        
        // Performance monitoring только в dev режиме
        if (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1') {
            logPerformance();
        }
        
        console.log('✨ Micro-interactions loaded');
    }
    
    // Запуск после полной загрузки
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

})();
