// Simple JavaScript for PDF Generator

// Add event listener to login form
const loginForm = document.querySelector('form[action*="dashboard"]');
if (loginForm) {
    loginForm.addEventListener('submit', function(e) {
        // In a real app, validate credentials here
        alert('Login successful! Redirecting to dashboard...');
    });
}

// Add event listener to PDF generation form
const pdfForm = document.querySelector('form[action*="generate_pdf"]');
if (pdfForm) {
    pdfForm.addEventListener('submit', function(e) {
        alert('Generating PDF...');
    });
}