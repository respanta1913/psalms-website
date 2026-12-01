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


  // holiday decor: comes back every year from Dec 1 through Jan 2, and is hidden the rest of the year
  const now = new Date(), mo = now.getMonth(), dy = now.getDate();
  if (mo === 11 || (mo === 0 && dy <= 2)) {
    $$('.hero, .phero').forEach(sec => {
      const sn = document.createElement('div');
      sn.className = 'snow'; sn.setAttribute('aria-hidden', 'true');
      let h = '';
      for (let k = 0; k < 42; k++) {
        const size = 2 + Math.random() * 4;
        h += `<i style="left:${Math.random() * 100}%;width:${size}px;height:${size}px;--dx:${(Math.random() * 80 - 40).toFixed(0)}px;animation-duration:${(9 + Math.random() * 12).toFixed(1)}s;animation-delay:-${(Math.random() * 20).toFixed(1)}s;opacity:${(.35 + Math.random() * .5).toFixed(2)}"></i>`;
      }
      sn.innerHTML = h;
      sec.prepend(sn);
    });
    const hd = $('.head');
    if (hd) {
      const li = document.createElement('div');
      li.className = 'lights'; li.setAttribute('aria-hidden', 'true');
      li.innerHTML = '<b></b>'.repeat(Math.max(12, Math.round(innerWidth / 60)));
      hd.appendChild(li);
    }
  }

  const y = $('#year'); if (y) y.textContent = new Date().getFullYear();
}
