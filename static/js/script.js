// Hospital Management System - JavaScript Functions

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    initializeTooltips();
    setupFormValidation();
});

// Initialize Bootstrap Tooltips
function initializeTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

// Form Validation
function setupFormValidation() {
    const forms = document.querySelectorAll('form');
    forms.forEach(function(form) {
        form.addEventListener('submit', function(e) {
            if (!form.checkValidity()) {
                e.preventDefault();
                e.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });
}

// Show loading state on form submit
function showLoadingState(buttonId) {
    const button = document.getElementById(buttonId);
    if (button) {
        button.disabled = true;
        button.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Processing...';
    }
}

// Toggle password visibility
function togglePasswordVisibility(inputId) {
    const input = document.getElementById(inputId);
    if (input) {
        input.type = input.type === 'password' ? 'text' : 'password';
    }
}

// Format date to readable format
function formatDate(dateString) {
    if (!dateString) return '';
    const options = { year: 'numeric', month: 'long', day: 'numeric' };
    return new Date(dateString).toLocaleDateString(undefined, options);
}

// Format currency
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

// AJAX - Get available appointment slots
function getAvailableSlots(doctorId, date, callback) {
    if (!doctorId || !date) {
        callback([]);
        return;
    }

    fetch(`/api/appointments/${doctorId}/${date}`)
        .then(response => response.json())
        .then(data => callback(data.available_slots || []))
        .catch(error => {
            console.error('Error fetching slots:', error);
            callback([]);
        });
}

// AJAX - Get doctor details
function getDoctorDetails(doctorId, callback) {
    if (!doctorId) {
        callback(null);
        return;
    }

    fetch(`/api/doctor/${doctorId}`)
        .then(response => response.json())
        .then(data => callback(data))
        .catch(error => {
            console.error('Error fetching doctor details:', error);
            callback(null);
        });
}

// Confirm action with modal
function confirmAction(title, message, callback) {
    const modalElement = document.createElement('div');
    modalElement.className = 'modal fade';
    modalElement.innerHTML = `
        <div class="modal-dialog">
            <div class="modal-content">
                <div class="modal-header">
                    <h5 class="modal-title">${title}</h5>
                    <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
                </div>
                <div class="modal-body">
                    ${message}
                </div>
                <div class="modal-footer">
                    <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Cancel</button>
                    <button type="button" class="btn btn-danger" id="confirmBtn">Confirm</button>
                </div>
            </div>
        </div>
    `;
    
    document.body.appendChild(modalElement);
    const modal = new bootstrap.Modal(modalElement);
    
    document.getElementById('confirmBtn').addEventListener('click', function() {
        modal.hide();
        callback(true);
        document.body.removeChild(modalElement);
    });
    
    modal.show();
}

// Show toast notification
function showNotification(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.setAttribute('role', 'alert');
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    const container = document.querySelector('.container-fluid') || document.querySelector('.container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
        
        setTimeout(() => {
            alertDiv.remove();
        }, 5000);
    }
}

// Disable buttons during submission
function disableSubmitButtons(formId) {
    const form = document.getElementById(formId);
    if (form) {
        const submitButtons = form.querySelectorAll('button[type="submit"]');
        submitButtons.forEach(btn => {
            btn.disabled = true;
            btn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Processing...';
        });
    }
}

// Reset form
function resetFormFields(formId) {
    const form = document.getElementById(formId);
    if (form) {
        form.reset();
        form.classList.remove('was-validated');
    }
}

// Validate email format
function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

// Validate phone number
function isValidPhone(phone) {
    const phoneRegex = /^[\d\s\-\+\(\)]{10,}$/;
    return phoneRegex.test(phone);
}

// Check if date is in the past
function isPastDate(dateString) {
    const selectedDate = new Date(dateString);
    const today = new Date();
    today.setHours(0, 0, 0, 0);
    return selectedDate < today;
}

// Set minimum date to today for date inputs
function setMinDateToToday(inputId) {
    const dateInput = document.getElementById(inputId);
    if (dateInput) {
        const today = new Date().toISOString().split('T')[0];
        dateInput.min = today;
    }
}

// Calculate age from date of birth
function calculateAge(dob) {
    const birthDate = new Date(dob);
    const today = new Date();
    let age = today.getFullYear() - birthDate.getFullYear();
    const monthDiff = today.getMonth() - birthDate.getMonth();
    
    if (monthDiff < 0 || (monthDiff === 0 && today.getDate() < birthDate.getDate())) {
        age--;
    }
    
    return age;
}

// Format phone number
function formatPhoneNumber(phone) {
    const cleaned = phone.replace(/\D/g, '');
    const match = cleaned.match(/^(\d{3})(\d{3})(\d{4})$/);
    if (match) {
        return `(${match[1]}) ${match[2]}-${match[3]}`;
    }
    return phone;
}

// Copy to clipboard
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showNotification('Copied to clipboard!', 'success');
    }).catch(err => {
        console.error('Failed to copy:', err);
        showNotification('Failed to copy', 'danger');
    });
}

// Local storage helpers
const Storage = {
    set: function(key, value) {
        localStorage.setItem(key, JSON.stringify(value));
    },
    get: function(key) {
        const value = localStorage.getItem(key);
        return value ? JSON.parse(value) : null;
    },
    remove: function(key) {
        localStorage.removeItem(key);
    },
    clear: function() {
        localStorage.clear();
    }
};

// Session timeout warning
function setupSessionTimeout(warningTime = 10 * 60 * 1000) {
    let warningShown = false;
    
    document.addEventListener('mousemove', resetTimeout);
    document.addEventListener('keydown', resetTimeout);
    
    function resetTimeout() {
        clearTimeout(sessionTimer);
        
        sessionTimer = setTimeout(() => {
            if (!warningShown) {
                warningShown = true;
                showNotification('Your session will expire soon. Please save your work.', 'warning');
            }
        }, warningTime);
    }
    
    let sessionTimer;
    resetTimeout();
}

// Generate unique ID
function generateId() {
    return `_${Math.random().toString(36).substr(2, 9)}`;
}

// Export functions for global use
window.HospitalApp = {
    formatDate,
    formatCurrency,
    getAvailableSlots,
    getDoctorDetails,
    confirmAction,
    showNotification,
    disableSubmitButtons,
    resetFormFields,
    isValidEmail,
    isValidPhone,
    isPastDate,
    setMinDateToToday,
    calculateAge,
    formatPhoneNumber,
    copyToClipboard,
    Storage,
    setupSessionTimeout,
    generateId
};

console.log('Hospital Management System - Scripts loaded successfully');
