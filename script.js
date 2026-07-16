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
    this.degree = <span class="syntax-string">'B.Tech AI & Data Science'</span>;
    this.status = <span class="syntax-string">'Final Year Student'</span>;
    this.focus = <span class="syntax-string">'MERN & Intelligent Systems'</span>;
    this.passion = <span class="syntax-string">'Integrating AI engines with MERN stack web apps'</span>;
  }
}`,
        skills: `<span class="syntax-keyword">PASS</span>  ./skills.test.js
  ✓ MongoDB & Mongoose: Schema Definition & Pipeline Aggregation (84 ms)
  ✓ Express.js & Node: Middleware Routing & Route Authentication (62 ms)
  ✓ React & Redux: Hooks, Context, State Management Reducers (105 ms)
  ✓ Security & API Quality: CORS, Helmet, Rate Limiter, Joi Validation (45 ms)

<span class="syntax-keyword">Test Suites:</span> <span class="syntax-string">1 passed</span>, 1 total
<span class="syntax-keyword">Tests:</span>       <span class="syntax-string">4 passed</span>, 4 total
<span class="syntax-keyword">Snapshots:</span>   0 total
<span class="syntax-keyword">Time:</span>        0.65s, estimated 1s`,
        status: `<span class="terminal-prompt">&gt;</span> Checking developer availability...
<span class="syntax-string">
● Available for: Full-Time Software Engineering Roles (MERN & AI Focused)
● Graduation date: June 2027
● Open for: Remote and relocation options
● Status: Actively interviewing & open to coding assessments!</span>`,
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
        devsync: {
            title: 'DevSync Workspace',
            tags: ['MERN Stack', 'WebSockets', 'Redis', 'TailwindCSS'],
            desc: 'DevSync is an advanced collaborative developer suite featuring a synchronized real-time code and markdown editor. Multiple users can share room tokens, live edit code blocks, interact via chat widgets, and execute/view render outputs in real-time.',
            features: [
                'Instant peer-to-peer room creation and sharing via WebSockets.',
                'Code workspace environment supporting operational transformations (OT) to prevent write-collisions.',
                'Interactive chat panel with message history and online user lists.',
                'Markdown and HTML editor with dynamic visual rendering preview pane.',
                'User authorization protocols built using cookies, JWTs, and secure MongoDB sessions.'
            ],
            stack: ['React.js', 'Redux Toolkit', 'Socket.io', 'Node.js', 'Express', 'MongoDB & Mongoose', 'Redis', 'TailwindCSS'],
            github: 'https://github.com/selva5067/devsync'
        },
        merncart: {
            title: 'MernCart E-Commerce Engine',
            tags: ['React.js', 'Redux', 'Express', 'Stripe API'],
            desc: 'MernCart is a fully production-ready e-commerce solution configured with automated role-based routing, customer checkout, order logs, product indexing search filters, and administrator dashboard utilities.',
            features: [
                'Secured payment portal via modern Stripe integration.',
                'Robust role-based middlewares (Admin dashboards vs Customer portals).',
                'Advanced filtering for products by price range, brand catalog, search query, and rating scale.',
                'State persistence across browser sessions for guest and authenticated shopping carts.',
                'Automatic inventory balance updates and checkout invoice logs.'
            ],
            stack: ['React.js', 'Redux Toolkit', 'Node.js', 'Express.js', 'MongoDB', 'Mongoose ORM', 'Stripe SDK', 'Tailwind CSS'],
            github: 'https://github.com/selva5067/merncart'
        },
        taskflux: {
            title: 'TaskFlux Kanban Board',
            tags: ['React', 'HTML5 DnD API', 'CSS Grid'],
            desc: 'TaskFlux provides a high-fidelity visual workstation board for agile team tasks. Users can organize cards across status categories, set priority flags, append due dates, and filter task items.',
            features: [
                'Smooth fluid drag-and-drop workspace lanes using vanilla HTML5 Drag and Drop APIs.',
                'Interactive task dialog card modals containing checklists, due date badges, and labels.',
                'Visual filter parameters to segment tasks by owner, tag categories, or priority flags.',
                'Seamless browser-wide state synchronization caching items to LocalStorage.'
            ],
            stack: ['React.js', 'HTML5 Drag & Drop API', 'Context API', 'CSS Custom Variables', 'Lucide Icons'],
            github: 'https://github.com/selva5067/taskflux'
        },
        gateway: {
            title: 'Secure Auth & API Gateway',
            tags: ['Node.js', 'Express', 'Redis Cache', 'JWT Security'],
            desc: 'A robust microservices middleware layer built using Node.js to manage authentication protocols, API traffic limits, caching optimizations, and route aggregation rules.',
            features: [
                'JWT Token signing with short-duration access tokens and HTTP-Only refresh cookies.',
                'Custom API Rate Limiter leveraging Redis database counters to secure server resources.',
                'Automated request validation middlewares integrating Zod parsing schemas.',
                'Proxy routing with unified CORS handling and central error mapping.'
            ],
            stack: ['Node.js', 'Express.js', 'Redis Cache', 'Zod Validator', 'Helmet JS', 'JWT Authentication', 'Morgan Logger'],
            github: 'https://github.com/selva5067/api-gateway'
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
