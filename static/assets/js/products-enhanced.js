/**
 * Enhanced Products Page JavaScript
 * Профессиональные эффекты для страницы продуктов
 */

(function() {
    'use strict';

    // ═══════════════════════════════════════════════════════════
    // PARTICLES для страницы
    // ═══════════════════════════════════════════════════════════
    
    function createParticles(container, count = 20) {
        const wrapper = document.createElement('div');
        wrapper.className = 'particles-wrapper';
        wrapper.style.zIndex = '0';
        
        for (let i = 0; i < count; i++) {
            const particle = document.createElement('div');
            particle.className = 'particle';
            
            const size = Math.random() * 50 + 15;
            const startPos = Math.random() * 100;
            const duration = Math.random() * 12 + 8;
            const delay = Math.random() * 4;
            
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
    // CATEGORY TREE
    // ═══════════════════════════════════════════════════════════
    
    function setupCategoryTree() {
        document.querySelectorAll('.tree-root-head').forEach(head => {
            const targetId = head.dataset.target;
            const children = document.getElementById(targetId);
            const root = head.closest('.tree-root');
            if (!children) return;

            // Автооткрытие активной категории
            if (children.querySelector('.sub-active') || root.classList.contains('root-active')) {
                children.classList.add('is-open');
                root.classList.add('is-open');
            }

            head.addEventListener('click', () => toggle(root, children));
            head.addEventListener('keydown', e => {
                if (e.key === 'Enter' || e.key === ' ') {
                    e.preventDefault();
                    toggle(root, children);
                }
            });
        });

        function toggle(root, children) {
            const isOpen = children.classList.contains('is-open');
            
            // Закрываем все остальные
            document.querySelectorAll('.tree-children.is-open').forEach(c => {
                if (c !== children) {
                    c.classList.remove('is-open');
                    c.closest('.tree-root').classList.remove('is-open');
                }
            });
            
            if (!isOpen) {
                children.classList.add('is-open');
                root.classList.add('is-open');
            } else {
                children.classList.remove('is-open');
                root.classList.remove('is-open');
            }
        }
    }

    // ═══════════════════════════════════════════════════════════
    // PRODUCT CARDS HOVER 3D
    // ═══════════════════════════════════════════════════════════
    
    function setup3DHoverEffect() {
        const cards = document.querySelectorAll('.prod-card');
        
        cards.forEach(card => {
            card.addEventListener('mousemove', (e) => {
                const rect = card.getBoundingClientRect();
                const x = e.clientX - rect.left;
                const y = e.clientY - rect.top;
                
                const centerX = rect.width / 2;
                const centerY = rect.height / 2;
                
                const rotateX = (y - centerY) / 20;
                const rotateY = (centerX - x) / 20;
                
                card.style.transform = `
                    perspective(1000px) 
                    rotateX(${-rotateX}deg) 
                    rotateY(${rotateY}deg) 
                    translateY(-10px)
                    rotate(1deg)
                `;
            });
            
            card.addEventListener('mouseleave', () => {
                card.style.transform = '';
            });
        });
    }

    // ═══════════════════════════════════════════════════════════
    // RIPPLE EFFECT на карточках
    // ═══════════════════════════════════════════════════════════
    
    function createRipple(event) {
        const card = event.currentTarget;
        const existingRipples = card.querySelectorAll('.ripple');
        existingRipples.forEach(ripple => ripple.remove());
        
        const circle = document.createElement('span');
        const diameter = Math.max(card.clientWidth, card.clientHeight);
        const radius = diameter / 2;
        
        const rect = card.getBoundingClientRect();
        circle.style.width = circle.style.height = `${diameter}px`;
        circle.style.left = `${event.clientX - rect.left - radius}px`;
        circle.style.top = `${event.clientY - rect.top - radius}px`;
        circle.classList.add('ripple');
        
        card.appendChild(circle);
        setTimeout(() => circle.remove(), 600);
    }
    
    function setupRippleEffect() {
        const cards = document.querySelectorAll('.prod-card');
        cards.forEach(card => {
            card.classList.add('ripple-container');
            card.addEventListener('click', createRipple);
        });
    }

    // ═══════════════════════════════════════════════════════════
    // SEARCH INPUT DEBOUNCE
    // ═══════════════════════════════════════════════════════════
    
    function setupSearchDebounce() {
        const searchInput = document.querySelector('.prod-search-input');
        if (!searchInput) return;
        
        let timeout;
        searchInput.addEventListener('input', (e) => {
            clearTimeout(timeout);
            timeout = setTimeout(() => {
                const form = searchInput.closest('form');
                if (form && e.target.value.length > 2 || e.target.value.length === 0) {
                    form.submit();
                }
            }, 800);
        });
    }

    // ═══════════════════════════════════════════════════════════
    // FILTER ANIMATION
    // ═══════════════════════════════════════════════════════════
    
    function setupFilterAnimation() {
        const filterSelects = document.querySelectorAll('.prod-filter-select');
        
        filterSelects.forEach(select => {
            select.addEventListener('change', () => {
                // Добавляем loading состояние
                select.style.opacity = '0.5';
                select.style.pointerEvents = 'none';
                
                // Показываем индикатор загрузки
                const loader = document.createElement('div');
                loader.style.cssText = `
                    position: fixed;
                    top: 50%;
                    left: 50%;
                    transform: translate(-50%, -50%);
                    background: rgba(255, 255, 255, 0.95);
                    padding: 20px 40px;
                    border-radius: 16px;
                    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
                    z-index: 9999;
                    font-weight: 600;
                    color: var(--primary);
                `;
                loader.innerHTML = '<i class="fa-solid fa-spinner fa-spin me-2"></i>Yüklənir...';
                document.body.appendChild(loader);
            });
        });
    }

    // ═══════════════════════════════════════════════════════════
    // SCROLL REVEAL для карточек
    // ═══════════════════════════════════════════════════════════
    
    function setupScrollReveal() {
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.style.opacity = '1';
                    entry.target.style.transform = 'translateY(0)';
                    observer.unobserve(entry.target);
                }
            });
        }, observerOptions);
        
        document.querySelectorAll('.prod-card').forEach(card => {
            observer.observe(card);
        });
    }

    // ═══════════════════════════════════════════════════════════
    // SIDEBAR SCROLL SHADOW
    // ═══════════════════════════════════════════════════════════
    
    function setupSidebarScroll() {
        const sidebar = document.querySelector('.prod-sidebar');
        if (!sidebar) return;
        
        let lastScroll = 0;
        
        window.addEventListener('scroll', () => {
            const currentScroll = window.pageYOffset;
            
            if (currentScroll > 100) {
                sidebar.style.boxShadow = '0 4px 20px rgba(26, 111, 196, 0.08)';
            } else {
                sidebar.style.boxShadow = 'none';
            }
            
            lastScroll = currentScroll;
        }, { passive: true });
    }

    // ═══════════════════════════════════════════════════════════
    // SMOOTH SCROLL TO TOP при пагинации
    // ═══════════════════════════════════════════════════════════
    
    function setupPaginationScroll() {
        const paginationLinks = document.querySelectorAll('.prod-pagination .page-link');
        
        paginationLinks.forEach(link => {
            link.addEventListener('click', (e) => {
                const gridHeader = document.querySelector('.prod-grid-header');
                if (gridHeader) {
                    setTimeout(() => {
                        const offsetTop = gridHeader.offsetTop - 100;
                        window.scrollTo({
                            top: offsetTop,
                            behavior: 'smooth'
                        });
                    }, 100);
                }
            });
        });
    }

    // ═══════════════════════════════════════════════════════════
    // ACTIVE CATEGORY HIGHLIGHT
    // ═══════════════════════════════════════════════════════════
    
    function setupActiveCategoryHighlight() {
        const activeLink = document.querySelector('.tree-sub-link.sub-active');
        if (activeLink) {
            // Прокручиваем к активной категории
            setTimeout(() => {
                activeLink.scrollIntoView({
                    behavior: 'smooth',
                    block: 'nearest'
                });
            }, 500);
        }
    }

    // ═══════════════════════════════════════════════════════════
    // PRODUCT COUNT ANIMATION
    // ═══════════════════════════════════════════════════════════
    
    function getLang() {
        const match = document.cookie.match(/(?:^|;\s*)django_language=([^;]+)/);
        return match ? match[1] : 'ru';
    }

    function animateProductCount() {
        const countPill = document.querySelector('.prod-count-pill');
        if (!countPill) return;
        
        const text = countPill.textContent;
        const match = text.match(/\d+/);
        if (!match) return;
        
        const lang = getLang();
        const label = lang === 'en' ? 'products' : 'продуктов';

        const targetNumber = parseInt(match[0]);
        const duration = 1000;
        const startTime = performance.now();
        
        function update(currentTime) {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            const easeProgress = 1 - Math.pow(1 - progress, 3);
            const current = Math.floor(easeProgress * targetNumber);
            
            countPill.textContent = `${current} ${label}`;
            
            if (progress < 1) {
                requestAnimationFrame(update);
            }
        }
        
        requestAnimationFrame(update);
    }

    // ═══════════════════════════════════════════════════════════
    // KEYBOARD NAVIGATION
    // ═══════════════════════════════════════════════════════════
    
    function setupKeyboardNav() {
        let focusedCardIndex = -1;
        const cards = Array.from(document.querySelectorAll('.prod-card'));
        
        document.addEventListener('keydown', (e) => {
            // Только если не в input
            if (document.activeElement.tagName === 'INPUT') return;
            
            if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
                e.preventDefault();
                
                if (e.key === 'ArrowRight') {
                    focusedCardIndex = Math.min(focusedCardIndex + 1, cards.length - 1);
                } else {
                    focusedCardIndex = Math.max(focusedCardIndex - 1, 0);
                }
                
                if (cards[focusedCardIndex]) {
                    cards[focusedCardIndex].focus();
                    cards[focusedCardIndex].scrollIntoView({
                        behavior: 'smooth',
                        block: 'nearest'
                    });
                }
            }
            
            if (e.key === 'Enter' && focusedCardIndex >= 0) {
                cards[focusedCardIndex].click();
            }
        });
        
        // Делаем карточки focusable
        cards.forEach((card, index) => {
            card.setAttribute('tabindex', '0');
            card.addEventListener('focus', () => {
                focusedCardIndex = index;
            });
        });
    }

    // ═══════════════════════════════════════════════════════════
    // ИНИЦИАЛИЗАЦИЯ
    // ═══════════════════════════════════════════════════════════
    
    function init() {
        // Частицы отключены для уменьшения пустого пространства
        // const productsPage = document.querySelector('.products-page');
        // if (productsPage) {
        //     createParticles(productsPage, 15);
        // }
        
        // Запускаем все функции
        setupCategoryTree();
        setupRippleEffect();
        setupSearchDebounce();
        setupFilterAnimation();
        setupScrollReveal();
        setupSidebarScroll();
        setupPaginationScroll();
        setupActiveCategoryHighlight();
        setupKeyboardNav();
        
        // Анимация счетчика
        setTimeout(animateProductCount, 300);
        
        // 3D эффект только на desktop
        const isMobile = /Android|webOS|iPhone|iPad|iPod|BlackBerry|IEMobile|Opera Mini/i.test(navigator.userAgent);
        
        if (!isMobile) {
            setup3DHoverEffect();
        }
        
        console.log('✨ Products page enhancements loaded');
    }
    
    // Запуск после полной загрузки DOM
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

})();
