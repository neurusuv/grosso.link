"""Generate the Grosso Link site pages (docs/*.md).

Run: python scripts/build_pages.py
"""
import html, io, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'docs')
E = html.escape
CONTACT = 'info@grosso.link'
ADDRESS = ['Grosso Link GmbH', 'St. Jakobstrasse 58', '6330 Cham', 'Switzerland']


def write(name, body, title, desc, home=False):
    fm = f'---\ntitle: {json.dumps(title, ensure_ascii=False)}\ndescription: {json.dumps(desc, ensure_ascii=False)}\n'
    if home:
        fm += 'titleTemplate: Swiss Innovation\n'
    fm += 'aside: false\nsidebar: false\n---\n\n'
    path = os.path.join(DOCS, name + '.md')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    io.open(path, 'w', encoding='utf-8', newline='\n').write(fm + body.strip() + '\n')


# 线描图标（24 网格，描边随 currentColor）
ICON = {
    'chip':   '<rect x="6" y="6" width="12" height="12" rx="1.5"/><rect x="9.5" y="9.5" width="5" height="5" rx=".5"/><path d="M9 2.5V6M15 2.5V6M9 18v3.5M15 18v3.5M2.5 9H6M2.5 15H6M18 9h3.5M18 15h3.5"/>',
    'wave':   '<path d="M2 12h3.5l2-6 3.5 12 3-9 2 3H22"/>',
    'clock':  '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    'thermo': '<path d="M10 13.5V4.5a2 2 0 1 1 4 0v9a4 4 0 1 1-4 0z"/><path d="M12 9v7"/>',
    'prox':   '<path d="M3 12h6"/><circle cx="11" cy="12" r="1.5"/><path d="M15 8a5.5 5.5 0 0 1 0 8M18 5a10 10 0 0 1 0 14"/>',
    'leaf':   '<path d="M5 19C5 11 11 5 19 5c0 8-6 14-14 14z"/><path d="M5 19l8-8"/>',
    'target': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r=".8"/>',
    'fit':    '<path d="M4 4h7v7H4zM13 13h7v7h-7z"/><path d="M11 7.5h4.5V13"/>',
    'lock':   '<rect x="5" y="11" width="14" height="10" rx="1.5"/><path d="M8 11V7.5a4 4 0 0 1 8 0V11"/>',
    'layers': '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 12.5l9 5 9-5"/><path d="M3 17l9 5 9-5"/>',
    'nav':    '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
    'mixed':  '<path d="M2 15c2.5 0 2.5-6 5-6s2.5 6 5 6"/><path d="M12 15h2V9h2v6h2V9h2v6h2"/>',
}


def icon(name):
    return f'<svg class="gl-ico" viewBox="0 0 24 24" aria-hidden="true">{ICON[name]}</svg>'


def head(no, label, title, lead=None):
    lead_html = f'<p class="gl-head__lead">{E(lead)}</p>' if lead else ''
    return (f'<div class="gl-head"><div class="gl-head__meta"><span class="gl-head__no">{E(no)}</span>'
            f'<span class="gl-head__label">{E(label)}</span></div>'
            f'<div><h2 class="gl-h2">{title}</h2>{lead_html}</div></div>')


def feats(items, cols=3):
    return f'<div class="gl-feats gl-feats--{cols}">' + ''.join(
        f'<div class="gl-feat">{icon(ic)}<h3>{E(t)}</h3><p>{E(d)}</p></div>' for ic, t, d in items) + '</div>'


def bullets(items):
    return '<ul class="gl-list">' + ''.join(f'<li>{E(x)}</li>' for x in items) + '</ul>'


def page_hero(label, title, lead, art='phero'):
    return (f'<section class="gl-phero gl-bg gl-bg--{art}"><div class="gl-wrap">'
            f'<p class="gl-kicker"><span class="gl-swiss" aria-hidden="true"></span>{E(label)}</p>'
            f'<h1 class="gl-phero__title">{title}</h1><p class="gl-phero__lead">{E(lead)}</p></div></section>')


STEPS = '''<ol class="gl-steps">
<li><b>Specify</b><span>Your system, the quantity to sense, the interface and the power budget.</span></li>
<li><b>Architect</b><span>The right split between sensor, analog front-end, converter and on-chip logic.</span></li>
<li><b>Design &amp; verify</b><span>Full custom mixed-signal design, verified against a model of your system.</span></li>
<li><b>Qualify</b><span>Silicon validation, reliability qualification and production test.</span></li>
<li><b>Supply</b><span>Plan production volumes and long-term supply around the life of your platform.</span></li>
</ol>'''

def cta(art):
    return CTA.replace('gl-bg--contour', f'gl-bg--cta-{art}')


CTA = f'''
<section class="gl-cta gl-bg gl-bg--contour"><div class="gl-wrap gl-cta__in">
<div>
<p class="gl-kicker gl-kicker--inv"><span class="gl-swiss" aria-hidden="true"></span>Start a conversation</p>
<h2 class="gl-cta__title">Working on a sensor IC project?</h2>
<p class="gl-cta__text">Talk to us about your design, a customer demonstration or your plans for the European market.</p>
</div>
<a class="gl-btn gl-btn--inv" href="mailto:{CONTACT}">{CONTACT}<span class="gl-arrow" aria-hidden="true">→</span></a>
</div></section>
'''

# ---------------- 首页 ----------------
home = f'''
<section class="gl-hero gl-bg gl-bg--world-link"><div class="gl-wrap">
<p class="gl-kicker"><span class="gl-swiss" aria-hidden="true"></span>Grosso Link GmbH · Swiss Innovation since 2013</p>
<h1 class="gl-hero-title">Engineering Services &amp; Market Development for Sensor ICs</h1>
<p class="gl-hero-lead">We design custom mixed-signal chips and help partners demonstrate their technology to customers across Europe.</p>
<div class="gl-actions"><a class="gl-btn" href="./custom-asic">How we work<span class="gl-arrow" aria-hidden="true">→</span></a><a class="gl-btn gl-btn--ghost" href="./technology">Our technology</a></div>
</div></section>
<div class="gl-band"><span>Precision</span><i></i><span>Integration</span><i></i><span>Reliability</span></div>

<section class="gl-section"><div class="gl-wrap">
{head('01', 'IC design', 'One chip, designed for one system', 'Sensor, analog front-end, converter and digital control — integrated on a single piece of silicon that is built around your product, and nobody else’s.')}
{feats([('chip', 'Custom sensor ICs', 'Sensor, analog front-end, ADC and digital control on one chip, built around your system and your interface.'),
        ('wave', 'Precision mixed-signal', 'A high-precision analog signal chain with a low 1/f-noise front-end — the foundation of accurate, low-power sensing.'),
        ('clock', 'Long-life reliability', 'Wide-temperature operation and long-term reliability designed in from the start, for platforms that ship for many years.')])}
</div></section>

<section class="gl-art gl-bg gl-bg--chip"><div class="gl-wrap gl-art__in">
<p class="gl-kicker">Inside the silicon</p>
<h2 class="gl-h2">Every block on the die earns its place</h2>
</div></section>

<section class="gl-section"><div class="gl-wrap">
{head('02', 'Market development', 'Bringing sensor ICs to European customers', 'From our base in Cham, we help technology partners introduce their chips to equipment makers in Switzerland and across Europe.')}
{feats([('target', 'Product demonstrations', 'At trade shows and customer meetings, we show how a sensor IC measures temperature or tracks position in a working system.'),
        ('wave', 'Application support', 'We help engineering teams evaluate a device in their own system, from the first sample to a field trial.'),
        ('nav', 'Local operations', 'We coordinate customer visits, sample logistics and the computing and network resources needed for demonstrations and trials.')])}
</div></section>

<section class="gl-statement gl-bg gl-bg--quote"><div class="gl-wrap">
<p class="gl-quote">“L’esprit de collaboration et l’envie d’explorer de nouvelles opportunités ont été soulignés comme étant les forces motrices des entreprises innovantes.”</p>
<span class="gl-quote-by">Swiss Innovation</span>
</div></section>

''' + cta('cham-panorama')
write('index', home, 'Grosso Link', 'Swiss engineering services for sensor and mixed-signal ICs, from custom chip design to application support and market development in Europe.', home=True)

# ---------------- Technology ----------------
tech = page_hero('Technology', 'Sensor ICs in real applications',
                 'We combine low-noise electronics and on-chip algorithms to measure temperature, position and proximity.', 'wafer-probe') + f'''

<section class="gl-section"><div class="gl-wrap">
{head('01', 'Core technology', 'From sensor signals to measurements')}
<div class="gl-pillars2">
<div class="gl-pcard"><div class="gl-pcard__top">{icon('nav')}<span class="gl-pcard__tag">Pillar 1</span></div>
<h3>Navigation &amp; Position Sensing</h3>
{bullets(['Proven navigation sensing IP from previous-generation products', 'Robust sensing algorithms embedded on-chip', 'The foundation for custom proximity and position sensing ASICs'])}
</div>
<div class="gl-pcard"><div class="gl-pcard__top">{icon('mixed')}<span class="gl-pcard__tag">Pillar 2</span></div>
<h3>High-Performance Mixed-Signal</h3>
{bullets(['High-precision analog signal chain with a low 1/f-noise front-end', 'Sensor, ADC and digital control integrated on one chip', 'Wide-temperature, long-life reliability by design'])}
</div>
</div>
</div></section>

<section class="gl-section gl-section--ice"><div class="gl-wrap">
{head('02', 'Proof point', 'A temperature sensor in volume production', 'For a battery-powered monitor, three questions guide the evaluation. How accurate is the reading as temperature changes? How much current does the chip draw between readings? How is it calibrated?')}
<div class="gl-stats">
<div class="gl-stat"><b>Full range</b><span>accuracy across the whole operating temperature range — not only at room temperature</span></div>
<div class="gl-stat"><b>µA-class</b><span>standby current between measurements</span></div>
<div class="gl-stat"><b>1-point</b><span>calibration in production instead of multi-point trimming</span></div>
</div>
</div></section>

<section class="gl-section"><div class="gl-wrap">
{head('03', 'Application support', 'Evaluating an inductive proximity sensor', 'For industrial equipment, a useful demonstration starts with a moving target. We help engineers check where the sensor switches as the target approaches and where it releases as the target moves away.')}
{feats([('target', 'Programmable thresholds', 'Vary the switching threshold and hysteresis to see how the two switching positions change.'),
        ('thermo', 'Temperature compensation', 'Compare the switching distance at cold start and under load to assess on-chip compensation.'),
        ('clock', 'Repeatability', 'Repeat the motion at the same speed and record the spread in switching positions over successive cycles.')])}
</div></section>
''' + cta('wafer-probe')
write('technology', tech, 'Technology', 'Explore sensor IC design and application testing, from low-power temperature measurement to switching distance and repeatability in proximity sensing.')

# ---------------- Custom ASIC（合作方式） ----------------
asic = page_hero('Services', 'Engineering and market development',
                 'We design custom sensor ICs and help chip suppliers introduce existing devices to European equipment makers.', 'custom-asic-farm') + f'''

<section class="gl-section"><div class="gl-wrap">
{head('01', 'Our services', 'How we work with engineering teams')}
{feats([('chip', 'Custom ASIC design', 'We design the analog front-end, conversion and digital interface around the sensor, power budget and operating conditions of your system.'),
        ('target', 'Market development', 'We identify potential customers and distributors, arrange technical demonstrations at trade shows and follow up on sample requests.'),
        ('wave', 'Application engineering', 'We work with customers to select test conditions, evaluate samples in their equipment and share findings with the chip supplier.'),
        ('nav', 'Local operations', 'We coordinate site visits, local suppliers and equipment logistics in Switzerland and across Europe.')], 4)}
</div></section>

<section class="gl-section gl-section--ice"><div class="gl-wrap gl-split">
<div>
<p class="gl-kicker">Customer evaluations</p>
<h2 class="gl-h2">From a first demonstration to a field trial</h2>
<p class="gl-body">A demonstration can show how a sensor responds to motion. A field trial lets the customer test the same device under the loads and temperatures of a working machine. For these projects, we arrange sample delivery, computing and communications equipment rental, and network access through local providers.</p>
</div>
<div>
<p class="gl-kicker">Planning a trial</p>
{bullets(['Which measurements will guide the customer’s decision?', 'Where will the equipment run, and for how long?', 'What data will the team need to collect and review?'])}
</div>
</div></section>

<section class="gl-section"><div class="gl-wrap">
{head('02', 'Custom ASIC', 'From system requirements to silicon', 'When an application calls for a dedicated chip, we work directly with your engineers. We keep your design and test data confidential throughout development.')}
{STEPS}
</div></section>
''' + cta('custom-asic-farm')
write('custom-asic', asic, 'Services', 'Custom ASIC design, technical demonstrations, customer trials and local support for sensor IC suppliers in Switzerland and across Europe.')

# ---------------- About us ----------------
about = page_hero('About us', 'A Swiss partner for sensor technology',
                  'Based in Cham, we specialise in IC design, application support and European market development.', 'neuchatel') + f'''

<section class="gl-section"><div class="gl-wrap gl-split gl-split--wide">
<div>
<p class="gl-kicker">Our story</p>
<h2 class="gl-h2">From navigation research to sensor applications</h2>
</div>
<div class="gl-prose">

Grosso Link GmbH develops low-power sensor and mixed-signal ICs for industrial and commercial customers, designed around each customer’s own system.

Our roots are in precision temperature measurement and position sensing. Our early research included work with EPFL on navigation algorithms. Today we combine low-noise analog circuits with on-chip processing in custom sensor ICs.

We also help partners bring sensor ICs to market in Switzerland and across Europe. We present products at trade shows, arrange demonstrations for equipment makers and follow up with local distributors.

For customer evaluations, we coordinate local operations, from sample delivery to on-site trials. Project support can include the rental of computing and communications equipment, with network access arranged through local providers.

</div>
</div></section>

<section class="gl-art gl-bg gl-bg--epfl"><div class="gl-wrap gl-art__in">
<p class="gl-kicker">Swiss roots</p>
<h2 class="gl-h2">Lausanne, Neuchâtel, Cham</h2>
<p class="gl-body">Our Swiss roots span research with EPFL in Lausanne, our founding in Neuchâtel in 2013 and our headquarters in Cham, in the canton of Zug.</p>
</div></section>

<section class="gl-section gl-section--ice"><div class="gl-wrap">
<div class="gl-facts">
<div><b>Headquarters</b><span>St. Jakobstrasse 58<br>6330 Cham, Switzerland</span></div>
<div><b>Founded</b><span>2013<br>Neuchâtel</span></div>
<div><b>Focus</b><span>Low-power sensor &amp;<br>mixed-signal ICs</span></div>
<div><b>Services</b><span>IC design &amp;<br>market development</span></div>
</div>
</div></section>
''' + cta('neuchatel')
write('about-us', about, 'About us', 'Grosso Link GmbH in Cham, Switzerland, provides sensor IC design, technical product promotion and local support for customer trials across Europe.')

# ---------------- Contact ----------------
contact = page_hero('Contact', 'Let’s talk about your project',
                    'For IC design, application support and market development in Europe.', 'cham-panorama') + f'''

<section class="gl-section"><div class="gl-wrap gl-contact">
<div class="gl-contact__main">
<p class="gl-kicker">Write to us</p>
<a class="gl-contact__mail" href="mailto:{CONTACT}">{CONTACT}<span class="gl-arrow" aria-hidden="true">→</span></a>
<p class="gl-body">Tell us what you are designing or where you would like to demonstrate your technology. Every enquiry is treated confidentially.</p>
<div class="gl-facts gl-facts--2 gl-contact__facts">
<div><b>Address</b><span>{'<br>'.join(E(x) for x in ADDRESS)}</span></div>
<div><b>Where</b><span>Cham, canton of Zug<br>on the shore of Lake Zug</span></div>
</div>
</div>
<aside class="gl-contact__side">
<p class="gl-kicker">What helps us answer</p>
<ol class="gl-contact__list">
<li><b>Your application</b><span>The sensor or system you are developing or introducing to customers.</span></li>
<li><b>Engineering needs</b><span>Measurement range, accuracy, interface and power requirements.</span></li>
<li><b>Local support</b><span>Where you plan to run trials and what equipment you need on site.</span></li>
<li><b>Market &amp; timing</b><span>Target customers, expected volumes and plans for demonstrations or trials.</span></li>
</ol>
</aside>
</div></section>
'''
write('contact', contact, 'Contact', 'Contact Grosso Link, St. Jakobstrasse 58, 6330 Cham, Switzerland, for sensor IC design, product demonstrations and customer trials in Europe.')

# ---------------- 404 ----------------
nf = page_hero('404', 'Page not found', 'We couldn’t find the page you requested.') + '''
<section class="gl-section"><div class="gl-wrap"><a class="gl-btn" href="/">Back to the home page</a></div></section>
'''
write('404', nf, 'Page not found', 'Page not found')
print('pages written')
