/* ============================================================
   ROBOCORE AI — MAIN JAVASCRIPT
   Handles: particles, nav, scroll animations, counters, filters
   + Backend API integration (graceful degradation)
   ============================================================ */

/* ── API Configuration ── */
const API_BASE = 'http://localhost:5000/api';

/**
 * Generic fetch wrapper — returns parsed JSON or null on failure.
 * Never throws, so all UI degrades gracefully when backend is offline.
 */
async function apiFetch(path, options = {}) {
  try {
    const res = await fetch(`${API_BASE}${path}`, {
      headers: { 'Content-Type': 'application/json' },
      ...options,
    });
    if (!res.ok) return null;
    return await res.json();
  } catch {
    return null;
  }
}

/* ── Stats: Load live counts into hero counters ── */
async function fetchAndFillStats() {
  const data = await apiFetch('/stats');
  if (!data) return; // fall back to static HTML values

  const map = {
    '[data-target="120"]': data.total_parts,
    '[data-target="8"]': data.total_categories,
    '[data-target="25"]': data.ai_models,
    '[data-target="5"]': data.build_stages,
  };
  Object.entries(map).forEach(([sel, val]) => {
    const el = document.querySelector(sel);
    if (el) el.setAttribute('data-target', val);
  });
}

/* ── Featured Parts: inject API-driven cards on index.html ── */
async function fetchAndRenderFeatured() {
  const container = document.querySelector('[data-featured-list]');
  if (!container) return;

  const data = await apiFetch('/parts?featured=true&limit=3');
  if (!data || !data.data.length) return;

  const BADGE_COLOR = {
    motors: 'orange', sensors: 'cyan', controllers: 'purple',
    ai: 'purple', power: 'orange', chassis: 'blue', comm: 'purple', vision: 'blue',
  };

  container.innerHTML = data.data.map(part => `
    <div class="featured-card animate-on-scroll">
      <div class="featured-img">${part.emoji}</div>
      <div class="featured-body">
        <div class="badge badge-${BADGE_COLOR[part.category] || 'blue'}" style="margin-bottom:0.75rem">
          ${part.category.charAt(0).toUpperCase() + part.category.slice(1)}
        </div>
        <h3>${part.name}</h3>
        <p>${part.description}</p>
        <div class="featured-tags">
          ${part.tags.slice(0, 3).map(t => `<span class="badge badge-blue">${t}</span>`).join('')}
          ${part.price_range ? `<span class="badge badge-cyan">${part.price_range}</span>` : ''}
        </div>
      </div>
    </div>
  `).join('');

  // Re-observe newly injected cards
  activateScrollAnimations();
}

/* ── Parts Catalog Page: dynamic grid from API ── */
async function initPartsPage() {
  const grid = document.getElementById('parts-grid');
  if (!grid) return;

  const urlParams = new URLSearchParams(location.search);
  const activeCat = urlParams.get('cat') || '';
  const searchVal = urlParams.get('search') || '';
  let currentPage = 1;

  async function loadParts(page = 1) {
    grid.innerHTML = '<div class="parts-loading">Loading components…</div>';
    const qs = new URLSearchParams({ page, limit: 12, ...(activeCat && { cat: activeCat }), ...(searchVal && { search: searchVal }) });
    const data = await apiFetch(`/parts?${qs}`);
    if (!data) { grid.innerHTML = ''; return; }

    if (!data.data.length) {
      grid.innerHTML = '<p style="color:var(--text-muted);text-align:center;grid-column:1/-1">No components found.</p>';
      return;
    }

    grid.innerHTML = data.data.map(p => `
      <div class="part-card animate-on-scroll" data-id="${p.id}">
        <div class="part-icon">${p.emoji}</div>
        <div class="part-body">
          <div class="badge badge-blue" style="margin-bottom:0.5rem;font-size:0.65rem">${p.category}</div>
          <h3 class="part-name">${p.name}</h3>
          <p class="part-desc">${p.description.slice(0, 120)}${p.description.length > 120 ? '…' : ''}</p>
          <div class="part-meta">
            ${p.price_range ? `<span class="badge badge-cyan">${p.price_range}</span>` : ''}
            <span class="badge badge-purple">${p.difficulty}</span>
          </div>
        </div>
      </div>
    `).join('');

    activateScrollAnimations();
    currentPage = page;

    // Update pagination if element exists
    const pageInfo = document.getElementById('page-info');
    if (pageInfo) pageInfo.textContent = `Page ${data.page} of ${data.pages}`;

    const prevBtn = document.getElementById('prev-page');
    const nextBtn = document.getElementById('next-page');
    if (prevBtn) prevBtn.disabled = data.page <= 1;
    if (nextBtn) nextBtn.disabled = data.page >= data.pages;
  }

  // Pagination button listeners
  document.getElementById('prev-page')?.addEventListener('click', () => loadParts(currentPage - 1));
  document.getElementById('next-page')?.addEventListener('click', () => loadParts(currentPage + 1));

  // Live search
  document.getElementById('parts-search')?.addEventListener('input', (e) => {
    const q = e.target.value.trim();
    const base = activeCat ? `?cat=${activeCat}` : '?';
    if (q.length === 0 || q.length > 2) {
      history.replaceState(null, '', q ? `${base}&search=${encodeURIComponent(q)}` : base);
      loadParts(1);
    }
  });

  loadParts();
}

/* ── AI Brain Page: dynamic component cards ── */
async function initAIPage() {
  const container = document.getElementById('ai-components-grid');
  if (!container) return;

  const data = await apiFetch('/ai-components');
  if (!data || !data.length) return;

  const TYPE_COLOR = { processor: 'purple', accelerator: 'cyan', sensor: 'blue', model: 'orange', framework: 'cyan' };

  container.innerHTML = data.map(ai => `
    <div class="glass-card animate-on-scroll">
      <div style="font-size:2.5rem;margin-bottom:1rem">${ai.emoji}</div>
      <span class="badge badge-${TYPE_COLOR[ai.type] || 'blue'}" style="margin-bottom:0.75rem;display:inline-block">${ai.type}</span>
      <h3 style="margin-bottom:0.5rem;font-size:1rem">${ai.name}</h3>
      <p style="font-size:0.85rem;margin-bottom:1rem">${ai.description.slice(0, 140)}…</p>
      <div class="perf-bar" title="AI power level: ${ai.power_level}/100">
        <div class="perf-fill" style="width:${ai.power_level}%"></div>
      </div>
      <div style="display:flex;justify-content:space-between;font-size:0.7rem;color:var(--text-muted);margin-top:0.3rem">
        <span>AI Power</span><span>${ai.power_level}/100</span>
      </div>
      ${ai.price_range ? `<div style="margin-top:0.75rem"><span class="badge badge-cyan">${ai.price_range}</span></div>` : ''}
    </div>
  `).join('');

  activateScrollAnimations();
  // Re-run perf bar animation for injected bars
  animatePerfBarsOnScroll();
}

/* ── Contact Form: submit via API ── */
function initContactForm() {
  const form = document.getElementById('contact-form');
  if (!form) return;

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const btn = form.querySelector('[type=submit]');
    btn.disabled = true;
    btn.textContent = 'Sending…';

    const result = await apiFetch('/contact', {
      method: 'POST',
      body: JSON.stringify({
        name: form.querySelector('[name=name]')?.value,
        email: form.querySelector('[name=email]')?.value,
        message: form.querySelector('[name=message]')?.value,
      }),
    });

    btn.disabled = false;
    btn.textContent = 'Send Message';

    const msg = document.getElementById('form-feedback');
    if (result && result.id) {
      form.reset();
      if (msg) { msg.textContent = '✅ ' + result.message; msg.className = 'form-success'; }
    } else {
      if (msg) { msg.textContent = '❌ Something went wrong. Please try again.'; msg.className = 'form-error'; }
    }
  });
}

/* ── Newsletter Form: submit via API ── */
function initNewsletterForm() {
  document.querySelectorAll('.newsletter-form').forEach(form => {
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const emailEl = form.querySelector('[type=email]');
      if (!emailEl) return;

      const result = await apiFetch('/newsletter', {
        method: 'POST',
        body: JSON.stringify({ email: emailEl.value }),
      });

      const fb = form.querySelector('.newsletter-feedback');
      if (fb) fb.textContent = result?.message || '✅ Subscribed!';
      emailEl.value = '';
    });
  });
}

/* ── Boot API integrations ── */
document.addEventListener('DOMContentLoaded', () => {
  fetchAndFillStats();
  fetchAndRenderFeatured();
  initPartsPage();
  initAIPage();
  initContactForm();
  initNewsletterForm();
});

/* ── Particle System ── */
(function initParticles() {
  const canvas = document.getElementById('particles-canvas');
  if (!canvas) return;

  const ctx = canvas.getContext('2d');
  let w, h, particles = [];

  function resize() {
    w = canvas.width = window.innerWidth;
    h = canvas.height = window.innerHeight;
  }

  function Particle() {
    this.x = Math.random() * w;
    this.y = Math.random() * h;
    this.vx = (Math.random() - 0.5) * 0.35;
    this.vy = (Math.random() - 0.5) * 0.35;
    this.radius = Math.random() * 1.5 + 0.3;
    this.alpha = Math.random() * 0.5 + 0.1;
    this.color = Math.random() > 0.6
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
        const dx = particles[i].x - particles[j].x;
        const dy = particles[i].y - particles[j].y;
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
  const ham = document.getElementById('hamburger');
  if (links) links.classList.toggle('open');
  if (ham) ham.classList.toggle('open');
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
  const target = parseInt(el.getAttribute('data-target'), 10);
  const duration = 1800;
  const step = target / (duration / 16);
  let current = 0;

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
      e.clientY >= rect.top && e.clientY <= rect.bottom
    ) {
      const cx = (e.clientX - rect.left - rect.width / 2) / (rect.width / 2);
      const cy = (e.clientY - rect.top - rect.height / 2) / (rect.height / 2);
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
function animatePerfBarsOnScroll() {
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
}
animatePerfBarsOnScroll();

console.log('%c🤖 ROBOCORE AI', 'color:#00c8ff;font-family:Orbitron,monospace;font-size:24px;font-weight:900;');
console.log('%cBuilt with ❤️ — AI Robotics Platform', 'color:#00ffcc;font-size:12px;');
