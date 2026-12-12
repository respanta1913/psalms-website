"""Builds the Psalms Bookkeeping Solutions website into the repository root.
Edit text below or add an article in articles.py, then run: python3 _build/build.py
"""
import json, os, datetime
from articles import ARTICLES

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')  # repository root = live website
DOMAIN = 'https://psalmsbookkeeping.com'

# ---------- details used on every page ----------
NAME = 'Psalms Bookkeeping Solutions LLC'
BRAND = 'Psalms Bookkeeping Solutions'
EMAIL = 'info@psalmsbookkeeping.com'
CITY = 'Roseville, CA'
REGION = 'across California and the West Coast'
QUOTE = 'https://2s430zq2i46.typeform.com/to/NcppnNgs'
SOCIAL = {
    'Instagram': 'https://www.instagram.com/psalmsbookkeeping/',
    'Facebook': 'https://www.facebook.com/psalmsbookkeepingsolutions/',
    'Alignable': 'https://www.alignable.com/roseville-ca/psalms-bookkeeping-solutions-llc',
    'Thumbtack': 'https://www.thumbtack.com/ca/sacramento/accounting/psalms-bookkeeping-solutions-llc/service/481052939279671313',
}
WALL = 'https://testimonial.to/psalms-bookkeeping-solutions/all'
NAV = [('services.html', 'Services'), ('industries.html', 'Industries'), ('pricing.html', 'Pricing'),
       ('insights.html', 'Insights'), ('about.html', 'About'), ('contact.html', 'Contact')]
AR = '<span class="ar" aria-hidden="true">&rarr;</span>'
def cta_btn(extra=''):
    return f'<a class="btn{extra}" href="{QUOTE}" rel="noopener">Request a quote {AR}</a>'

ICONS = {
    'hammer': '<path d="M3 21l9-9"/><path d="M14 4l6 6-3 3-6-6z"/><path d="M11 7l2-2"/>',
    'wrench': '<path d="M14.7 6.3a4 4 0 0 0 5 5L21 13l-8 8-3-3 8-8-1.3-1.3a4 4 0 0 0-5-5z"/><path d="M3 21l4-4"/>',
    'brief': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><path d="M3 13h18"/>',
    'store': '<path d="M3 9l2-5h14l2 5"/><path d="M4 9v11h16V9"/><path d="M3 9h18"/><path d="M10 20v-6h4v6"/>',
    'cart': '<circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/><path d="M2 3h3l2.7 12.4a2 2 0 0 0 2 1.6h7.6a2 2 0 0 0 2-1.5L21 8H6"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5"/>',
    'eye': '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    'doc': '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/>',
    'spark': '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
    'camera': '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1"/>',
}
def ico(k):
    return f'<div class="ico" aria-hidden="true"><svg viewBox="0 0 24 24">{ICONS[k]}</svg></div>'

def img(name, alt, cls='', eager=False):
    return (f'<img src="{name}.webp" srcset="{name}-sm.webp 600w, {name}.webp 1200w" '
            f'sizes="(max-width: 900px) 100vw, 50vw" alt="{alt}" class="{cls}" {"fetchpriority=high" if eager else "loading=lazy"} decoding="async">')

# ---------- layout ----------
def schema(extra=None):
    data = [{
        '@context': 'https://schema.org', '@type': 'AccountingService', 'name': NAME,
        'url': DOMAIN + '/', 'logo': DOMAIN + '/logo.png', 'image': DOMAIN + '/og.jpg', 'email': EMAIL, 'priceRange': '$$',
        'description': 'Bookkeeping cleanup and catch-up, monthly bookkeeping and financial reporting for construction, trades, professional services, local service, retail and e-commerce businesses.',
        'knowsAbout': ['Bookkeeping cleanup', 'Catch-up bookkeeping', 'QuickBooks Online', 'Account reconciliation', 'Job costing', 'Cash flow forecasting'],
        'address': {'@type': 'PostalAddress', 'addressLocality': 'Roseville', 'addressRegion': 'CA', 'addressCountry': 'US'},
        'areaServed': [{'@type': 'State', 'name': 'California'}, 'West Coast, United States'],
        'founder': {'@type': 'Person', 'name': 'Richie Mae Espanta'},
        'sameAs': list(SOCIAL.values()),
    }]
    if extra: data.append(extra)
    return ''.join(f'<script type="application/ld+json">{json.dumps(d)}</script>' for d in data)

def faq_schema(items):
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}

def faq_html(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'

def page(slug, title, desc, body, extra_schema=None):
    canon = DOMAIN + '/' + ('' if slug == 'index.html' else slug)
    navlinks = ''.join(f'<a href="{h}"{" aria-current=page" if h == slug else ""}>{t}</a>' for h, t in NAV)
    social = ''.join(f'<a href="{u}" rel="noopener">{n}</a>' for n, u in SOCIAL.items())
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMAIN}/og.jpg">
<meta name="theme-color" content="#0B1E24">
<link rel="icon" type="image/png" href="favicon.png"><link rel="apple-touch-icon" href="icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
{schema(extra_schema)}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="head"><div class="wrap">
<a class="logo" href="index.html" aria-label="{BRAND} home"><img class="lt" src="logo-light.png" alt="" width="156" height="44"><img class="dk" src="logo.png" alt="{NAME}" width="156" height="44"></a>
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
<nav class="nav" id="nav" aria-label="Main">{navlinks}<a class="btn" href="{QUOTE}" rel="noopener">Request a quote</a></nav>
</div></header>
<main id="main">
{body}
<section class="sec" style="padding-top:0"><div class="wrap"><div class="cta" data-reveal="zoom">
<div class="copy"><div class="kicker">Start here</div><h2>Bring us the pieces.</h2><p class="lead">Tell us a little about your business and where your books stand. We'll come back with a clear quote and a straight answer about what it takes.</p>
<div class="btns">{cta_btn()}</div></div>
<div class="pic">{img('richie-coffee', 'Richie Mae Espanta, founder of Psalms Bookkeeping Solutions, holding a coffee cup')}</div>
</div></div></section>
</main>
<footer class="foot"><div class="wrap"><div class="cols">
<div><img src="logo-slogan-light.png" alt="{NAME}. We bring order to financial chaos." width="212" height="76"><p>Bookkeeping cleanup and catch-up, monthly bookkeeping and reporting.</p><p>Based in {CITY}. Working with businesses {REGION}.</p></div>
<div><b>Services</b><a href="services.html#cleanup">Cleanup and catch-up</a><a href="services.html#monthly">Monthly bookkeeping</a><a href="services.html#reconciliations">Account reconciliations</a><a href="services.html#reports">Financial reports</a><a href="services.html#advisory">Reporting and advisory</a><a href="insights.html">Insights</a></div>
<div><b>Industries</b><a href="industries.html#construction">Construction</a><a href="industries.html#trades">Trades and contractors</a><a href="industries.html#professional-services">Professional services</a><a href="industries.html#local-services">Local service businesses</a><a href="industries.html#retail-ecommerce">Retail and e-commerce</a></div>
<div><b>Contact</b><a href="{QUOTE}" rel="noopener">Request a quote</a><a href="mailto:{EMAIL}">{EMAIL}</a>{social}</div>
</div><div class="legal"><span>&copy; <span id="year">{datetime.date.today().year}</span> {NAME}.</span><span>We work alongside your CPA and do not prepare tax returns or give legal advice.</span></div></div></footer>
<script src="site.js"></script>
</body>
</html>'''
    with open(os.path.join(OUT, slug), 'w') as f:
        f.write(html)

def phero(crumb, h1, lead, photo=None, alt=''):
    pic = f'<div class="photo" data-reveal="zoom">{img(photo, alt, eager=True)}</div>' if photo else ''
    return f'''<section class="phero{"" if photo else " solo"}"><div class="wrap">
<div><div class="crumbs"><a href="index.html">Home</a> &nbsp;/&nbsp; {crumb}</div><h1>{h1}</h1><p class="lead">{lead}</p>
<div class="btns">{cta_btn()}</div></div>{pic}
</div></section>'''

# ---------- shared content ----------
PIECES = [  # messy, detail, fixed, detail   (illustration)
    ('Uncategorized transactions', '$18,420 sitting idle', 'Transactions', 'Coded to the right account'),
    ('Venmo deposit', 'from... who?', 'Customer payment', 'Matched to invoice'),
    ('Banks and credit cards', '7 months unreconciled', 'Banks and credit cards', 'Reconciled to statements'),
    ('Duplicates', '43 of them', 'Duplicates removed', 'All 43 cleared'),
    ('Owner draw or expense?', 'anyone\'s guess', 'Owner draw', 'Separated from expenses'),
    ('Undeposited funds', '$9,870 in limbo', 'Deposits', 'Cleared to the bank'),
    ('Receipts', '112 missing', 'Receipts', 'Attached and matched'),
    ('Loan payment', 'booked as expense', 'Loan', 'Principal and interest split'),
    ('Opening balance', "doesn't tie", 'Opening balance', 'Ties to the tax return'),
]
SCATTER = [(-14, -18, -7), (10, 14, 5), (-8, 22, 9), (16, -12, -4), (-4, 8, 6), (12, -20, -9), (-16, 6, 4), (8, 18, -6), (-10, -10, 8)]

FAQ_DIAG = ('What is the diagnostic review?', 'An in-depth look at your books before anyone commits to a cleanup. We go through your QuickBooks file, bank and credit card activity and last tax return, then tell you exactly what is wrong, what it takes to fix and what it will cost.')
FAQ_CLEAN = ('What does a cleanup actually involve?', 'It starts with the diagnostic review. Then we catch up the missing months, reconcile every bank and credit card account to its statements, correct what was coded wrong and tie your opening balances to your last tax return. You get progress reports along the way, so you always know where things stand.')
FAQ_FAR = ('How far behind is too far behind?', "There's no point of no return. We've caught up books that were months, even years behind. The diagnostic review shows how many pieces are missing, and you get a fixed quote before any cleanup work begins.")
FAQ_CPA = ('Do you replace my CPA?', 'No. We keep your books complete all year and work alongside your CPA. At tax time they get a finished file instead of a box of questions, which tends to make everyone happier.')
FAQ_WHERE = ('Do you only work with businesses near Roseville?', "Not at all. We're based in Roseville and work virtually with businesses across California and the West Coast, including Los Angeles.")
FAQ_SOFT = ('What software do you use?', 'QuickBooks Online is home base. Your monthly reports are delivered through a secure client portal, so nothing important ends up buried in an email thread.')
FAQ_PRICE = ('How is pricing set?', 'Every cleanup starts with a diagnostic review and is then quoted as a fixed project. Monthly packages start at $500 for Basic and $1,200 for Standard, with Premium priced to fit. Every quote depends on the volume and complexity of your books.')
FAQ = [FAQ_DIAG, FAQ_CLEAN, FAQ_FAR, FAQ_CPA, FAQ_WHERE, FAQ_SOFT, FAQ_PRICE]

REVIEWS = [
    ('Richie has truly been a blessing as our bookkeeper! She is efficient, organized, always on top of things, and never hesitates to answer our questions. Her knowledge, responsiveness, and dedication make such a difference. We are so grateful to have her. She is simply the best!', 'Susan P.', '5-star review on Google'),
    ('Psalms Bookkeeping has been a saving grace to our company. They have helped to clean up our books&hellip; Richie has been amazing at communication and working with our team to keep everything updated.', 'Jeremy R.', 'President, construction company'),
    ('Psalms Bookkeeping has saved my life. Richie has done an amazing job organizing my books in the most professional way I have ever seen. I know I am in good hands and able to communicate with them at any time.', 'Amber Z.', 'Small business client'),
    ('Richie was very keen and strategic. She made everything easy for me. Also, I didn&rsquo;t know bookkeeping can be virtual now, so the process was smoother.', 'Verified client', 'Review on Thumbtack'),
]

def board():
    tiles = ''.join(f'''<div class="pc" style="--i:{i};--x:{SCATTER[i][0]}px;--y:{SCATTER[i][1]}px;--r:{SCATTER[i][2]}deg"><div class="in">
<div class="fa mess"><i>Out of place</i><div><b>{m}</b><br><span>{md}</span></div></div>
<div class="fa fixed"><i>In place</i><div><b>{f}</b><br><span>{fd}</span></div></div></div></div>''' for i, (m, md, f, fd) in enumerate(PIECES))
    return f'''<div class="board" data-reveal="zoom" data-d="2">
<div class="boardtop"><div class="cnt">Pieces in place <b id="pzcount">0</b> / {len(PIECES)}</div>
<div class="toggle" role="group" aria-label="Show books before or after"><button type="button" data-s="0" aria-pressed="true">Before</button><button type="button" data-s="1" aria-pressed="false">After</button></div></div>
<div class="puzzle" id="puzzle">{tiles}</div>
<div class="picture" aria-label="The finished picture"><div><small>Gross margin</small><b>31.4%</b></div><div><small>Cash runway</small><b>4.2 mo</b></div><div><small>Books current to</small><b>Oct 31</b></div></div>
<p class="note">An illustration of a typical cleanup.</p>
</div>'''

def questions():
    spark_pts = [52, 48, 55, 61, 58, 50, 46, 44, 49, 57, 63, 60, 66]
    W, H, lo, hi = 520, 150, 35, 70
    pts = ' '.join(f'{i * W / (len(spark_pts) - 1):.0f},{H - (v - lo) / (hi - lo) * H:.0f}' for i, v in enumerate(spark_pts))
    floor_y = H - (40 - lo) / (hi - lo) * H
    spark = f'''<svg viewBox="0 0 {W} {H + 20}" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="cg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#3FA27A" stop-opacity=".35"/><stop offset="1" stop-color="#3FA27A" stop-opacity="0"/></linearGradient></defs>
<line x1="0" x2="{W}" y1="{floor_y:.0f}" y2="{floor_y:.0f}" stroke="#EF7A63" stroke-dasharray="6 6" stroke-width="1.5"/>
<text x="4" y="{floor_y - 6:.0f}" fill="#EF7A63" font-size="12" font-family="Plus Jakarta Sans,sans-serif">$40,000 floor</text>
<polygon points="0,{H} {pts} {W},{H}" fill="url(#cg)"/><polyline points="{pts}" fill="none" stroke="#6FD3A6" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
<text x="0" y="{H + 18}" fill="#A9BCC2" font-size="12" font-family="Plus Jakarta Sans,sans-serif">This week</text><text x="{W}" y="{H + 18}" fill="#A9BCC2" font-size="12" text-anchor="end" font-family="Plus Jakarta Sans,sans-serif">Week 13</text></svg>'''
    hb = ''.join(f'<div><span>{n}</span><i style="width:{v / 40 * 100:.0f}%;--c:{c}"></i><b>{v}%</b></div>' for n, v, c in
                 [('Commercial projects', 34, '#6FD3A6'), ('Service calls', 27, '#7FB3C2'), ('Residential remodels', 18, '#D9A54A'), ('Small repairs', 6, '#EF7A63')])
    flow = [('Starting cash', 0, 62400, '#7FB3C2'), ('Collected', 62400, 148900, '#6FD3A6'), ('Payroll', 211300 - 71300, 71300, '#EF7A63'),
            ('Materials', 140000 - 46800, 46800, '#EF7A63'), ('Owner draws', 93200 - 24000, 24000, '#EF7A63'), ('Ending cash', 0, 69200, '#D9A54A')]
    sign = ['', '+', '&minus;', '&minus;', '&minus;', '']
    wf = ''.join(f'<div><span>{n}</span><div class="t"><i style="left:{s / 211300 * 100:.1f}%;width:{v / 211300 * 100:.1f}%;background:{c}"></i></div><b>{sign[k]}${v:,.0f}</b></div>' for k, (n, s, v, c) in enumerate(flow))
    months = [('Jun', 33), ('Jul', 32), ('Aug', 29), ('Sep', 27), ('Oct', 26), ('Nov', 28)]
    mb = ''.join(f'<div><span>{m}</span><i style="width:{v / 36 * 100:.0f}%;--c:{"#EF7A63" if v < 30 and m != "Nov" else "#6FD3A6" if m == "Nov" else "#7FB3C2"}"></i><b>{v}%</b></div>' for m, v in months)
    qs = [
        ('Which customers or services actually make money?', 'Gross margin by type of work', f'<div class="hb">{hb}</div>', '<b>Small repairs</b> keep the crew busy and the margin thin. Worth a second look at pricing.'),
        ('Can we afford a new hire in March?', '13-week cash forecast', spark, '<b>Yes.</b> Cash stays above your $40,000 floor, as long as the two open invoices are collected by mid-February.'),
        ('Where did the cash go last quarter?', 'Cash movement, last quarter', f'<div class="wf">{wf}</div>', 'Revenue was strong, yet cash grew only $6,800. <b>Materials and owner draws</b> quietly took the rest.'),
        ('Is our pricing keeping up with costs?', 'Gross margin by month', f'<div class="hb">{mb}</div>', 'Margin slipped 7 points over the summer as costs crept up. <b>The November price update is already working.</b>'),
        ('Are we ready for our CPA?', 'Year-end checklist', '<ul class="cl"><li>Every bank and credit card account reconciled through December 31</li><li>Balance sheet ties to last year&rsquo;s return</li><li>1099 vendors identified</li><li>Loans split into principal and interest</li><li>Owner activity separated from the business</li></ul>', 'Your CPA gets <b>a finished file</b>, not a box of questions.'),
    ]
    tabs = ''.join(f'<button role="tab" id="qb{i}" aria-controls="qa{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{q}</button>' for i, (q, *_r) in enumerate(qs))
    panels = ''.join(f'<div class="qans" role="tabpanel" id="qa{i}" aria-labelledby="qb{i}"{"" if i == 0 else " hidden"}><h3>{q}</h3><div class="lab">{lab}</div>{vis}<div class="ans">{a}</div></div>' for i, (q, lab, vis, a) in enumerate(qs))
    return f'''<div class="app" data-reveal="zoom"><div class="appbar"><i></i><i></i><i></i><span>Your books, finished &middot; sample answers with illustrative numbers</span></div>
<div class="qapp"><div class="qlist" role="tablist" aria-label="Questions your books can answer">{tabs}</div><div>{panels}</div></div></div>'''

def reviews():
    one = ''.join(f'''<figure class="rev"><blockquote>{q}</blockquote><figcaption><span class="av" aria-hidden="true">{n[0]}</span><span><b>{n}</b>{r}</span></figcaption></figure>''' for q, n, r in REVIEWS)
    return f'''<section class="sec revsec"><div class="wrap">
<div class="shead"><div data-reveal><div class="kicker">In their words</div><h2>Said better than we could.</h2></div>
<p class="lead" data-reveal data-d="1">From clients who handed us their pieces. Read the originals on <a href="https://www.google.com/search?q=Psalms+Bookkeeping+Solutions+LLC" rel="noopener" style="color:var(--coral);font-weight:700">Google</a>, <a href="{WALL}" rel="noopener" style="color:var(--coral);font-weight:700">Testimonial</a> and <a href="{SOCIAL["Thumbtack"]}" rel="noopener" style="color:var(--coral);font-weight:700">Thumbtack</a>.</p></div></div>
<div class="revrail" data-reveal><div class="revtrack">{one}{one.replace('<figure class="rev">', '<figure class="rev" aria-hidden="true">')}{one.replace('<figure class="rev">', '<figure class="rev" aria-hidden="true">')}</div></div>
</section>'''

INDUSTRIES = [
    ('construction', 'hammer', 'Construction', 'General contractors and builders. Job costs, change orders, retainage and draws, each tied to the job that earned it.'),
    ('trades', 'wrench', 'Trades and specialty contractors', 'Electricians, plumbers, HVAC, roofers and landscapers. Trucks, crews and materials sorted so you can see which jobs pay.'),
    ('professional-services', 'brief', 'Professional services', 'Time, retainers and invoices that finally agree with each other, with profit by client.'),
    ('local-services', 'spark', 'Local service businesses', 'Salons, dog trainers and groomers, sports programs, studios and the rest of Main Street. Bookings, packages and payment apps, finally in agreement.'),
    ('retail-ecommerce', 'cart', 'Retail and e-commerce', 'Storefronts and online shops. Inventory, sales tax and Shopify or Amazon payouts unpacked into sales, fees, refunds and cost of goods.'),
]

# ---------- pages ----------
def home():
    marquee_items = ['Months behind', 'Uncategorized transactions', 'Unreconciled accounts', 'Duplicates', 'Undeposited funds', 'Missing receipts', 'Personal spending mixed in', "Opening balances that don't tie", 'Three bookkeepers ago']
    mq = ''.join(f'<span>{m}</span>' for m in marquee_items) * 2
    v1 = ''.join(f'<span style="left:{l}%;top:{t}%;transform:rotate({r}deg);--tx:{tx}px;--ty:{ty}px"></span>' for l, t, r, tx, ty in
                 [(8, 18, -18, 30, 20), (40, 8, 14, 0, 30), (70, 22, -10, -30, 18), (20, 58, 12, 34, -8), (55, 55, -16, 0, -6)])
    v2 = '<span></span>' * 12
    v3 = ''.join(f'<span style="--h:{h}%"></span>' for h in [40, 55, 48, 70, 64, 88])
    stages = [
        ('Find', 'Find every piece', 'We trace every account back to the bank: missing months, duplicates, mystery deposits, personal spending and opening balances that never quite tied.', ['Diagnostic review', 'Catch-up', 'Reconciliations'], f'<div class="vis v1">{v1}</div>'),
        ('Fit', 'Fit them together', 'Each transaction lands in a chart of accounts built around how your business actually earns money. Every balance ties to a statement. No "close enough."', ['Chart of accounts', 'Corrections', 'Tie-outs'], f'<div class="vis v2">{v2}</div>'),
        ('Read', 'Read the whole picture', "With every piece in place, the numbers start talking: what's profitable, where the cash went and what can safely wait.", ['Monthly close', 'KPIs', 'Cash forecasts'], f'<div class="vis v3">{v3}</div>'),
    ]
    st = ''.join(f'<div class="stage-c" data-reveal data-d="{i + 1}">{vis}<div class="k">{k}</div><h3>{t}</h3><p>{d}</p><ul>{"".join(f"<li>{c}</li>" for c in chips)}</ul></div>' for i, (k, t, d, chips, vis) in enumerate(stages))
    qs = ['Every bank and credit card account is reconciled through last month.',
          'Nothing is sitting in "uncategorized" or "ask my accountant."',
          'My books are current, not months behind.',
          'I know which customers, jobs or products earn the most.',
          'I can see my cash position for the next 90 days.',
          'My CPA could use my books exactly as they are today.']
    qhtml = ''.join(f'<div class="q"><span>{q}</span><div class="yn"><button type="button" class="y" aria-pressed="false">Yes</button><button type="button" class="n" aria-pressed="false">No</button></div></div>' for q in qs)
    inds = ''.join(f'<a class="ind" href="industries.html#{a}" data-reveal data-d="{i + 1}">{ico(k)}<h3>{t}</h3><p>{d}</p></a>' for i, (a, k, t, d) in enumerate(INDUSTRIES))
    body = f'''
<section class="hero"><div class="wrap hgrid">
<div data-reveal>
<div class="pill"><i></i>Your Bookkeeping Cleanup Specialist</div>
<h1>Every number has a place. <span class="grad">We find it.</span></h1>
<p class="lead">{BRAND} takes books that are behind, tangled or abandoned halfway and puts every piece back where it belongs. What you get back is a complete picture you can actually make decisions with.</p>
<div class="btns">{cta_btn()}<a class="btn ghost" href="#method">See how it fits together</a></div>
<div class="trust"><div><b data-count="15">15</b><span>years rebuilding books other people gave up on</span></div></div>
</div>
{board()}
</div>
<div class="marquee" aria-hidden="true"><div class="track">{mq}</div></div>
</section>

<section class="sec" id="method"><div class="wrap">
<div class="shead"><div data-reveal><div class="kicker">The method</div><h2>Cleanup is a puzzle. We solve it in three moves.</h2></div>
<p class="lead" data-reveal data-d="1">Messy books rarely have one big problem. They have hundreds of small ones hiding in plain sight. We find each piece, fit it where it belongs and hand back a picture that finally makes sense.</p></div>
<div class="stages">{st}</div>
</div></section>

<section class="sec dark"><div class="wrap">
<div class="shead"><div data-reveal><div class="kicker">The point of it all</div><h2>Finished books answer questions.</h2></div>
<p class="lead" data-reveal data-d="1">That's the whole point. Pick a question and see the kind of answer a complete set of books gives back.</p></div>
{questions()}
</div></section>

<section class="sec white"><div class="wrap split">
<div class="stack2" data-reveal="left"><div class="photo">{img('richie-phone', 'Richie Mae Espanta reviewing a client file at her desk')}</div>
<div class="prog" data-reveal data-d="2"><div class="ph"><div><small>Cleanup progress report</small><div class="big" data-count="81" data-suf="%">81%</div></div><span class="chipg">On schedule</span></div>
<div class="prow"><span>Setup and access</span><div class="t"><i style="--w:100%;background:var(--coral)"></i></div><b>100%</b></div>
<div class="prow"><span>Corrections</span><div class="t"><i style="--w:89%;background:var(--teal)"></i></div><b>89%</b></div>
<div class="prow"><span>Process setup</span><div class="t"><i style="--w:52%;background:var(--gold)"></i></div><b>52%</b></div>
<p class="note" style="margin:10px 0 0">Sample progress report</p></div></div>
<div data-reveal data-d="1"><div class="kicker">While we work</div><h2>Watch the picture come together.</h2>
<p class="lead">Every cleanup comes with progress reports: what's done, what's moving and the short list of things we need from you. No disappearing act, no guessing.</p>
<ul class="checks"><li>Fixed scope and price agreed before we start</li><li>Progress reports from start to finish</li><li>Open questions kept in one place, not buried in your inbox</li><li>A finished file handed to your CPA</li></ul></div>
</div></section>

<section class="sec dark" id="healthcheck"><div class="wrap">
<div class="shead"><div data-reveal><div class="kicker">Self-check</div><h2>How scattered are your pieces?</h2></div><p class="lead" data-reveal data-d="1">Six statements. Be honest, nobody's grading.</p></div>
<div class="check"><div class="qs" data-reveal>{qhtml}</div>
<div class="result" aria-live="polite" data-reveal data-d="2"><div class="ring"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="50" fill="none" stroke="#F1EEE6" stroke-width="12"/><circle id="ringarc" cx="60" cy="60" r="50" fill="none" stroke="#DB5656" stroke-width="12" stroke-linecap="round" transform="rotate(-90 60 60)" style="transition:stroke-dashoffset .6s,stroke .6s"/></svg><span class="num" id="ringnum">0/6</span></div>
<h3 id="rtitle">Answer the six statements</h3><p id="rtext">Tap Yes or No on each line.</p><a class="btn darkbtn" id="rbtn" href="{QUOTE}" rel="noopener" hidden>Request a quote</a></div></div>
</div></section>

<section class="sec"><div class="wrap">
<div class="shead"><div data-reveal><div class="kicker">Industries we serve</div><h2>Five industries. Five very different puzzles.</h2></div>
<p class="lead" data-reveal data-d="1">We serve the industries below, where the books have extra moving parts and the details matter most.</p></div>
<div class="inds">{inds}</div>
<div class="region" data-reveal><svg viewBox="0 0 24 40" fill="none" stroke="#EF7A63" stroke-width="2" aria-hidden="true"><path d="M12 38s9-11 9-20a9 9 0 0 0-18 0c0 9 9 20 9 20z"/><circle cx="12" cy="18" r="3.5"/></svg><div>Based in <b>Roseville</b>. Working with businesses across <b>California and the West Coast</b>.</div></div>
</div></section>

<section class="sec white"><div class="wrap split">
<div data-reveal><div class="kicker">Who's solving it</div><h2>Fifteen years of finding where things belong.</h2>
<p class="lead">{BRAND} is a Roseville firm led by Richie Mae Espanta, with 15 years of experience rebuilding books that other people gave up on.</p>
<p class="lead">Her favorite part of the job is the one most people avoid: opening a file nobody has touched in months and making it make sense again. And we work alongside your CPA, never instead of them.</p>
<div class="btns"><a class="btn darkbtn" href="about.html">More about us {AR}</a></div></div>
<div class="photo" data-reveal="zoom" data-d="1" style="aspect-ratio:3/2">{img('richie-desk', 'Richie Mae Espanta, founder of Psalms Bookkeeping Solutions, at her desk')}<div class="tag"><b>Richie Mae Espanta</b>Founder</div></div>
</div></section>

{reviews()}

<section class="sec white"><div class="wrap split" style="align-items:start">
<div data-reveal><div class="kicker">Questions</div><h2>Before you ask.</h2><p class="lead">Anything else? <a href="mailto:{EMAIL}" style="color:var(--coral);font-weight:700">Email us</a>.</p></div>
<div data-reveal data-d="1">{faq_html(FAQ)}</div>
</div></section>'''
    page('index.html', 'Bookkeeping Cleanup Specialist | Psalms Bookkeeping Solutions',
         'Your bookkeeping cleanup specialist. Behind or messy books rebuilt into a complete picture you can make decisions with, for businesses across California and the West Coast.',
         body, faq_schema(FAQ))

def services():
    rows = [
        ('cleanup', 'Where most clients start', 'Cleanup and catch-up', 'For books that are behind, tangled or abandoned halfway. We rebuild them into a complete, reconciled set and hand them back better than we found them.',
         ['Diagnostic review of your file and bank records', 'Missing months, or years, caught up', 'Every bank and credit card account reconciled to its statements', 'Duplicates, miscoding and personal spending sorted out', 'Opening balances tied to your last tax return', 'A fixed quote and progress reports along the way']),
        ('monthly', 'Keeping the picture whole', 'Monthly bookkeeping', 'Once the puzzle is solved, it stays solved. Every month, every transaction finds its place.',
         ['Transactions coded and matched every month', 'Receipts attached where they belong', 'Receivables and payables kept current', 'Year-end file ready for your CPA']),
        ('reconciliations', 'Proof, every month', 'Monthly account reconciliations', 'Bookkeeping says where the money went. Reconciliation proves it, line by line, against the statement.',
         ['Bank accounts reconciled monthly', 'Credit cards reconciled monthly', 'Loans and lines of credit tied out', 'Odd items flagged, not ignored']),
        ('reports', 'Your numbers, delivered', 'Monthly financial reports', 'The three statements that tell the full story, delivered to your secure client portal every month.',
         ['Profit and loss', 'Balance sheet', 'Statement of cash flows', 'Secure client portal access']),
        ('advisory', 'Putting the picture to work', 'Reporting and advisory', 'Complete books can answer harder questions. We build the reports that turn them into decisions.',
         ['Profitability by job, client, service or product', 'Monthly KPIs, metrics and trends', '13-week rolling cash forecast', 'Annual budget and monthly variance review', 'Quarterly planning session']),
    ]
    blocks = ''.join(f'''<div class="svc" id="{a}"><div data-reveal><span class="num">{k}</span><h2>{t}</h2><p class="lead">{d}</p></div><ul class="checks" data-reveal data-d="1">{"".join(f"<li>{x}</li>" for x in pts)}</ul></div>''' for a, k, t, d, pts in rows)
    body = phero('Services', 'From a box of pieces to a finished picture.', 'Services that build on each other: rebuild the books, keep them whole, prove them every month, then put them to work.', 'richie-standing', 'Richie Mae Espanta standing at her desk') + f'''
<section class="sec"><div class="wrap">{blocks}</div></section>
<section class="sec white"><div class="wrap"><div class="shead"><div data-reveal><div class="kicker">The payoff</div><h2>What finished books can tell you.</h2></div></div>
<div style="background:var(--night);border-radius:30px;padding:clamp(14px,2vw,24px)">{questions()}</div></div></section>'''
    page('services.html', 'Bookkeeping Cleanup, Reconciliations & Monthly Bookkeeping | Psalms Bookkeeping Solutions',
         'Bookkeeping cleanup and catch-up, monthly bookkeeping, monthly account reconciliations, financial reports and advisory from Psalms Bookkeeping Solutions.', body)

def industries():
    detail = {
        'construction': (['Costs that never reached the right job', 'Change orders that were never billed', 'Retainage nobody is tracking', 'Customer deposits recorded as income'],
                         ['Profit on every job, while it is still running', 'Estimate versus actual', 'Retainage and draws tracked to the dollar', 'Overhead built into what you bid']),
        'trades': (['Truck, fuel and tool costs in one big pile', 'Job materials coded as general supplies', 'Service agreements mixed with one-off calls', 'Payment app deposits with no name attached'],
                   ['Which jobs and job types actually pay', 'Costs per truck and per crew', 'Recurring service revenue you can count on', 'Every deposit matched to a customer']),
        'professional-services': (['Hours worked that never became invoices', 'Retainers booked as revenue too early', 'Reimbursable expenses never billed back', 'Partner and owner draws blended in'],
                                  ['Profit by client and by service', 'Retainers recognized as the work is done', 'Billable time that matches invoices', 'Clear owner compensation']),
        'local-services': (['Square, Venmo and Zelle deposits with no names attached', 'Packages and memberships booked as income on day one', 'A slow season nobody planned for', 'Personal and business spending on the same card'],
                           ['Revenue by service, class or event', 'Prepaid packages and memberships tracked properly', 'Cash planned around the slow months', 'Owner pay separated and clear']),
        'retail-ecommerce': (['Card and marketplace payouts booked as one net number', 'Inventory counts that never touch the books', 'Sales tax collected but not tracked', 'Refunds and platform fees buried in deposits'],
                             ['Sales, fees, refunds and shipping unpacked', 'Cost of goods that reflects your shelves and warehouses', 'Sales tax owed, always known', 'Margin by channel and product line']),
    }
    blocks = ''
    for i, (a, k, t, d) in enumerate(INDUSTRIES):
        mess, clean = detail[a]
        extra = ''
        if a == 'construction':
            extra = f'''<div class="calc" data-calc="job" style="grid-column:1/-1;margin-top:8px" data-reveal>
<div class="inputs"><h3 style="margin:0">Quick job profit check</h3>
<div class="field"><label for="contract">Contract value ($)</label><input type="number" id="contract" name="contract" value="185000" min="0" step="1000" inputmode="numeric"></div>
<div class="field"><label for="labor">Labor ($)</label><input type="number" id="labor" name="labor" value="52000" min="0" step="500" inputmode="numeric"></div>
<div class="field"><label for="materials">Materials ($)</label><input type="number" id="materials" name="materials" value="61000" min="0" step="500" inputmode="numeric"></div>
<div class="field"><label for="subs">Subcontractors ($)</label><input type="number" id="subs" name="subs" value="34000" min="0" step="500" inputmode="numeric"></div>
<div class="field"><label for="overhead">Overhead as % of revenue <output for="overhead"></output></label><input type="range" id="overhead" name="overhead" min="0" max="30" step="1" value="12" data-suf="%"></div></div>
<div class="out"><div class="lab">Net margin after overhead</div><div class="big" id="jobBig">0%</div><p id="jobSay" style="margin:6px 0 0;color:var(--on-dark-2)"></p>
<div class="row"><span>Gross profit</span><b id="jobGross"></b></div><div class="row"><span>Overhead share</span><b id="jobOver"></b></div><div class="row"><span>Net profit on this job</span><b id="jobNet"></b></div>
<p class="note">The starting numbers are an example. Swap in one of your own jobs.</p></div></div>'''
        blocks += f'''<div class="svc" id="{a}"><div data-reveal>{ico(k)}<h2 style="margin-top:20px">{t}</h2><p class="lead">{d}</p></div>
<div data-reveal data-d="1" style="display:grid;gap:14px">
<div class="card" style="padding:24px"><b style="color:var(--coral)">Pieces we usually find</b><ul class="checks plain" style="margin-top:14px">{"".join(f"<li>{x}</li>" for x in mess)}</ul></div>
<div class="card" style="padding:24px;background:var(--teal);color:var(--on-dark);border-color:transparent"><b style="color:#fff">What you see once they fit</b><ul class="checks plain" style="margin-top:14px">{"".join(f"<li>{x}</li>" for x in clean)}</ul></div>
</div>{extra}</div>'''
    body = phero('Industries', 'Five industries. Five very different puzzles.', f'We serve the industries below, for businesses {REGION}. Each one hides its own kind of mess, and we know exactly where to look.', 'richie-wide', 'Richie Mae Espanta in her office') + f'''
<section class="sec"><div class="wrap">{blocks}</div></section>'''
    page('industries.html', 'Bookkeeping for Contractors, Service Businesses & Retail | Psalms Bookkeeping Solutions',
         'Bookkeeping cleanup and monthly bookkeeping for construction, trades and specialty contractors, professional services, local service businesses, retail and e-commerce.', body)

def pricing():
    tiers = [
        ('Basic', 'The books, kept whole.', '<div class="price">$500<small> /month and up</small></div>',
         ['Monthly bookkeeping', 'Monthly bank and credit card reconciliations', 'Monthly financial reports: profit and loss, balance sheet and cash flow statement', 'Receivables and payables kept current', 'Year-end file for your CPA', 'Secure client portal'], False),
        ('Standard', 'The books, read every month.', '<div class="price">$1,200<small> /month and up</small></div>',
         ['Everything in Basic', 'Profitability by job, client or product', 'Monthly KPIs, metrics and trends', 'Monthly review call'], True),
        ('Premium', 'The books, looking ahead.', '<div class="price">Custom<small> pricing</small></div>',
         ['Everything in Standard', '13-week cash flow forecast', 'Annual budget and monthly variance review', 'Quarterly planning session', 'Priority support'], False),
    ]
    cards = ''.join(f'<div class="tier{" pick" if pick else ""}" data-reveal data-d="{i + 1}">{"<span class=badge>Recommended</span>" if pick else ""}<h3>{n}</h3><p class="for">{w}</p>{p}<ul class="checks">{"".join(f"<li>{x}</li>" for x in pts)}</ul>{cta_btn("" if pick else " ghost")}</div>' for i, (n, w, p, pts, pick) in enumerate(tiers))
    body = phero('Pricing', 'Clear scope. Honest quotes.', 'Every engagement starts with a diagnostic review. Cleanup is quoted as a fixed project, and monthly packages start at $500.') + f'''
<section class="sec" id="cleanup"><div class="wrap">
<div class="cta" style="margin-bottom:56px" data-reveal><div class="copy"><div class="kicker">Step one</div><h2>Diagnostic review, then cleanup</h2><p class="lead">The diagnostic review is an honest look at what's wrong, what it takes to fix and what it will cost. The cleanup is then quoted as a fixed project, with progress reports until it's done.</p>
<ul class="checks" style="color:var(--on-dark)"><li>Diagnostic review before any work begins</li><li>Fixed project price for the cleanup</li><li>Progress reports along the way</li><li>Every bank and credit card account reconciled</li><li>Finished file handed to your CPA</li></ul>
<div class="btns">{cta_btn()}</div></div>
<div class="pic">{img('richie-phone', 'Richie Mae Espanta working on a client cleanup')}</div></div>
<div class="shead"><div data-reveal><div class="kicker">After the cleanup</div><h2>Monthly packages</h2></div><p class="lead" data-reveal data-d="1">Starting prices are below. Your final quote depends on the volume and complexity of your books. Ask about our referral discount.</p></div>
<div class="tiers">{cards}</div>
</div></section>
<section class="sec white"><div class="wrap split" style="align-items:start"><div data-reveal><div class="kicker">Questions</div><h2>About pricing</h2></div><div data-reveal data-d="1">{faq_html([FAQ_PRICE, FAQ_DIAG, FAQ_FAR, FAQ_CPA])}</div></div></section>'''
    page('pricing.html', 'Bookkeeping Cleanup & Monthly Bookkeeping Pricing | Psalms Bookkeeping Solutions',
         'Diagnostic review, fixed-price bookkeeping cleanup, and monthly packages from $500 (Basic) and $1,200 (Standard). Premium priced to fit.', body, faq_schema([FAQ_PRICE, FAQ_DIAG, FAQ_FAR, FAQ_CPA]))

def about():
    vals = [('search', 'Nothing left unexplained', 'Every balance ties to something you can see: a statement, an invoice, a return. If it doesn\'t tie, we keep digging.'),
            ('eye', 'You can see the work', "Progress reports during a cleanup, and a monthly report package once you're current."),
            ('doc', 'Your CPA, in the loop', 'We keep the books, your CPA files your taxes, and the handoff between us is clean.')]
    cards = ''.join(f'<div class="card" data-reveal data-d="{i + 1}">{ico(k)}<h3>{t}</h3><p>{d}</p></div>' for i, (k, t, d) in enumerate(vals))
    body = phero('About', 'The person behind the pieces.', f'{BRAND} is a Roseville firm led by Richie Mae Espanta, with 15 years of experience rebuilding books that other people gave up on.', 'richie-cardigan', 'Portrait of Richie Mae Espanta') + f'''
<section class="sec white"><div class="wrap split">
<div class="photo" data-reveal="zoom" style="aspect-ratio:3/2">{img('richie-desk', 'Richie Mae Espanta at her desk')}</div>
<div data-reveal data-d="1"><div class="kicker">Richie Mae Espanta</div><h2>Founder</h2>
<p class="lead">Richie has spent 15 years in accounting and bookkeeping. The part of the job she enjoys most is the part most people avoid: opening a file that's been put off for months, finding what went wrong and putting every piece back where it belongs.</p>
<p class="lead">She founded {BRAND} to give small businesses what larger companies take for granted: complete books every month, and someone who can explain what they're saying. Today the firm works with businesses {REGION}.</p></div>
</div></section>
<section class="sec"><div class="wrap"><div class="shead"><div data-reveal><div class="kicker">How we work</div><h2>Three things we don't compromise on.</h2></div></div><div class="cards3">{cards}</div></div></section>'''
    page('about.html', 'About Richie Mae Espanta | Psalms Bookkeeping Solutions, Roseville',
         'Psalms Bookkeeping Solutions is a Roseville firm led by Richie Mae Espanta, with 15 years of experience rebuilding books that other people gave up on.', body)

def contact():
    subj = 'Bookkeeping%20inquiry'
    gmail = f'https://mail.google.com/mail/?view=cm&fs=1&to={EMAIL}&su={subj}'
    quote = f'''<div class="card" data-reveal data-d="1">{ico('doc')}<h3>Request a quote</h3><p>A few questions about your business and your books, and we send back a clear, custom quote.</p>{cta_btn()}</div>'''
    mail = f'''<div class="card" data-reveal data-d="2">{ico('mail')}<h3>Email us</h3><p>Rather write first? This opens a new Gmail message with our address already filled in.</p>
<a class="btn darkbtn" href="{gmail}" target="_blank" rel="noopener">Email us {AR}</a>
<button type="button" class="copybtn" data-copy="{EMAIL}"><span>{EMAIL}</span><em>Copy</em></button></div>'''
    insta = f'''<div class="card" data-reveal data-d="3">{ico('camera')}<h3>Follow along</h3><p>Updates, tips and the occasional before-and-after, posted on Instagram.</p><a class="btn darkbtn" href="{SOCIAL['Instagram']}" rel="noopener">Visit Instagram {AR}</a></div>'''
    body = phero('Contact', 'Ready when your books are.', f'Based in {CITY}. Working virtually with businesses {REGION}.', 'richie-hero', 'Richie Mae Espanta, founder of Psalms Bookkeeping Solutions') + f'''
<section class="sec"><div class="wrap"><div class="cards3">{quote}{mail}{insta}</div></div></section>'''
    page('contact.html', 'Request a Quote | Psalms Bookkeeping Solutions',
         f'Request a bookkeeping cleanup or monthly bookkeeping quote from Psalms Bookkeeping Solutions in Roseville, CA. Email {EMAIL}.', body)


def fmt_date(d):
    return datetime.date.fromisoformat(d).strftime('%B %-d, %Y')

def insights():
    cards = ''.join(f'''<a class="post" href="{a['slug']}.html" data-reveal data-d="{min(i + 1, 5)}"><div class="pmeta"><span>{a['kicker']}</span><span>{fmt_date(a['date'])} &middot; {a['minutes']} min read</span></div><h3>{a['title']}</h3><p>{a['description']}</p><span class="more">Read the article {AR}</span></a>''' for i, a in enumerate(ARTICLES))
    body = phero('Insights', 'Notes from the puzzle table.', 'Articles on cleanup, catch-up and making your numbers useful. New pieces every month.') + f'''
<section class="sec"><div class="wrap"><div class="posts">{cards}</div></div></section>'''
    page('insights.html', 'Bookkeeping Insights & Articles | Psalms Bookkeeping Solutions',
         'Articles on bookkeeping cleanup, catch-up and turning your numbers into decisions, from Psalms Bookkeeping Solutions.', body)

def article_pages():
    for i, a in enumerate(ARTICLES):
        url = f"{DOMAIN}/{a['slug']}.html"
        schema_post = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': a['title'], 'description': a['description'],
                       'datePublished': a['date'], 'dateModified': a['date'], 'mainEntityOfPage': url,
                       'author': {'@type': 'Person', 'name': 'Richie Mae Espanta'},
                       'publisher': {'@type': 'Organization', 'name': NAME, 'logo': {'@type': 'ImageObject', 'url': DOMAIN + '/logo.png'}},
                       'image': DOMAIN + '/og.jpg'}
        others = [b for b in ARTICLES if b['slug'] != a['slug']][:2]
        more = ''
        if others:
            more = '<div class="morepost"><b>Keep reading</b>' + ''.join(f'<a href="{b["slug"]}.html">{b["title"]} {AR}</a>' for b in others) + '</div>'
        body = f'''<section class="phero solo"><div class="wrap"><div>
<div class="crumbs"><a href="index.html">Home</a> &nbsp;/&nbsp; <a href="insights.html">Insights</a> &nbsp;/&nbsp; {a['kicker']}</div>
<h1>{a['title']}</h1>
<div class="byline"><span class="av" aria-hidden="true">RE</span><span><b>Richie Mae Espanta</b>{fmt_date(a['date'])} &middot; {a['minutes']} min read</span></div>
</div></div></section>
<section class="sec white"><div class="wrap"><article class="prose">{a['body']}
<div class="endcta"><h3>Want to know what your books need?</h3><p>Tell us where things stand and we'll come back with a clear quote.</p>{cta_btn()}</div>
{more}</article></div></section>'''
        page(f"{a['slug']}.html", f"{a['title']} | Psalms Bookkeeping Solutions", a['description'], body, schema_post)

def extras():
    pages = ['', 'services.html', 'industries.html', 'pricing.html', 'insights.html', 'about.html', 'contact.html'] + [a['slug'] + '.html' for a in ARTICLES]
    today = datetime.date.today().isoformat()
    urls = ''.join(f'<url><loc>{DOMAIN}/{p}</loc><lastmod>{today}</lastmod></url>' for p in pages)
    with open(os.path.join(OUT, 'sitemap.xml'), 'w') as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    with open(os.path.join(OUT, 'robots.txt'), 'w') as f:
        f.write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
    with open(os.path.join(OUT, 'CNAME'), 'w') as f:
        f.write('psalmsbookkeeping.com\n')
    body = '<section class="phero solo"><div class="wrap"><div><h1>This piece is missing.</h1><p class="lead">The page you were looking for has moved. Try <a href="services.html" style="color:#fff">our services</a> or <a href="contact.html" style="color:#fff">get in touch</a>.</p></div></div></section>'
    page('404.html', 'Page Not Found | Psalms Bookkeeping Solutions', 'This page could not be found.', body)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for old in ['real-estate-bookkeeping.html', 'construction-bookkeeping.html']:
        p = os.path.join(OUT, old)
        if os.path.exists(p): os.remove(p)
    home(); services(); industries(); pricing(); insights(); article_pages(); about(); contact(); extras()
    print('built:', sorted(os.listdir(OUT)))
