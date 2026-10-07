// Portfolio Interactive Scripts

document.addEventListener('DOMContentLoaded', () => {
    // 1. Initialize Lucide Icons
    if (typeof lucide !== 'undefined') {
        lucide.createIcons();
    }

    // 2. Navigation Mobile Menu Toggle
    const mobileToggle = document.getElementById('mobile-toggle');
    const navMenu = document.getElementById('nav-menu');
    const navLinks = document.querySelectorAll('.nav-link');

    if (mobileToggle && navMenu) {
        mobileToggle.addEventListener('click', () => {
            navMenu.classList.toggle('active');
            const icon = mobileToggle.querySelector('i');
            if (icon) {
                const isMenuOpen = navMenu.classList.contains('active');
                icon.setAttribute('data-lucide', isMenuOpen ? 'x' : 'menu');
                lucide.createIcons();
            }
        });
    }

    // Close menu when clicking nav links
    navLinks.forEach(link => {
        link.addEventListener('click', () => {
            if (navMenu && navMenu.classList.contains('active')) {
                navMenu.classList.remove('active');
                const icon = mobileToggle.querySelector('i');
                if (icon) {
                    icon.setAttribute('data-lucide', 'menu');
                    lucide.createIcons();
                }
            }
        });
    });

    // 3. Theme Custom Toggler (Light / Dark Mode)
    const themeToggle = document.getElementById('theme-toggle');
    const htmlElement = document.documentElement;
    
    // Check for cached preference or system default
    const savedTheme = localStorage.getItem('theme');
    const systemPrefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    
    if (savedTheme) {
        htmlElement.setAttribute('data-theme', savedTheme);
    } else {
        htmlElement.setAttribute('data-theme', 'light');
    }

    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            const currentTheme = htmlElement.getAttribute('data-theme');
            const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
            htmlElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('theme', newTheme);
        });
    }

    // 4. Interactive Hero Terminal Shell
    const terminalOutput = document.getElementById('terminal-output');
    const terminalButtons = document.querySelectorAll('.terminal-btn');
    
    const terminalContents = {
        bio: `<span class="syntax-keyword">class</span> <span class="syntax-string">Engineer</span> {
  constructor() {
    this.name = <span class="syntax-string">'Selva Praveen C'</span>;
    this.degree = <span class="syntax-string">'B.E. Artificial Intelligence & Data Science'</span>;
    this.institution = <span class="syntax-string">'RVS Institute of Technology, Coimbatore'</span>;
    this.aggregate = <span class="syntax-string">'90% (Zero Arrears)'</span>;
    this.coreSkills = [<span class="syntax-string">'HTML'</span>, <span class="syntax-string">'CSS'</span>, <span class="syntax-string">'JavaScript'</span>, <span class="syntax-string">'React.js'</span>, <span class="syntax-string">'Node.js'</span>, <span class="syntax-string">'Express.js'</span>, <span class="syntax-string">'MongoDB'</span>];
    this.foundations = [<span class="syntax-string">'Python'</span>, <span class="syntax-string">'Java'</span>, <span class="syntax-string">'SQL'</span>, <span class="syntax-string">'OOP'</span>];
  }
}`,
        skills: `<span class="syntax-keyword">PASS</span>  ./resume_competencies.test.js
  ✓ Web & Frontend: HTML5, CSS3, JavaScript (ES6+), React.js, Redux, Responsive Web Design, Bootstrap (84 ms)
  ✓ Backend & APIs: Node.js, Express.js, RESTful API Design, JWT Auth, Middleware, Socket.io (62 ms)
  ✓ Database Management: MongoDB (Mongoose ODM), SQL, Database Schema Design, Query (45 ms)
  ✓ Languages & Tools: JavaScript, Python, Core Java, Git, GitHub, Vercel, Netlify, Render, Postman, VS Code (38 ms)
  ✓ Professional Practices: Problem Solving, Agile Collaboration, Teamwork, Communication (25 ms)

<span class="syntax-keyword">Test Suites:</span> <span class="syntax-string">1 passed</span>, 1 total
<span class="syntax-keyword">Tests:</span>       <span class="syntax-string">5 passed</span>, 5 total
<span class="syntax-keyword">Snapshots:</span>   0 total
<span class="syntax-keyword">Time:</span>        0.75s`,
        status: `<span class="terminal-prompt">&gt;</span> Checking candidate profile...
<span class="syntax-string">
● Degree: B.E. AI & Data Science (2023 - 2027) | 90% Aggregate
● Internships Completed: Sri Lakshmi Technology (Full Stack), New Technologies (Data Analytics)
● Open For: Full Stack Web Development / MERN Stack Engineering Roles
● Location: Coimbatore, India (Open to Remote & On-Site)</span>`,
        clear: ''
    };

    if (terminalButtons && terminalOutput) {
        terminalButtons.forEach(btn => {
            btn.addEventListener('click', () => {
                const action = btn.getAttribute('data-action');
                const actionLine = document.getElementById('terminal-action-line');
                
                // Set the current prompt text simulation
                if (action === 'clear') {
                    terminalOutput.innerHTML = '';
                    if (actionLine) actionLine.style.display = 'none';
                } else {
                    let cmdText = '';
                    switch(action) {
                        case 'bio': cmdText = 'cat bio.md'; break;
                        case 'skills': cmdText = 'npm run test:skills'; break;
                        case 'status': cmdText = 'node check_status.js'; break;
                    }
                    
                    // Direct inject
                    terminalOutput.innerHTML = `<div><span class="terminal-prompt">&gt;</span> <span class="terminal-cmd">${cmdText}</span></div><div class="terminal-output">${terminalContents[action]}</div>`;
                    if (actionLine) actionLine.style.display = 'block';
                }
            });
        });
    }

    // 5. Scroll-Spy Navigation
    const sections = document.querySelectorAll('section');
    window.addEventListener('scroll', () => {
        let currentSectionId = '';
        const scrollPosition = window.scrollY + 120; // Nav offset buffer

        sections.forEach(section => {
            const sectionTop = section.offsetTop;
            const sectionHeight = section.offsetHeight;
            if (scrollPosition >= sectionTop && scrollPosition < sectionTop + sectionHeight) {
                currentSectionId = section.getAttribute('id');
            }
        });

        navLinks.forEach(link => {
            link.classList.remove('active');
            if (link.getAttribute('href') === `#${currentSectionId}`) {
                link.classList.add('active');
            }
        });
    });

    // 6. Portfolio Card Filtering
    const filterButtons = document.querySelectorAll('.filter-btn');
    const projectCards = document.querySelectorAll('.project-card');

    if (filterButtons && projectCards) {
        filterButtons.forEach(btn => {
            btn.addEventListener('click', () => {
                // Update active state
                filterButtons.forEach(b => b.classList.remove('active'));
                btn.classList.add('active');

                const filterValue = btn.getAttribute('data-filter');

                projectCards.forEach(card => {
                    const category = card.getAttribute('data-category');
                    if (filterValue === 'all' || category === filterValue) {
                        card.style.display = 'flex';
                        // Add fade-in effect
                        card.style.opacity = '0';
                        setTimeout(() => {
                            card.style.opacity = '1';
                            card.style.transform = 'translateY(0)';
                        }, 50);
                    } else {
                        card.style.display = 'none';
                    }
                });
            });
        });
    }

    // 7. Dynamic Project Details Modal content database
    const projectDetailsData = {
        'vehicle-tracker': {
            title: 'Vehicle Maintenance Tracker',
            tags: ['React.js', 'Node.js', 'Express.js', 'MongoDB'],
            desc: 'A full-stack application built to log, monitor, and streamline vehicle service history and maintenance expenses.',
            features: [
                'Built an app to track vehicle service history and expenses.',
                'Added automated service reminders and support for tracking multiple vehicles.',
                'Interactive dashboard for visual expense categorization and maintenance alerts.',
                'Secure MongoDB database schema for storing vehicle specs, logs, and service records.'
            ],
            stack: ['React.js', 'Node.js', 'Express.js', 'MongoDB', 'Mongoose ODM', 'REST APIs'],
            github: 'https://github.com/selva5067/vehicle-maintenance-tracker'
        },
        'social-media': {
            title: 'Real-Time Social Media Application',
            tags: ['MongoDB', 'Express.js', 'React 18 (Vite)', 'Node.js', 'Socket.io'],
            desc: 'A dynamic real-time social networking application supporting user accounts, image posts, live chat rooms, and real-time interaction feedback.',
            features: [
                'Built a social media app with secure login, profile management, and post creation with images.',
                'Added real-time chat and a commenting/liking system using Socket.io.',
                'Fast frontend rendering built on React 18 with Vite build tooling.',
                'JWT session authentication and password encryption protocols.'
            ],
            stack: ['MongoDB', 'Express.js', 'React 18 (Vite)', 'Node.js', 'Socket.io', 'JWT Auth'],
            github: 'https://github.com/selva5067/social-media-app'
        },
        'ecommerce': {
            title: 'Full-Stack E-Commerce Platform',
            tags: ['React.js', 'Node.js', 'Express.js', 'MongoDB'],
            desc: 'A complete online shopping ecosystem enabling product browsing, filtering, cart management, and order processing.',
            features: [
                'Built an online shopping platform with secure login, product management, and order processing.',
                'Added product search, filtering, and a shopping cart for a smooth buying experience.',
                'REST API backend for handling product catalogs, categories, user auth, and cart state.',
                'Responsive UI design with instant visual feedback and seamless navigation.'
            ],
            stack: ['React.js', 'Node.js', 'Express.js', 'MongoDB', 'REST APIs', 'Responsive CSS'],
            github: 'https://github.com/selva5067/ecommerce'
        }
    };

    const projectModal = document.getElementById('project-modal');
    const modalBody = document.getElementById('modal-body-content');
    const modalClose = document.getElementById('modal-close-btn');
    const detailButtons = document.querySelectorAll('.detail-btn');

    if (projectModal && modalBody && detailButtons) {
        detailButtons.forEach(btn => {
            btn.addEventListener('click', () => {
                const projectId = btn.getAttribute('data-project');
                const project = projectDetailsData[projectId];

                if (project) {
                    // Populate modal contents
                    let tagsHTML = project.tags.map(t => `<span class="tag">${t}</span>`).join('');
                    let featuresHTML = project.features.map(f => `<li class="modal-list-item">${f}</li>`).join('');
                    let stackHTML = project.stack.map(s => `<span class="skill-badge">${s}</span>`).join('');

                    modalBody.innerHTML = `
                        <div class="modal-proj-header">
                            <div>
                                <h3 class="modal-proj-title">${project.title}</h3>
                                <div class="modal-proj-meta">${tagsHTML}</div>
                            </div>
                        </div>
                        <p class="modal-proj-desc">${project.desc}</p>
                        
                        <h4 class="modal-section-title">Core Features Implemented</h4>
                        <ul class="modal-list">${featuresHTML}</ul>
                        
                        <h4 class="modal-section-title">Technologies Used</h4>
                        <div class="modal-tech-stack">${stackHTML}</div>
                        
                        <div class="modal-links">
                            <a href="${project.github}" target="_blank" class="btn btn-primary">
                                <i data-lucide="github"></i> View Source Code
                            </a>
                            <button class="btn btn-secondary" onclick="document.getElementById('project-modal').classList.remove('active')">
                                Close Panel
                            </button>
                        </div>
                    `;

                    // Trigger Lucide on newly injected elements
                    lucide.createIcons();

                    // Open Modal
                    projectModal.classList.add('active');
                    projectModal.setAttribute('aria-hidden', 'false');
                    document.body.style.overflow = 'hidden'; // Stop background scrolling
                }
            });
        });
    }

    // Modal Close Trigger handlers
    const closeModal = () => {
        if (projectModal) {
            projectModal.classList.remove('active');
            projectModal.setAttribute('aria-hidden', 'true');
            document.body.style.overflow = '';
        }
    };

    if (modalClose) {
        modalClose.addEventListener('click', closeModal);
    }

    if (projectModal) {
        projectModal.querySelector('.modal-backdrop').addEventListener('click', closeModal);
        
        // Escape key close listener
        window.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && projectModal.classList.contains('active')) {
                closeModal();
            }
        });
    }

    // 8. Contact Form Submission Toast Notification Systems
    const contactForm = document.getElementById('contact-form');
    const toastContainer = document.getElementById('toast-container');

    const showToast = (message, type = 'success') => {
        if (!toastContainer) return;

        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        
        const iconName = type === 'success' ? 'check-circle' : 'alert-circle';
        
        toast.innerHTML = `
            <i data-lucide="${iconName}"></i>
            <span>${message}</span>
        `;
        
        toastContainer.appendChild(toast);
        lucide.createIcons();

        // Remove toast after duration
        setTimeout(() => {
            toast.style.opacity = '0';
            setTimeout(() => {
                toast.remove();
            }, 300);
        }, 4000);
    };

    if (contactForm) {
        contactForm.addEventListener('submit', (e) => {
            e.preventDefault();
            
            const submitBtn = contactForm.querySelector('.submit-btn');
            const submitText = submitBtn.querySelector('.submit-text');
            const submitIcon = submitBtn.querySelector('.submit-icon');
            
            const name = document.getElementById('form-name').value.trim();
            const email = document.getElementById('form-email').value.trim();
            const message = document.getElementById('form-message').value.trim();

            if (!name || !email || !message) {
                showToast('Please fill out all input fields.', 'error');
                return;
            }

            // Set loading state
            submitBtn.disabled = true;
            submitBtn.style.opacity = '0.7';
            if (submitText) submitText.textContent = 'Sending Message...';
            if (submitIcon) {
                submitIcon.setAttribute('data-lucide', 'loader-2');
                submitIcon.classList.add('spin-loader'); // We can style spinning in CSS or JS
                lucide.createIcons();
            }

            // Simulate form delivery timeout
            setTimeout(() => {
                // Reset submit button state
                submitBtn.disabled = false;
                submitBtn.style.opacity = '';
                if (submitText) submitText.textContent = 'Send Message';
                if (submitIcon) {
                    submitIcon.setAttribute('data-lucide', 'send');
                    submitIcon.classList.remove('spin-loader');
                    lucide.createIcons();
                }

                // Show success feedback
                showToast(`Thank you, ${name}! Your message was simulated successfully.`, 'success');
                contactForm.reset();
            }, 1800);
        });
    }
});
