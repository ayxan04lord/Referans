/**
 * Enhanced About Page JavaScript
 * Профессиональные анимации, динамические счетчики и частицы
 */

(function() {
    'use strict';

    // ═══════════════════════════════════════════════════════════
    // PARTICLES GENERATOR
    // ═══════════════════════════════════════════════════════════
    
    function createParticles(container, count = 50) {
        const wrapper = document.createElement('div');
        wrapper.className = 'particles-wrapper';
        
        for (let i = 0; i < count; i++) {
            const particle = document.createElement('div');
            particle.className = 'particle';
            
            // Случайные параметры для каждой частицы
            const size = Math.random() * 60 + 20; // 20-80px
            const startPos = Math.random() * 100; // 0-100%
            const duration = Math.random() * 15 + 10; // 10-25s
            const delay = Math.random() * 5; // 0-5s
            
            particle.style.cssText = `
                width: ${size}px;
                height: ${size}px;
                left: ${startPos}%;
                animation-duration: ${duration}s;
                animation-delay: ${delay}s;
            `;
            
            wrapper.appendChild(particle);
        }
        
        container.insertBefore(wrapper, container.firstChild);
    }

    // ═══════════════════════════════════════════════════════════
    // ANIMATED COUNTER
    // ═══════════════════════════════════════════════════════════
    
    function animateCounter(element, target, duration = 2000) {
        const start = 0;
        const startTime = performance.now();
        
        // Определяем, есть ли символы после числа (например, +, %)
        const suffix = target.match(/[+%]/g)?.join('') || '';
        const numericValue = parseInt(target.replace(/[^\d]/g, ''));
        
        function update(currentTime) {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            
            // Easing function (easeOutExpo)
            const easeProgress = progress === 1 ? 1 : 1 - Math.pow(2, -10 * progress);
            
            const current = Math.floor(easeProgress * numericValue);
            element.textContent = current + suffix;
            element.classList.add('counting');
            
            if (progress < 1) {
                requestAnimationFrame(update);
            } else {
                element.classList.remove('counting');
            }
        }
        
        requestAnimationFrame(update);
    }

    // ═══════════════════════════════════════════════════════════
    // INTERSECTION OBSERVER - для запуска анимаций при скролле
    // ═══════════════════════════════════════════════════════════
    
    function setupScrollReveal() {
        const observerOptions = {
            threshold: 0.15,
            rootMargin: '0px 0px -50px 0px'
        };
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('revealed');
                    
                    // Запуск счетчика для статистики
                    if (entry.target.classList.contains('stat-card')) {
                        const valueElement = entry.target.querySelector('.stat-value');
                        if (valueElement && !valueElement.classList.contains('counted')) {
                            valueElement.classList.add('counted');
                            const targetValue = valueElement.textContent.trim();
                            animateCounter(valueElement, targetValue, 2500);
                        }
                    }
                    
                    // Отключаем наблюдение после первой анимации
                    observer.unobserve(entry.target);
                }
            });
        }, observerOptions);
        
        // Добавляем класс reveal-on-scroll к элементам
        document.querySelectorAll('.stat-card, .mission-vision-card, .certificate-card').forEach(el => {
            el.classList.add('reveal-on-scroll');
            observer.observe(el);
        });
    }

    // ═══════════════════════════════════════════════════════════
    // PARALLAX EFFECT для изображения
    // ═══════════════════════════════════════════════════════════
    
    function setupParallax() {
        const parallaxElements = document.querySelectorAll('.about-image-container');
        
        if (parallaxElements.length === 0) return;
        
        let ticking = false;
        
        function updateParallax() {
            const scrolled = window.pageYOffset;
            
            parallaxElements.forEach(el => {
                const rect = el.getBoundingClientRect();
                const elementTop = rect.top + scrolled;
                const elementHeight = rect.height;
                
                // Проверяем, находится ли элемент в зоне видимости
                if (rect.top < window.innerHeight && rect.bottom > 0) {
                    const parallaxSpeed = 0.3;
                    const yPos = (scrolled - elementTop + window.innerHeight) * parallaxSpeed;
                    
                    const image = el.querySelector('.about-main-image');
                    if (image) {
                        image.style.transform = `translateY(${-yPos * 0.15}px) scale(1.1)`;
                    }
                }
            });
            
            ticking = false;
        }
        
        window.addEventListener('scroll', () => {
            if (!ticking) {
                requestAnimationFrame(updateParallax);
                ticking = true;
            }
        }, { passive: true });
    }

    // ═══════════════════════════════════════════════════════════
    // HOVER 3D EFFECT для карточек
    // ═══════════════════════════════════════════════════════════
    
    function setup3DHoverEffect() {
        const cards = document.querySelectorAll('.stat-card, .mission-vision-card, .certificate-card');
        
        cards.forEach(card => {
            card.addEventListener('mousemove', (e) => {
                const rect = card.getBoundingClientRect();
                const x = e.clientX - rect.left;
                const y = e.clientY - rect.top;
                
                const centerX = rect.width / 2;
                const centerY = rect.height / 2;
                
                const rotateX = (y - centerY) / 10;
                const rotateY = (centerX - x) / 10;
                
                card.style.transform = `
                    perspective(1000px) 
                    rotateX(${rotateX}deg) 
                    rotateY(${rotateY}deg) 
                    translateY(-10px) 
                    scale(1.02)
                `;
            });
            
            card.addEventListener('mouseleave', () => {
                card.style.transform = '';
            });
        });
    }

    // ═══════════════════════════════════════════════════════════
    // SMOOTH SCROLL для якорных ссылок
    // ═══════════════════════════════════════════════════════════
    
    function setupSmoothScroll() {
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function(e) {
                const href = this.getAttribute('href');
                if (href === '#') return;
                
                const target = document.querySelector(href);
                if (target) {
                    e.preventDefault();
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });
    }

    // ═══════════════════════════════════════════════════════════
    // GLOWING CURSOR EFFECT (опционально)
    // ═══════════════════════════════════════════════════════════
    
    function setupGlowingCursor() {
        const aboutMain = document.querySelector('.about-main');
        if (!aboutMain) return;
        
        const glow = document.createElement('div');
        glow.className = 'cursor-glow';
        glow.style.cssText = `
            position: fixed;
            width: 300px;
            height: 300px;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(26, 111, 196, 0.15) 0%, transparent 70%);
            pointer-events: none;
            transform: translate(-50%, -50%);
            transition: opacity 0.3s ease;
            opacity: 0;
            z-index: 9999;
            mix-blend-mode: screen;
        `;
        
        document.body.appendChild(glow);
        
        let mouseX = 0, mouseY = 0;
        let glowX = 0, glowY = 0;
        
        document.addEventListener('mousemove', (e) => {
            mouseX = e.clientX;
            mouseY = e.clientY;
            
            // Показываем свечение только на секции about
            const rect = aboutMain.getBoundingClientRect();
            if (mouseY >= rect.top && mouseY <= rect.bottom) {
                glow.style.opacity = '1';
            } else {
                glow.style.opacity = '0';
            }
        });
        
        // Плавное следование за курсором
        function animateGlow() {
            glowX += (mouseX - glowX) * 0.1;
            glowY += (mouseY - glowY) * 0.1;
            
            glow.style.left = glowX + 'px';
            glow.style.top = glowY + 'px';
            
            requestAnimationFrame(animateGlow);
        }
        
        animateGlow();
    }

    // ═══════════════════════════════════════════════════════════
    // TYPING EFFECT для заголовков (опционально)
    // ═══════════════════════════════════════════════════════════
    
    function setupTypingEffect() {
        const elements = document.querySelectorAll('[data-typing]');
        
        elements.forEach(el => {
            const text = el.textContent;
            el.textContent = '';
            el.style.opacity = '1';
            
            let index = 0;
            const speed = 50;
            
            function type() {
                if (index < text.length) {
                    el.textContent += text.charAt(index);
                    index++;
                    setTimeout(type, speed);
                }
            }
            
            // Запускаем только когда элемент виден
            const observer = new IntersectionObserver((entries) => {
                if (entries[0].isIntersecting) {
                    type();
                    observer.disconnect();
                }
            });
            
            observer.observe(el);
        });
    }

    // ═══════════════════════════════════════════════════════════
    // LOAD MORE ANIMATION для сертификатов
    // ═══════════════════════════════════════════════════════════
    
    function setupStaggerAnimation() {
        const certificates = document.querySelectorAll('.certificate-card');
        
        certificates.forEach((cert, index) => {
            cert.style.opacity = '0';
            cert.style.transform = 'translateY(30px)';
            
            setTimeout(() => {
                cert.style.transition = 'all 0.6s cubic-bezier(0.4, 0, 0.2, 1)';
                cert.style.opacity = '1';
                cert.style.transform = 'translateY(0)';
            }, index * 100);
        });
    }

    // ═══════════════════════════════════════════════════════════
    // ИНИЦИАЛИЗАЦИЯ
    // ═══════════════════════════════════════════════════════════
    
    // ═══════════════════════════════════════════════════════════
    // DECORATIVE RING для изображения
    // ═══════════════════════════════════════════════════════════
    
    function addDecorativeRing() {
        const imageContainer = document.querySelector('.about-image-container');
        if (!imageContainer) return;
        
        const ring = document.createElement('div');
        ring.className = 'decorative-ring';
        imageContainer.appendChild(ring);
    }

    // ═══════════════════════════════════════════════════════════
    // PARTICLE EFFECTS для счетчиков
    // ═══════════════════════════════════════════════════════════
    
    function addStatCardParticles() {
        const statCards = document.querySelectorAll('.stat-card');
        
        statCards.forEach(card => {
            card.addEventListener('mouseenter', () => {
                for (let i = 0; i < 6; i++) {
                    const particle = document.createElement('div');
                    particle.className = 'particle-effect';
                    
                    const angle = (Math.PI * 2 * i) / 6;
                    const distance = 80 + Math.random() * 40;
                    const tx = Math.cos(angle) * distance;
                    const ty = Math.sin(angle) * distance;
                    
                    particle.style.cssText = `
                        --tx: ${tx}px;
                        --ty: ${ty}px;
                        left: 50%;
                        top: 50%;
                        animation-delay: ${i * 0.1}s;
                    `;
                    
                    card.appendChild(particle);
                    
                    setTimeout(() => particle.remove(), 3000);
                }
            });
        });
    }

    // ═══════════════════════════════════════════════════════════
    // CERTIFICATE PARTICLES
    // ═══════════════════════════════════════════════════════════
    
    function addCertificateParticles() {
        const certificates = document.querySelectorAll('.certificate-card');
        
        certificates.forEach(cert => {
            // Добавляем 3 частицы к каждому сертификату
            for (let i = 0; i < 3; i++) {
                const particle = document.createElement('div');
                particle.className = 'cert-particle';
                cert.appendChild(particle);
            }
        });
    }

    function init() {
        // Добавляем декоративное кольцо
        addDecorativeRing();
        
        // Добавляем частицы для сертификатов
        addCertificateParticles();
        
        // Создаем частицы для основной секции
        const aboutMain = document.querySelector('.about-main');
        if (aboutMain) {
            createParticles(aboutMain, 40);
        }
        
        // Создаем частицы для секции статистики
        const statsSection = document.querySelector('.statistics-section');
        if (statsSection) {
            createParticles(statsSection, 25);
        }
        
        // Добавляем эффекты частиц для счетчиков
        addStatCardParticles();
        
        // Запускаем все анимации и эффекты
        setupScrollReveal();
        setupSmoothScroll();
        
        // Проверка поддержки браузером (отключаем сложные эффекты на мобильных)
        const isMobile = /Android|webOS|iPhone|iPad|iPod|BlackBerry|IEMobile|Opera Mini/i.test(navigator.userAgent);
        
        if (!isMobile) {
            setupParallax();
            setup3DHoverEffect();
            // setupGlowingCursor(); // Раскомментируйте для эффекта свечения курсора
        }
        
        // Эффекты доступные и на мобильных
        setupTypingEffect();
        
        // Stagger animation для сертификатов
        setTimeout(setupStaggerAnimation, 500);
        
        // Добавляем класс loaded к body после загрузки
        setTimeout(() => {
            document.body.classList.add('page-loaded');
        }, 100);
    }

    // Запуск после полной загрузки DOM
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

    // ═══════════════════════════════════════════════════════════
    // УТИЛИТЫ
    // ═══════════════════════════════════════════════════════════
    
    // Debounce функция для оптимизации событий
    function debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }
    
    // Throttle функция для оптимизации скролла
    function throttle(func, limit) {
        let inThrottle;
        return function(...args) {
            if (!inThrottle) {
                func.apply(this, args);
                inThrottle = true;
                setTimeout(() => inThrottle = false, limit);
            }
        };
    }

})();
