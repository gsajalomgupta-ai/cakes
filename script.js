/**
 * Gupta's Cake Website - Interactive Script
 *
 * This script handles two main functionalities:
 * 1. Animating sections into view as the user scrolls.
 * 2. Simulating an order submission and payment flow for the enquiry form.
 */

document.addEventListener('DOMContentLoaded', () => {

    // --- Live Animation on Scroll ---
    const initScrollAnimations = () => {
        // Select all sections within <main> to be animated
        const sections = document.querySelectorAll('main > section');

        const observer = new IntersectionObserver(entries => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    // Add a 'visible' class to trigger the CSS animation
                    entry.target.classList.add('visible');
                    // Stop observing the element after it has become visible
                    observer.unobserve(entry.target);
                }
            });
        }, {
            threshold: 0.1 // Trigger when 10% of the section is visible
        });

        sections.forEach(section => observer.observe(section));
    };

    // --- Handle Form Submission (Mock Payment Flow) ---
    const initFormHandler = () => {
        const enquiryForm = document.querySelector('.enquiry-form');

        if (enquiryForm) {
            enquiryForm.addEventListener('submit', function(event) {
                event.preventDefault(); // Prevent page reload

                const nameInput = enquiryForm.querySelector('input[name="name"]');
                const name = nameInput && nameInput.value ? nameInput.value.trim() : 'Customer';

                alert(
                    `Hello, ${name}!\n\n` +
                    `Thank you for your order. Clicking 'OK' would normally redirect you to a secure payment page.\n\n` +
                    `Once payment is complete, we will be notified with your order details!`
                );
            });
        }
    };

    initScrollAnimations();
    initFormHandler();
});