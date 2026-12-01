/**
 * Career Page — career-enhanced.js
 * Vacancy accordion, modal, drag&drop, validation, AJAX submit
 */
(function () {
    'use strict';

    const cfg = window.CAREER_CONFIG || {};
    const i18n = cfg.i18n || {};

    /* ═══════════════════════════════════════════════
       VACANCY ACCORDION
    ═══════════════════════════════════════════════ */
    document.querySelectorAll('.vacancy-toggle-btn').forEach(function (btn) {
        btn.addEventListener('click', function () {
            const id   = btn.dataset.vacancy;
            const card = document.getElementById('vacancy-' + id);
            if (!card) return;

            const isOpen = card.classList.contains('is-open');

            // Close all
            document.querySelectorAll('.vacancy-card.is-open').forEach(function (c) {
                c.classList.remove('is-open');
                c.querySelector('.vacancy-toggle-btn').setAttribute('aria-expanded', 'false');
            });

            // Open clicked if it was closed
            if (!isOpen) {
                card.classList.add('is-open');
                btn.setAttribute('aria-expanded', 'true');
            }
        });
    });

    /* ═══════════════════════════════════════════════
       MODAL
    ═══════════════════════════════════════════════ */
    const overlay      = document.getElementById('careerModalOverlay');
    const modal        = document.getElementById('careerModal');
    const btnClose     = document.getElementById('careerModalClose');
    const vacancyInput = document.querySelector('#careerForm [name="vacancy"]');
    const subtitleEl   = document.getElementById('careerModalVacancyName');

    function openModal(vacancyId, vacancyTitle) {
        if (!overlay) return;

        // Reset form state
        resetForm();

        // Set vacancy
        if (vacancyInput) vacancyInput.value = vacancyId || '';
        if (subtitleEl)   subtitleEl.textContent = vacancyTitle || '';

        overlay.classList.add('is-open');
        document.body.style.overflow = 'hidden';

        // Focus first input
        setTimeout(function () {
            const first = modal.querySelector('.career-input');
            if (first) first.focus();
        }, 350);
    }

    function closeModal() {
        if (!overlay) return;
        overlay.classList.remove('is-open');
        document.body.style.overflow = '';
    }

    // Open modal on "Apply" buttons
    document.querySelectorAll('.btn-apply-open').forEach(function (btn) {
        btn.addEventListener('click', function () {
            openModal(btn.dataset.vacancyId, btn.dataset.vacancyTitle);
        });
    });

    if (btnClose) btnClose.addEventListener('click', closeModal);

    // Close on backdrop click
    if (overlay) {
        overlay.addEventListener('click', function (e) {
            if (e.target === overlay) closeModal();
        });
    }

    // Close on Escape
    document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && overlay && overlay.classList.contains('is-open')) {
            closeModal();
        }
    });

    // Success close button
    const successCloseBtn = document.getElementById('careerSuccessClose');
    if (successCloseBtn) successCloseBtn.addEventListener('click', closeModal);

    /* ═══════════════════════════════════════════════
       DRAG & DROP
    ═══════════════════════════════════════════════ */
    const dropzone       = document.getElementById('careerDropzone');
    const fileInput      = document.getElementById('cvFileInput');
    const dropzoneIdle   = document.getElementById('dropzoneIdle');
    const dropzoneSelected = document.getElementById('dropzoneSelected');
    const selectedName   = document.getElementById('selectedFileName');
    const removeFileBtn  = document.getElementById('removeFile');

    const ALLOWED_EXT  = ['.pdf', '.doc', '.docx'];
    const MAX_SIZE     = 5 * 1024 * 1024; // 5 MB

    let selectedFile = null;

    function getExt(filename) {
        return filename.slice(filename.lastIndexOf('.')).toLowerCase();
    }

    function showFile(file) {
        selectedFile = file;
        if (dropzoneIdle)    dropzoneIdle.style.display    = 'none';
        if (dropzoneSelected) dropzoneSelected.style.display = 'flex';
        if (selectedName)    selectedName.textContent       = file.name;
        if (dropzone)        dropzone.classList.remove('has-error');
        clearError('cv_file');
    }

    function clearFile() {
        selectedFile = null;
        if (fileInput)        fileInput.value              = '';
        if (dropzoneIdle)    dropzoneIdle.style.display    = 'block';
        if (dropzoneSelected) dropzoneSelected.style.display = 'none';
        if (selectedName)    selectedName.textContent       = '';
    }

    function validateFile(file) {
        if (!ALLOWED_EXT.includes(getExt(file.name))) {
            showError('cv_file', i18n.invalidExt);
            if (dropzone) dropzone.classList.add('has-error');
            return false;
        }
        if (file.size > MAX_SIZE) {
            showError('cv_file', i18n.tooLarge);
            if (dropzone) dropzone.classList.add('has-error');
            return false;
        }
        return true;
    }

    if (fileInput) {
        fileInput.addEventListener('change', function () {
            if (fileInput.files && fileInput.files[0]) {
                const file = fileInput.files[0];
                if (validateFile(file)) showFile(file);
                else { clearFile(); fileInput.value = ''; }
            }
        });
    }

    if (removeFileBtn) {
        removeFileBtn.addEventListener('click', function (e) {
            e.stopPropagation();
            clearFile();
        });
    }

    if (dropzone) {
        dropzone.addEventListener('dragover', function (e) {
            e.preventDefault();
            dropzone.classList.add('drag-over');
        });
        dropzone.addEventListener('dragleave', function () {
            dropzone.classList.remove('drag-over');
        });
        dropzone.addEventListener('drop', function (e) {
            e.preventDefault();
            dropzone.classList.remove('drag-over');
            const file = e.dataTransfer.files[0];
            if (!file) return;
            if (validateFile(file)) {
                // Create a new FileList-like object via DataTransfer
                const dt = new DataTransfer();
                dt.items.add(file);
                fileInput.files = dt.files;
                showFile(file);
            } else {
                clearFile();
            }
        });
    }

    /* ═══════════════════════════════════════════════
       VALIDATION HELPERS
    ═══════════════════════════════════════════════ */
    function showError(field, msg) {
        const errEl = document.getElementById('err-' + field);
        const input = document.querySelector('[name="' + field + '"]');
        if (errEl) { errEl.textContent = msg; errEl.classList.add('is-visible'); }
        if (input) input.classList.add('has-error');
    }

    function clearError(field) {
        const errEl = document.getElementById('err-' + field);
        const input = document.querySelector('[name="' + field + '"]');
        if (errEl) { errEl.textContent = ''; errEl.classList.remove('is-visible'); }
        if (input) input.classList.remove('has-error');
    }

    function clearAllErrors() {
        document.querySelectorAll('.career-error').forEach(function (el) {
            el.textContent = '';
            el.classList.remove('is-visible');
        });
        document.querySelectorAll('.career-input').forEach(function (el) {
            el.classList.remove('has-error');
        });
        if (dropzone) dropzone.classList.remove('has-error');
        const genErr = document.getElementById('careerGeneralError');
        if (genErr) genErr.style.display = 'none';
    }

    function validateEmail(email) {
        return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
    }

    function validatePhone(phone) {
        return phone.replace(/\D/g, '').length >= 7;
    }

    function clientValidate() {
        let valid = true;

        const required = ['first_name', 'last_name', 'email', 'phone'];
        required.forEach(function (field) {
            const input = document.querySelector('[name="' + field + '"]');
            if (!input) return;
            if (!input.value.trim()) {
                showError(field, i18n.required);
                valid = false;
            } else {
                clearError(field);
            }
        });

        // Email format
        const emailInput = document.querySelector('[name="email"]');
        if (emailInput && emailInput.value.trim() && !validateEmail(emailInput.value.trim())) {
            showError('email', i18n.invalidEmail);
            valid = false;
        }

        // Phone format
        const phoneInput = document.querySelector('[name="phone"]');
        if (phoneInput && phoneInput.value.trim() && !validatePhone(phoneInput.value.trim())) {
            showError('phone', i18n.invalidPhone);
            valid = false;
        }

        // CV required
        if (!selectedFile && (!fileInput || !fileInput.files || !fileInput.files[0])) {
            showError('cv_file', i18n.cvRequired);
            if (dropzone) dropzone.classList.add('has-error');
            valid = false;
        }

        // Consent
        const consent = document.getElementById('consentCheck');
        if (consent && !consent.checked) {
            showError('consent', i18n.consentRequired);
            valid = false;
        } else if (consent) {
            clearError('consent');
        }

        return valid;
    }

    /* ═══════════════════════════════════════════════
       FORM SUBMIT
    ═══════════════════════════════════════════════ */
    const form       = document.getElementById('careerForm');
    const submitBtn  = document.getElementById('careerSubmitBtn');
    const btnText    = submitBtn && submitBtn.querySelector('.btn-submit-text');
    const btnLoading = submitBtn && submitBtn.querySelector('.btn-submit-loading');
    const successDiv = document.getElementById('careerSuccess');
    const formWrap   = document.getElementById('careerFormWrap');
    const genErrEl   = document.getElementById('careerGeneralError');
    const successTxt = document.getElementById('careerSuccessText');

    function setLoading(on) {
        if (!submitBtn) return;
        submitBtn.disabled = on;
        if (btnText)    btnText.style.display    = on ? 'none'  : 'inline-flex';
        if (btnLoading) btnLoading.style.display = on ? 'inline-flex' : 'none';
    }

    function resetForm() {
        if (form) form.reset();
        clearFile();
        clearAllErrors();
        setLoading(false);
        if (successDiv) successDiv.style.display = 'none';
        if (formWrap)   formWrap.style.display   = 'block';
        if (genErrEl)   genErrEl.style.display   = 'none';
        // Reset close button position
        const closeBtn = document.getElementById('careerModalClose');
        if (closeBtn)   closeBtn.style.display   = 'flex';
    }

    if (form) {
        // Live validation — clear error on input
        form.querySelectorAll('.career-input').forEach(function (input) {
            input.addEventListener('input', function () {
                clearError(input.name);
            });
        });

        form.addEventListener('submit', function (e) {
            e.preventDefault();
            clearAllErrors();

            if (!clientValidate()) {
                // Scroll to first error
                const firstErr = form.querySelector('.career-error.is-visible');
                if (firstErr) firstErr.scrollIntoView({ behavior: 'smooth', block: 'center' });
                return;
            }

            setLoading(true);

            const data = new FormData(form);
            // Attach file explicitly (drag&drop may bypass native input)
            if (selectedFile) {
                data.set('cv_file', selectedFile, selectedFile.name);
            }

            const csrfToken = form.querySelector('[name="csrfmiddlewaretoken"]');

            fetch(cfg.applyUrl, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': csrfToken ? csrfToken.value : '',
                    'X-Requested-With': 'XMLHttpRequest',
                },
                body: data,
            })
            .then(function (resp) {
                return resp.json().then(function (json) {
                    return { ok: resp.ok, json: json };
                });
            })
            .then(function (result) {
                setLoading(false);
                if (result.ok && result.json.success) {
                    // Show success
                    if (formWrap)   formWrap.style.display   = 'none';
                    if (successDiv) successDiv.style.display  = 'block';
                    if (successTxt) successTxt.textContent    = result.json.message || '';
                    // Hide close X (user uses the button inside success)
                    const closeBtn = document.getElementById('careerModalClose');
                    if (closeBtn) closeBtn.style.display = 'none';
                } else {
                    // Show field errors
                    const errors = result.json.errors || {};
                    Object.keys(errors).forEach(function (field) {
                        showError(field, errors[field]);
                    });
                    if (result.json.message && genErrEl) {
                        genErrEl.textContent = result.json.message;
                        genErrEl.style.display = 'block';
                    }
                    // Scroll to top of form
                    if (genErrEl) genErrEl.scrollIntoView({ behavior: 'smooth', block: 'center' });
                }
            })
            .catch(function () {
                setLoading(false);
                if (genErrEl) {
                    genErrEl.textContent = cfg.lang === 'en'
                        ? 'A network error occurred. Please try again.'
                        : 'Произошла ошибка сети. Пожалуйста, попробуйте снова.';
                    genErrEl.style.display = 'block';
                }
            });
        });
    }

})();
