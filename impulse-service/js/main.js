document.addEventListener('DOMContentLoaded', () => {
    const header = document.getElementById('header');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) { header.classList.add('scrolled'); } 
        else { header.classList.remove('scrolled'); }
    });

    const reveals = document.querySelectorAll('.reveal');
    const revealOptions = { threshold: 0.15, rootMargin: "0px 0px -50px 0px" };
    const revealOnScroll = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
                observer.unobserve(entry.target);
            }
        });
    }, revealOptions);
    reveals.forEach(reveal => revealOnScroll.observe(reveal));

    const mobileBtn = document.getElementById('mobile-menu-btn');
    const navLinks = document.getElementById('nav-links');
    mobileBtn.addEventListener('click', () => {
        if(navLinks.style.display === 'flex') { navLinks.style.display = 'none'; } 
        else {
            navLinks.style.display = 'flex'; navLinks.style.flexDirection = 'column';
            navLinks.style.position = 'absolute'; navLinks.style.top = '80px';
            navLinks.style.left = '0'; navLinks.style.width = '100%';
            navLinks.style.background = '#fff'; navLinks.style.padding = '20px';
            navLinks.style.boxShadow = '0 10px 10px rgba(0,0,0,0.1)';
        }
    });
});