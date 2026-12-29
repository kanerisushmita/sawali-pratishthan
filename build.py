#!/usr/bin/env python3
"""Builds the static pages. Run: python3 build.py
Photos: put files in assets/img and list them in photos.json; team portraits go in assets/team/<slug>.jpg"""
import json, re
from html import escape as e
from pathlib import Path
from urllib.parse import quote
R = Path(__file__).parent
P = json.loads((R/'photos.json').read_text()) if (R/'photos.json').exists() else {}
# photos.json: {"hero":{"src","alt"}, "home":[...], "about":[...], "shelter":[...], "canal":[...], "childcare":[...], "food":[...], "girls":[...], "women":[...], "gallery":[...], "qr":{...}}

MAIL='yuvi_1098@yahoo.co.in'
FB='https://www.facebook.com/share/1EvoGTtieX/'
IG='https://www.instagram.com/sawaliniwaraparbhani'
WA='https://chat.whatsapp.com/JcxEQAyVtbGHnW1wqCK1FN'
NAV=[('index','Home'),('about','About'),('programs','Programs'),('gallery','Gallery'),('contact','Contact')]
LOGO='<img src="assets/logo.jpg" alt="" width="52" height="52">'
SITE='https://kanerisushmita.github.io/sawali-pratishthan/'

def dim(src):
    b=(R/src).read_bytes(); i=2
    while True:  # walk JPEG segments to the frame header
        m,n=b[i+1],int.from_bytes(b[i+2:i+4],'big')
        if 0xC0<=m<=0xCF and m not in (0xC4,0xC8,0xCC):
            return f'width="{int.from_bytes(b[i+7:i+9],"big")}" height="{int.from_bytes(b[i+5:i+7],"big")}"'
        i+=2+n

def video(n,label,cap):  # assets/video/<n>.mp4 with a poster image <n>.jpg
    d=dim(f'assets/video/{n}.jpg'); w,h=map(int,re.findall(r'\d+',d))
    return f'<figure class="vid" style="--r:{w/h:.4f}"><video controls playsinline preload="none" poster="assets/video/{n}.jpg" {d} aria-label="{e(label)}"><source src="assets/video/{n}.mp4" type="video/mp4"><a href="assets/video/{n}.mp4">Download the video</a></video>'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>'
def mail(s): return f'mailto:{MAIL}?subject={quote(s)}'
def ul(items): return '<ul>'+''.join(f'<li>{i}</li>' for i in items)+'</ul>'
def strip(k):
    return '<div class="strip">'+''.join(f'<img src="{p["src"]}" alt="{e(p["alt"])}" {dim(p["src"])} loading="lazy">' for p in P[k])+'</div>' if P.get(k) else ''
def more(t,b): return f'<details><summary>{t}</summary>{b}</details>'
def head(t,d): return f'<header class="page"><div class="wrap"><h1>{t}</h1><p class="lead">{d}</p></div></header>'

def page(name,title,desc,body):
    links=''.join(f'<a href="{n}.html"{" aria-current=page" if n==name else ""}>{l}</a>' for n,l in NAV)
    full='Sawali Pratishthan, Parbhani' if name=='index' else f'{title} | Sawali Pratishthan, Parbhani'
    og=f'<meta property="og:image" content="{SITE}{P["hero"]["src"]}">' if P.get('hero') else ''
    (R/f'{name}.html').write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{full}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{full}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">{og}
<meta name="theme-color" content="#0f3b34">
<link rel="icon" href="assets/logo.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anek+Devanagari:wght@700&family=Anek+Latin:wght@600..700&family=Mukta:wght@400;500;600&display=swap">
<link rel="stylesheet" href="assets/style.css?v=6">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="top"><div class="wrap">
<a class="brand" href="index.html">{LOGO}<span>Sawali Pratishthan<small>Parbhani, Maharashtra</small></span></a>
<button class="burger" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main">{links}<a class="btn" href="donate.html"{" aria-current=page" if name=="donate" else ""}>Donate</a></nav>
</div></div>
<main id="main">
{body}
</main>
<footer><div class="wrap"><div class="foot">
<div><h2>Sawali Pratishthan</h2><p>Shelter, food, healthcare and dignity for homeless, destitute, visually impaired, disabled and elderly people in Parbhani.</p></div>
<div><h2>Reach us</h2><p><a href="tel:+919763838718">97638 38718</a><br><a href="tel:+918862022729">88620 22729</a><br><a href="mailto:{MAIL}">{MAIL}</a></p></div>
<div><h2>Follow</h2><ul><li><a href="{FB}">Facebook</a></li><li><a href="{IG}">Instagram</a></li><li><a href="{WA}">WhatsApp group</a></li></ul></div>
</div>
<p class="legal">Societies Registration Act, 1860: MAH/542/2007. Bombay Public Trusts Act, 1950: F-8342, Parbhani.</p>
</div></footer>
<script src="assets/site.js?v=3"></script>
</body>
</html>
''')

# ---------- Home ----------
areas=[('Shelter and rehabilitation','Safe shelter and a life of dignity for people who are homeless, destitute, visually impaired, disabled or living on the streets.'),
('Food and nutrition','Regular access to wholesome, nutritious meals.'),
('Healthcare','Health check-up camps, medical treatment and essential medical assistance.'),
('Care for the elderly','Love, care, security and support for destitute elderly men and women.'),
('Disability and visual impairment support','The facilities and assistance each person needs.'),
('Dignity and inclusion','Working so that every person lives free from discrimination.'),
('Social awareness','Talking openly about homelessness, neglect of the elderly and our shared responsibility.')]
progs=[('shelter','Sawali Niwara','A shelter near Parbhani railway station, home to 42 people today.'),
('food','Food distribution','Free meals for about 200 people every Tuesday.'),
('childcare','Child care scheme support','Surveying single women and helping their children get government benefits.'),
('girls','Guidance for adolescent girls','School workshops on health, safety and confidence.'),
('canal','Canal and stream clearing','Restoring the flow of water to farms in Purna taluka.'),
('women','Women’s self-help groups','Training, and help selling what the groups make.')]
offer=[('Clothing and essentials','Clothing, footwear, hygiene products and daily necessities.'),
('Festivals together','Diwali, Eid, Holi and Ramadan, celebrated with those who have no one else.'),
('Birthday and memorial annadan','Donate a meal to mark a birthday, a death anniversary or another day that matters to you.'),
('Rescue and rehabilitation','We find people in need on streets, at railway stations and near bus terminals, and connect them with shelter.'),
('Community participation','Volunteers, donors, organizations and CSR partners all take part in the work.')]
hero=P.get('hero')
page('index','Home','Sawali Pratishthan runs a free shelter in Parbhani, Maharashtra, and brings food, healthcare and dignity to homeless, destitute, visually impaired and disabled people.',f'''
<div class="hero{" has-photo" if hero else ""}">{f'<img class="photo" src="{hero["src"]}" alt="{e(hero["alt"])}">' if hero else '<div class="word" lang="mr" aria-hidden="true">सावली</div>'}
<div class="wrap"><h1>A roof of hope for those who have none</h1>
<p>Sawali means shade in Marathi. In Parbhani, we give shelter, food, healthcare and company to people who are homeless, destitute, visually impaired or disabled.</p>
<div class="row"><a class="btn" href="donate.html">Donate</a><a class="btn ghost" href="contact.html#visit">Visit the shelter</a></div></div></div>

<section class="dark" style="border-top:1px solid #ffffff26"><div class="wrap split"><div><h2>What your support has done so far</h2><p>For us, impact is a positive change in one person’s life. These are the people behind the count.</p>
<div class="story">{video('welcome-to-shelter','An elderly man is led by the hand to the Sawali Niwara shelter and shown to a bed','')}<div><h3>From the road to a bed of his own</h3><p>Our team walks an elderly man to Sawali Niwara and shows him to his bed.</p><p><a href="programs.html#videos">Watch more videos</a></p></div></div></div>
<ul class="ledger">
<li><b>138</b><span>homeless, destitute, visually impaired and disabled people supported</span></li>
<li><b>22</b><span>people reunited with their families</span></li>
<li><b>200</b><span>people served a meal every Tuesday at the Government Women’s Hospital, Parbhani</span></li>
<li><b>160</b><span>children of single parents helped to access child care schemes</span></li>
<li><b>500</b><span>teenage girls guided on adolescent health and development</span></li>
<li><b>25</b><span>villages in Purna taluka where we worked on canals, streams and farmer guidance</span></li>
</ul></div></section>

<section><div class="wrap"><h2>Our programs</h2><ul class="progs">{"".join(f'<li><a href="programs.html#{i}"><h3>{t}</h3><span>{d}</span><i aria-hidden="true">→</i></a></li>' for i,t,d in progs)}</ul>{strip("home")}</div></section>

<section class="mist"><div class="wrap"><h2>What we work on</h2><div class="defs">{"".join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t,d in areas)}</div></div></section>

<section><div class="wrap split"><div><h2>Ways we show up</h2><p class="lead">Beyond a bed and a meal, the everyday things that make a place feel like home.</p></div>
<div>{"".join(f'<h3>{t}</h3><p>{d}</p>' for t,d in offer)}</div></div></section>

<section class="dark"><div class="wrap split"><h2>Mark a special day with a meal</h2><div><p class="lead" style="color:#d5e8e1">Birthdays, wedding anniversaries, memorial days: share the day by feeding someone who needs it. The shelter runs without government grants, on the generosity of people like you.</p><div class="row"><a class="btn" href="donate.html">See how to donate</a><a class="btn ghost" style="color:#fff" href="contact.html">Contact us</a></div></div></div></section>
''')

# ---------- About ----------
team=[('Yuvraj Marotrao Gavhane','Director','B.A., M.S.W., G.D.C.&A.','20 years in social work, including the Childline project, microplanning and School in Development (SID) with UNICEF-AAMRAE. Working on shelter for homeless, destitute, blind and disabled people since 2020.'),
('Digambarrao Jagannathrao Karhale','Director','B.A.','More than 50 years of social work at the grassroots.'),
('Suvarna Madhukarrao Poul','Director','B.A.','More than 30 years in women’s empowerment and self-help groups.'),
('Sukeshini Rajendra Choudhary','Director','B.A., M.S.W.','20 years in social work. Former CWC member at Parbhani and counsellor in the Bharosa Cell at the S.P. Office. Administrative officer at the One Stop Centre, Parbhani.'),
('Pradhnya Eshwar Nagarkar','Director','B.A., M.S.W.','More than 20 years in social work, event management and anchoring.'),
('Yogesh Wamanrao Tawade','Director','B.A., M.S.W.','More than 20 years in the social field in Mumbai, across various programs.'),
('Adv. Vidya Yashwant Premavati Sarmalkar','Director and Legal Adviser','B.A., M.S.W., LL.B.','20 years in women’s empowerment and legal services.'),
('Vitthal Laxmanrao Kale','Director','B.Sc.','More than 20 years in social work and teaching.'),
('Kashinathrao Shankarrao Maid','Director','B.A.','Over 25 years in social work. Has personally conducted the funeral rites of more than 200 poor and destitute people.'),
('Pathan Yakhtyarkhan','Adviser','M.S.W.','30 years of experience as a state-level Master Trainer with YASHADA and UNICEF. City Manager, DAY-NULM, Parbhani City Municipal Corporation.'),
('Siddharth Ramrao Tongrao','Master Trainer','M.A., B.Ed. (English)','More than 18 years in social projects such as microplanning and SID, and in teaching.'),
('Anurath Marotrao Kamble','Master Trainer','B.Com.','Social work and training programs including SHG, PRA and microplanning since 2007.'),
('Anand Dattatray Tupsamander','Master Trainer','B.Com., M.B.A. (Finance), G.D.C.&A.','More than 18 years in training programs including SHG, PRA, microplanning and SID.'),
('Pradeep Bhimrao Landge','Project Coordinator and Counselor','M.S.W., M.A. (Psychology)','More than 5 years in shelter for homeless people and health programs.'),
('Sudesh Vasant Kamble','Volunteer','B.A., M.S.W.','Volunteers at the shelter home.'),
('Suresh Marotrao Kamble','Social Worker','B.A.','25 years of work with senior citizens.'),
('Pradeep Balaji Bhosle','IT Expert','B.C.S.','Handles social media and data entry.')]
def slug(n): return re.sub(r'[^a-z]+','-',n.lower().replace('adv. ','')).strip('-')
def person(n,r,q,b):
    w=n.replace('Adv. ','').split(); f=R/f'assets/team/{slug(n)}.jpg'
    pic=f'<img class="face" src="assets/team/{slug(n)}.jpg" alt="{n}" loading="lazy">' if f.exists() else f'<div class="face" aria-hidden="true">{w[0][0]}{w[-1][0]}</div>'
    return f'<div class="person">{pic}<div><h3>{n}</h3><p class="role">{r}</p><p>{q}</p><p>{b}</p></div></div>'
values=['Humanity','Human dignity','Equality and inclusion','Service and dedication','Transparency and accountability','Compassion and empathy','Independence and empowerment','Safety and well-being','Collaboration and partnership','Commitment and sustainability']
page('about','About','How Sawali Pratishthan began in Parbhani in 2007, why it opened Sawali Niwara in 2024, and the people who run it.',head('Colleagues who chose to do more, together','Sawali Pratishthan was founded in Parbhani in 2007 by people who had already worked side by side for a decade.')+f'''
<section><div class="wrap split"><h2>Who we are</h2><div>
<p>On September 10, 2007, a group of colleagues met at Yeldarkar Colony on Basmat Road, Parbhani, and decided to register a new organization. After detailed discussion they agreed on its name unanimously: Sawali Pratishthan.</p>
<p>Our main aim is that homeless, destitute, visually impaired and disabled people can exercise their right to live with dignity. To that end we opened Sawali Niwara, our shelter, in 2024. It provides food, clothing, shelter and healthcare, along with counseling and recreation.</p>
<p>Homelessness has many causes: poverty, physical or mental illness, sexual exploitation, addiction, domestic violence, a lack of affordable housing, discrimination, and disasters. An estimated 1.8 million people in India are homeless today, without secure shelter, adequate clothing or enough food. Sawali Niwara is our response.</p>
<p>We also help children of single parents reach government child care schemes, run workshops for teenage girls in schools, and work with farmers on canals, streams, desilting and guidance camps.</p>
</div></div></section>
<section class="dark"><div class="wrap split"><h2>How Sawali Niwara started</h2><div>
<p class="lead" style="color:#fff">“A small endeavor to build a roof of hope in the lives of those who have no roof over their heads.”</p>
<p>A home is where a family lives in harmony, where lives flourish and dreams come true. Many people in our society are deprived of one. Some have lost their homes, their families’ support and any sense of security, and face neglect and deep loneliness.</p>
<p>We believe every person has the right to live with love, security and dignity. From that belief came Sawali Niwara, which opened in Parbhani on October 1, 2024.</p>
<p>It offers a safe place to stay, nutritious food, healthcare, sanitation, daily necessities and emotional support. Generous individuals, social workers, NGOs, charitable groups and caring citizens have kept it going. It is becoming more than a place to stay: a home that gives the lonely the warmth of a family.</p>
<p>For us, social service is a sacred mission to uphold our shared humanity.</p>
</div></div></section>
<section><div class="wrap split"><div><h2>Vision</h2></div><p class="lead" style="color:var(--ink)">To become a leading and exemplary social service organization, committed to ensuring that every homeless, destitute, visually impaired, differently-abled and elderly person has the opportunity to live a safe, healthy and dignified life.</p></div>
<div class="wrap split" style="margin-top:56px"><div><h2>Mission</h2></div><p class="lead" style="color:var(--ink)">To provide safe shelter, nutritious food, healthcare, essential facilities and emotional support to homeless, destitute, visually impaired, differently-abled and elderly individuals; to protect their rights and promote their rehabilitation, independence and social inclusion; and to empower them to live with dignity and confidence through collaboration with government bodies, corporate organizations, NGOs and compassionate individuals.</p></div>{f'<div class="wrap">{strip("about")}</div>' if P.get("about") else ""}</section>
<section class="mist"><div class="wrap split"><h2>What we hold to</h2><ul class="values">{"".join(f"<li>{v}</li>" for v in values)}</ul></div></section>
<section id="team"><div class="wrap"><h2>Our team</h2><div class="team">{"".join(person(*t) for t in team)}</div></div></section>
''')

# ---------- Programs ----------
fac=[('Safe shelter','Cots, bed sheets, blankets, storage boxes and hygiene kits, plus clothing, footwear and dining essentials. A solar system heats water for bathing.'),
('Nutritious diet','Tea and breakfast, lunch, evening tea and dinner every day, made possible by donors, organizations and volunteers.'),
('Healthcare','Regular check-ups and medication, monthly screenings, and help with procedures such as MRI scans. Cataract surgery arranged for 20 people so far.'),
('Counseling','Conversation, affection and companionship for people facing loneliness, depression or estrangement, with an experienced professional counselor.'),
('Recreation','Television, cultural programs, birthdays, and every festival: Diwali, Dussehra, Gudi Padwa, Holi, Eid and Christmas.'),
('Government schemes','Help getting Aadhaar, voter ID and ration cards, pensions and other public welfare benefits.'),
('Family reunion','We trace families, listen to both sides and counsel them through conflict. 22 people have been reunited with their families.'),
('Outreach surveys','We look for people in need at railway stations, bus terminals, hospitals and on the streets, and bring them to the shelter.'),
('Volunteering','Social work students, activists, institutions, NGOs and companies all take part in the shelter’s work.')]
GN={g['id']:g for g in P.get('gallery') or []}
def more_photos(k): return f'<p style="margin-top:20px"><a href="gallery.html#{k}">See all {len(GN[k]["photos"])} photos</a></p>' if k in GN else ''
def prog(i,t,intro,body): return f'<section class="prog" id="{i}"><div class="wrap"><div class="split"><div><h2>{t}</h2><p class="lead">{intro}</p></div><div>{body}</div></div>{strip(i)}{more_photos(i)}</div></section>'
shelter=f'''<section class="prog light" id="shelter"><div class="wrap"><div class="split"><div><h2>Sawali Niwara</h2><p class="lead">Our shelter for homeless people, open since October 1, 2024 at Sakhla Plot, near Parbhani railway station.</p>
<p>Old age, difficult family circumstances, and physical or mental challenges force some people to live on streets, at bus stands and railway stations, or in temples and dargahs. We offer them food and a bed, and also love, company and self-respect.</p><p>The shelter runs without government grants. Generous individuals keep it open.</p></div>
<ul class="ledger"><li><b>42</b><span>people living at the shelter now</span></li><li><b>138</b><span>people served to date, of whom 22 were reunited with their families and 9 have passed away</span></li><li><b>26</b><span>monthly health camps held</span></li><li><b>20</b><span>eye surgeries performed</span></li><li><b>500+</b><span>generous contributors, with 50 supporting individuals and organizations</span></li></ul></div>
<div class="fac">{"".join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in fac)}</div>
<p style="margin-top:40px">Our health partners include the Parbhani Municipal Corporation’s Health Department, R.P. Medical College, Prafulla Patil Ayurvedic Medical College, the Lions Club, and several doctors and donors.</p>{strip("shelter")}{more_photos("life")}
<h3 class="vh" id="videos">Videos from our work</h3>
<div class="vids">{video('meeting-on-bench','A team member talks with an elderly man sitting on a public bench','Talking with an elderly man on a public bench')}{video('homeless-day-songs','Women sing for shelter residents seated around a red carpet','Songs with residents on World Homeless Day')}</div>
<div class="vids">{video('street-outreach','Volunteers with leaflets speak to people on the streets of Parbhani','Outreach survey on the streets of Parbhani, November 2025')}{video('first-day-care','Staff help a man wash at the shelter','Helping a man wash and start afresh')}{video('help-with-bathing','A team member helps a man who uses crutches to bathe and dress','“God is not in stone, but in people”: help with bathing and dressing')}</div>
<h3 class="vh" id="last-rites">Performing the last rites of a homeless and destitute person</h3>
<div class="vids solo">{video('last-rites','Team members carry a garlanded bier out of the Sawali Niwara shelter to a hearse and on to the cremation ground','')}</div></div></section>'''
food=prog('food','Food distribution','Every Tuesday, about 200 people in need receive a free meal.',
'<p>We serve relatives of women admitted to hospital, poor families staying with patients, and homeless people, travelers and others going without food around the railway station.</p><p>That is about 800 meals a month, and nearly 10,400 over a year. For relatives of patients in government hospitals, who often struggle to arrange their own meals, it is a real relief.</p><h3>What we want this to do</h3>'+ul(['Make sure no one goes hungry','Ease the burden on relatives accompanying patients','Support homeless and marginalized people','Encourage food donation, generosity and social commitment','Involve individuals, organizations and volunteers in service'])+'<h3>Join in</h3><p>We invite individuals, business owners and organizations to sponsor meals on birthdays, wedding anniversaries, death anniversaries, memorial days and other milestones.</p><p><a class="btn" href="donate.html">Donate food</a></p>')
child=prog('childcare','Child care scheme support','A survey of single women, and steady work to get their children the support they are entitled to.',
'<p>Death of a husband, divorce, abandonment, family disputes or domestic violence leave many women raising children alone. Money, health, schooling and social security all become harder. We find these families in and around Parbhani and help their children stay in education. So far we have helped 160 children of single parents access child care schemes.</p>'
+more('What the project sets out to do',ul(['Identify single women in Parbhani city and nearby areas through a survey','Record their children’s number, ages, schooling and health','Help eligible children benefit from child care and welfare schemes','Enroll children who are out of school','Provide uniforms, notebooks, textbooks and educational support','Hold health check-up camps for children','Tell women about government schemes, financial help and empowerment programs','Raise awareness of children’s rights and safety','Encourage confidence, values and self-reliance in children']))
+more('How we help with the Child Care Scheme','<p>The scheme is run by the Department of Women and Child Development, Government of Maharashtra.</p>'+ul(['Explain who is eligible','List the documents needed','Help fill in the application forms','Coordinate with offices to obtain certificates','Help submit applications','Follow up on each application','Contact approved families to check the benefit is arriving'])))
girls=prog('girls','Guidance for adolescent girls','School workshops that explain the changes between 12 and 18, clearly and without shame.',
'<p>Without good information, girls can meet adolescence with fear, hesitation and misconceptions. Our workshops give scientific information about physical, mental and emotional changes in simple language. We have guided 500 teenage girls so far.</p>'
+more('Menstruation and hygiene','<p>Girls learn what menstruation is and why it happens, and that it is natural and nothing to hide.</p>'+ul(['Using clean sanitary pads correctly and disposing of them safely','Bathing regularly, drinking enough water and eating well','Seeing a doctor for irregular cycles, excessive bleeding or severe pain']))
+more('Mental and emotional changes',ul(['Recognizing and expressing emotions','Coping with stress and exam anxiety','Building confidence and a positive mindset','Knowing one’s own abilities','Talking to a parent, teacher or trusted person when things are hard']))
+more('Safety and self-protection',ul(['The difference between good touch and bad touch','Saying a clear no to behavior that feels uncomfortable','Knowing they have complete authority over their own bodies','Taking care with strangers, and online','Never sharing personal photos, information or passwords with strangers','Telling a trusted adult about harassment, threats or mistreatment']))
+more('Education, career and self-reliance','<p>Girls hear about higher education, skill development, competitive examinations, vocational training and financial independence, and are encouraged not to give up their studies when challenges come.</p>')
+'<h3>What changes</h3><p>Girls gain accurate information, better hygiene habits and more confidence in making decisions and protecting themselves. Schools, parents and the wider community become more aware too.</p>')
villages='Degaon, Suhagan, Barbadi, Mategaon, Surwadi, Aadgaon, Aavhai, Marsul, Pangara, Chudava, Vai, Dhotra, Pandhari, Gour, Pimpala Lokhande and Govindpur'
canal=prog('canal','Canal and stream clearing','Bringing irrigation water back to farms across Purna taluka, Parbhani district.',
f'<p>Grass, thorny shrubs, soil and silt block canals until water no longer reaches the fields at the tail end. Natural streams narrow and clog in the same way. We cleaned canals under the Purna Irrigation Division, Vasmatnagar, and cleared and straightened streams, working with farmers and villagers throughout.</p><h3>Where we worked</h3><p class="villages">Villages including {villages}.</p>'
+more('Canal cleaning',ul(['Removing overgrown grass, shrubs and thorny plants','Clearing trash, soil and silt','Cleaning the points where flow is obstructed','Teaching farmers how to clean and maintain canals']))
+more('Stream clearing and straightening',ul(['Removing vegetation, waste and silt','Taking out obstacles so streams run naturally','Opening drainage paths before the monsoon','Raising awareness about preventing water wastage']))
+more('Why it matters',ul(['Smoother irrigation and fewer interruptions for farmers','More efficient use of the water available','Better drainage of rainwater','Awareness of clean, healthy water sources','Collective action at the village level'])))
women=prog('women','Women’s self-help groups','Training, and a route to market for what women make.',
'<p>Many women have the talent and skill to run a business but lack training, guidance, finance or access to markets. We train women’s self-help groups and help them sell the food products and home-industry goods they produce, so that they can earn, stand on their own and take their place in economic and social life.</p>')
page('programs','Programs','Sawali Niwara shelter, weekly food distribution, child care scheme support, adolescent guidance, canal clearing and women’s self-help groups in Parbhani.',
head('Six programs, one aim: a life with dignity','From a bed near the railway station to water in a farmer’s field.')
+'<nav class="sub" aria-label="Programs"><div class="wrap">'+''.join(f'<a href="#{i}">{t}</a>' for i,t,_ in progs)+'</div></nav>'
+shelter+food+child+girls+canal+women)

# ---------- Gallery ----------
G=P.get('gallery') or []
def tile(p): return f'<button aria-label="Enlarge: {e(p["alt"])}"><img src="{p["src"]}" alt="{e(p["alt"])}" {dim(p["src"])} loading="lazy"></button>'
gal='<ul class="gnav">'+''.join(f'<li><a href="#{g["id"]}">{g["title"]}</a></li>' for g in G)+'</ul>'+''.join(f'<section class="ggroup" id="{g["id"]}"><h2>{g["title"]}</h2><div class="gal{" docs" if g["id"] in ("news","leaflets") else ""}">{"".join(map(tile,g["photos"]))}</div></section>' for g in G)+'<dialog aria-label="Photo viewer"><img alt=""><div class="row"><button class="btn" data-prev>Previous</button><button class="btn" data-next>Next</button><button class="btn" data-close>Close</button></div></dialog>'
page('gallery','Gallery','Photos from Sawali Niwara and the field work of Sawali Pratishthan.',head('Life at Sawali','Moments from the shelter and from our work in the field.')+f'<section><div class="wrap">{gal}</div></section>')

# ---------- Donate ----------
bank=[('Account name','Sawali Pratishthan',0),('Bank','State Bank of India',0),('Branch','Stadium Branch, Parbhani, Maharashtra',0),('Account number','62051491611',1),('IFSC','SBIN0020016',1),('PAN','AAHTS2807A',1)]
upi='sawalipratishthan@sbi'
qr=P.get('qr')
page('donate','Donate','Donate to Sawali Pratishthan by UPI or bank transfer. Bank details for supporting the Sawali Niwara shelter in Parbhani.',head('Keep the roof up','Sawali Niwara runs without government grants. Your gift pays for meals, medicine and a safe bed.')+f'''
{f'<section class="mist"><div class="wrap split"><div><h2>Scan and pay by UPI</h2><p class="lead">Open any UPI app and scan the code. The name shown should be Sawali Pratishthan, Parbhani.</p></div><div class="upi"><img src="{qr["src"]}" alt="{e(qr["alt"])}" width="280" height="280"><dl class="bank"><div><dt>UPI ID</dt><dd>{upi}</dd><button class="copy" data-v="{upi}" aria-label="Copy UPI ID">Copy</button></div></dl></div></div></section>' if qr else ""}
<section><div class="wrap split"><div><h2>Bank transfer</h2><p class="lead">Use these details for a transfer from any bank or app. Please check the account name before you confirm.</p></div>
<dl class="bank">{"".join(f'<div><dt>{a}</dt><dd>{b}</dd>'+(f'<button class="copy" data-v="{b}" aria-label="Copy {a}">Copy</button>' if c else '')+'</div>' for a,b,c in bank)}</dl></div></section>
<section class="mist" id="receipt"><div class="wrap"><h2>Get your receipt</h2><p class="lead" style="margin-top:18px">After making a transfer, please send us the transaction details by email or WhatsApp, so we can keep a record and issue your receipt.</p>
<div class="defs"><div><h3>What to send</h3><p>Your full name, the amount, the date and the transaction number. For an 80G receipt, please add your PAN and address.</p></div>
<div><h3>Tax benefit under 80G</h3><p>Donors can claim an income tax deduction on donations to Sawali Pratishthan under Section 80G, now Section 133 of the Income-tax Act, 2025. How much you can claim depends on the tax regime you choose and the current rules.</p></div></div>
<div class="row"><a class="btn" href="https://wa.me/919763838718?text={quote('Hello, I have made a donation to Sawali Pratishthan. My transaction details are:')}">WhatsApp 97638 38718</a><a class="btn ghost" style="color:var(--shade)" href="{mail('Donation receipt: transaction details')}">Email the details</a></div>
<p style="margin-top:18px">Email: <a href="mailto:{MAIL}">{MAIL}</a></p></div></section>
<section><div class="wrap"><h2>Other ways to give</h2><div class="defs">
<div><h3>Annadan</h3><p>Sponsor a meal on a birthday, anniversary or memorial day.</p></div>
<div><h3>Clothing and essentials</h3><p>Clothes, footwear, blankets and hygiene products.</p></div>
<div><h3>Healthcare</h3><p>Medicines for blood pressure and diabetes, or help with a medical procedure.</p></div>
<div><h3>Books and learning</h3><p>Educational and reading materials.</p></div></div>
<div class="row"><a class="btn" href="tel:+919763838718">Call 97638 38718</a><a class="btn ghost" style="color:var(--shade)" href="{mail('Donation to Sawali Pratishthan')}">Email us</a></div></div></section>''')

# ---------- Contact ----------
def mp(q): return 'https://www.google.com/maps/search/?api=1&query='+quote(q)
page('contact','Contact','Visit Sawali Niwara, volunteer, or partner with Sawali Pratishthan in Parbhani. Phone, email and addresses.',head('Come and meet us','Call, write or visit. If you know someone who needs shelter in Parbhani, please call.')+f'''
<section><div class="wrap split"><div><h2>Phone and email</h2></div><div>
<p style="font:700 clamp(1.8rem,4vw,2.6rem)/1.35 var(--head)"><a href="tel:+919763838718">97638 38718</a><br><a href="tel:+918862022729">88620 22729</a></p>
<p><a href="mailto:{MAIL}">{MAIL}</a></p><p><a href="{FB}">Facebook</a>, <a href="{IG}">Instagram</a>, <a href="{WA}">WhatsApp group</a></p></div></div></section>
<section class="mist"><div class="wrap"><h2>How would you like to help?</h2><div class="defs">
<div id="visit"><h3>Visit</h3><p>Spend time with the residents, or celebrate a birthday or festival with them. Please call before you come.</p><p><a href="tel:+919763838718">Call to plan a visit</a></p></div>
<div id="volunteer"><h3>Volunteer</h3><p>Students, professionals and neighbors are all welcome at the shelter and in the field.</p><p><a href="{mail('I would like to volunteer')}">Email about volunteering</a></p></div>
<div id="corporate"><h3>Corporate and CSR</h3><p>Partner with us on shelter, food, healthcare or rural water work.</p><p><a href="{mail('Corporate / CSR partnership')}">Email about a partnership</a></p></div></div></div></section>
<section><div class="wrap"><h2>Where to find us</h2><div class="defs">
<div><h3>Sawali Niwara (shelter)</h3><address>Survey No. 508, Sakhla Plot,<br>near the railway station,<br>Parbhani 431401, Maharashtra</address><p><a href="{mp('Sakhla Plot, Parbhani 431401, Maharashtra')}">Open the area in Google Maps</a></p></div>
<div><h3>Office</h3><address>C/o Ajay Madhukarrao Poul,<br>Nrusinh Niwas, behind Trend Mall,<br>Yeldarkar Colony, Basmat Road,<br>Parbhani 431401, Maharashtra</address><p><a href="{mp('Yeldarkar Colony, Basmat Road, Parbhani 431401, Maharashtra')}">Open the area in Google Maps</a></p></div></div></div></section>''')
print('built',sorted(p.name for p in R.glob('*.html')))
