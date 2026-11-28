# scripts/templates/card_js.py
# JavaScript logic, card generator, dynamic caliper wrist calculator, JOMW video links, UV Lume mode, and Escapement Simulator

CARD_JS = """
  <script>
    const WATCH_DATA = __WATCH_DATA_PLACEHOLDER__;

    // DOM Elements
    const searchInput = document.getElementById('search-input');
    const archetypeFilter = document.getElementById('archetype-filter');
    const complicationFilter = document.getElementById('complication-filter');
    const movementFilter = document.getElementById('movement-filter');
    const l2lSlider = document.getElementById('l2l-filter-slider');
    const l2lSliderDisplay = document.getElementById('l2l-slider-display');
    const wristSlider = document.getElementById('wrist-slider');
    const wristCircDisplay = document.getElementById('wrist-circumference-display');
    const flatSpanDisplay = document.getElementById('flat-span-display');
    const visibleCount = document.getElementById('visible-count');
    const totalCount = document.getElementById('total-count');
    const watchGrid = document.getElementById('watch-grid');
    const priceTabs = document.querySelectorAll('.price-tab-btn');
    const lumeToggleBtn = document.getElementById('lume-toggle-btn');
    const lumeBtnText = document.getElementById('lume-btn-text');
    const dockLumeBtn = document.getElementById('dock-lume-btn');
    const dockLumeText = document.getElementById('dock-lume-text');
    const backToTopBtn = document.getElementById('back-to-top-btn');

    let currentPriceMode = 'choice';
    let currentWristCirc = 16.5;
    let currentFlatSpan = 47.0;

    totalCount.textContent = WATCH_DATA.length;

    // Calculate anatomical flat top span in mm from circumference in cm
    function calculateFlatSpan(circumferenceCm) {
      return (circumferenceCm * 10 * 0.285).toFixed(1);
    }

    // Dynamic Phosphorescent Chemistry Badge Helper
    function getLumeBadge(w) {
      const l = (w.lume || '').toLowerCase();
      if (l.includes('dual') || (l.includes('bgw9') && l.includes('c3'))) {
        return {
          label: 'Dual BGW9 & C3',
          color: 'var(--lume-bgw9)',
          bg: 'rgba(0, 229, 255, 0.16)',
          border: 'rgba(0, 229, 255, 0.45)',
          glow: 'rgba(0, 229, 255, 0.3)',
          icon: 'fa-solid fa-bolt'
        };
      }
      if (l.includes('bgw9')) {
        return {
          label: 'BGW9 Super-LumiNova',
          color: 'var(--lume-bgw9)',
          bg: 'rgba(0, 229, 255, 0.16)',
          border: 'rgba(0, 229, 255, 0.45)',
          glow: 'rgba(0, 229, 255, 0.3)',
          icon: 'fa-solid fa-moon'
        };
      }
      if (l.includes('electro') || l.includes('backlight') || l.includes('illuminator')) {
        return {
          label: 'ElectroLuminescence',
          color: '#26d0ce',
          bg: 'rgba(38, 208, 206, 0.18)',
          border: 'rgba(38, 208, 206, 0.5)',
          glow: 'rgba(38, 208, 206, 0.35)',
          icon: 'fa-solid fa-lightbulb'
        };
      }
      if (l.includes('neobrite')) {
        return {
          label: 'Casio Neobrite',
          color: '#90ee90',
          bg: 'rgba(144, 238, 144, 0.16)',
          border: 'rgba(144, 238, 144, 0.45)',
          glow: 'rgba(144, 238, 144, 0.25)',
          icon: 'fa-solid fa-sun'
        };
      }
      if (l.includes('none') || l.includes('formal') || l.includes('zero') || l.includes('vintage watch layout') || l.includes('breguet')) {
        return {
          label: 'Zero Lume (Pure Dress)',
          color: 'var(--ctp-subtext0)',
          bg: 'rgba(255, 255, 255, 0.06)',
          border: 'rgba(255, 255, 255, 0.18)',
          glow: 'transparent',
          icon: 'fa-regular fa-eye-slash'
        };
      }
      return {
        label: 'C3 Super-LumiNova',
        color: 'var(--lume-c3)',
        bg: 'rgba(57, 255, 20, 0.16)',
        border: 'rgba(57, 255, 20, 0.45)',
        glow: 'rgba(57, 255, 20, 0.3)',
        icon: 'fa-solid fa-radiation'
      };
    }

    // 365nm UV Torch Excitation Strobe for Lume Mode (Zero Party Confetti)
    let lumeActive = false;
    function toggleLumeMode() {
      lumeActive = !lumeActive;
      document.body.classList.toggle('lume-mode', lumeActive);
      
      if (lumeActive) {
        if (lumeBtnText) lumeBtnText.textContent = 'Lume Darkroom: ACTIVE';
        if (dockLumeText) dockLumeText.textContent = 'Lume: ON';
        if (dockLumeBtn) dockLumeBtn.classList.add('dock-lume-active');
        
        // Spawn 365nm UV beam sweep
        const uvBeam = document.createElement('div');
        uvBeam.className = 'uv-strobe-overlay';
        document.body.appendChild(uvBeam);
        setTimeout(() => {
          if (uvBeam.parentNode) uvBeam.parentNode.removeChild(uvBeam);
        }, 900);
      } else {
        if (lumeBtnText) lumeBtnText.textContent = 'Lume Darkroom: OFF';
        if (dockLumeText) dockLumeText.textContent = 'Lume Mode';
        if (dockLumeBtn) dockLumeBtn.classList.remove('dock-lume-active');
      }

      // Smoothly crossfade all watch thumbnail images between day and darkroom lume
      const allThumbs = document.querySelectorAll('.watch-thumb-img');
      allThumbs.forEach(img => {
        const targetSrc = lumeActive ? img.dataset.lumeSrc : img.dataset.daySrc;
        if (targetSrc && img.getAttribute('src') !== targetSrc) {
          img.style.opacity = '0';
          setTimeout(() => {
            img.setAttribute('src', targetSrc);
            img.style.opacity = '1';
          }, 180);
        }
      });

      // Toggle dynamic phosphorescent chemistry badges
      const allLumeBadges = document.querySelectorAll('.lume-chemistry-badge');
      allLumeBadges.forEach(badge => {
        badge.style.display = lumeActive ? 'inline-flex' : 'none';
      });
    }

    if (lumeToggleBtn) lumeToggleBtn.addEventListener('click', toggleLumeMode);
    if (dockLumeBtn) dockLumeBtn.addEventListener('click', toggleLumeMode);

    // Back to Top button scroll detection & smooth scroll
    if (backToTopBtn) {
      window.addEventListener('scroll', () => {
        if (window.scrollY > 300) {
          backToTopBtn.classList.add('visible');
        } else {
          backToTopBtn.classList.remove('visible');
        }
      }, { passive: true });

      backToTopBtn.addEventListener('click', () => {
        window.scrollTo({ top: 0, behavior: 'smooth' });
      });
    }

    // Wrist Caliper Slider Listener
    wristSlider.addEventListener('input', (e) => {
      currentWristCirc = parseFloat(e.target.value);
      currentFlatSpan = parseFloat(calculateFlatSpan(currentWristCirc));
      
      const inches = (currentWristCirc / 2.54).toFixed(1);
      wristCircDisplay.textContent = `${currentWristCirc.toFixed(1)} cm / ${inches}"`;
      flatSpanDisplay.textContent = `${currentFlatSpan.toFixed(1)} mm`;

      renderWatches();
    });

    // Filter controls
    l2lSlider.addEventListener('input', (e) => {
      const val = parseFloat(e.target.value).toFixed(1);
      l2lSliderDisplay.textContent = `${val} mm`;
      renderWatches();
    });

    searchInput.addEventListener('input', renderWatches);
    archetypeFilter.addEventListener('change', renderWatches);
    if (complicationFilter) complicationFilter.addEventListener('change', renderWatches);
    movementFilter.addEventListener('change', renderWatches);

    // Clickable tiles in Complications Field Guide
    document.querySelectorAll('.complication-guide-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const comp = btn.dataset.comp;
        if (complicationFilter && comp) {
          complicationFilter.value = comp;
          archetypeFilter.value = 'all';
          movementFilter.value = 'all';
          searchInput.value = '';
          renderWatches();
          const grid = document.getElementById('watch-grid');
          if (grid) grid.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
      });
    });

    priceTabs.forEach(btn => {
      btn.addEventListener('click', () => {
        priceTabs.forEach(b => {
          b.classList.remove('active');
          b.style.background = 'var(--ctp-surface0)';
          b.style.color = 'var(--ctp-subtext0)';
          b.style.borderColor = 'var(--ctp-surface1)';
        });
        btn.classList.add('active');
        btn.style.background = 'var(--gold-bg)';
        btn.style.color = 'var(--gold-primary)';
        btn.style.borderColor = 'var(--gold-border)';
        currentPriceMode = btn.getAttribute('data-mode');
        renderWatches();
      });
    });

    // ==========================================
    // ESCAPEMENT & BEAT RATE ENGINE
    // ==========================================
    let currentBps = 6; // Default: Seiko NH35 (6 beats per second / 21,600 bph)
    const escapementHandPivot = document.getElementById('escapement-hand-pivot');
    const balanceWheelAnim = document.getElementById('balance-wheel-anim');
    const cadenceReadout = document.getElementById('cadence-readout');
    const escapementInfo = document.getElementById('escapement-info');
    const escapementButtons = document.querySelectorAll('.escapement-btn');

    escapementButtons.forEach(btn => {
      btn.addEventListener('click', () => {
        escapementButtons.forEach(b => {
          b.classList.remove('active');
          b.style.background = 'var(--ctp-surface0)';
          b.style.borderColor = 'var(--ctp-surface1)';
          const nameSpan = b.querySelector('span:first-child');
          const subSpan = b.querySelector('span:last-child');
          if (nameSpan) nameSpan.style.color = '#fff';
          if (subSpan) subSpan.style.color = 'var(--ctp-subtext0)';
        });

        btn.classList.add('active');
        btn.style.background = 'var(--gold-bg)';
        btn.style.borderColor = 'var(--gold-border)';
        const activeSub = btn.querySelector('span:last-child');
        if (activeSub) activeSub.style.color = 'var(--gold-primary)';

        currentBps = parseInt(btn.getAttribute('data-bps'), 10);
        const name = btn.getAttribute('data-name');
        const desc = btn.getAttribute('data-desc');
        
        cadenceReadout.textContent = `${currentBps} TICK${currentBps > 1 ? 'S' : ''} / SEC`;
        escapementInfo.textContent = desc;
      });
    });

    // High Precision Animation Loop for Escapement Second Hand & Balance Wheel
    function animateEscapement() {
      const now = performance.now();
      
      // Step-quantized second hand rotation
      const totalStepsPerMin = currentBps * 60;
      const stepIntervalMs = 1000 / currentBps;
      const currentStep = Math.floor((now % 60000) / stepIntervalMs);
      const angle = (currentStep / totalStepsPerMin) * 360;
      
      if (escapementHandPivot) {
        escapementHandPivot.style.transform = `rotate(${angle.toFixed(2)}deg)`;
      }

      // Balance wheel hairspring oscillation: 35 degree amplitude
      // Frequency matches Hz: currentBps / 2 cycles per sec (since 2 ticks = 1 full oscillation)
      const oscFreq = (currentBps / 2) * (2 * Math.PI / 1000);
      const balanceAngle = Math.sin(now * oscFreq) * 36;
      if (balanceWheelAnim) {
        balanceWheelAnim.style.transform = `rotate(${balanceAngle.toFixed(1)}deg)`;
      }

      requestAnimationFrame(animateEscapement);
    }
    requestAnimationFrame(animateEscapement);

    // ==========================================
    // WATCH GRID RENDERER
    // ==========================================
    function renderWatches() {
      const query = searchInput.value.toLowerCase().trim();
      const archetype = archetypeFilter.value;
      const complication = complicationFilter ? complicationFilter.value : 'all';
      const movement = movementFilter.value;
      const maxL2L = parseFloat(l2lSlider.value);

      const filtered = WATCH_DATA.filter(w => {
        if (w.lug_to_lug_mm > maxL2L) return false;
        if (archetype !== 'all') {
          const archLower = archetype.toLowerCase();
          const wArchLower = w.archetype.toLowerCase();
          const isDiverMatch = (archLower === 'diver' || archLower === 'dive') && wArchLower.includes('dive');
          if (!wArchLower.includes(archLower) && !isDiverMatch) return false;
        }
        if (complication !== 'all') {
          const compLower = complication.toLowerCase();
          const comps = (w.complications || []).map(c => c.toLowerCase());
          const matchComp = comps.some(c => c.includes(compLower));
          if (!matchComp) return false;
        }
        if (movement !== 'all' && !w.movement.toLowerCase().includes(movement.toLowerCase())) return false;
        if (query) {
          const compsStr = (w.complications || []).join(' ');
          const haystack = `${w.brand} ${w.model} ${w.archetype} ${compsStr} ${w.movement} ${w.crystal} ${w.wrist_notes}`.toLowerCase();
          if (!haystack.includes(query)) return false;
        }
        return true;
      });

      // Sort by JOMW Spec Score descending
      filtered.sort((a, b) => b.jomw_spec_score - a.jomw_spec_score);

      visibleCount.textContent = filtered.length;

      if (filtered.length === 0) {
        watchGrid.innerHTML = `
          <div style="grid-column: 1 / -1; padding: 3rem 1.5rem; text-align: center; background: var(--ctp-mantle); border-radius: var(--radius-lg); border: 1px dashed var(--ctp-surface2);">
            <div style="font-size: 2rem; color: var(--ctp-overlay1); margin-bottom: 0.5rem;"><i class="fa-solid fa-gauge"></i></div>
            <p style="font-family: var(--font-display); font-size: 1.25rem; color: var(--ctp-subtext1); margin-bottom: 0.5rem;">No watches match your filter criteria</p>
            <p style="font-size: 0.875rem; color: var(--ctp-overlay1);">Try raising the Lug-To-Lug slider or resetting search parameters.</p>
          </div>
        `;
        return;
      }

      watchGrid.innerHTML = filtered.map(w => {
        const isCasio = ['casio', 'timex', 'lorus', 'swatch', 'citizen', 'skagen'].some(b => (w.brand || '').toLowerCase().includes(b));

        let displayPrice = w.choice_price_eur;
        let priceLabel = 'Ali Choice';
        if (isCasio) {
          // For Casio, domestic German retail (Amazon.de Prime) is the primary recommendation
          displayPrice = w.street_price_eur;
          priceLabel = 'Amazon Prime';
        } else if (currentPriceMode === 'singles') {
          displayPrice = w.singles_day_price_eur;
          priceLabel = '11.11 Lowest';
        } else if (currentPriceMode === 'street') {
          displayPrice = w.street_price_eur;
          priceLabel = 'Retail';
        }

        let altStoreName = 'Amazon.de';
        let altStoreIcon = 'fa-brands fa-amazon';
        if (w.buy_url_alt.includes('watchdives')) {
          altStoreName = 'Watchdives';
          altStoreIcon = 'fa-solid fa-store';
        } else if (w.buy_url_alt.includes('sugess')) {
          altStoreName = 'Sugess Direct';
          altStoreIcon = 'fa-solid fa-gem';
        } else if (w.buy_url_alt.includes('steeldive')) {
          altStoreName = 'Steeldive';
          altStoreIcon = 'fa-solid fa-anchor';
        } else if (w.buy_url_alt.includes('paganidesign')) {
          altStoreName = 'Pagani Direct';
          altStoreIcon = 'fa-solid fa-gauge-high';
        } else if (w.buy_url_alt.includes('berny')) {
          altStoreName = 'Berny Direct';
          altStoreIcon = 'fa-solid fa-compass';
        } else if (w.buy_url_alt.includes('merkur')) {
          altStoreName = 'Merkur Direct';
          altStoreIcon = 'fa-solid fa-clock';
        } else if (w.buy_url_alt.includes('addiesdivewatches')) {
          altStoreName = 'Addiesdive Direct';
          altStoreIcon = 'fa-solid fa-anchor';
        } else if (w.buy_url_alt.includes('cadisenwatch')) {
          altStoreName = 'Cadisen Direct';
          altStoreIcon = 'fa-solid fa-gem';
        }

        // Dynamic wrist fit evaluation
        let fitClass = 'color: var(--ctp-green); background: rgba(166, 227, 161, 0.1); border-color: rgba(166, 227, 161, 0.3);';
        let fitIcon = 'fa-solid fa-circle-check';
        let fitTitle = 'Tailored Zero Overhang';
        let fitDesc = 'Lug tips sit comfortably within your wrist silhouette.';

        const diff = w.lug_to_lug_mm - currentFlatSpan;
        if (diff > 1.5) {
          fitClass = 'color: var(--ctp-red); background: rgba(243, 139, 168, 0.1); border-color: rgba(243, 139, 168, 0.3);';
          fitIcon = 'fa-solid fa-triangle-exclamation';
          fitTitle = 'Overhang Alert';
          fitDesc = `L2L (${w.lug_to_lug_mm}mm) exceeds flat span (${currentFlatSpan}mm) by ${diff.toFixed(1)}mm.`;
        } else if (diff >= -1.5) {
          fitClass = 'color: var(--ctp-yellow); background: rgba(249, 226, 175, 0.1); border-color: rgba(249, 226, 175, 0.3);';
          fitIcon = 'fa-solid fa-circle-exclamation';
          fitTitle = 'Borderline Flush';
          fitDesc = 'Lug tips reach the outer bone edge. Wear on flexible strap.';
        }

        const prosHtml = w.pros.map(p => `<li style="display: flex; gap: 0.35rem; align-items: flex-start;"><i class="fa-solid fa-check" style="color: var(--ctp-green); margin-top: 0.2rem; font-size: 0.75rem;"></i><span>${p}</span></li>`).join('');
        const consHtml = w.cons.map(c => `<li style="display: flex; gap: 0.35rem; align-items: flex-start;"><i class="fa-solid fa-xmark" style="color: var(--ctp-red); margin-top: 0.2rem; font-size: 0.75rem;"></i><span>${c}</span></li>`).join('');

        const videoBtnHtml = w.jomw_video_url ? `
          <div style="display: flex; justify-content: flex-end; margin-top: 0.4rem;">
            <a href="${w.jomw_video_url}" target="_blank" rel="noopener noreferrer" class="btn-tactile" style="display: inline-flex; align-items: center; gap: 0.45rem; background: rgba(239, 68, 68, 0.12); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.3); font-family: var(--font-mono); font-size: 0.75rem; font-weight: 600; padding: 0.4rem 0.75rem; border-radius: var(--radius-sm); text-decoration: none; min-height: 44px; box-sizing: border-box;" title="Watch Jody's Review on YouTube">
              <i class="fa-brands fa-youtube" style="color: #ef4444; font-size: 0.95rem;"></i>
              <span>JOMW Video Review</span>
            </a>
          </div>
        ` : '';

        const currentImgSrc = lumeActive ? (w.lume_image || w.image) : w.image;
        const lumeBadge = getLumeBadge(w);

        return `
          <article class="atelier-card watch-card" style="display: flex; flex-direction: column; justify-content: space-between; position: relative;">
            <div>
              <!-- Image & Top Header with Dynamic Sunburst Sheen -->
              <div class="watch-card-media" style="margin: -1.25rem -1.25rem 1rem -1.25rem; border-top-left-radius: var(--radius-lg); border-top-right-radius: var(--radius-lg);">
                <img src="${currentImgSrc}" data-day-src="${w.image}" data-lume-src="${w.lume_image || w.image}" alt="${w.brand} ${w.model}" class="watch-thumb-img" loading="lazy">
                
                <div style="position: absolute; top: 0.75rem; left: 0.75rem; display: flex; gap: 0.4rem; flex-wrap: wrap; z-index: 2;">
                  <span style="background: rgba(17, 17, 27, 0.88); backdrop-filter: blur(6px); border: 1px solid var(--gold-border); color: var(--gold-primary); font-family: var(--font-mono); font-size: 0.7rem; font-weight: 700; padding: 0.25rem 0.55rem; border-radius: 4px; text-transform: uppercase;">
                    ${w.brand}
                  </span>
                  <span style="background: rgba(17, 17, 27, 0.88); backdrop-filter: blur(6px); border: 1px solid var(--ctp-surface1); color: var(--ctp-subtext1); font-family: var(--font-mono); font-size: 0.7rem; padding: 0.25rem 0.55rem; border-radius: 4px;">
                    ${w.archetype}
                  </span>
                  ${isCasio ? `
                    <span style="background: rgba(255, 153, 0, 0.22); backdrop-filter: blur(6px); border: 1px solid rgba(255, 153, 0, 0.55); color: #ffb84d; font-family: var(--font-mono); font-size: 0.65rem; font-weight: 700; padding: 0.25rem 0.5rem; border-radius: 4px; display: inline-flex; align-items: center; gap: 0.25rem;">
                      <i class="fa-brands fa-amazon"></i> Prime DE First
                    </span>
                  ` : ''}
                </div>

                <div style="position: absolute; top: 0.75rem; right: 0.75rem; background: rgba(17, 17, 27, 0.92); backdrop-filter: blur(6px); border: 1px solid var(--gold-border); border-radius: 8px; padding: 0.3rem 0.6rem; text-align: center; z-index: 2;">
                  <div style="font-size: 0.55rem; font-family: var(--font-mono); color: var(--gold-primary); text-transform: uppercase; font-weight: 700;">JOMW</div>
                  <div style="font-size: 1rem; font-family: var(--font-mono); font-weight: 800; color: #fff;">${w.jomw_spec_score}</div>
                </div>

                <span class="lume-chemistry-badge" style="display: ${lumeActive ? 'inline-flex' : 'none'}; background: ${lumeBadge.bg}; color: ${lumeBadge.color}; border: 1px solid ${lumeBadge.border}; box-shadow: 0 0 12px ${lumeBadge.glow};">
                  <i class="${lumeBadge.icon}"></i>
                  <span>${lumeBadge.label}</span>
                </span>
              </div>

              <!-- Title & Model + Complication Pills -->
              <div style="margin-bottom: 0.85rem;">
                <h3 style="font-family: var(--font-display); font-size: 1.25rem; font-weight: 700; color: #fff; line-height: 1.25;">
                  ${w.model}
                </h3>
                ${(w.complications && w.complications.length) ? `
                  <div style="display: flex; flex-wrap: wrap; gap: 0.35rem; margin-top: 0.45rem;">
                    ${w.complications.map(c => {
                      const isSpecial = ['GMT', 'Power Reserve', 'Moonphase', 'World Time', 'Perpetual Calendar', 'Open Heart', 'Compass', 'Chronograph'].includes(c);
                      const pillStyle = isSpecial
                        ? 'background: rgba(238, 212, 159, 0.12); color: var(--gold-primary); border: 1px solid rgba(238, 212, 159, 0.32);'
                        : 'background: var(--ctp-crust); color: var(--ctp-subtext1); border: 1px solid var(--ctp-surface1);';
                      return `<span style="${pillStyle} font-family: var(--font-mono); font-size: 0.72rem; font-weight: 600; padding: 0.18rem 0.5rem; border-radius: 999px; display: inline-flex; align-items: center; gap: 0.25rem;">${c}</span>`;
                    }).join('')}
                  </div>
                ` : ''}
              </div>

              <!-- Caliper Specs Matrix -->
              <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 0.4rem; background: var(--ctp-crust); padding: 0.65rem; border-radius: var(--radius-md); border: 1px solid var(--ctp-surface0); margin-bottom: 0.85rem; text-align: center;">
                <div>
                  <div style="font-size: 0.65rem; font-family: var(--font-mono); color: var(--ctp-overlay1); text-transform: uppercase;">Diameter</div>
                  <div style="font-size: 0.85rem; font-family: var(--font-mono); font-weight: 700; color: var(--ctp-text);">${w.case_diameter_mm}mm</div>
                </div>
                <div style="background: rgba(238, 212, 159, 0.08); border-radius: 4px;">
                  <div style="font-size: 0.65rem; font-family: var(--font-mono); color: var(--gold-primary); text-transform: uppercase; font-weight: 700;">L2L</div>
                  <div style="font-size: 0.85rem; font-family: var(--font-mono); font-weight: 800; color: var(--gold-primary);">${w.lug_to_lug_mm}mm</div>
                </div>
                <div>
                  <div style="font-size: 0.65rem; font-family: var(--font-mono); color: var(--ctp-overlay1); text-transform: uppercase;">Thick</div>
                  <div style="font-size: 0.85rem; font-family: var(--font-mono); font-weight: 700; color: var(--ctp-text);">${w.thickness_mm}mm</div>
                </div>
                <div>
                  <div style="font-size: 0.65rem; font-family: var(--font-mono); color: var(--ctp-overlay1); text-transform: uppercase;">Lug</div>
                  <div style="font-size: 0.85rem; font-family: var(--font-mono); font-weight: 700; color: var(--ctp-text);">${w.lug_width_mm}mm</div>
                </div>
              </div>

              <!-- Anatomical Wrist Silhouette Assessment -->
              <div style="padding: 0.65rem 0.85rem; border-radius: var(--radius-md); border: 1px solid; margin-bottom: 0.85rem; font-size: 0.75rem; font-family: var(--font-mono); ${fitClass}">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.2rem;">
                  <span style="font-weight: 700; display: inline-flex; align-items: center; gap: 0.35rem;">
                    <i class="${fitIcon}"></i> ${fitTitle}
                  </span>
                  <span style="opacity: 0.85;">${w.lug_to_lug_mm}mm vs ${currentFlatSpan}mm</span>
                </div>
                <div style="font-family: var(--font-body); opacity: 0.9; line-height: 1.35;">
                  ${fitDesc}
                </div>
              </div>

              <!-- Technical Caliber & Build Specifications -->
              <div style="background: var(--ctp-surface0); padding: 0.75rem; border-radius: var(--radius-md); border: 1px solid var(--ctp-surface1); margin-bottom: 0.85rem; font-size: 0.75rem; font-family: var(--font-mono); display: flex; flex-direction: column; gap: 0.35rem;">
                <div style="display: flex; justify-content: space-between;">
                  <span style="color: var(--ctp-overlay1);">Caliber Engine:</span>
                  <span style="color: #fff; font-weight: 600;">${w.movement}</span>
                </div>
                <div style="display: flex; justify-content: space-between;">
                  <span style="color: var(--ctp-overlay1);">Crystal Glass:</span>
                  <span style="color: #fff;">${w.crystal}</span>
                </div>
                <div style="display: flex; justify-content: space-between;">
                  <span style="color: var(--ctp-overlay1);">Bezel Insert:</span>
                  <span style="color: #fff;">${w.bezel}</span>
                </div>
                <div style="display: flex; justify-content: space-between;">
                  <span style="color: var(--ctp-overlay1);">Water Resist:</span>
                  <span style="color: #fff;">${w.water_resistance_m}m ${w.water_resistance_m >= 100 ? '(Screw Crown)' : '(Push-Pull)'}</span>
                </div>
                <div style="display: flex; justify-content: space-between;">
                  <span style="color: var(--ctp-overlay1);">Lume Rating:</span>
                  <span class="lume-target" style="color: var(--lume-bgw9); font-weight: 600;">${w.lume}</span>
                </div>
              </div>

              <!-- Pros & Cons -->
              <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 0.6rem; font-size: 0.75rem; margin-bottom: 0.85rem;">
                <ul style="list-style: none; display: flex; flex-direction: column; gap: 0.3rem;">${prosHtml}</ul>
                <ul style="list-style: none; display: flex; flex-direction: column; gap: 0.3rem;">${consHtml}</ul>
              </div>

              <!-- JOMW Quote & Video Link -->
              <div style="background: var(--ctp-crust); padding: 0.75rem 0.85rem; border-radius: var(--radius-sm); border-left: 2px solid var(--gold-primary); margin-bottom: 1rem;">
                <div style="font-size: 0.75rem; color: var(--ctp-subtext1); font-style: italic; line-height: 1.4;">
                  "${w.jomw_quote}"
                </div>
                ${videoBtnHtml}
              </div>
            </div>

            <!-- Footer Price & Buy Links with >=44px Touch Targets -->
            <div style="padding-top: 0.85rem; border-top: 1px solid var(--ctp-surface0);">
              <div style="display: flex; justify-content: space-between; align-items: flex-end; margin-bottom: 0.85rem;">
                <div>
                  <div style="font-size: 0.65rem; font-family: var(--font-mono); color: var(--ctp-overlay1); text-transform: uppercase;">${priceLabel}</div>
                  <div style="font-size: 1.4rem; font-family: var(--font-display); font-weight: 800; color: var(--gold-primary); line-height: 1;">
                    &euro;${displayPrice.toFixed(0)}
                  </div>
                </div>
                <div style="display: flex; gap: 0.35rem; font-family: var(--font-mono); font-size: 0.7rem;">
                  <span style="background: ${isCasio ? 'var(--gold-bg)' : 'var(--ctp-surface0)'}; border: ${isCasio ? '1px solid var(--gold-border)' : 'none'}; padding: 0.2rem 0.4rem; border-radius: 4px; color: ${isCasio ? 'var(--gold-primary)' : 'var(--ctp-subtext0)'};" title="Amazon.de Retail">&euro;${w.street_price_eur.toFixed(0)}</span>
                  <span style="background: ${!isCasio ? 'var(--gold-bg)' : 'var(--ctp-surface0)'}; border: ${!isCasio ? '1px solid var(--gold-border)' : 'none'}; padding: 0.2rem 0.4rem; border-radius: 4px; color: ${!isCasio ? 'var(--gold-primary)' : 'var(--ctp-subtext0)'};" title="AliExpress Choice">&euro;${w.choice_price_eur.toFixed(0)}</span>
                  <span style="background: rgba(250, 179, 135, 0.1); border: 1px solid rgba(250, 179, 135, 0.3); padding: 0.2rem 0.4rem; border-radius: 4px; color: var(--ctp-peach);" title="11.11 Lowest">&euro;${w.singles_day_price_eur.toFixed(0)}</span>
                </div>
              </div>

              <!-- Buy Action Buttons with >=44px Touch Targets -->
              <div style="display: grid; grid-template-columns: 1.3fr 1fr; gap: 0.5rem;">
                ${isCasio ? `
                  <a href="${w.buy_url_alt}" target="_blank" rel="noopener noreferrer" class="btn-tactile" style="display: flex; align-items: center; justify-content: center; gap: 0.4rem; background: var(--gold-primary); color: #11111b; font-family: var(--font-mono); font-size: 0.8rem; font-weight: 700; padding: 0.65rem 0.5rem; border-radius: var(--radius-sm); text-decoration: none; border: 1px solid var(--gold-hover); min-height: 44px; box-sizing: border-box;" title="Buy on Amazon.de with Prime Next-Day Delivery and Official German Warranty">
                    <i class="fa-brands fa-amazon" style="font-size: 1rem;"></i>
                    <span>Amazon Prime</span>
                  </a>
                  <a href="${w.buy_url_aliexpress}" target="_blank" rel="noopener noreferrer" class="btn-tactile" style="display: flex; align-items: center; justify-content: center; gap: 0.4rem; background: var(--ctp-surface0); color: var(--ctp-text); font-family: var(--font-mono); font-size: 0.8rem; font-weight: 600; padding: 0.65rem 0.5rem; border-radius: var(--radius-sm); text-decoration: none; border: 1px solid var(--ctp-surface1); min-height: 44px; box-sizing: border-box;" title="Check AliExpress Pricing (Note: Slower import and replica risk)">
                    <i class="fa-solid fa-cart-shopping" style="font-size: 0.85rem;"></i>
                    <span>AliExpress</span>
                  </a>
                ` : `
                  <a href="${w.buy_url_aliexpress}" target="_blank" rel="noopener noreferrer" class="btn-tactile" style="display: flex; align-items: center; justify-content: center; gap: 0.4rem; background: var(--gold-primary); color: #11111b; font-family: var(--font-mono); font-size: 0.8rem; font-weight: 700; padding: 0.65rem 0.5rem; border-radius: var(--radius-sm); text-decoration: none; border: 1px solid var(--gold-hover); min-height: 44px; box-sizing: border-box;">
                    <i class="fa-solid fa-cart-shopping"></i>
                    <span>Ali Choice</span>
                  </a>
                  <a href="${w.buy_url_alt}" target="_blank" rel="noopener noreferrer" class="btn-tactile" style="display: flex; align-items: center; justify-content: center; gap: 0.4rem; background: var(--ctp-surface0); color: var(--ctp-text); font-family: var(--font-mono); font-size: 0.8rem; font-weight: 600; padding: 0.65rem 0.5rem; border-radius: var(--radius-sm); text-decoration: none; border: 1px solid var(--ctp-surface1); min-height: 44px; box-sizing: border-box;" title="Shop on ${altStoreName}">
                    <i class="${altStoreIcon}"></i>
                    <span>${altStoreName}</span>
                  </a>
                `}
              </div>
            </div>
          </article>
        `;
      }).join('');

      // Wire up dynamic sunburst sheen listeners on all watch card media containers
      document.querySelectorAll('.watch-card-media').forEach(media => {
        media.addEventListener('mousemove', (e) => {
          const rect = media.getBoundingClientRect();
          const x = ((e.clientX - rect.left) / rect.width) * 100;
          const y = ((e.clientY - rect.top) / rect.height) * 100;
          media.style.setProperty('--sheen-x', `${x}%`);
          media.style.setProperty('--sheen-y', `${y}%`);
        });
      });
    }

    // Initial render
    renderWatches();
  </script>
</body>
</html>
"""
