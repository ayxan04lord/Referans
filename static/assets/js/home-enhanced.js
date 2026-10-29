/**
 * Enhanced Home Page JavaScript
 * Профессиональные эффекты для главной страницы
 */

(function() {
    'use strict';

    // ═══════════════════════════════════════════════════════════
    // PARTICLES для секций
    // ═══════════════════════════════════════════════════════════
    
    function createParticles(container, count = 30) {
        const wrapper = document.createElement('div');
        wrapper.className = 'particles-wrapper';
        
        for (let i = 0; i < count; i++) {
            const particle = document.createElement('div');
            particle.className = 'particle';
            
            const size = Math.random() * 60 + 20;
            const startPos = Math.random() * 100;
            const duration = Math.random() * 15 + 10;
            const delay = Math.random() * 5;
            
            particle.style.cssText = `
                width: ${size}px;
                height: ${size}px;
                left: ${startPos}%;
                animation-duration: ${duration}s;
                animation-delay: ${delay}s;
            `;
            
            wrapper.appendChild(particle);
        }
        
        container.style.position = 'relative';
        container.insertBefore(wrapper, container.firstChild);
    }

    // ═══════════════════════════════════════════════════════════
    // ANIMATED COUNTER для статистики
    // ═══════════════════════════════════════════════════════════
    
    function animateCounter(element, target, duration = 2000) {
        const start = 0;
        const startTime = performance.now();
        const suffix = target.match(/[+%]/g)?.join('') || '';
        const numericValue = parseInt(target.replace(/[^\d]/g, ''));
        
        function update(currentTime) {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            const easeProgress = progress === 1 ? 1 : 1 - Math.pow(2, -10 * progress);
            const current = Math.floor(easeProgress * numericValue);
            
            element.textContent = current + suffix;
            element.style.transform = `scale(${1 + (1 - progress) * 0.2})`;
            
            if (progress < 1) {
                requestAnimationFrame(update);
            } else {
                element.style.transform = 'scale(1)';
            }
        }
        
        requestAnimationFrame(update);
    }

    // ═══════════════════════════════════════════════════════════
    // SCROLL REVEAL ANIMATIONS
    // ═══════════════════════════════════════════════════════════
    
    function setupScrollReveal() {
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('revealed');
                    
                    // Анимация счетчиков статистики
                    if (entry.target.classList.contains('about-stat')) {
                        const strong = entry.target.querySelector('strong');
                        if (strong && !strong.classList.contains('counted')) {
                            strong.classList.add('counted');
                            const targetValue = strong.textContent.trim();
                            animateCounter(strong, targetValue, 2000);
                        }
                    }
                    
                    observer.unobserve(entry.target);
                }
            });
        }, observerOptions);
        
        // Добавляем элементы для наблюдения
        document.querySelectorAll('.why-card, .testi-card, .about-stat, .faq-item').forEach(el => {
            el.classList.add('reveal-fade');
            observer.observe(el);
        });
    }

    // ═══════════════════════════════════════════════════════════
    // HERO SLIDER ENHANCEMENTS
    // ═══════════════════════════════════════════════════════════
    
    function enhanceHeroSlider() {
        const heroSlider = document.querySelector('.hero-swiper');
        if (!heroSlider) return;
        
        // Добавляем parallax эффект при скролле
        let ticking = false;
        
        function updateParallax() {
            const scrolled = window.pageYOffset;
            const heroSection = document.querySelector('.hero-slider');
            
            if (heroSection) {
                const heroHeight = heroSection.offsetHeight;
                if (scrolled < heroHeight) {
                    const opacity = 1 - (scrolled / heroHeight) * 0.5;
                    const overlay = document.querySelector('.hero-overlay');
                    if (overlay) {
                        overlay.style.opacity = opacity;
                    }
                }
            }
            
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
    // SMOOTH SCROLL для навигации
    // ═══════════════════════════════════════════════════════════
    
    function setupSmoothScroll() {
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function(e) {
                const href = this.getAttribute('href');
                if (href === '#') return;
                
                const target = document.querySelector(href);
                if (target) {
                    e.preventDefault();
                    const offsetTop = target.offsetTop - 80;
                    window.scrollTo({
                        top: offsetTop,
                        behavior: 'smooth'
                    });
                }
            });
        });
    }

    // ═══════════════════════════════════════════════════════════
    // 3D HOVER EFFECT для карточек
    // ═══════════════════════════════════════════════════════════
    
    function setup3DHoverEffect() {
        const cards = document.querySelectorAll('.why-card, .testi-card');
        
        cards.forEach(card => {
            card.addEventListener('mousemove', (e) => {
                const rect = card.getBoundingClientRect();
                const x = e.clientX - rect.left;
                const y = e.clientY - rect.top;
                
                const centerX = rect.width / 2;
                const centerY = rect.height / 2;
                
                const rotateX = (y - centerY) / 15;
                const rotateY = (centerX - x) / 15;
                
                card.style.transform = `
                    perspective(1000px) 
                    rotateX(${-rotateX}deg) 
                    rotateY(${rotateY}deg) 
                    translateY(-12px)
                    scale(1.02)
                `;
            });
            
            card.addEventListener('mouseleave', () => {
                card.style.transform = '';
            });
        });
    }

    // ═══════════════════════════════════════════════════════════
    // STAGGER ANIMATION для карточек
    // ═══════════════════════════════════════════════════════════
    
    function setupStaggerAnimation() {
        const whyCards = document.querySelectorAll('.why-card');
        
        whyCards.forEach((card, index) => {
            card.style.opacity = '0';
            card.style.transform = 'translateY(30px)';
            
            setTimeout(() => {
                card.style.transition = 'all 0.6s cubic-bezier(0.4, 0, 0.2, 1)';
                card.style.opacity = '1';
                card.style.transform = 'translateY(0)';
            }, index * 100);
        });
    }

    // ═══════════════════════════════════════════════════════════
    // PARTNERS SCROLL SPEED
    // ═══════════════════════════════════════════════════════════
    
    function setupPartnersScroll() {
        const track = document.querySelector('.partners-track');
        if (!track) return;
        
        // Hover для паузы анимации уже в CSS
        // Здесь можем добавить динамическую скорость
        
        track.addEventListener('mouseenter', () => {
            track.style.animationPlayState = 'paused';
        });
        
        track.addEventListener('mouseleave', () => {
            track.style.animationPlayState = 'running';
        });
    }

    // ═══════════════════════════════════════════════════════════
    // FAQ SMOOTH ACCORDION
    // ═══════════════════════════════════════════════════════════
    
    function enhanceFAQ() {
        const faqAccordion = document.getElementById('faqAccordion');
        if (!faqAccordion) return;
        
        // Добавляем плавную анимацию при открытии/закрытии
        const collapseElements = faqAccordion.querySelectorAll('.accordion-collapse');
        
        collapseElements.forEach(collapse => {
            collapse.addEventListener('show.bs.collapse', function() {
                // Добавляем класс для анимации
                const item = this.closest('.faq-item');
                if (item) {
                    item.classList.add('active');
                }
            });
            
            collapse.addEventListener('hide.bs.collapse', function() {
                // Убираем класс
                const item = this.closest('.faq-item');
                if (item) {
                    item.classList.remove('active');
                }
            });
            
            collapse.addEventListener('shown.bs.collapse', function() {
                // Плавный скролл к вопросу после открытия
                const item = this.closest('.faq-item');
                if (item) {
                    const offsetTop = item.offsetTop - 100;
                    if (window.pageYOffset > offsetTop) {
                        setTimeout(() => {
                            window.scrollTo({
                                top: offsetTop,
                                behavior: 'smooth'
                            });
                        }, 100);
                    }
                }
            });
        });
        
        console.log('✓ FAQ accordion initialized');
    }

    // ═══════════════════════════════════════════════════════════
    // TESTIMONIALS АВТОПРОКРУТКА
    // ═══════════════════════════════════════════════════════════
    
    function enhanceTestimonials() {
        const carousel = document.getElementById('testimonialCarousel');
        if (!carousel) return;
        
        // Пауза при hover
        carousel.addEventListener('mouseenter', () => {
            const bsCarousel = bootstrap.Carousel.getInstance(carousel);
            if (bsCarousel) {
                bsCarousel.pause();
            }
        });
        
        carousel.addEventListener('mouseleave', () => {
            const bsCarousel = bootstrap.Carousel.getInstance(carousel);
            if (bsCarousel) {
                bsCarousel.cycle();
            }
        });
    }

    // ═══════════════════════════════════════════════════════════
    // LAZY LOADING для изображений
    // ═══════════════════════════════════════════════════════════
    
    function setupLazyLoad() {
        const images = document.querySelectorAll('img[loading="lazy"]');
        
        if ('loading' in HTMLImageElement.prototype) {
            // Браузер поддерживает native lazy loading
            return;
        }
        
        // Fallback для старых браузеров
        const imageObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    if (img.dataset.src) {
                        img.src = img.dataset.src;
                        img.removeAttribute('data-src');
                    }
                    imageObserver.unobserve(img);
                }
            });
        });
        
        images.forEach(img => imageObserver.observe(img));
    }

    // ═══════════════════════════════════════════════════════════
    // BACK TO TOP BUTTON
    // ═══════════════════════════════════════════════════════════
    
    function setupBackToTop() {
        const button = document.getElementById('scrollToTop');
        if (!button) return;
        
        let visible = false;
        
        window.addEventListener('scroll', () => {
            if (window.pageYOffset > 300 && !visible) {
                button.classList.remove('d-none');
                button.style.opacity = '0';
                setTimeout(() => {
                    button.style.transition = 'opacity 0.3s ease';
                    button.style.opacity = '1';
                }, 10);
                visible = true;
            } else if (window.pageYOffset <= 300 && visible) {
                button.style.opacity = '0';
                setTimeout(() => {
                    button.classList.add('d-none');
                }, 300);
                visible = false;
            }
        }, { passive: true });
        
        button.addEventListener('click', () => {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
    }

    // ═══════════════════════════════════════════════════════════
    // BACK TO TOP BUTTON
    // ═══════════════════════════════════════════════════════════
    
    function setupBackToTop() {
        const button = document.getElementById('scrollToTop');
        if (!button) return;
        
        let visible = false;
        
        window.addEventListener('scroll', () => {
            if (window.pageYOffset > 300 && !visible) {
                button.classList.remove('d-none');
                button.style.opacity = '0';
                setTimeout(() => {
                    button.style.transition = 'opacity 0.3s ease';
                    button.style.opacity = '1';
                }, 10);
                visible = true;
            } else if (window.pageYOffset <= 300 && visible) {
                button.style.opacity = '0';
                setTimeout(() => {
                    button.classList.add('d-none');
                }, 300);
                visible = false;
            }
        }, { passive: true });
        
        button.addEventListener('click', () => {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
    }

    // ═══════════════════════════════════════════════════════════
    // RIPPLE EFFECT на карточках
    // ═══════════════════════════════════════════════════════════
    
    function createRipple(event) {
        const button = event.currentTarget;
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
        setTimeout(() => circle.remove(), 600);
    }
    
    function setupRippleEffect() {
        const cards = document.querySelectorAll('.why-card, .testi-card, .about-stat, .partner-item');
        cards.forEach(card => {
            card.classList.add('ripple-container');
            card.addEventListener('click', createRipple);
        });
    }

    // ═══════════════════════════════════════════════════════════
    // ИНИЦИАЛИЗАЦИЯ
    // ═══════════════════════════════════════════════════════════
    
    function init() {
        // Создаем частицы для ключевых секций
        const aboutSection = document.querySelector('.about-section');
        if (aboutSection) {
            createParticles(aboutSection, 25);
        }
        
        const whyUsSection = document.querySelector('.why-us-section');
        if (whyUsSection) {
            createParticles(whyUsSection, 20);
        }
        
        // Запускаем все эффекты
        setupScrollReveal();
        enhanceHeroSlider();
        setupSmoothScroll();
        setupPartnersScroll();
        enhanceFAQ();
        enhanceTestimonials();
        setupLazyLoad();
        setupBackToTop();
        setupRippleEffect();
        
        // Проверка на мобильные устройства
        const isMobile = /Android|webOS|iPhone|iPad|iPod|BlackBerry|IEMobile|Opera Mini/i.test(navigator.userAgent);
        
        if (!isMobile) {
            setup3DHoverEffect();
        }
        
        // Stagger animation для why-us карточек
        const whyUsCards = document.querySelectorAll('.why-card');
        if (whyUsCards.length > 0) {
            setTimeout(setupStaggerAnimation, 500);
        }
        
        console.log('✨ Home page enhancements loaded');
    }
    
    // Запуск после полной загрузки DOM
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

})();
