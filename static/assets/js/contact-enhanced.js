/**
 * Contact Page Enhanced - JavaScript
 * Professional animations, form validation, particles
 */

(function() {
    'use strict';

    // ── helpers ────────────────────────────────────────────────
    function getLang() {
        const match = document.cookie.match(/(?:^|;\s*)django_language=([^;]+)/);
        return match ? match[1] : 'ru';
    }
    function t(ru, en) { return getLang() === 'en' ? en : ru; }

    // Particle system for contact page
    class ContactParticles {
        constructor(containerId, count = 15) {
            this.container = document.getElementById(containerId);
            if (!this.container) return;
            
            this.count = count;
            this.particles = [];
            this.init();
        }

        init() {
            for (let i = 0; i < this.count; i++) {
                const particle = document.createElement('div');
                particle.className = 'contact-particle';
                
                const size = Math.random() * 6 + 3;
                const startX = Math.random() * 100;
                const startY = Math.random() * 100;
                const duration = Math.random() * 20 + 15;
                const delay = Math.random() * 5;
                const opacity = Math.random() * 0.3 + 0.1;
                
                particle.style.cssText = `
                    width: ${size}px;
                    height: ${size}px;
                    left: ${startX}%;
                    top: ${startY}%;
                    animation-duration: ${duration}s;
                    animation-delay: ${delay}s;
                    opacity: ${opacity};
                `;
                
                this.container.appendChild(particle);
                this.particles.push(particle);
            }
        }
    }

    // Form validation and enhancement
    class ContactFormEnhancer {
        constructor(formSelector) {
            this.form = document.querySelector(formSelector);
            if (!this.form) return;
            
            this.inputs = this.form.querySelectorAll('input, textarea, select');
            this.submitBtn = this.form.querySelector('button[type="submit"]');
            this.init();
        }

        init() {
            this.setupInputAnimations();
            this.setupValidation();
            this.setupSubmitAnimation();
        }

        setupInputAnimations() {
            this.inputs.forEach(input => {
                const wrapper = input.closest('.form-group, .mb-3, .mb-4');
                
                input.addEventListener('focus', () => {
                    wrapper?.classList.add('focused');
                });

                input.addEventListener('blur', () => {
                    wrapper?.classList.remove('focused');
                    if (input.value) {
                        wrapper?.classList.add('filled');
                    } else {
                        wrapper?.classList.remove('filled');
                    }
                });

                // Initial state
                if (input.value) {
                    wrapper?.classList.add('filled');
                }
            });
        }

        setupValidation() {
            this.inputs.forEach(input => {
                input.addEventListener('blur', () => {
                    this.validateInput(input);
                });

                input.addEventListener('input', () => {
                    if (input.classList.contains('invalid')) {
                        this.validateInput(input);
                    }
                });
            });
        }

        validateInput(input) {
            const wrapper = input.closest('.form-group, .mb-3, .mb-4');
            let isValid = true;
            let errorMessage = '';

            // Remove previous error
            const existingError = wrapper?.querySelector('.error-message');
            if (existingError) existingError.remove();

            if (input.hasAttribute('required') && !input.value.trim()) {
                isValid = false;
                errorMessage = 'Bu sahə tələb olunur';
            } else if (input.type === 'email' && input.value) {
                const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
                if (!emailRegex.test(input.value)) {
                    isValid = false;
                    errorMessage = 'Email düzgün formatda deyil';
                }
            } else if (input.type === 'tel' && input.value) {
                const phoneRegex = /^[\d\s\-\+\(\)]+$/;
                if (!phoneRegex.test(input.value) || input.value.replace(/\D/g, '').length < 9) {
                    isValid = false;
                    errorMessage = 'Telefon nömrəsi düzgün formatda deyil';
                }
            }

            if (!isValid) {
                input.classList.add('invalid');
                input.classList.remove('valid');
                
                const errorDiv = document.createElement('div');
                errorDiv.className = 'error-message';
                errorDiv.textContent = errorMessage;
                wrapper?.appendChild(errorDiv);
            } else if (input.value) {
                input.classList.remove('invalid');
                input.classList.add('valid');
            } else {
                input.classList.remove('invalid', 'valid');
            }

            return isValid;
        }

        setupSubmitAnimation() {
            if (!this.submitBtn) return;

            this.form.addEventListener('submit', (e) => {
                e.preventDefault();
                
                let allValid = true;
                this.inputs.forEach(input => {
                    if (!this.validateInput(input)) {
                        allValid = false;
                    }
                });

                if (allValid) {
                    this.submitBtn.classList.add('loading');
                    this.submitBtn.disabled = true;
                    
                    // Simulate form submission
                    setTimeout(() => {
                        this.submitBtn.classList.remove('loading');
                        this.submitBtn.classList.add('success');
                        this.submitBtn.innerHTML = '<i class="fas fa-check"></i> ' + t('Отправлено', 'Sent');
                        
                        setTimeout(() => {
                            this.form.submit();
                        }, 1000);
                    }, 2000);
                }
            });
        }
    }

    // Info cards animation
    class InfoCardsAnimator {
        constructor() {
            this.cards = document.querySelectorAll('.contact-info-card-enhanced');
            this.init();
        }

        init() {
            if (!this.cards.length) return;

            const observer = new IntersectionObserver((entries) => {
                entries.forEach((entry, index) => {
                    if (entry.isIntersecting) {
                        setTimeout(() => {
                            entry.target.classList.add('visible');
                        }, index * 100);
                        observer.unobserve(entry.target);
                    }
                });
            }, { threshold: 0.2 });

            this.cards.forEach(card => {
                observer.observe(card);
                this.setupCardInteractions(card);
            });
        }

        setupCardInteractions(card) {
            // Copy to clipboard functionality
            const linkElement = card.querySelector('a[href^="tel:"], a[href^="mailto:"]');
            if (!linkElement) return;

            const copyBtn = document.createElement('button');
            copyBtn.className = 'copy-info-btn';
            copyBtn.innerHTML = '<i class="far fa-copy"></i>';
            copyBtn.title = t('Копировать', 'Copy');
            
            card.appendChild(copyBtn);

            copyBtn.addEventListener('click', (e) => {
                e.preventDefault();
                e.stopPropagation();
                
                const text = linkElement.textContent.trim();
                navigator.clipboard.writeText(text).then(() => {
                    copyBtn.innerHTML = '<i class="fas fa-check"></i>';
                    copyBtn.classList.add('copied');
                    
                    setTimeout(() => {
                        copyBtn.innerHTML = '<i class="far fa-copy"></i>';
                        copyBtn.classList.remove('copied');
                    }, 2000);
                });
            });
        }
    }

    // Map enhancement
    class MapEnhancer {
        constructor() {
            this.mapContainer = document.querySelector('.contact-map-wrapper');
            this.init();
        }

        init() {
            if (!this.mapContainer) return;

            const observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('visible');
                        observer.unobserve(entry.target);
                    }
                });
            }, { threshold: 0.1 });

            observer.observe(this.mapContainer);

            // Add interactive overlay
            const iframe = this.mapContainer.querySelector('iframe');
            if (iframe) {
                const overlay = document.createElement('div');
                overlay.className = 'map-overlay';
                overlay.innerHTML = '<i class="fas fa-map-marker-alt"></i> ' + t('Нажмите, чтобы активировать карту', 'Click to activate the map');
                
                this.mapContainer.appendChild(overlay);
                
                overlay.addEventListener('click', () => {
                    overlay.style.opacity = '0';
                    overlay.style.pointerEvents = 'none';
                    iframe.style.pointerEvents = 'auto';
                });
            }
        }
    }

    // Scroll reveal animations
    class ScrollReveal {
        constructor() {
            this.elements = document.querySelectorAll('.contact-form-wrapper, .contact-section h2, .contact-section p');
            this.init();
        }

        init() {
            if (!this.elements.length) return;

            const observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('reveal-visible');
                        observer.unobserve(entry.target);
                    }
                });
            }, { threshold: 0.15 });

            this.elements.forEach((el, index) => {
                el.style.transitionDelay = `${index * 0.1}s`;
                observer.observe(el);
            });
        }
    }

    // Parallax effect for section backgrounds
    class ParallaxEffect {
        constructor() {
            this.sections = document.querySelectorAll('.contact-section');
            this.init();
        }

        init() {
            if (!this.sections.length || window.innerWidth < 768) return;

            let ticking = false;

            window.addEventListener('scroll', () => {
                if (!ticking) {
                    window.requestAnimationFrame(() => {
                        this.updateParallax();
                        ticking = false;
                    });
                    ticking = true;
                }
            });
        }

        updateParallax() {
            const scrolled = window.pageYOffset;

            this.sections.forEach(section => {
                const rect = section.getBoundingClientRect();
                const sectionTop = rect.top + scrolled;
                const sectionHeight = rect.height;
                
                if (rect.top < window.innerHeight && rect.bottom > 0) {
                    const yPos = (scrolled - sectionTop) * 0.3;
                    section.style.backgroundPositionY = `${yPos}px`;
                }
            });
        }
    }

    // Phone number formatter
    class PhoneFormatter {
        constructor() {
            this.phoneInputs = document.querySelectorAll('input[type="tel"]');
            this.init();
        }

        init() {
            this.phoneInputs.forEach(input => {
                input.addEventListener('input', (e) => {
                    let value = e.target.value.replace(/\D/g, '');
                    
                    if (value.length > 0) {
                        if (value.startsWith('994')) {
                            value = '+994 ' + value.substring(3);
                        } else if (value.startsWith('0')) {
                            value = '+994 ' + value.substring(1);
                        } else {
                            value = '+994 ' + value;
                        }
                        
                        // Format: +994 XX XXX XX XX
                        const parts = value.match(/\+994\s?(\d{0,2})(\d{0,3})(\d{0,2})(\d{0,2})/);
                        if (parts) {
                            value = '+994';
                            if (parts[1]) value += ' ' + parts[1];
                            if (parts[2]) value += ' ' + parts[2];
                            if (parts[3]) value += ' ' + parts[3];
                            if (parts[4]) value += ' ' + parts[4];
                        }
                    }
                    
                    e.target.value = value.trim();
                });
            });
        }
    }

    // Initialize when DOM is ready
    function init() {
        // Particles
        new ContactParticles('contact-particles-1', 15);
        new ContactParticles('contact-particles-2', 12);

        // Form
        new ContactFormEnhancer('.contact-form-wrapper form');

        // Cards
        new InfoCardsAnimator();

        // Map
        new MapEnhancer();

        // Scroll effects
        new ScrollReveal();
        new ParallaxEffect();

        // Phone formatter
        new PhoneFormatter();

        // Add ripple effect to buttons
        const buttons = document.querySelectorAll('.contact-form-wrapper button, .btn');
        buttons.forEach(button => {
            button.addEventListener('click', function(e) {
                const ripple = document.createElement('span');
                ripple.className = 'ripple';
                
                const rect = this.getBoundingClientRect();
                const size = Math.max(rect.width, rect.height);
                const x = e.clientX - rect.left - size / 2;
                const y = e.clientY - rect.top - size / 2;
                
                ripple.style.width = ripple.style.height = size + 'px';
                ripple.style.left = x + 'px';
                ripple.style.top = y + 'px';
                
                this.appendChild(ripple);
                
                setTimeout(() => ripple.remove(), 600);
            });
        });
    }

    // Run on page load
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

})();
