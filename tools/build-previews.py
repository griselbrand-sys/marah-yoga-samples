"""Render the five independent Starter concepts. Run with Python 3.9+."""
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'previews'
BRAND = 'Marah | Core &amp; Flow'
PLACE = 'San Gabriel Valley, California'
ARROW = '<svg class="arrow" aria-hidden="true" viewBox="0 0 24 24"><path d="M2 12h19m-7-7 7 7-7 7"/></svg>'
SUN = '<svg class="sun" aria-hidden="true" viewBox="0 0 80 48"><path d="M4 39h72M18 45h44M21 39a19 19 0 0 1 38 0"/>' + ''.join(
    f'<path transform="rotate({i*15} 40 39)" d="M40 15V{3 if i%2==0 else 9}"/>' for i in range(-5,6)) + '</svg>'
LEAF = """<svg class="leaf" aria-hidden="true" viewBox="0 0 100 130">
<path d="M6 128Q69 79 77 14M27 110Q46 69 98 66Q75 99 27 110M27 110Q59 84 83 74M39 97Q5 68 26 30Q47 67 39 97M39 97Q26 72 26 43M60 65Q72 37 99 33Q86 55 60 65M63 58Q41 47 50 14Q67 36 63 58M74 30Q70 7 89 2Q87 20 74 30"/></svg>"""
WAVE = '<svg class="wave" aria-hidden="true" viewBox="0 0 100 48">'+''.join(
    f'<path d="M2 {i}q24 -20 48 0t48 0"/>' for i in (12,24,36))+'</svg>'
FLOWER = '<svg class="flower" aria-hidden="true" viewBox="0 0 80 80">'+''.join(
    f'<ellipse cx="40" cy="23" rx="8" ry="21" transform="rotate({i*30} 40 40)"/>' for i in range(12))+'</svg>'

ALT = {
    'about-warrior': 'A standing warrior pose beside sunlit studio windows',
    'class-private': 'Two people talking on their mats before a private lesson',
    'seated': 'A seated twist on a mat in a quiet studio',
    'sunset-silhouette': 'A deep side stretch against a pink evening sky',
    'park-sunset': 'A group practicing together on the grass in late afternoon light',
    'forest-tree-pose': 'Tree pose on a leafy path in the woods',
    'class-online': 'A low lunge on a green mat',
    'cork-blocks': 'Two cork blocks on a green mat',
    'candle-blocks': 'Blocks and mats laid out in a softly lit room',
    'mats-light': 'Rolled mats in a shaft of sunlight',
    'forward-fold': 'Standing forward fold against a pale studio wall',
    'dancer': 'A standing balance in a sunlit corner',
    'hero-window': 'A kneeling stretch by a large window',
    'class-group': 'A group reaching overhead together during a guided stretch',
    'portrait': 'A student seated cross-legged with her eyes closed',
}

def photo(key, cls=''):
    return f'<img class="{cls}" src="../../assets/img/{key}.webp" alt="{ALT[key]}">'

def head(title, prefix='../'):
    return f"""<!doctype html>
<html lang="en-US" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex,nofollow">
  <meta name="description" content="Private yoga, Mat Pilates and small groups with Marah in the San Gabriel Valley, California. Explore classes and plan a first visit. Design preview.">
  <title>{title} · {BRAND}</title>
  <link rel="icon" href="{prefix}sun.svg">
  <link rel="stylesheet" href="{prefix}earthy-minimal.css">
  <link rel="stylesheet" href="{prefix}fonts.css">
  <link rel="stylesheet" href="{prefix}style.css">
</head>"""

NAMES = ['Morning Light', 'Open Air', 'Soft Bloom', 'Studio Rhythm', 'Afterglow']
SECTIONS = {'about':'Meet Marah', 'classes':'Classes', 'first':'First class', 'hours':'Availability', 'inquire':'Inquire'}
ORDER = ['about classes first hours', 'classes first about hours', 'first classes about hours',
         'classes about first hours', 'about first classes hours']
MARKS = [SUN, LEAF, FLOWER, WAVE, SUN]

def navigation(i, order):
    links = ''.join(f'<a href="#{key}">{SECTIONS[key]}{ARROW if key=="inquire" else ""}</a>' for key in order)
    return f"""<header>
  <a class="brand" href="#home">{MARKS[i]}<span>Marah <b>|</b> Core &amp; Flow</span></a>
  <button type="button" class="menu" aria-controls="links" aria-expanded="false">Menu <span></span></button>
  <nav id="links" aria-label="Main">{links}</nav>
</header>"""

def hero(i):
    cta = f'<a class="cta" href="#inquire">Send an inquiry {ARROW}</a>'
    location = f'<p class="label">{PLACE}</p>'
    yoga = 'Private yoga, Mat Pilates and small group classes'
    return [
        f"""<div class="intro">{location}
        <h1>Move with<br>strength <em>&amp; ease.</em></h1>
        <p>{yoga} for all levels, at your own pace.</p>{cta}</div>
        <div class="arch">{photo('about-warrior')}{LEAF}</div>""",
        f"""<div class="slides">{photo('forest-tree-pose')}{photo('park-sunset')}{photo('sunset-silhouette')}</div>
        <div class="intro">{location}<h1>Space to<br>breathe.</h1>
        <p>{yoga} with Marah.</p>{cta}</div>
        <div class="gallery"><a href="#classes">{ARROW} Explore classes</a>
        <div class="controls"><button aria-label="Previous photo">{ARROW}</button>
        <span role="status">01 / 03</span><button aria-label="Next photo">{ARROW}</button></div></div>""",
        f"""{photo('dancer','left')}
        <div class="intro">{SUN}{location}<h1>Yoga &amp;<br><em>Mat Pilates</em></h1>
        <p>One-on-one sessions and small groups. Come as you are, even if it’s your first time on the mat.</p>{cta}</div>
        {photo('portrait','right')}{FLOWER}""",
        f"""{photo('forward-fold')}<div class="intro">{location}
        <h1>Yoga &amp;<br>Mat Pilates<br><em>with Marah.</em></h1>
        <p>Build strength at your own pace with private sessions and small group classes.</p>{cta}{WAVE}</div>""",
        f"""<div class="intro"><div>{location}<h1>Strength in <em>stillness.</em></h1></div>
        <div><p>{yoga} with Marah.</p>{cta}</div></div>
        <div class="diptych">{photo('mats-light')}{photo('seated')}</div>"""
    ][i]

CLASSES = [
    ('Private 1-on-1 Yoga', 'Vinyasa or Gentle Flow', '60 minutes', 'In your home or a private studio',
     'Complete beginners wanting to learn foundational alignment, or experienced practitioners seeking personalized pacing, hands-on adjustments, and stress relief.'),
    ('Private 1-on-1 Mat Pilates', '', '45 or 60 minutes', 'In your home or a private studio',
     'Anyone looking to build deep core strength, improve posture, and tone muscles through low-impact, alignment-focused movement without joint strain.'),
    ('Core &amp; Flow Fusion', 'Yoga + Mat Pilates', '60 minutes', 'Private or small group (duets, friends, or private parties)',
     'Busy individuals who want the best of both worlds, combining targeted Pilates core and stability work with mindful yoga stretching and breathwork.'),
    ('Corporate Workplace Wellness', 'Desktop Detox &amp; Mat Flow', '45 or 60 minutes', 'Group sessions on-site at offices or corporate events',
     'Office teams and corporate groups looking to relieve desk-related neck, shoulder, and lower back tension, boost midday energy, and reduce workplace stress.')
]
FIRST = [
    ('The pace &amp; flow', 'Your first class moves at an unhurried, accessible pace designed to help you settle in without feeling rushed or overwhelmed. We start with a quick check-in about your goals, any injuries, and how your body feels that day, followed by gentle breathwork, foundational alignment, and low-impact movement that warms up your spine and core before ending in a relaxing cool-down.'),
    ('What to bring', 'Just bring yourself, comfortable clothing you can move easily in, a water bottle, and a yoga mat if you have one. Extra mats and props are available if you’re just getting started.'),
    ('How I support beginners', 'You don’t need to be flexible or know any pose names before stepping onto the mat. I break down movements step-by-step using clear, simple cues, offer hands-on modifications or props to fit your body’s current mobility, and always encourage you to listen to your body and take a breather in Child’s Pose whenever you need one.')
]

def classes(i):
    items = []
    for j,(name,kind,time,where,who) in enumerate(CLASSES):
        title = f'<span class="label">0{j+1}</span><span>{name}</span>'
        copy = f'<div><p class="meta">{kind+" · " if kind else ""}{time}</p><p>{where}</p><p><strong>Who it suits</strong> {who}</p></div>'
        if i in (1,3):
            items.append(f'<details{" open" if not j else ""}><summary>{title}</summary>{copy}</details>')
        else:
            media = photo(['seated','cork-blocks','class-private','class-group'][j]) if i==2 else ''
            items.append(f'<article>{media}<h3>{title}</h3>{copy}</article>')
    side = photo('class-online') if i==1 else ''
    return f"""<div class="classname"><p class="label">Classes</p><h2>Ways to practice</h2>{side}</div>
    <div class="offerings">{''.join(items)}</div>"""

def about(i):
    pic = ['class-private','seated','hero-window','class-private','about-warrior'][i]
    return f"""{photo(pic)}
    <div><p class="label">Meet your teacher</p><h2>Hi, I’m Marah.</h2>
      <p>I’m a yoga and Mat Pilates instructor dedicated to helping you move with more strength, ease, and intention.</p>
      <p>With 7 years of experience teaching yoga and 3 years teaching Mat Pilates, my classes blend mindful breathwork with core-focused, functional movement. I hold a 200-hour Ashtanga-Vinyasa certification and am a Registered Yoga Teacher (RYT) with Yoga Alliance.</p>
      <h3>Who I teach</h3>
      <p>I work with students of all levels, from complete beginners stepping onto a mat for the very first time to busy professionals, parents, and active adults looking to build sustainable strength and reduce stress.</p>
      <p>Most of my students come to me because they feel stiff from sitting at a desk all day, want to rebuild core strength safely without high-impact strain, or feel intimidated by crowded studio classes and want personalized guidance at their own pace.</p>
    </div>"""

def first(i):
    pic = ['cork-blocks','class-private','about-warrior','mats-light','candle-blocks'][i]
    text = ''.join(f'<details{" open" if not j else ""}><summary>{title}</summary><p>{body}</p></details>' for j,(title,body) in enumerate(FIRST))
    return f'<div><p class="label">Getting started</p><h2>Your first class</h2>{text}</div>{photo(pic)}'

def hours(i):
    return f"""{MARKS[i]}<div><p class="label">Availability</p>
    <h2>Monday through Saturday</h2><p>7 a.m. to 7 p.m. · {PLACE}</p></div>
    <a class="text-link" href="#inquire">Ask about a time {ARROW}</a>"""

INQUIRY = """<div><p class="label">Booking inquiries</p>
    <h2>Send a message</h2>
    <p>Share your movement goals, experience level, and preferred days and times.</p>
    <p>From there, I can match you with the right private session or small group class, confirm studio or in-home availability in the San Gabriel Valley, and lock in your first appointment.</p>
    <p><strong>Booking link</strong> · To be confirmed</p></div>
    <form>
      <label>Your name<input required autocomplete="name" maxlength="100"></label>
      <label>Email address<input required type="email" autocomplete="email"></label>
      <label>Message<textarea rows="4" maxlength="1800" required></textarea></label>
      <p id="demo">Preview only. This form won’t send or save your information.</p>
      <button class="cta" type="submit" aria-describedby="demo" disabled>Preview inquiry ARROW</button>
      <p role="status"></p>
    </form>""".replace('ARROW',ARROW)

def render(i):
    order = ORDER[i].split()+['inquire']
    content = dict(about=about(i),classes=classes(i),first=first(i),hours=hours(i),inquire=INQUIRY)
    sections = '\n'.join(f'  <section id="{key}" tabindex="-1">{content[key]}</section>' for key in order)
    return f"""{head(NAMES[i])}
<body class="p{i+1}">
<a class="skip" href="#home">Skip to content</a>
{navigation(i, order)}
<main>
  <section class="hero" id="home" tabindex="-1">{hero(i)}</section>
{sections}
</main>
<footer>
  <div><strong>{BRAND}</strong><a href="#home">Back to top ↑</a></div>
  <div><span>Email · To be confirmed</span><span>Social links · To be confirmed</span><span>Domain · To be confirmed</span></div>
  <div><span>Preview {i+1} · Photos are stock placeholders. The logo is temporary.</span><a href="../">All previews {ARROW}</a></div>
</footer>
<script src="../preview.js"></script>
</body>
</html>
"""

for i in range(len(NAMES)):
    directory = OUT/str(i+1)
    directory.mkdir(exist_ok=True, parents=True)
    (directory/'index.html').write_text(render(i),encoding='utf-8')

tiles = ''.join(f"""<a href="{i}/"><img src="covers/{i}.webp" alt="">
    <div><span class="label">Preview {i}</span><h2>{name}</h2>{ARROW}</div></a>""" for i,name in enumerate(NAMES,1))
(OUT/'index.html').write_text(f"""{head('Design previews','')}
<body class="index">
<main>
  {SUN}<p class="label">{BRAND}</p>
  <h1>Five ways to welcome you.</h1>
  <p>Explore each design on your phone or computer. Choose a favorite, or tell me which details you’d like to combine.</p>
  <div class="tiles">{tiles}</div>
  <p>All photos and logos are placeholders. Inquiry forms are for preview only.</p>
</main>
</body>
</html>
""",encoding='utf-8')
