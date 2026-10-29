/**
 * Demo Controls - Панель управления для демонстрации эффектов
 * Используется только для демонстрации возможностей
 */

(function() {
    'use strict';

    // Создаем панель управления
    function createDemoPanel() {
        const panel = document.createElement('div');
        panel.id = 'demo-controls';
        panel.style.cssText = `
            position: fixed;
            bottom: 20px;
            left: 20px;
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border: 2px solid var(--primary);
            border-radius: 16px;
            padding: 20px;
            z-index: 10000;
            box-shadow: 0 8px 32px rgba(26, 111, 196, 0.3);
            max-width: 300px;
            font-family: var(--font);
            transform: translateX(-350px);
            transition: transform 0.3s ease;
        `;

        panel.innerHTML = `
            <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 15px;">
                <h4 style="margin: 0; font-size: 1rem; color: var(--primary);">
                    <i class="fa-solid fa-sliders"></i> Demo Панель
                </h4>
                <button id="close-demo-panel" style="
                    background: none;
                    border: none;
                    color: var(--muted);
                    cursor: pointer;
                    font-size: 1.2rem;
                    padding: 0;
                    width: 24px;
                    height: 24px;
                ">
                    <i class="fa-solid fa-times"></i>
                </button>
            </div>

            <div style="font-size: 0.85rem; color: var(--muted); margin-bottom: 15px;">
                Управление эффектами и анимациями
            </div>

            <div class="demo-section" style="margin-bottom: 15px;">
                <label style="display: flex; align-items: center; cursor: pointer; margin-bottom: 8px;">
                    <input type="checkbox" id="toggle-particles" checked style="margin-right: 8px;">
                    <span style="font-size: 0.9rem;">Частицы</span>
                </label>

                <label style="display: flex; align-items: center; cursor: pointer; margin-bottom: 8px;">
                    <input type="checkbox" id="toggle-animations" checked style="margin-right: 8px;">
                    <span style="font-size: 0.9rem;">Анимации</span>
                </label>

                <label style="display: flex; align-items: center; cursor: pointer; margin-bottom: 8px;">
                    <input type="checkbox" id="toggle-3d-effects" checked style="margin-right: 8px;">
                    <span style="font-size: 0.9rem;">3D Эффекты</span>
                </label>

                <label style="display: flex; align-items: center; cursor: pointer; margin-bottom: 8px;">
                    <input type="checkbox" id="toggle-progress-bar" checked style="margin-right: 8px;">
                    <span style="font-size: 0.9rem;">Progress Bar</span>
                </label>

                <label style="display: flex; align-items: center; cursor: pointer; margin-bottom: 8px;">
                    <input type="checkbox" id="toggle-section-nav" checked style="margin-right: 8px;">
                    <span style="font-size: 0.9rem;">Навигация</span>
                </label>
            </div>

            <div class="demo-section" style="border-top: 1px solid var(--border); padding-top: 15px;">
                <button id="restart-counters" style="
                    width: 100%;
                    padding: 10px;
                    background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
                    color: #fff;
                    border: none;
                    border-radius: 8px;
                    font-weight: 600;
                    font-size: 0.85rem;
                    cursor: pointer;
                    margin-bottom: 8px;
                    transition: transform 0.2s ease;
                ">
                    <i class="fa-solid fa-rotate-right"></i> Перезапустить счетчики
                </button>

                <button id="scroll-to-stats" style="
                    width: 100%;
                    padding: 10px;
                    background: var(--white);
                    color: var(--primary);
                    border: 2px solid var(--primary);
                    border-radius: 8px;
                    font-weight: 600;
                    font-size: 0.85rem;
                    cursor: pointer;
                    transition: all 0.2s ease;
                ">
                    <i class="fa-solid fa-arrow-down"></i> К статистике
                </button>
            </div>

            <div style="margin-top: 12px; font-size: 0.75rem; color: var(--muted); text-align: center;">
                Для демонстрации возможностей
            </div>
        `;

        document.body.appendChild(panel);

        // Кнопка открытия панели
        const toggleButton = document.createElement('button');
        toggleButton.id = 'toggle-demo-panel';
        toggleButton.style.cssText = `
            position: fixed;
            bottom: 20px;
            left: 20px;
            width: 50px;
            height: 50px;
            background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
            color: #fff;
            border: none;
            border-radius: 50%;
            font-size: 1.2rem;
            cursor: pointer;
            z-index: 9999;
            box-shadow: 0 4px 20px rgba(26, 111, 196, 0.4);
            transition: transform 0.3s ease;
        `;
        toggleButton.innerHTML = '<i class="fa-solid fa-sliders"></i>';
        document.body.appendChild(toggleButton);

        // События
        let isPanelOpen = false;

        toggleButton.addEventListener('click', () => {
            isPanelOpen = !isPanelOpen;
            panel.style.transform = isPanelOpen ? 'translateX(0)' : 'translateX(-350px)';
            toggleButton.style.transform = isPanelOpen ? 'translateX(320px)' : 'translateX(0)';
        });

        document.getElementById('close-demo-panel').addEventListener('click', () => {
            isPanelOpen = false;
            panel.style.transform = 'translateX(-350px)';
            toggleButton.style.transform = 'translateX(0)';
        });

        // Hover эффекты для кнопок
        document.querySelectorAll('#demo-controls button').forEach(btn => {
            btn.addEventListener('mouseenter', () => {
                if (btn.id === 'restart-counters') {
                    btn.style.transform = 'scale(1.05)';
                }
            });
            btn.addEventListener('mouseleave', () => {
                btn.style.transform = 'scale(1)';
            });
        });

        return panel;
    }

    // Функции управления эффектами
    function setupControls() {
        const panel = createDemoPanel();

        // Частицы
        document.getElementById('toggle-particles').addEventListener('change', (e) => {
            const particles = document.querySelectorAll('.particles-wrapper');
            particles.forEach(p => {
                p.style.display = e.target.checked ? 'block' : 'none';
            });
        });

        // Анимации
        document.getElementById('toggle-animations').addEventListener('change', (e) => {
            document.body.style.setProperty('--animation-state', e.target.checked ? 'running' : 'paused');
            const style = document.createElement('style');
            style.id = 'animation-toggle';
            style.textContent = e.target.checked ? '' : '* { animation-play-state: paused !important; }';
            
            const existing = document.getElementById('animation-toggle');
            if (existing) existing.remove();
            if (!e.target.checked) document.head.appendChild(style);
        });

        // 3D эффекты
        document.getElementById('toggle-3d-effects').addEventListener('change', (e) => {
            const style = document.createElement('style');
            style.id = '3d-toggle';
            style.textContent = e.target.checked ? '' : `
                .stat-card:hover,
                .mission-vision-card:hover,
                .certificate-card:hover {
                    transform: none !important;
                }
            `;
            
            const existing = document.getElementById('3d-toggle');
            if (existing) existing.remove();
            if (!e.target.checked) document.head.appendChild(style);
        });

        // Progress bar
        document.getElementById('toggle-progress-bar').addEventListener('change', (e) => {
            const progressBar = document.getElementById('reading-progress');
            if (progressBar) {
                progressBar.style.display = e.target.checked ? 'block' : 'none';
            }
        });

        // Section navigation
        document.getElementById('toggle-section-nav').addEventListener('change', (e) => {
            const sectionNav = document.getElementById('section-nav');
            if (sectionNav) {
                sectionNav.style.display = e.target.checked ? 'flex' : 'none';
            }
        });

        // Перезапуск счетчиков
        document.getElementById('restart-counters').addEventListener('click', () => {
            const counters = document.querySelectorAll('.stat-value');
            counters.forEach(counter => {
                counter.classList.remove('counted');
                const target = counter.getAttribute('data-target');
                counter.textContent = '0';
                
                // Небольшая задержка для визуального эффекта
                setTimeout(() => {
                    if (window.animateCounter) {
                        window.animateCounter(counter, target, 2500);
                    }
                }, 100);
            });
        });

        // Скролл к статистике
        document.getElementById('scroll-to-stats').addEventListener('click', () => {
            const statsSection = document.querySelector('.statistics-section');
            if (statsSection) {
                statsSection.scrollIntoView({ behavior: 'smooth', block: 'center' });
            }
        });
    }

    // Показываем информацию о загрузке
    function showWelcomeMessage() {
        const welcome = document.createElement('div');
        welcome.style.cssText = `
            position: fixed;
            top: 80px;
            right: 20px;
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: #fff;
            padding: 16px 20px;
            border-radius: 12px;
            font-size: 0.9rem;
            font-weight: 600;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.3);
            z-index: 10001;
            animation: slideInRight 0.5s ease forwards;
            max-width: 300px;
        `;

        const style = document.createElement('style');
        style.textContent = `
            @keyframes slideInRight {
                from {
                    transform: translateX(400px);
                    opacity: 0;
                }
                to {
                    transform: translateX(0);
                    opacity: 1;
                }
            }
            
            @keyframes slideOutRight {
                from {
                    transform: translateX(0);
                    opacity: 1;
                }
                to {
                    transform: translateX(400px);
                    opacity: 0;
                }
            }
        `;
        document.head.appendChild(style);

        welcome.innerHTML = `
            <div style="display: flex; align-items: center; gap: 10px;">
                <i class="fa-solid fa-sparkles" style="font-size: 1.5rem;"></i>
                <div>
                    <div style="font-weight: 700; margin-bottom: 4px;">Улучшения Активны!</div>
                    <div style="font-size: 0.8rem; opacity: 0.9;">
                        Используйте панель слева для управления эффектами
                    </div>
                </div>
            </div>
        `;

        document.body.appendChild(welcome);

        setTimeout(() => {
            welcome.style.animation = 'slideOutRight 0.5s ease forwards';
            setTimeout(() => welcome.remove(), 500);
        }, 5000);
    }

    // Экспорт функции animateCounter для использования в других скриптах
    window.animateCounter = function(element, target, duration = 2000) {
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
            element.classList.add('counting');
            
            if (progress < 1) {
                requestAnimationFrame(update);
            } else {
                element.classList.remove('counting');
            }
        }
        
        requestAnimationFrame(update);
    };

    // Инициализация
    function init() {
        // Проверяем, что мы на странице about
        if (!document.querySelector('.about-main')) {
            return;
        }

        setupControls();
        
        // Показываем приветственное сообщение только при первом посещении
        const hasSeenWelcome = sessionStorage.getItem('demo-welcome-seen');
        if (!hasSeenWelcome) {
            setTimeout(showWelcomeMessage, 1000);
            sessionStorage.setItem('demo-welcome-seen', 'true');
        }

        console.log('🎮 Demo Controls активированы');
        console.log('💡 Используйте кнопку слева внизу для управления');
    }

    // Запуск
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

})();
