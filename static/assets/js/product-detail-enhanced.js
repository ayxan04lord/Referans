/**
 * Enhanced Product Detail Page JavaScript
 * Профессиональные эффекты для детальной страницы продукта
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
    // PARTICLES для страницы
    // ═══════════════════════════════════════════════════════════
    
    function createParticles(container, count = 15) {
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
    // IMAGE ZOOM на клик
    // ═══════════════════════════════════════════════════════════
    
    function setupImageZoom() {
        const image = document.querySelector('.product-detail-image');
        if (!image) return;
        
        image.style.cursor = 'zoom-in';
        
        image.addEventListener('click', () => {
            // Создаем overlay
            const overlay = document.createElement('div');
            overlay.style.cssText = `
                position: fixed;
                inset: 0;
                background: rgba(0, 0, 0, 0.9);
                z-index: 10000;
                display: flex;
                align-items: center;
                justify-content: center;
                cursor: zoom-out;
                animation: fadeIn 0.3s ease;
            `;
            
            // Создаем увеличенное изображение
            const zoomedImg = document.createElement('img');
            zoomedImg.src = image.src;
            zoomedImg.alt = image.alt;
            zoomedImg.style.cssText = `
                max-width: 90%;
                max-height: 90%;
                object-fit: contain;
                border-radius: 8px;
                box-shadow: 0 20px 80px rgba(0, 0, 0, 0.5);
                animation: zoomIn 0.3s ease;
            `;
            
            // Добавляем стили для анимации
            const style = document.createElement('style');
            style.textContent = `
                @keyframes fadeIn {
                    from { opacity: 0; }
                    to { opacity: 1; }
                }
                @keyframes zoomIn {
                    from {
                        transform: scale(0.8);
                        opacity: 0;
                    }
                    to {
                        transform: scale(1);
                        opacity: 1;
                    }
                }
            `;
            document.head.appendChild(style);
            
            overlay.appendChild(zoomedImg);
            document.body.appendChild(overlay);
            document.body.style.overflow = 'hidden';
            
            // Закрытие по клику
            overlay.addEventListener('click', () => {
                overlay.style.animation = 'fadeOut 0.3s ease';
                setTimeout(() => {
                    overlay.remove();
                    document.body.style.overflow = '';
                    style.remove();
                }, 300);
            });
            
            // Закрытие по Escape
            const handleEscape = (e) => {
                if (e.key === 'Escape') {
                    overlay.click();
                    document.removeEventListener('keydown', handleEscape);
                }
            };
            document.addEventListener('keydown', handleEscape);
        });
    }

    // ═══════════════════════════════════════════════════════════
    // INFO ROWS ANIMATION при скролле
    // ═══════════════════════════════════════════════════════════
    
    function setupInfoRowsAnimation() {
        const rows = document.querySelectorAll('.info-row');
        if (rows.length === 0) return;
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach((entry, index) => {
                if (entry.isIntersecting) {
                    setTimeout(() => {
                        entry.target.style.opacity = '0';
                        entry.target.style.transform = 'translateX(-20px)';
                        entry.target.style.transition = 'all 0.4s ease';
                        
                        setTimeout(() => {
                            entry.target.style.opacity = '1';
                            entry.target.style.transform = 'translateX(0)';
                        }, 10);
                    }, index * 100);
                    
                    observer.unobserve(entry.target);
                }
            });
        }, {
            threshold: 0.1
        });
        
        rows.forEach(row => observer.observe(row));
    }

    // ═══════════════════════════════════════════════════════════
    // RIPPLE EFFECT на кнопках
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
        
        const style = document.createElement('style');
        style.textContent = `
            .ripple {
                position: absolute;
                border-radius: 50%;
                background: rgba(255, 255, 255, 0.4);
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
        if (!document.getElementById('ripple-style')) {
            style.id = 'ripple-style';
            document.head.appendChild(style);
        }
        
        button.appendChild(circle);
        setTimeout(() => circle.remove(), 600);
    }
    
    function setupRippleEffect() {
        const buttons = document.querySelectorAll('.btn-contact-primary, .btn-back-secondary');
        buttons.forEach(button => {
            button.style.position = 'relative';
            button.style.overflow = 'hidden';
            button.addEventListener('click', createRipple);
        });
    }

    // ═══════════════════════════════════════════════════════════
    // COPY REGISTRATION NUMBER
    // ═══════════════════════════════════════════════════════════
    
    function setupCopyRegistration() {
        const regRow = Array.from(document.querySelectorAll('.info-row')).find(row => {
            const txt = row.querySelector('.info-label span')?.textContent || '';
            return txt.includes('Регистрационный') || txt.includes('Registration');
        });
        
        if (!regRow) return;
        
        const valueDiv = regRow.querySelector('.info-value');
        if (!valueDiv) return;
        
        const copyBtn = document.createElement('button');
        copyBtn.innerHTML = '<i class="fa-solid fa-copy"></i>';
        copyBtn.style.cssText = `
            margin-left: 10px;
            padding: 6px 12px;
            background: var(--primary-light);
            color: var(--primary);
            border: none;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s ease;
            font-size: 0.9rem;
        `;
        copyBtn.title = t('Копировать', 'Copy');
        
        copyBtn.addEventListener('mouseenter', () => {
            copyBtn.style.background = 'var(--primary)';
            copyBtn.style.color = '#fff';
        });
        
        copyBtn.addEventListener('mouseleave', () => {
            copyBtn.style.background = 'var(--primary-light)';
            copyBtn.style.color = 'var(--primary)';
        });
        
        copyBtn.addEventListener('click', async () => {
            const text = valueDiv.textContent.trim();
            try {
                await navigator.clipboard.writeText(text);
                copyBtn.innerHTML = '<i class="fa-solid fa-check"></i>';
                copyBtn.style.background = '#10b981';
                copyBtn.style.color = '#fff';
                
                setTimeout(() => {
                    copyBtn.innerHTML = '<i class="fa-solid fa-copy"></i>';
                    copyBtn.style.background = 'var(--primary-light)';
                    copyBtn.style.color = 'var(--primary)';
                }, 2000);
            } catch (err) {
                console.error('Copy failed:', err);
            }
        });
        
        valueDiv.appendChild(copyBtn);
    }

    // ═══════════════════════════════════════════════════════════
    // SCROLL TO DESCRIPTION
    // ═══════════════════════════════════════════════════════════
    
    function setupScrollToDescription() {
        const descCard = document.querySelector('.product-description-card');
        if (!descCard) return;
        
        // Добавляем кнопку "Читать подробнее"
        const leadText = document.querySelector('.product-lead');
        if (!leadText) return;
        
        const readMoreBtn = document.createElement('button');
        readMoreBtn.innerHTML = '<i class="fa-solid fa-arrow-down me-2"></i>' + t('Подробнее', 'Read more');
        readMoreBtn.style.cssText = `
            display: inline-flex;
            align-items: center;
            margin-top: 10px;
            padding: 8px 20px;
            background: var(--primary-light);
            color: var(--primary);
            border: 2px solid rgba(26, 111, 196, .2);
            border-radius: 50px;
            font-size: 0.9rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
        `;
        
        readMoreBtn.addEventListener('mouseenter', () => {
            readMoreBtn.style.background = 'var(--primary)';
            readMoreBtn.style.color = '#fff';
        });
        
        readMoreBtn.addEventListener('mouseleave', () => {
            readMoreBtn.style.background = 'var(--primary-light)';
            readMoreBtn.style.color = 'var(--primary)';
        });
        
        readMoreBtn.addEventListener('click', () => {
            descCard.scrollIntoView({ behavior: 'smooth', block: 'start' });
        });
        
        leadText.after(readMoreBtn);
    }

    // ═══════════════════════════════════════════════════════════
    // PRINT BUTTON
    // ═══════════════════════════════════════════════════════════
    
    function setupPrintButton() {
        const actions = document.querySelector('.product-actions');
        if (!actions) return;
        
        const printBtn = document.createElement('button');
        printBtn.innerHTML = '<i class="fa-solid fa-print"></i><span>' + t('Распечатать', 'Print') + '</span>';
        printBtn.className = 'btn-back-secondary';
        printBtn.style.background = '#fff';
        
        printBtn.addEventListener('click', () => {
            window.print();
        });
        
        actions.appendChild(printBtn);
    }

    // ═══════════════════════════════════════════════════════════
    // ИНИЦИАЛИЗАЦИЯ
    // ═══════════════════════════════════════════════════════════
    
    function init() {
        // Создаем частицы
        const productDetail = document.querySelector('.product-detail');
        if (productDetail) {
            createParticles(productDetail, 12);
        }
        
        // Запускаем все функции
        setupImageZoom();
        setupInfoRowsAnimation();
        setupRippleEffect();
        setupCopyRegistration();
        setupScrollToDescription();
        setupPrintButton();
        
        console.log('✨ Product detail enhancements loaded');
    }
    
    // Запуск после полной загрузки DOM
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

})();
