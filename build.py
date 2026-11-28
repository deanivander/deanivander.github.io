# Generates the static site. Run: python3 build.py
import html, os
OUT = os.path.dirname(os.path.abspath(__file__))
EMAIL = "deanivander12@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/dean-ivander"
NAME = "Dean Ivander Bong"

CSS = """
:root{--bg:#faf8f4;--ink:#161616;--muted:#5b5b57;--line:#e3dfd6;--accent:#1f5c57;--accent-ink:#ffffff;--card:#ffffff;--soft:#eef3f1}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--accent)}
a:focus-visible,button:focus-visible{outline:3px solid #f2a900;outline-offset:3px;border-radius:4px}
.skip{position:absolute;left:-999px;top:8px;background:#000;color:#fff;padding:10px 14px;border-radius:6px;z-index:10}
.skip:focus{left:8px}
header.site{position:sticky;top:0;background:rgba(250,248,244,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);z-index:5}
.bar{max-width:1080px;margin:0 auto;padding:14px 24px;display:flex;align-items:center;justify-content:space-between;gap:16px}
.brand{font-weight:700;text-decoration:none;color:var(--ink);letter-spacing:.01em}
nav a{margin-left:22px;text-decoration:none;color:var(--ink);font-size:15px}
nav a:hover{color:var(--accent);text-decoration:underline}
main{max-width:1080px;margin:0 auto;padding:0 24px}
.hero{padding:84px 0 56px;display:grid;grid-template-columns:1.4fr 1fr;gap:48px;align-items:center}
.eyebrow{font-size:14px;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);font-weight:600;margin:0 0 14px}
h1{font-size:clamp(34px,5.2vw,56px);line-height:1.08;margin:0 0 20px;letter-spacing:-.02em}
h2{font-size:clamp(26px,3.4vw,34px);line-height:1.15;margin:0 0 18px;letter-spacing:-.01em}
h3{font-size:20px;margin:28px 0 8px}
.lead{font-size:20px;color:var(--muted);max-width:640px}
.cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}
.btn{display:inline-block;padding:12px 20px;border-radius:999px;text-decoration:none;font-weight:600;border:2px solid var(--ink);color:var(--ink);background:transparent}
.btn.primary{background:var(--accent);border-color:var(--accent);color:var(--accent-ink)}
.btn:hover{transform:translateY(-1px)}
.facts{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:24px;font-size:15px}
.facts dt{font-weight:600;margin-top:12px}.facts dt:first-child{margin-top:0}.facts dd{margin:2px 0 0;color:var(--muted)}
section{padding:56px 0;border-top:1px solid var(--line)}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:24px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;text-decoration:none;color:inherit;display:flex;flex-direction:column;transition:box-shadow .2s,transform .2s}
.card:hover{box-shadow:0 10px 30px rgba(0,0,0,.08);transform:translateY(-3px)}
.card img{width:100%;height:230px;object-fit:cover;object-position:top;background:var(--soft);border-bottom:1px solid var(--line)}
.card .body{padding:20px 22px 24px}
.tag{font-size:13px;color:var(--accent);font-weight:600;letter-spacing:.04em;text-transform:uppercase;margin:0 0 6px}
.card h3{margin:0 0 8px;font-size:22px}.card p{margin:0;color:var(--muted);font-size:16px}
.card.feature{grid-column:1/-1;flex-direction:row}
.card.feature img{width:48%;height:auto;min-height:300px;border-bottom:0;border-right:1px solid var(--line)}
.card.feature .body{padding:32px;align-self:center}
.more{margin-top:14px;font-weight:600;color:var(--accent)}
.skills{display:flex;flex-wrap:wrap;gap:10px;padding:0;list-style:none;margin:16px 0 0}
.skills li{background:var(--soft);border-radius:999px;padding:6px 14px;font-size:15px}
.about{display:grid;grid-template-columns:1fr 1fr;gap:48px}
footer{border-top:1px solid var(--line);padding:32px 24px;text-align:center;color:var(--muted);font-size:15px}
/* case study */
.crumb{padding-top:32px;font-size:15px}
.cs-head{padding:24px 0 36px}
.meta{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin:28px 0 0;padding:22px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.meta div{font-size:15px}.meta b{display:block;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-bottom:4px}
article section{padding:36px 0;border-top:0}
article p,article li{max-width:720px}
figure{margin:28px 0}
figure img{width:100%;height:auto;border-radius:14px;border:1px solid var(--line);background:#fff;display:block}
figure.narrow img{max-width:560px}
figcaption{font-size:14px;color:var(--muted);margin-top:8px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.two figure{margin:0}
.callout{background:var(--soft);border-left:5px solid var(--accent);padding:18px 22px;border-radius:0 12px 12px 0;max-width:720px}
.next{display:flex;justify-content:space-between;gap:16px;border-top:1px solid var(--line);padding:32px 0 56px;flex-wrap:wrap}
@media (max-width:820px){
 .hero,.about{grid-template-columns:1fr;gap:28px}.hero{padding-top:48px}
 .grid,.two{grid-template-columns:1fr}.card.feature{flex-direction:column}.card.feature img{width:100%;min-height:0;height:240px;border-right:0;border-bottom:1px solid var(--line)}
 .meta{grid-template-columns:1fr 1fr}nav a{margin-left:14px}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
"""

def page(title, desc, body, depth=0, current=""):
    pre = "../" * depth
    nav = (f'<a href="{pre}index.html#work">Work</a><a href="{pre}index.html#about">About</a>'
           f'<a href="{pre}index.html#contact">Contact</a>')
    return f"""<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="stylesheet" href="{pre}style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="bar"><a class="brand" href="{pre}index.html">{NAME}</a><nav aria-label="Main">{nav}</nav></div></header>
<main id="main">
{body}
</main>
<footer>&copy; {NAME}. Melbourne, Australia.</footer>
</body>
</html>
"""

def fig(src, alt, cap, cls=""):
    return f'<figure class="{cls}"><a href="assets/{src}" target="_blank" rel="noopener"><img src="assets/{src}" alt="{html.escape(alt)}" loading="lazy"></a><figcaption>{cap}</figcaption></figure>'

def meta(items):
    return '<div class="meta">' + "".join(f"<div><b>{k}</b>{v}</div>" for k, v in items) + "</div>"

def study(slug, tag, title, intro, metas, sections, nxt):
    sec = "".join(f"<section><h2>{h}</h2>{c}</section>" for h, c in sections)
    body = f"""<article>
<p class="crumb"><a href="index.html#work">&larr; All work</a></p>
<div class="cs-head"><p class="eyebrow">{tag}</p><h1>{title}</h1><p class="lead">{intro}</p>{meta(metas)}</div>
{sec}
<div class="next"><a class="btn" href="index.html#work">Back to all work</a><a class="btn primary" href="{nxt[0]}">Next: {nxt[1]} &rarr;</a></div>
</article>"""
    return body

PAGES = {}

# ---------------- MyCareer ----------------
mc = study("mycareer", "Group project, University of Melbourne, 2025",
 "MyCareer: a career map for new graduates",
 "An app that turns the uncertain months after university into a visual map of milestones, peer advice and conversations. I worked in a team of six, designed the chat experience, ran usability sessions and prototyped the next iteration.",
 [("Context", "INFO30008 Interactive Technology Project"), ("Team", "Six students"), ("My role", "UX research, chat page design, usability testing, next-step prototypes"), ("Tools", "Figma, Notion")],
 [
 ("The problem",
  "<p>Many graduates plan their careers alone. We found a gap between the skills they have and the jobs available, little guidance once university support ends, and trouble building connections in an unfamiliar field. These problems also affect people changing careers later in life.</p>"
  + fig("mc-rich-picture.jpg", "Rich picture showing seven stakeholders around a graduate, including government, employers, university, support services, landlords and banks, and friends and family, with their concerns.", "Our rich picture mapped the stakeholders around a graduate and what each of them wants or worries about.")),
 ("Research",
  "<p>We interviewed recent graduates, final-semester students and other people around the transition out of university. Three themes kept coming up:</p>"
  "<ul><li>The sudden loss of routine and mental stimulation after years of study.</li><li>Little preparation or support for housing, finances and finding work.</li><li>Existing tools such as LinkedIn feel impersonal, and connections made there do not feel genuine.</li></ul>"
  "<p>That pointed us towards a space that combines progress tracking with real conversations between people on similar paths.</p>"),
 ("The concept",
  "<p>MyCareer is built around an interactive map. Users log milestones, upload a resume, browse community forums, view other people's maps and message them for advice. The aim was for the journey to feel less like ticking boxes and more like shaping a personal career story.</p>"
  + fig("mc-poster.jpg", "Poster excerpt showing the My Career problem domain and five prototype screens: onboarding, map homescreen, forum and discussions, chats and profile.", "Prototype overview from our design history poster: onboarding, map homescreen, forum, chats and profile.")),
 ("My focus: the chat page",
  "<p>I designed the chat experience, based on the design principle of <strong>user control and freedom</strong>. Talking about career struggles is personal, so people need to choose how they show up.</p>"
  "<ul><li><strong>Named or anonymous:</strong> users can switch modes inside the conversation.</li><li><strong>Dark or light background:</strong> users adapt the screen to their comfort and accessibility needs.</li><li><strong>Report button:</strong> a direct way to deal with unwanted or harmful behaviour.</li></ul>"
  + fig("mc-chat-variants.jpg", "Four phone screens showing the chat in dark and light modes, each in named and anonymous versions.", "The chat page in dark and light modes, with named and anonymous versions.")),
 ("Testing with real users",
  "<p>We ran moderated usability tests with 12 people. Each completed four tasks as a recent graduate: upload a resume, view another user's resume, post to the community board and message another user. I ran sessions with a master's graduate and a final-year computer science student.</p>"
  + fig("mc-ube-table.jpg", "Table of results from one participant across four tasks, with difficulty ratings between 1.0 and 2.5 out of 5.", "Results from one of my sessions (1 is easy, 5 is hard). Ratings ranged from 1.0 to 2.5.")
  + "<h3>What we found</h3><ul><li>Customisable privacy settings and the approachable, semi-casual look worked well.</li><li>Upload feedback was clear.</li><li>Icons on the map homescreen had no text labels, which confused people.</li><li>The forum gave no confirmation after a post.</li></ul>"),
 ("What I designed next",
  "<p>For my individual report I designed four next-step prototypes that respond directly to those findings.</p>"
  "<div class=\"two\">" + fig("mc-next-map.jpg", "Redesigned map screens with labelled icons, a search panel and a direct link to the resume forum.", "1. Labelled icons, search and a direct link from a milestone to its forum.")
  + fig("mc-next-forum.jpg", "Forum screens showing a thread, a comment box and posting progress with a 'Topic posted' confirmation.", "3. Clear feedback when a post is being processed and when it is live.") + "</div>"
  "<div class=\"two\" style=\"margin-top:24px\">" + fig("mc-next-access.jpg", "Profile and map screens with a visible Request Access button and a chat where access is granted.", "2. A visible Request Access button, and a conversation flow for granting it.")
  + fig("mc-next-group.jpg", "Screens showing group creation, sharing a group link in chat and joining the group.", "4. Create a small peer group and share it in chat.") + "</div>"),
 ("What I would do next",
  "<p>The next step is to test these four prototypes with the same task set and see whether the confusion around icons, access and posting disappears. I would also keep exploring how anonymity and moderation work together, since trust was the thing participants cared about most.</p>"),
 ], ("clarify.html", "Clarify"))
PAGES["mycareer.html"] = (f"MyCareer case study | {NAME}", "Case study: designing a career map app for new graduates.", mc)

# ---------------- Clarify ----------------
cl = study("clarify", "Concept, University of Melbourne, 2025",
 "Clarify: real graduate stories, shared anonymously",
 "A prototype I proposed during the early design phase of our graduate app. Graduates post about the path they took to their first career job and the people who helped them, without feeling exposed.",
 [("Context", "INFO30008 Interactive Technology Project"), ("Type", "Individual prototype within a group project"), ("My role", "Concept, research and prototype"), ("Tools", "Figma")],
 [
 ("The idea",
  "<p>Existing platforms show polished success stories. I wanted a place for ordinary paths: the applications that went nowhere, the connections that helped, the companies people tried to reach. I drew on how Reddit lets people talk openly in topic-based communities, then asked what that would look like for graduates.</p>"),
 ("The prototype",
  "<p>Clarify has a log in screen, a feed of story cards, topic search, profiles and direct chat. Profiles use animal avatars so people can be open without oversharing.</p>"
  + fig("clarify-screens.jpg", "Five phone screens of the Clarify prototype: log in, story feed, search by role, user profile and chat.", "Log in, story feed, search by role, a profile and the chat screen.")),
 ("What testers said",
  "<p>The prototype scored an average of 3.6 out of 5 in our peer tests.</p>"
  "<h3>What worked</h3><ul><li>The playful look and animal avatars made it feel lighthearted and less stressful.</li><li>Anonymity let people stay personal without oversharing.</li><li>Real stories from people like them felt more trustworthy than sponsored posts or polished profiles.</li><li>Hearing different paths reassured people that careers are not always linear.</li></ul>"
  "<h3>What did not</h3><ul><li>Some people disliked the black background and typography.</li><li>Several felt it overlapped too much with Reddit, Instagram or LinkedIn.</li><li>People worried about posting sensitive career struggles without stronger moderation.</li><li>Call functionality was seen as unnecessary and uncomfortable.</li></ul>"),
 ("What it taught me",
  "<p>Testing showed that trust and moderation matter as much as the idea. These lessons carried into our group's final design, which offered anonymous and named chat, light and dark backgrounds, and a report button.</p>"),
 ], ("simplyclean.html", "SimplyClean"))
PAGES["clarify.html"] = (f"Clarify case study | {NAME}", "Case study: an anonymous graduate stories app.", cl)

# ---------------- SimplyClean ----------------
sc = study("simplyclean", "Solo UI project, University of Melbourne",
 "SimplyClean: an online shop for eco-friendly cleaning",
 "A solo project: I designed and prototyped a complete online shopping flow, from the home page to order confirmation, for a fictional Australian-made, toxin-free cleaning brand. Built for a university UI subject.",
 [("Context", "University UI subject"), ("Type", "Solo project, interactive prototype"), ("Flow", "Browse, search, cart, pay, confirm"), ("Tested", "On phones")],
 [
 ("The brief",
  "<p>Design and build an online store people can browse and buy from without thinking about the interface. I chose a warm, natural palette with deep green text and orange calls to action, so the brand feels clean and friendly rather than clinical.</p>"
  + fig("sc-home.jpg", "SimplyClean home page with a hero reading 'For a healthier home and planet', three trust badges and a row of popular products.", "Home page. Three trust signals sit directly under the hero: eco-friendly, Australian made and toxin free.")),
 ("Design decisions",
  "<ul><li><strong>One clear action per screen.</strong> A single orange button leads each step, so the next move is obvious.</li><li><strong>Consistent header.</strong> Search, Shop, About, Contact and the cart sit in the same place on every page.</li><li><strong>Trust up front.</strong> The badges answer the first question a cautious buyer has before they scroll.</li></ul>"),
 ("The shopping flow",
  "<div class=\"two\">" + fig("sc-search.jpg", "Search results page with filter and sort controls and a grid of products.", "Search results with filter and sort.") + fig("sc-cart.jpg", "Cart page with an order summary and a checkout button.", "Cart with a clear order summary.") + "</div>"
  "<div class=\"two\" style=\"margin-top:24px\">" + fig("sc-payment.jpg", "Payment page with contact information, a choice of credit card or Apple Pay, and shipping address fields.", "Payment with contact, method and shipping on one page.") + fig("sc-confirm.jpg", "Order confirmed page with a thank you message and a button to continue shopping.", "Order confirmation, with a way back to the shop.") + "</div>"),
 ("What I would improve",
  "<p>The screens use placeholder product names and prices, so the next step would be real content and product copy. I would also run an accessibility check on contrast and keyboard use, since a store has to work for everyone.</p>"),
 ], ("briefbot.html", "BriefBot"))
PAGES["simplyclean.html"] = (f"SimplyClean case study | {NAME}", "Case study: an e-commerce UI prototype.", sc)

# ---------------- BriefBot ----------------
bb = study("briefbot", "Group project, University of Melbourne, 2026",
 "BriefBot: an AI that documents a small business",
 "A conversational AI that interviews small business owners and turns what is in their heads into structured files that other AI tools can use. I contributed to the chatbot design, Voiceflow build, error handling and testing in a team of four.",
 [("Context", "INFO30005 Advanced Interface Prototyping"), ("Team", "Four students"), ("My role", "Chatbot design, Voiceflow build, error handling and testing (team project)"), ("Tools", "Voiceflow, Figma, Notion")],
 [
 ("The question",
  "<p>We asked: <em>how might we help small business owners efficiently document and organise key business knowledge into a structured format that AI systems can understand and reuse by 2030?</em></p>"
  "<p>BriefBot works as an interviewer, not an advisor. It asks targeted follow-up questions, clarifies what is missing and produces AI-readable files covering the audience, finances, industry, production, inventory and daily processes. The owner keeps the data and can use it with whichever AI model they prefer.</p>"
  + fig("bb-summary.jpg", "Slide titled Proposal Summary with the how might we question, a description of the chatbot, its functionality and its benefits.", "Proposal summary.")),
 ("Conversation design",
  "<p>The bot asks for specific formats (for example DD-MM-YYYY), gives example answers, lets the user choose how the output is formatted, and remembers the chosen template throughout the conversation.</p>"
  + fig("bb-conversation.jpg", "Slide showing a conversation between a user and the bot with numbered callouts marking good design elements.", "Numbered callouts mark the good conversation design elements.")
  + fig("bb-structure.jpg", "Diagram of the chatbot structure showing a conversation starter, process templates, snapshot templates and output.", "Chatbot structure: conversation starter, templates and output.", "")),
 ("Designing for things going wrong",
  "<p>We designed and tested four error cases, each with a rule behind it:</p>"
  "<ul><li><strong>Invalid data type:</strong> when a number is expected and text arrives, the bot asks again instead of recording it.</li><li><strong>Incomplete information:</strong> it collects missing fields one at a time to keep the load low.</li><li><strong>Out of scope requests:</strong> it politely declines and steers back to documenting the business.</li><li><strong>Ambiguous answers:</strong> it keeps the context and asks for the missing detail, never guessing.</li></ul>"
  + fig("bb-error1.jpg", "Slide describing the invalid data type error case with the design principle and key takeaway.", "One of the four error cases: invalid data type.")),
 ("Human-centred challenges",
  "<p>We also looked at the human side of an AI that asks for sensitive information:</p>"
  "<ul><li><strong>Privacy:</strong> clear documentation of what is stored, and user control over what is saved or marked private.</li><li><strong>Mental models:</strong> an opening message that explains the bot extracts data rather than answering questions.</li><li><strong>System visibility:</strong> human-readable Markdown outputs and progress indicators so users can see what the AI is doing.</li></ul>"
  + fig("bb-hcd.jpg", "Slide on the human-centred design challenge of privacy, with the challenge on one side and the proposed approach on the other.", "Human-centred design challenge: privacy and trust.")),
 ], ("youtube-review.html", "YouTube Critical Review"))
PAGES["briefbot.html"] = (f"BriefBot case study | {NAME}", "Case study: a conversational AI for small business documentation.", bb)

# ---------------- YouTube ----------------
yt = study("youtube", "Individual assignment, University of Melbourne, 2026",
 "YouTube: a critical review through systems, access and impact",
 "An individual research project looking at who YouTube really serves. I mapped the platform as a system, checked its accessibility and assessed its social and environmental impact.",
 [("Context", "INFO30005 Assignment 1"), ("Type", "Individual research"), ("Methods", "Systems mapping, W3C accessibility checks, UN SDG assessment"), ("Output", "Slide pack with supporting materials")],
 [
 ("Seeing YouTube as a system",
  "<p>I used a cluster map and interconnected circles to show how creators, viewers, algorithms, advertisers, regulators and infrastructure depend on each other. The map shows a feedback loop: engagement feeds the algorithm, the algorithm drives ad revenue, and ad revenue pushes the platform to optimise for even more engagement.</p>"
  + fig("yt-cluster.jpg", "Slide titled Cluster Map with a hand-drawn whiteboard map and notes on algorithmic visibility, advertising and hidden infrastructure.", "Cluster map and the key ideas drawn from it.")
  + fig("yt-map.jpg", "Slide titled Interconnected Systems Map showing creators, viewers, algorithms, advertisers, regulators and infrastructure connected by numbered relationships.", "The interconnected systems map, with each relationship numbered and explained in the supporting materials.")),
 ("Accessibility",
  "<p>I ran the W3C WAI Easy Checks and sorted results by priority. YouTube performed well on captions, transcripts and audio support. The headings, page title and language checks failed, which makes page structure unclear for screen reader users. Keyboard focus and skip links were also weak, and some colour contrast was low.</p>"
  "<div class=\"callout\">The main takeaway: accessibility barriers come from platform design, not from users' limitations.</div>"
  + fig("yt-access.jpg", "Slide titled Accessibility Evaluation listing high, moderate and light priority issues and accessible features.", "Findings sorted by priority.")),
 ("Social and environmental impact",
  "<p>I assessed the platform against three UN Sustainable Development Goals.</p>"
  "<ul><li><strong>SDG 8, decent work:</strong> algorithm visibility decides who earns, and most creators earn very little compared with top channels.</li><li><strong>SDG 4, quality education:</strong> educational content is widely available and tutorials supplement formal learning.</li><li><strong>SDG 13, climate action:</strong> streaming depends on energy and water intensive data centres.</li></ul>"
  + fig("yt-sdg8.jpg", "Slide on SDG 8 showing a channel statistics page and notes that algorithm visibility determines revenue.", "SDG 8: algorithm visibility determines revenue.")),
 ("Looking ahead",
  "<p>The review closes with two possible futures for YouTube: a surge of AI-generated content and growing pressure to regulate misinformation. It also proposes a participatory design workshop with disabled users, content creators and accessibility experts, aimed at more inclusive captions and a more accessible interface. I also reflected on how I used generative AI in the project, including where it needed human checking.</p>"),
 ], ("mycareer.html", "MyCareer"))
PAGES["youtube-review.html"] = (f"YouTube critical review | {NAME}", "Case study: a systems, accessibility and impact review of YouTube.", yt)

# ---------------- Home ----------------
def card(href, img, tag, title, text, feature=False):
    cls = "card feature" if feature else "card"
    return (f'<a class="{cls}" href="{href}"><img src="assets/{img}" alt="" loading="lazy"><div class="body">'
            f'<p class="tag">{tag}</p><h3>{title}</h3><p>{text}</p><p class="more">Read the case study &rarr;</p></div></a>')

home = f"""
<section class="hero" style="border-top:0">
<div>
<p class="eyebrow">UX / UI designer, Melbourne</p>
<h1>I design clear, human interfaces and test them with real people.</h1>
<p class="lead">I'm {NAME}, a recent Bachelor of Design (User Experience) graduate from the University of Melbourne. I like research-led work: finding out where people get stuck, then fixing it.</p>
<div class="cta"><a class="btn primary" href="#work">See my work</a><a class="btn" href="#contact">Get in touch</a></div>
</div>
<dl class="facts">
<dt>Looking for</dt><dd>UX/UI, web and multimedia design roles</dd>
<dt>Based in</dt><dd>Melbourne, Victoria</dd>
<dt>Work rights</dt><dd>Full work rights in Australia</dd>
<dt>Availability</dt><dd>Ready to start immediately</dd>
</dl>
</section>

<section id="work">
<h2>Selected work</h2>
<div class="grid">
{card("mycareer.html", "mc-next-map.jpg", "Group project, 2025", "MyCareer: a career map for graduates", "Research, chat page design, usability testing with 12 users and four next-step prototypes.", True)}
{card("clarify.html", "clarify-screens.jpg", "Concept, 2025", "Clarify", "A prototype for sharing real graduate career stories anonymously.")}
{card("simplyclean.html", "sc-home.jpg", "Solo UI project", "SimplyClean", "A solo project: a complete online shopping flow for an eco-friendly cleaning brand.")}
{card("briefbot.html", "bb-conversation.jpg", "Group project, 2026", "BriefBot", "A conversational AI that documents a small business, with careful error handling.")}
{card("youtube-review.html", "yt-map.jpg", "Individual research, 2026", "YouTube critical review", "Systems mapping, accessibility checks and impact assessment of a global platform.")}
</div>
</section>

<section id="about">
<div class="about">
<div>
<h2>About me</h2>
<p>I study how people use technology and design for the moments where they feel unsure. My projects have covered graduates finding their first career step, small businesses working with AI, and how large platforms treat creators and disabled users.</p>
<p>I also work in hospitality as a barista and waitstaff, including events serving hundreds of customers a night. It taught me to stay calm, communicate clearly and design for people under pressure.</p>
</div>
<div>
<h3 style="margin-top:0">Tools and skills</h3>
<ul class="skills"><li>Figma</li><li>Prototyping</li><li>Usability testing</li><li>User interviews</li><li>Wireframing</li><li>Adobe Creative Suite</li><li>Filmora</li><li>Voiceflow</li><li>Notion</li><li>Systems thinking</li><li>Accessibility checks</li></ul>
</div>
</div>
</section>

<section id="contact">
<h2>Let's talk</h2>
<p class="lead">I'm looking for my first UX/UI role and would love to hear about yours.</p>
<div class="cta"><a class="btn primary" href="mailto:{EMAIL}">Email me</a><a class="btn" href="{LINKEDIN}" rel="noopener">LinkedIn</a></div>
</section>
"""
PAGES["index.html"] = (f"{NAME} | UX/UI Designer, Melbourne", "UX/UI designer in Melbourne. Case studies in research, prototyping and usability testing.", home)

with open(os.path.join(OUT, "style.css"), "w") as f:
    f.write(CSS)
for name, (title, desc, body) in PAGES.items():
    with open(os.path.join(OUT, name), "w") as f:
        f.write(page(title, desc, body))
print("built", list(PAGES))
