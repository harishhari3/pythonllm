/* ============================================================
   ROBOCORE AI — MAIN JAVASCRIPT
   Handles: particles, nav, scroll animations, counters, filters
   ============================================================ */

/* ── Particle System ── */
(function initParticles() {
  const canvas = document.getElementById('particles-canvas');
  if (!canvas) return;

  const ctx = canvas.getContext('2d');
  let w, h, particles = [];

  function resize() {
    w = canvas.width  = window.innerWidth;
    h = canvas.height = window.innerHeight;
  }

  function Particle() {
    this.x     = Math.random() * w;
    this.y     = Math.random() * h;
    this.vx    = (Math.random() - 0.5) * 0.35;
    this.vy    = (Math.random() - 0.5) * 0.35;
    this.radius = Math.random() * 1.5 + 0.3;
    this.alpha  = Math.random() * 0.5 + 0.1;
    this.color  = Math.random() > 0.6
      ? '0, 200, 255'
      : Math.random() > 0.5
        ? '0, 255, 204'
        : '139, 92, 246';
  }

  Particle.prototype.update = function () {
    this.x += this.vx;
    this.y += this.vy;
    if (this.x < 0 || this.x > w) this.vx *= -1;
    if (this.y < 0 || this.y > h) this.vy *= -1;
  };

  Particle.prototype.draw = function () {
    ctx.beginPath();
    ctx.arc(this.x, this.y, this.radius, 0, Math.PI * 2);
    ctx.fillStyle = `rgba(${this.color}, ${this.alpha})`;
    ctx.fill();
  };

  function initParticlesArr() {
    const count = Math.min(Math.floor((w * h) / 14000), 120);
    particles = Array.from({ length: count }, () => new Particle());
  }

  const MAX_DIST = 130;

  function drawConnections() {
    for (let i = 0; i < particles.length; i++) {
      for (let j = i + 1; j < particles.length; j++) {
        const dx   = particles[i].x - particles[j].x;
        const dy   = particles[i].y - particles[j].y;
        const dist = Math.sqrt(dx * dx + dy * dy);
        if (dist < MAX_DIST) {
          const alpha = (1 - dist / MAX_DIST) * 0.12;
          ctx.beginPath();
          ctx.moveTo(particles[i].x, particles[i].y);
          ctx.lineTo(particles[j].x, particles[j].y);
          ctx.strokeStyle = `rgba(0, 200, 255, ${alpha})`;
          ctx.lineWidth = 0.6;
          ctx.stroke();
        }
      }
    }
  }

  function loop() {
    ctx.clearRect(0, 0, w, h);
    particles.forEach(p => { p.update(); p.draw(); });
    drawConnections();
    requestAnimationFrame(loop);
  }

  window.addEventListener('resize', () => { resize(); initParticlesArr(); });
  resize();
  initParticlesArr();
  loop();
})();

/* ── Navbar ── */
const navbar = document.getElementById('navbar');
if (navbar) {
  window.addEventListener('scroll', () => {
    navbar.classList.toggle('scrolled', window.scrollY > 50);
  }, { passive: true });
}

function toggleNav() {
  const links = document.getElementById('navLinks');
  const ham   = document.getElementById('hamburger');
  if (links) links.classList.toggle('open');
  if (ham)   ham.classList.toggle('open');
}

/* Close nav on link click */
document.querySelectorAll('.nav-links a').forEach(a => {
  a.addEventListener('click', () => {
    const links = document.getElementById('navLinks');
    if (links) links.classList.remove('open');
  });
});

/* ── Scroll Animations ── */
function activateScrollAnimations() {
  const els = document.querySelectorAll('.animate-on-scroll');
  if (!els.length) return;

  const obs = new IntersectionObserver(
    entries => entries.forEach(e => {
      if (e.isIntersecting) {
        e.target.classList.add('visible');
        obs.unobserve(e.target);
      }
    }),
    { threshold: 0.1, rootMargin: '0px 0px -30px 0px' }
  );

  els.forEach(el => obs.observe(el));
}

activateScrollAnimations();

/* ── Counter Animation ── */
function animateCounter(el) {
  const target   = parseInt(el.getAttribute('data-target'), 10);
  const duration = 1800;
  const step     = target / (duration / 16);
  let   current  = 0;

  const timer = setInterval(() => {
    current += step;
    if (current >= target) {
      current = target;
      clearInterval(timer);
    }
    el.textContent = Math.floor(current);
  }, 16);
}

/* Observe counters */
const counters = document.querySelectorAll('[data-target]');
if (counters.length) {
  const cObs = new IntersectionObserver(
    entries => entries.forEach(e => {
      if (e.isIntersecting) {
        animateCounter(e.target);
        cObs.unobserve(e.target);
      }
    }),
    { threshold: 0.5 }
  );
  counters.forEach(c => cObs.observe(c));
}

/* ── Smooth Scroll for anchor links ── */
document.querySelectorAll('a[href^="#"]').forEach(link => {
  link.addEventListener('click', e => {
    const target = document.querySelector(link.getAttribute('href'));
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
});

/* ── Tilt Effect on Cards ── */
document.addEventListener('mousemove', e => {
  document.querySelectorAll('.glass-card, .part-card, .pillar-card').forEach(card => {
    const rect = card.getBoundingClientRect();
    if (
      e.clientX >= rect.left && e.clientX <= rect.right &&
      e.clientY >= rect.top  && e.clientY <= rect.bottom
    ) {
      const cx = (e.clientX - rect.left - rect.width / 2)  / (rect.width / 2);
      const cy = (e.clientY - rect.top  - rect.height / 2) / (rect.height / 2);
      card.style.transform = `
        translateY(-8px)
        perspective(600px)
        rotateY(${cx * 4}deg)
        rotateX(${-cy * 4}deg)
        scale(1.01)
      `;
    } else {
      card.style.transform = '';
    }
  });
}, { passive: true });

/* ── Active Nav based on page ── */
(function setActiveNav() {
  const page = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav-links a').forEach(a => {
    const href = a.getAttribute('href');
    if (href === page || (page === '' && href === 'index.html')) {
      a.classList.add('active');
    }
  });
})();

/* ── Build Guide: Step Progress ── */
(function initStepsProgress() {
  const steps = document.querySelectorAll('.step-item');
  if (!steps.length) return;

  const obs = new IntersectionObserver(
    entries => entries.forEach((e, i) => {
      if (e.isIntersecting) {
        setTimeout(() => e.target.classList.add('step-visible'), i * 120);
        obs.unobserve(e.target);
      }
    }),
    { threshold: 0.3 }
  );

  steps.forEach(s => obs.observe(s));
})();

/* ── Perf bars animate in on scroll ── */
(function animatePerfBars() {
  const fills = document.querySelectorAll('.perf-fill');
  if (!fills.length) return;
  fills.forEach(el => {
    const w = el.style.width;
    el.style.width = '0';
    const obs = new IntersectionObserver(entries => {
      if (entries[0].isIntersecting) {
        el.style.width = w;
        obs.disconnect();
      }
    }, { threshold: 0.5 });
    obs.observe(el);
  });
})();

console.log('%c🤖 ROBOCORE AI', 'color:#00c8ff;font-family:Orbitron,monospace;font-size:24px;font-weight:900;');
console.log('%cBuilt with ❤️ — AI Robotics Platform', 'color:#00ffcc;font-size:12px;');
