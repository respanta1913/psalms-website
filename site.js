{
  document.documentElement.classList.add('js');
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const money = v => (v < 0 ? '-' : '') + '$' + Math.round(Math.abs(v)).toLocaleString('en-US');
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // header: transparent over dark hero, solid after scrolling
  const head = $('.head');
  const onScroll = () => head && head.classList.toggle('solid', scrollY > 30);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // mobile menu
  const burger = $('.burger'), nav = $('.nav');
  if (burger) burger.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    burger.setAttribute('aria-expanded', open);
  });
  $$('.nav a').forEach(a => a.addEventListener('click', () => { nav.classList.remove('open'); burger && burger.setAttribute('aria-expanded', false); }));

  // counters
  const count = el => {
    const end = parseFloat(el.dataset.count), dec = (el.dataset.count.split('.')[1] || '').length;
    const pre = el.dataset.pre || '', suf = el.dataset.suf || '';
    if (still) { el.textContent = pre + end.toFixed(dec) + suf; return; }
    const t0 = performance.now(), dur = 1600;
    const step = t => {
      const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      el.textContent = pre + (end * e).toFixed(dec) + suf;
      if (k < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };

  // reveal on scroll
  const seen = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    const el = e.target;
    el.classList.add('in');
    $$('[data-count]', el).forEach(count);
    if (el.dataset.count) count(el);
    $$('.minibars i', el).forEach(i => i.style.height = i.dataset.h + '%');
    seen.unobserve(el);
  }), { threshold: .15, rootMargin: '0px 0px -40px 0px' });
  $$('[data-reveal], .steps, .stage, .minibars, [data-count]').forEach(el => seen.observe(el));

  // spotlight on tiles
  $$('.tile').forEach(t => t.addEventListener('pointermove', e => {
    const r = t.getBoundingClientRect();
    t.style.setProperty('--mx', (e.clientX - r.left) + 'px');
    t.style.setProperty('--my', (e.clientY - r.top) + 'px');
  }));

  // gentle parallax on hero portrait
  const pimg = $('.portrait img');
  if (pimg && !still) addEventListener('scroll', () => {
    const y = Math.min(scrollY, 600);
    pimg.style.transform = `scale(1.08) translateY(${y * 0.06}px)`;
  }, { passive: true });

  // before / after switch
  const sw = $('.switch');
  if (sw) {
    const btns = $$('button', sw), knob = $('.knob', sw), list = $('#balist'), meter = $('#bameter');
    const data = JSON.parse($('#badata').textContent);
    const place = b => { knob.style.width = b.offsetWidth + 'px'; knob.style.transform = `translateX(${b.offsetLeft - 6}px)`; };
    const set = (mode, first) => {
      btns.forEach(b => b.setAttribute('aria-pressed', b.dataset.mode === mode));
      sw.classList.toggle('after', mode === 'after');
      place(btns.find(b => b.dataset.mode === mode));
      const d = data[mode];
      const paint = () => {
        list.className = 'balist ' + mode;
        list.innerHTML = d.items.map(([t, s]) => `<li><i>${mode === 'after' ? '&#10003;' : '!'}</i><div><b>${t}</b><span>${s}</span></div></li>`).join('');
      };
      if (first) paint(); else { list.classList.add('swap'); setTimeout(() => { paint(); }, 250); }
      meter.style.width = d.score + '%';
      meter.style.background = mode === 'after' ? 'linear-gradient(90deg,#3FA27A,#7BD3A8)' : 'linear-gradient(90deg,#DB5656,#E8906A)';
      $$('[data-ba]').forEach(el => el.textContent = d[el.dataset.ba]);
    };
    btns.forEach(b => b.addEventListener('click', () => set(b.dataset.mode)));
    addEventListener('resize', () => place(btns.find(b => b.getAttribute('aria-pressed') === 'true')));
    set('before', true);
  }

  // job dashboard
  const app = $('#jobapp');
  if (app) {
    const jobs = JSON.parse($('#jobdata').textContent);
    const btns = $$('.jobs button', app);
    const show = i => {
      const j = jobs[i], cost = j.labor + j.materials + j.subs, gp = j.contract - cost, m = gp / j.contract * 100;
      btns.forEach((b, k) => b.setAttribute('aria-selected', k === i));
      const d = $('.donut', app);
      d.style.setProperty('--p', Math.max(0, m).toFixed(1));
      d.style.setProperty('--c', m >= 20 ? '#3FA27A' : m >= 10 ? '#D9A54A' : '#DB5656');
      $('.donut b', app).textContent = m.toFixed(1) + '%';
      $('#jname', app).textContent = j.name;
      $('#jmeta', app).textContent = j.city + ' · ' + money(j.contract) + ' contract';
      const rows = [['Labor', j.labor, '#7FB3C2'], ['Materials', j.materials, '#D9A54A'], ['Subcontractors', j.subs, '#EF7A63'], ['Gross profit', gp, '#3FA27A']];
      $('.costs', app).innerHTML = rows.map(([n, v, c]) => `<div class="cost"><span>${n}</span><div class="track"><i style="background:${c}" data-w="${Math.max(0, v / j.contract * 100).toFixed(1)}"></i></div><b>${money(v)}</b></div>`).join('');
      requestAnimationFrame(() => requestAnimationFrame(() => $$('.cost i', app).forEach(x => x.style.width = x.dataset.w + '%')));
      $('.insight', app).innerHTML = j.note;
    };
    btns.forEach((b, i) => b.addEventListener('click', () => show(i)));
    show(0);
  }


  // puzzle: messy pieces settle and flip into place
  const pz = $('#puzzle');
  if (pz) {
    const btns = $$('.toggle button'), cnt = $('#pzcount'), n = $$('.pc', pz).length;
    let timer;
    const tick = solved => {
      clearInterval(timer);
      let k = solved ? 0 : n;
      cnt.textContent = k;
      timer = setInterval(() => { k += solved ? 1 : -1; cnt.textContent = k; if (k <= 0 || k >= n) clearInterval(timer); }, solved ? 120 : 60);
    };
    const set = solved => {
      pz.classList.toggle('solved', solved);
      btns.forEach(b => b.setAttribute('aria-pressed', (b.dataset.s === '1') === solved));
      tick(solved);
    };
    btns.forEach(b => b.addEventListener('click', () => set(b.dataset.s === '1')));
    const io = new IntersectionObserver(es => { if (es[0].isIntersecting) { setTimeout(() => set(true), still ? 0 : 1100); io.disconnect(); } }, { threshold: .35 });
    io.observe(pz);
  }

  // books health check
  const check = $('#healthcheck');
  if (check) {
    const answers = {};
    const qs = $$('.q', check), total = qs.length;
    const arc = $('#ringarc'), num = $('#ringnum'), title = $('#rtitle'), text = $('#rtext'), go = $('#rbtn');
    const C = 2 * Math.PI * 50;
    arc.setAttribute('stroke-dasharray', C);
    const results = [
      { min: 0, t: 'A full rebuild', p: 'Several pieces are missing or in the wrong box. A cleanup comes first: we rebuild the past, then keep it current every month.' },
      { min: 3, t: 'A few pieces missing', p: 'The frame is there. A targeted catch-up fills the gaps, and monthly bookkeeping keeps them filled.' },
      { min: 5, t: 'Nearly solved', p: 'Your books are close to complete. Reporting and forecasting are what turn them into decisions.' }
    ];
    const render = () => {
      const done = Object.keys(answers).length, yes = Object.values(answers).filter(Boolean).length;
      arc.setAttribute('stroke-dashoffset', C * (1 - yes / total));
      arc.setAttribute('stroke', yes >= 5 ? '#3FA27A' : yes >= 3 ? '#D9A54A' : '#DB5656');
      num.textContent = yes + '/' + total;
      if (!done) { title.textContent = 'Answer the six statements'; text.textContent = 'Tap Yes or No on each line. Your result updates as you go.'; go.hidden = true; return; }
      const r = results.filter(x => yes >= x.min).pop();
      title.textContent = r.t;
      text.textContent = r.p + (done < total ? ' (' + (total - done) + ' left to answer)' : '');
      go.hidden = false;
    };
    qs.forEach((q, i) => $$('button', q).forEach(b => b.addEventListener('click', () => {
      answers[i] = b.classList.contains('y');
      $$('button', q).forEach(x => x.setAttribute('aria-pressed', x === b));
      q.classList.toggle('yes', answers[i]); q.classList.toggle('no', !answers[i]);
      render();
    })));
    render();
  }

  // tabs
  $$('[role=tablist]').forEach(list => {
    const tabs = $$('[role=tab]', list);
    const pick = t => tabs.forEach(x => {
      const on = x === t;
      x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1;
      document.getElementById(x.getAttribute('aria-controls')).hidden = !on;
    });
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => pick(t));
      t.addEventListener('keydown', e => {
        const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (d) { const n = tabs[(i + d + tabs.length) % tabs.length]; pick(n); n.focus(); }
      });
    });
  });

  // calculators
  const calcs = {
    diy(v) {
      const yearly = v.hours * 52 * v.rate, plan = 500 * 12, diff = yearly - plan;
      $('#diyBig').textContent = money(yearly);
      $('#diyHours').textContent = Math.round(v.hours * 52) + ' hours a year away from your jobs';
      $('#diyPlan').textContent = money(plan);
      $('#diyDiff').textContent = diff >= 0 ? money(diff) + ' back' : money(-diff) + ' more';
    },
    job(v) {
      const cost = v.labor + v.materials + v.subs, overhead = v.contract * v.overhead / 100;
      const gross = v.contract - cost, net = gross - overhead;
      const gm = v.contract ? gross / v.contract * 100 : 0, nm = v.contract ? net / v.contract * 100 : 0;
      $('#jobBig').textContent = nm.toFixed(1) + '%';
      $('#jobGross').textContent = money(gross) + ' (' + gm.toFixed(1) + '%)';
      $('#jobOver').textContent = money(overhead);
      $('#jobNet').textContent = money(net);
      $('#jobSay').textContent = nm < 0 ? 'This job loses money once overhead is counted. Time to look at pricing or change orders.'
        : nm < 8 ? 'Thin. One surprise on labor or materials and this job breaks even.'
        : 'Healthy. Track actual costs against this estimate while the job runs.';
    }
  };
  $$('[data-calc]').forEach(box => {
    const fn = calcs[box.dataset.calc], inputs = $$('input', box);
    const run = () => {
      const v = {};
      inputs.forEach(i => {
        v[i.name] = parseFloat(i.value) || 0;
        if (i.type === 'range') i.style.setProperty('--fill', ((i.value - i.min) / (i.max - i.min) * 100) + '%');
        const o = box.querySelector('output[for="' + i.id + '"]');
        if (o) o.textContent = (i.dataset.pre || '') + Number(i.value).toLocaleString('en-US') + (i.dataset.suf || '');
      });
      fn(v);
    };
    inputs.forEach(i => i.addEventListener('input', run));
    run();
  });

  // copy email address
  $$('.copy').forEach(b => b.addEventListener('click', async () => {
    const em = $('em', b);
    try { await navigator.clipboard.writeText(b.dataset.copy); em.textContent = 'Copied'; b.classList.add('done'); }
    catch (e) { em.textContent = 'Select it'; }
    setTimeout(() => { em.textContent = 'Copy'; b.classList.remove('done'); }, 2200);
  }));

  // copy email address
  $$('[data-copy]').forEach(b => b.addEventListener('click', async () => {
    const t = b.dataset.copy, em = b.querySelector('em');
    try { await navigator.clipboard.writeText(t); }
    catch (e) { const r = document.createRange(); r.selectNodeContents(b.querySelector('span')); const sel = getSelection(); sel.removeAllRanges(); sel.addRange(r); }
    em.textContent = 'Copied'; b.classList.add('done');
    setTimeout(() => { em.textContent = 'Copy'; b.classList.remove('done'); }, 1800);
  }));


  // seasonal decor, every year. Christmas: Dec 1 to Dec 25. New Year: Dec 26 to Jan 2. Hidden the rest of the year.
  const now = new Date(), mo = now.getMonth(), dy = now.getDate();
  const xmas = mo === 11 && dy <= 25, newyear = (mo === 11 && dy >= 26) || (mo === 0 && dy <= 2);
  if (xmas) {
    const RED = '#A8202A', RED_D = '#7E1219', RED_L = '#D04A4F';
    const bow = (w) => {
      // classic red bow: two loops, knot and two tails
      const h = w * .8, c = w / 2;
      return `<svg width="${w}" height="${h}" viewBox="0 0 40 32" aria-hidden="true">
        <path d="M20 13 L12 30 L16 27 L18 31 Z" fill="${RED_D}"/><path d="M20 13 L28 30 L24 27 L22 31 Z" fill="${RED_D}"/>
        <path d="M20 12 C14 2 3 3 4 10 C5 17 14 16 20 12 Z" fill="${RED}"/><path d="M20 12 C26 2 37 3 36 10 C35 17 26 16 20 12 Z" fill="${RED}"/>
        <path d="M18 11 C14 6 8 6 8 9.5" fill="none" stroke="${RED_L}" stroke-width="1.4" stroke-linecap="round" opacity=".8"/>
        <path d="M22 11 C26 6 32 6 32 9.5" fill="none" stroke="${RED_L}" stroke-width="1.4" stroke-linecap="round" opacity=".8"/>
        <rect x="16.5" y="8.5" width="7" height="7.5" rx="2.2" fill="${RED_D}"/><rect x="17.6" y="9.4" width="2" height="5.5" rx="1" fill="${RED_L}" opacity=".55"/>
      </svg>`;
    };
    const wreath = () => {
      // deep green wreath of layered leaves, red berries, gold glints, red bow at top, hung on a red ribbon
      const W = 84, cx = 42, cy = 52, R = 26;
      const greens = ['#174632', '#1F5A3D', '#2B6E4B', '#225C40'];
      let leaves = '', berries = '', glints = '';
      for (let k = 0; k < 44; k++) {
        const a = k / 44 * Math.PI * 2, rr = R + (k % 3 - 1) * 4.2;
        const x = cx + Math.cos(a) * rr, y = cy + Math.sin(a) * rr, deg = a * 180 / Math.PI + 90 + (k % 2 ? 28 : -28);
        leaves += `<ellipse cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" rx="7.2" ry="3" transform="rotate(${deg.toFixed(0)} ${x.toFixed(1)} ${y.toFixed(1)})" fill="${greens[k % 4]}"/>`;
      }
      [20, 65, 110, 150, 200, 245, 290, 330].forEach((d, k) => {
        const a = d * Math.PI / 180, rr = R + (k % 2 ? 3 : -3), x = cx + Math.cos(a) * rr, y = cy + Math.sin(a) * rr;
        berries += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="2.4" fill="${RED}"/><circle cx="${(x - .7).toFixed(1)}" cy="${(y - .7).toFixed(1)}" r=".8" fill="#F4B3B3" opacity=".8"/>`;
      });
      [40, 130, 175, 260, 310].forEach(d => {
        const a = d * Math.PI / 180, x = cx + Math.cos(a) * (R + 1), y = cy + Math.sin(a) * (R + 1);
        glints += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="1.3" fill="#E8C77A"/>`;
      });
      return `<svg width="${W}" height="${cy + R + 10}" viewBox="0 0 ${W} ${cy + R + 10}" aria-hidden="true">
        <path d="M${cx} 0 L${cx} ${cy - R - 6}" stroke="${RED}" stroke-width="2.2"/>
        <circle cx="${cx}" cy="${cy}" r="${R + 6}" fill="none" stroke="#123726" stroke-width="7" opacity=".55"/>
        ${leaves}${berries}${glints}
        <g transform="translate(${cx - 20} ${cy - R - 17}) scale(1)">${bow(40).replace(/^<svg[^>]*>|<\/svg>$/g, '')}</g>
      </svg>`;
    };
    $$('.hero, .phero').forEach(sec => {
      const bb = document.createElement('div');
      bb.className = 'wreath'; bb.setAttribute('aria-hidden', 'true');
      bb.innerHTML = wreath();
      const sp = document.createElement('div');
      sp.className = 'sparkles'; sp.setAttribute('aria-hidden', 'true');
      sp.innerHTML = [[8, 30, 0], [22, 62, 1.2], [38, 18, 2.1], [55, 48, .6], [70, 26, 3], [84, 66, 1.7], [30, 84, 2.6]]
        .map(([x, y, d]) => `<i style="left:${x}%;top:${y}%;animation-delay:-${d}s"></i>`).join('');
      sec.prepend(sp); sec.prepend(bb);
    });
    const hd = $('.head');
    if (hd) {
      const rule = document.createElement('div'); rule.className = 'hol-rule'; rule.setAttribute('aria-hidden', 'true');
      rule.innerHTML = `<span class="rulebow l">${bow(36)}</span><span class="rulebow r">${bow(36)}</span>`;
      hd.appendChild(rule);
    }
    const legal = $('.foot .legal');
    if (legal) {
      const note = document.createElement('p');
      note.className = 'hol-note';
      note.innerHTML = '<span>Season&rsquo;s greetings from Psalms Bookkeeping Solutions. Wishing you a well-balanced New Year.</span>';
      legal.parentNode.insertBefore(note, legal);
    }
  }

  if (newyear) {
    document.body.classList.add('ny-on');
    const yr = mo === 11 ? now.getFullYear() + 1 : now.getFullYear();
    const medallion = () => `<svg width="70" height="92" viewBox="0 0 70 92" aria-hidden="true">
        <line x1="35" y1="0" x2="35" y2="18" stroke="#D9A54A" stroke-width="1.4"/>
        <circle cx="35" cy="20" r="2.6" fill="#D9A54A"/>
        <circle cx="35" cy="56" r="32" fill="#0B1E24" stroke="#D9A54A" stroke-width="1.6"/>
        <circle cx="35" cy="56" r="27.5" fill="none" stroke="#D9A54A" stroke-width=".7" opacity=".6"/>
        <text x="35" y="49" text-anchor="middle" font-family="Plus Jakarta Sans,Arial,sans-serif" font-size="6.6" font-weight="700" letter-spacing="1.4" fill="#E8C77A">HAPPY</text>
        <text x="35" y="64" text-anchor="middle" font-family="Plus Jakarta Sans,Arial,sans-serif" font-size="14.5" font-weight="800" fill="#F2DCA0">${yr}</text>
        <path d="M24 70 L46 70" stroke="#D9A54A" stroke-width=".7" opacity=".7"/>
        <path d="M35 75.5 l1.3 2.7 2.9.4-2.1 2 .5 2.9-2.6-1.4-2.6 1.4.5-2.9-2.1-2 2.9-.4z" fill="#D9A54A"/>
      </svg>`;
    const burst = (cls) => {
      let rays = '';
      for (let k = 0; k < 14; k++) {
        const a = k / 14 * Math.PI * 2, x1 = 50 + Math.cos(a) * 9, y1 = 50 + Math.sin(a) * 9, x2 = 50 + Math.cos(a) * 40, y2 = 50 + Math.sin(a) * 40;
        rays += `<line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}"/><circle cx="${(50 + Math.cos(a) * 44).toFixed(1)}" cy="${(50 + Math.sin(a) * 44).toFixed(1)}" r="1.4"/>`;
      }
      return `<svg class="${cls}" viewBox="0 0 100 100" aria-hidden="true"><g stroke="#E8C77A" stroke-width="1.1" stroke-linecap="round" fill="#F2DCA0">${rays}</g></svg>`;
    };
    $$('.hero, .phero').forEach(sec => {
      const md = document.createElement('div');
      md.className = 'ny-medal'; md.setAttribute('aria-hidden', 'true');
      md.innerHTML = medallion();
      const fw = document.createElement('div');
      fw.className = 'ny-fireworks'; fw.setAttribute('aria-hidden', 'true');
      fw.innerHTML = burst('b1') + burst('b2') + burst('b3');
      const sp = document.createElement('div');
      sp.className = 'sparkles'; sp.setAttribute('aria-hidden', 'true');
      sp.innerHTML = [[8, 30, 0], [22, 62, 1.2], [38, 18, 2.1], [55, 48, .6], [70, 26, 3], [84, 66, 1.7], [30, 84, 2.6]]
        .map(([x, y, d]) => `<i style="left:${x}%;top:${y}%;animation-delay:-${d}s"></i>`).join('');
      sec.prepend(sp); sec.prepend(fw); sec.prepend(md);
    });
    const hd = $('.head');
    if (hd) { const rule = document.createElement('div'); rule.className = 'hol-rule'; rule.setAttribute('aria-hidden', 'true'); hd.appendChild(rule); }
    const legal = $('.foot .legal');
    if (legal) {
      const note = document.createElement('p');
      note.className = 'hol-note';
      note.innerHTML = `<span>Happy New Year from Psalms Bookkeeping Solutions. Here&rsquo;s to a well-balanced ${yr}.</span>`;
      legal.parentNode.insertBefore(note, legal);
    }
  }

  const y = $('#year'); if (y) y.textContent = new Date().getFullYear();
}
