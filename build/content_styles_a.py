# -*- coding: utf-8 -*-
"""
Guide pages for the 2026 trend templates (Bento, Glass, Notion Style ...).

Before these existed, roughly half the catalogue had no page of its own, so search
engines could only find those designs through the homepage grid. Each page here
answers the search for the style by name, says honestly who it suits and when to
pick a plainer layout, and links to close alternatives. Same shape as
content.TEMPLATE_PAGES; content.py appends STYLE_PAGES_A to that list.
"""

from content_formats import _page, ATS, PRO, MODERN, CREATIVE, TECH  # noqa: F401

STYLE_PAGES_A = [
    # ------------------------------------------------------------------ bento
    _page(
        "bento", "bento-resume-template", MODERN,
        "Bento Resume Template, Free Bento Grid CV (2026) | ResumeElite",
        "The Bento resume template",
        "A free bento grid resume template: every section in its own rounded tile with a dark name card. Edit online, live preview, instant PDF download, no signup.",
        """
The bento grid is the layout of 2026 product websites: a set of rounded tiles of
different sizes, each holding one idea. This template applies it to a resume. Your
name sits in a dark card, and summary, experience, skills, education and languages
each get their own tile.
""",
        [
            ("Best for", "Product, design, marketing, startups, tech"),
            ("Structure", "Tiled grid, dark name card, one idea per tile"),
            ("Length", "One page works best"),
            ("ATS", "Real text; use Simple for strict portals"),
        ],
        ["notion", "glass", "impact"],
        """
## Why a bento layout works on a resume

A resume is already a set of separate blocks. Most layouts hide that by running
everything down one long column; a bento grid shows it. The reader sees the shape of
the page before reading a word: one big tile for experience, a tall one for skills,
small ones for languages and links. It is fast to scan because every tile has one job.

It also signals that you know current design. For a product designer, a front-end
developer or a growth marketer applying to a modern company, that is part of the
message.

## How to fill the tiles

- **Name card** -- name, the job title you are applying for and two or three contact
  lines. Keep it short; it is the darkest and most visible tile on the page.
- **Summary tile** -- two sentences at most. Who you are and the one result you are
  proudest of.
- **Experience tile** -- the largest. Three recent roles with two or three bullets
  each. Lead every bullet with a number where you can.
- **Skills tile** -- grouped short labels ("Figma, Framer, Webflow") rather than
  sentences.
- **Small tiles** -- languages, certifications, a portfolio link, a side project.

The grid only looks good when tiles are not overfilled. If experience needs more than
about ten bullets, you have outgrown the layout; switch to
[Professional](/templates/professional-resume-template/) and keep your content.

## When not to use it

Banks, law firms, public-sector bodies and most large companies with an online
application portal. Those readers expect a conventional single column, and some
older parsers read tiles in an unexpected order. Use
[Simple](/templates/simple-resume-template/) or
[ATS Friendly](/templates/ats-friendly-resume-template/) there; your text moves across
with one click.
""",
        [
            ("What is a bento resume?",
             "A resume laid out as a grid of rounded tiles of different sizes, borrowed from the bento-box layouts on modern product websites. Each section of the resume gets its own tile."),
            ("Is a bento resume ATS-friendly?",
             "The PDF contains real, selectable text, so most parsers read it. Very old applicant tracking systems can read tiles out of order, so for large-company portals use the Simple or ATS Friendly template instead."),
            ("Who should use a bento resume template?",
             "People applying to design-aware companies: product designers, front-end developers, product managers, marketers and startup roles. It is a poor fit for law, banking and government."),
            ("Can I fit a long career on a bento resume?",
             "Not comfortably. The layout works best on one page. With more than three or four roles, switch to a two-column or single-column template and keep your content."),
        ],
    ),

    # ------------------------------------------------------------------ glass
    _page(
        "glass", "glassmorphism-resume-template", CREATIVE,
        "Glassmorphism Resume Template, Free Dark CV | ResumeElite",
        "The Glass resume template",
        "A free glassmorphism resume template: frosted cards on a night-blue page with a soft colour glow. Live editor, accent colours and instant PDF download.",
        """
Frosted-glass cards floating on a deep night-blue background, with a soft glow of
colour behind them. Glassmorphism is the visual language of current operating
systems and app interfaces, and it makes a resume look unmistakably contemporary.
""",
        [
            ("Best for", "UI designers, front-end, motion, digital creative"),
            ("Structure", "Dark page, frosted section cards, bright accents"),
            ("Length", "One page"),
            ("ATS", "Real text; send a plain version to portals"),
        ],
        ["midnight", "aurora", "bento"],
        """
## Who this design is for

Glassmorphism is a statement. It works when the person reading your resume will judge
your visual taste: a UI or product designer applying to a design team, a front-end
developer who builds interfaces like this, a motion designer, an agency creative. In
those settings the resume is itself a small portfolio piece.

It is the wrong choice for a recruiter screening two hundred applications for an
accounting role. Match the design to the reader, not to your own preference.

## Getting the most from a dark resume

- **Keep text short.** Light text on a dark background is slower to read than black
  on white. Cut every bullet to one line where you can.
- **Pick one accent colour.** The glow behind the cards takes its colour from your
  accent. A single cyan, violet or green reads as deliberate; two or three look busy.
- **Put the portfolio link high.** For the people this template suits, the portfolio
  is the real application. Put it in the header, not at the bottom.
- **Send PDF, not a screenshot.** The PDF keeps the text selectable so it can be
  searched and copied.

## Printing and portals

Dark full-page backgrounds use a lot of ink and some offices still print resumes.
When you apply through a portal or know the resume will be printed, switch to a light
design such as [Modern](/templates/modern-resume-template/) or
[Simple](/templates/simple-resume-template/). Everything you typed comes with you.
""",
        [
            ("What is a glassmorphism resume?",
             "A resume design that uses translucent, frosted-glass cards over a dark, softly coloured background, the same style used in current operating system and app interfaces."),
            ("Is a dark resume a good idea?",
             "For design and front-end roles where the reader values visual taste, yes. For conventional corporate roles, portals and anything that will be printed, a light layout is safer."),
            ("Can applicant tracking systems read this template?",
             "The PDF contains real text, so most systems can read it. For high-volume corporate portals, switch to the Simple or ATS Friendly template, which keeps your content."),
        ],
    ),

    # ------------------------------------------------------------------ notion
    _page(
        "notion", "notion-resume-template", MODERN,
        "Notion Style Resume Template, Free PDF | ResumeElite",
        "The Notion Style resume template",
        "A free Notion-style resume template with a callout summary, property-style contact rows and colourful tag chips. Edit in your browser and download a PDF.",
        """
A resume that reads like a tidy workspace page: a callout box for your summary,
contact details laid out like page properties, and skills as small coloured tags. You
get the look people like in Notion templates, but as a proper one-page PDF you can send
to an employer.
""",
        [
            ("Best for", "Tech, product, operations, remote roles"),
            ("Structure", "Single main column, property rows, tag chips"),
            ("Length", "One to two pages"),
            ("ATS", "Single column, reads cleanly"),
        ],
        ["docs-style", "bento", "simple"],
        """
## Why people want a Notion-style resume

Many people already keep their career notes, projects and job search in a workspace
app. The page style is familiar, calm and easy to scan: grey property labels, a
coloured callout, small tags. A resume in that style feels modern without being loud,
which makes it a safe choice for tech companies, remote-first teams and startups.

Unlike a shared workspace page, a PDF cannot be edited by the reader, does not depend
on their account or permissions, and prints correctly. This template gives you the
style with none of those problems, and you do not need a Notion account.

## How to fill it in

- **Properties** -- location, email, phone, portfolio and LinkedIn each get a labelled
  row. Delete the ones you do not need; the block closes up.
- **Callout** -- two or three lines on what you do and what you want next. It is the
  first thing the eye lands on, so make it specific: "Operations lead who cut
  onboarding time from 3 weeks to 6 days at a 200-person SaaS company."
- **Experience** -- reverse chronological, two to four bullets per role.
- **Tags** -- skills and tools as short labels. Ten to fifteen is plenty.

## Is it ATS-friendly?

Yes. The main content runs in a single column with standard headings, so parsers read
it in the right order. Tags export as plain words. For very strict portals the
[ATS Friendly](/templates/ats-friendly-resume-template/) template removes even the
colour.
""",
        [
            ("Do I need a Notion account to use this template?",
             "No. The template runs in your browser on ResumeElite and downloads as a PDF. It only borrows the look of a workspace page."),
            ("Why not just share a Notion page as my resume?",
             "Shared pages depend on the reader's access, can change after you send them and often print badly. Most employers also ask for a PDF or Word file. A PDF in the same style avoids all of that."),
            ("Is a Notion-style resume ATS-friendly?",
             "Yes. It is a single column with standard headings and real text, so applicant tracking systems read it in order."),
        ],
    ),

    # ------------------------------------------------------------------ docs-style
    _page(
        "docs-style", "google-docs-style-resume-template", ATS,
        "Google Docs Style Resume Template, Free PDF | ResumeElite",
        "The Docs Style resume template",
        "A free resume template in the clean shared-document style: serif name, coral section labels and one plain column. Edit online and download a PDF, no account needed.",
        """
The clean document-style resume almost everyone has seen: a large serif name, small
coral section labels and one plain column of text. It is one of the most searched
resume looks because it is quick to read and hard to get wrong. Here you can fill it in
with a live preview and download a PDF, without formatting anything by hand.
""",
        [
            ("Best for", "Any role, students, first jobs, online portals"),
            ("Structure", "One column, serif name, coloured labels"),
            ("Length", "One page"),
            ("ATS", "Very safe: single text flow"),
        ],
        ["simple", "notion", "classic"],
        """
## Why this style is so popular

It looks like a well-made document rather than a design. Recruiters trust that,
because there is nothing to get in the way of the content. It is also forgiving: you
can add a fifth role or a second language without the layout breaking.

The problem with building it in a word processor is spacing. Margins drift, bullets
indent differently from one role to the next, and a single extra line pushes your
last section onto a second page. This template sets the spacing for you, so every
section lines up however much you write.

## How to fill it in

1. **Header** -- your name, then one line with city, email, phone and a link.
2. **Summary** -- optional. Two lines, only if you are changing careers or the role
   needs context.
3. **Experience** -- job title, employer, dates, then two to four bullets. Start each
   bullet with a verb and end it with a result.
4. **Education** -- degree, school, year. Add grades only if they are strong.
5. **Skills** -- one or two lines of comma-separated skills.

## Can I edit it in Google Docs or Word afterwards?

The template downloads as a PDF, which is what most employers ask for. If you need an
editable file, copy your text from the editor into your word processor; the structure
above transfers directly.

## Alternatives

[Simple](/templates/simple-resume-template/) is even plainer, with a centred name and no
colour. [Notion Style](/templates/notion-resume-template/) keeps the calm document feel
and adds tag chips for skills.
""",
        [
            ("Is this an actual Google Docs template?",
             "No. It is a ResumeElite template in the same clean document style, edited in your browser and downloaded as a PDF. You do not need a Google account."),
            ("Is a document-style resume ATS-friendly?",
             "Yes. It is one column of real text with standard headings, which is exactly what applicant tracking systems read best."),
            ("Can I get it as a Word or Docs file?",
             "The download is a PDF. If an employer asks for an editable file, copy your text into a word processor; the section order transfers directly."),
            ("How long should this resume be?",
             "One page for most people. The single-column layout can run to two pages if you have more than ten years of relevant experience."),
        ],
    ),

    # ------------------------------------------------------------------ pastel
    _page(
        "pastel", "pastel-resume-template", CREATIVE,
        "Pastel Resume Template, Free Soft-Colour CV | ResumeElite",
        "The Pastel resume template",
        "A free pastel resume template with a soft peach-to-lilac header, pill headings and a lilac side card. Friendly without looking young. Live editor and PDF download.",
        """
A soft peach-to-lilac header, rounded pill headings and a lilac side card. Pastel
colours make a resume feel warm and approachable, and this template keeps the
structure grown-up so it does not read as a school project.
""",
        [
            ("Best for", "Education, childcare, HR, social media, beauty, retail"),
            ("Structure", "Gradient header, main column, side card"),
            ("Length", "One page"),
            ("ATS", "Real text; light colours print well"),
        ],
        ["spectrum", "gradient", "student"],
        """
## When a soft design helps

Some jobs are about people first: teaching assistants, nursery staff, HR
coordinators, community managers, beauty therapists, retail and customer-facing roles.
For those, a resume that looks warm and friendly supports the message that you are
easy to work with. Pastel colours do that without the harshness of bright primaries.

Because the colours are light, the page still prints cleanly on an office printer and
the text keeps strong contrast.

## How to keep it professional

- **Let the content be serious.** Bullets with numbers and outcomes ("Ran the reading
  group for 24 pupils; 19 moved up a reading level") stop a soft design looking
  lightweight.
- **Use the side card for short items.** Skills, languages, certifications and
  availability. Long sentences belong in the main column.
- **One photo, or none.** If you include a photo in Europe or the Middle East, use a
  plain background so it sits well with the pastel header.

## When to choose something else

For finance, law, engineering or senior management, a soft palette can undersell you.
Use [Professional](/templates/professional-resume-template/) or
[Executive](/templates/executive-resume-template/) instead. If you like colour but
want something bolder, look at [Spectrum](/templates/aesthetic-resume-template/).
""",
        [
            ("Is a pastel resume professional?",
             "Yes, for people-focused roles such as education, HR, childcare, retail and social media. For finance, law and senior corporate roles, a neutral design is a safer choice."),
            ("Will a pastel resume print well?",
             "Yes. The colours are light, so they use little ink and the black text keeps strong contrast on paper."),
            ("Can I change the colours?",
             "You can change the accent colour in the editor. The soft gradient header is part of this template's design; for a single flat colour, try Modern or Professional."),
        ],
    ),

    # ------------------------------------------------------------------ midnight
    _page(
        "midnight", "dark-resume-template", TECH,
        "Dark Mode Resume Template, Free Black CV | ResumeElite",
        "The Midnight dark resume template",
        "A free dark-mode resume template with a glowing accent and deep side rail. Stands out in any inbox. Live editor, accent colours and instant PDF download.",
        """
A full dark-mode resume: a near-black page, a deep side rail and one glowing accent
colour. Developers live in dark mode, and a dark resume says the same thing at a
glance. It is the most striking design in the catalogue and the easiest to spot in a
pile of white pages.
""",
        [
            ("Best for", "Developers, game dev, data, cybersecurity, design"),
            ("Structure", "Dark page, side rail, glowing accent"),
            ("Length", "One page"),
            ("ATS", "Real text; use a light design for portals"),
        ],
        ["terminal", "glass", "modern-dark"],
        """
## Why a dark resume

It is memorable. A hiring manager scrolling through PDFs will remember the dark one,
and if the content is strong that memory works in your favour. It also fits the
culture of developer, game, security and data teams, where dark editors and dashboards
are the default.

## Making dark text readable

Dark designs fail when they are dense. On this template:

- **Keep bullets to one or two lines.** Light-on-dark text is tiring in long blocks.
- **Put your stack in the side rail.** Languages, frameworks, cloud and tools as short
  labels, grouped by type.
- **Use one bright accent.** The glow is your accent colour; teal, violet and lime all
  work, but pick one.
- **Link to proof.** GitHub, a portfolio, a live project or a CTF profile. For the
  people this template suits, links matter more than adjectives.

## Printing and recruiters

Dark backgrounds use a great deal of ink, and some recruiters print every resume.
If you are applying through a corporate portal or a recruitment agency, switch to
[Software Engineer](/templates/software-engineer-resume-template/) or
[Simple](/templates/simple-resume-template/); your content moves across untouched.
Keep the dark version for direct applications, referrals and portfolio sites.
""",
        [
            ("Is a black resume a bad idea?",
             "Not for tech and creative roles, where it stands out for the right reasons. Avoid it for conservative industries, printed applications and strict applicant tracking systems."),
            ("Can ATS read a dark resume?",
             "The text is real and selectable, so parsers can read it. The colour does not affect parsing, but for very old portals a plain single-column template is safer."),
            ("What should I put in the side rail?",
             "Contact details, links, your technical stack grouped by type, languages and certifications. Keep experience in the wide main column."),
        ],
    ),

    # ------------------------------------------------------------------ retro
    _page(
        "retro", "retro-resume-template", CREATIVE,
        "Retro Resume Template, Free 70s Style CV | ResumeElite",
        "The Retro resume template",
        "A free retro resume template with seventies stripes, cream paper and italic serif type. Warm, characterful and still easy to read. Edit online, download a PDF.",
        """
Seventies stripes across the header, cream paper and warm italic serif headings.
Retro design is back in branding, packaging and music, and this template brings that
warmth to a resume while keeping a clear, readable structure underneath.
""",
        [
            ("Best for", "Cafés, music, vintage retail, illustration, branding"),
            ("Structure", "Striped header, single main column"),
            ("Length", "One page"),
            ("ATS", "Real text; a plain version is safer for portals"),
        ],
        ["editorial", "gazette", "mono"],
        """
## Who a retro resume suits

People whose work has personality: baristas and café managers, record-shop and
vintage-retail staff, illustrators, brand designers, music and events people,
independent bakers and makers. In those places the person hiring often reads every
resume themselves, and a design with character helps you be remembered.

## Keeping it readable

The stripes and serif italics carry the style, so the content should stay plain:

- **Short sections.** Experience, skills and one extra section, such as "Things I
  make" or "Events I have run".
- **Concrete bullets.** "Ran Saturday service for 300 covers with a team of four" is
  better than "Excellent customer service skills".
- **One link.** An Instagram, Behance or shop page if your work is visual.

## When to switch

If you are applying through a corporate portal or to a bank, an agency or a large
retailer's head office, choose [Classic](/templates/classic-resume-template/) or
[Simple](/templates/simple-resume-template/). Keep this one for independent businesses
and creative studios.
""",
        [
            ("Is a retro resume unprofessional?",
             "Not for creative and independent businesses where personality is part of the job. For corporate roles, choose a classic layout."),
            ("Can I change the stripe colours?",
             "The accent colour in the editor changes the highlight colour. The warm cream-and-stripe palette is the heart of this design."),
            ("Does it work for an ATS?",
             "The text is real and selectable. For high-volume portals, switch to a plain single-column template, which keeps your content."),
        ],
    ),

    # ------------------------------------------------------------------ gradient
    _page(
        "gradient", "colorful-resume-template", CREATIVE,
        "Colorful Resume Template, Free with Photo Sidebar | ResumeElite",
        "The Gradient colorful resume template",
        "A free colorful resume template: a colour-wash sidebar carries your name and photo, with a clean white main column. Choose any accent, download a PDF.",
        """
A colourful resume that stays tidy: a colour-wash sidebar holds your name, photo and
contact details, and the main column is clean white for your experience. You get a
bold first impression on the left and easy reading on the right.
""",
        [
            ("Best for", "Marketing, hospitality, sales, design, events"),
            ("Structure", "Colour sidebar with photo, white main column"),
            ("Length", "One to two pages"),
            ("ATS", "Real text; sidebar is read after the main column"),
        ],
        ["pastel", "modern", "spectrum"],
        """
## Colour without the clutter

Most "colorful" resume templates put colour everywhere: headings, icons, bars,
backgrounds. The result is hard to read. This template keeps all the colour in one
place, the sidebar, and leaves the main column clean. The page looks bright, but the
part a recruiter reads is as calm as a plain resume.

## What goes where

- **Sidebar** -- photo (optional), name, job title, contact details, skills,
  languages. Short items only.
- **Main column** -- profile, experience, education. This is where your sentences go.

The sidebar colour follows the accent you choose in the editor. Navy, teal and
burgundy look professional; coral and violet feel more creative.

## With or without a photo

The sidebar is designed around a photo but looks complete without one. Leave the photo
out for the US, UK, Canada and Australia, where employers usually prefer resumes
without them. In much of Europe, the Gulf and Asia a photo is still common; see
[should you put a photo on your resume](/blog/resume-photo-on-resume/).

## Similar designs

[Modern](/templates/modern-resume-template/) uses the same sidebar idea with a solid
colour. [Pastel](/templates/pastel-resume-template/) is softer.
""",
        [
            ("Are colorful resumes a good idea?",
             "Yes, when the colour is controlled. Keeping colour in one sidebar gives a bright first impression while the main column stays easy to read."),
            ("Do I have to add a photo?",
             "No. The sidebar works with or without a photo. Leave it out for the US, UK, Canada and Australia."),
            ("Will applicant tracking systems read the sidebar?",
             "Yes. The text is real; parsers usually read the main column and then the sidebar. For very strict portals, use a single-column template."),
        ],
    ),

    # ------------------------------------------------------------------ aurora
    _page(
        "aurora", "gradient-resume-template", CREATIVE,
        "Gradient Resume Template, Free Mesh Gradient CV | ResumeElite",
        "The Aurora gradient resume template",
        "A free gradient resume template with a mesh-gradient masthead and a glass side rail. Built for design, marketing and product roles. Live editor, PDF download.",
        """
A mesh-gradient masthead, the soft multi-colour blend used across current brand
sites, with a frosted glass side rail below it. The top of the page is eye-catching;
everything under it is clean and structured.
""",
        [
            ("Best for", "Brand, product design, marketing, content, UX"),
            ("Structure", "Gradient masthead, main column, glass rail"),
            ("Length", "One page"),
            ("ATS", "Real text; use Simple for portals"),
        ],
        ["glass", "spectrum", "bento"],
        """
## Who it is for

Designers, brand and content marketers, product people and anyone applying to a
company with a strong visual identity. A gradient masthead shows you follow current
design without needing a portfolio-style layout.

## Using the masthead well

The masthead holds your name and job title. Keep the title specific to the job: "Brand
designer, packaging and identity" beats "Creative professional". The gradient takes
its main colour from your accent, so choose one that suits the employer's brand without
copying it.

## The rest of the page

- **Main column** -- a two-line profile, then experience with measurable bullets
  ("Redesigned onboarding emails; activation up 18%").
- **Glass rail** -- tools, skills, languages and links.
- **Projects** -- for designers, a short "Selected work" section with two or three
  named projects and a link often beats a longer job history.

## When to use something calmer

Large corporate portals, finance and public sector. Switch to
[Modern](/templates/modern-resume-template/) or
[Simple](/templates/simple-resume-template/); your text comes with you.
""",
        [
            ("What is a gradient resume?",
             "A resume that uses a smooth blend of colours, here in the masthead behind your name, to give a modern, brand-led first impression."),
            ("Is a gradient resume too much?",
             "Not for design, marketing and product roles. The gradient is limited to the masthead, so the content stays easy to read."),
            ("Can I print it?",
             "Yes. Only the masthead carries strong colour; the body is light, so it prints well."),
        ],
    ),

    # ------------------------------------------------------------------ spectrum
    _page(
        "spectrum", "aesthetic-resume-template", CREATIVE,
        "Aesthetic Resume Template, Free Colour-Spine CV | ResumeElite",
        "The Spectrum aesthetic resume template",
        "A free aesthetic resume template with a colour spine, gradient section rules and a soft card rail for skills. Live editor, accent colours and PDF download.",
        """
An aesthetic resume that is still a working document: a thin colour spine down the
page, gradient rules under each section heading and a soft card rail for your skills.
Pretty enough to share, structured enough to get read.
""",
        [
            ("Best for", "Social media, content, design students, creative juniors"),
            ("Structure", "Colour spine, main column, card rail"),
            ("Length", "One page"),
            ("ATS", "Real text; send a plain version to portals"),
        ],
        ["pastel", "aurora", "student"],
        """
## What "aesthetic" should mean on a resume

Searches for aesthetic resume templates are mostly from students and people early in
creative careers who want a resume that feels like them. The risk is a design so
decorative that the reader cannot find your experience. This template puts the style
in thin lines and soft colour, not in boxes and icons, so the content stays in charge.

## How to fill it in

- **Profile** -- two lines in your own voice. What you make, and what you want to make
  next.
- **Experience** -- part-time jobs, internships, freelance work and society roles all
  count. Two bullets each, with something concrete: followers grown, events run,
  posts made.
- **Card rail** -- tools (Canva, CapCut, Figma, Lightroom), languages, links.
- **Projects** -- a short section with your best two or three pieces and where to see
  them.

## Growing out of it

Once you have two or three years of experience, a calmer layout often suits you
better. [Modern](/templates/modern-resume-template/) or
[Professional](/templates/professional-resume-template/) keep a little colour and give
experience more room.
""",
        [
            ("What is an aesthetic resume?",
             "A resume designed to look visually pleasing, usually with soft colours, thin lines and careful typography, popular with students and early-career creatives."),
            ("Will recruiters take an aesthetic resume seriously?",
             "In creative, social media and content roles, yes, if the content is specific. For corporate roles, choose a classic layout."),
            ("Is this template good for students?",
             "Yes. It gives room to part-time work, projects and tools, which is what most student resumes have."),
        ],
    ),

    # ------------------------------------------------------------------ impact
    _page(
        "impact", "achievement-resume-template", PRO,
        "Achievement-Based Resume Template, Free | ResumeElite",
        "The Impact achievement resume template",
        "A free achievement-based resume template with oversized role titles, accent bars and a highlighted summary. Built for recruiters who scan for results.",
        """
A layout built for the six-second scan. Role titles are oversized, heavy accent bars
separate jobs, and a highlighted summary block at the top states your best results
before anything else. It suits anyone whose numbers are their strongest argument.
""",
        [
            ("Best for", "Sales, operations, growth, managers, engineers"),
            ("Structure", "Highlighted summary, large role titles, accent bars"),
            ("Length", "One to two pages"),
            ("ATS", "Single main column, reads in order"),
        ],
        ["sales", "professional", "metro"],
        """
## Results first

An achievement-based resume leads with outcomes, not duties. Recruiters read the top
third of a page and the first word of each line; this template makes sure what they see
there is a result. The highlighted summary holds your two or three strongest numbers,
and the large role titles make your career path obvious at a glance.

## Writing achievement bullets

Use the pattern **verb + what + measurable result**:

> Rebuilt the lead-routing process; response time fell from 9 hours to 40 minutes.
>
> Cut warehouse picking errors 31% by redesigning shelf labelling.
>
> Grew the partner channel from 4 to 22 accounts, $1.3M in new annual revenue.

If you have no exact number, use scale: team size, budget, number of customers,
locations or projects. "Managed a team of 12 across two shifts" is still concrete.

## The summary block

Three lines. Who you are, your strongest result, what you want next. For example:
"Operations manager with 8 years in e-commerce logistics. Took on-time delivery from
86% to 98% across three warehouses. Looking for a regional operations role."

## Alternatives

[Sales](/templates/sales-resume-template/) adds KPI cards above experience.
[Chronological](/templates/chronological-resume-template/) is the plain version of the
same results-first idea for strict portals.
""",
        [
            ("What is an achievement-based resume?",
             "A resume that leads each role with measurable results rather than a list of duties, so the reader sees what you achieved before what you were responsible for."),
            ("What if my job has no numbers?",
             "Use scale and comparison: how many people, customers, projects or locations; how much faster or better than before; what changed because of you."),
            ("Is the Impact template ATS-friendly?",
             "Yes. The main content runs in one column with standard headings, so parsers read it in order."),
        ],
    ),

    # ------------------------------------------------------------------ metro
    _page(
        "metro", "manager-resume-template", PRO,
        "Manager Resume Template, Free and Easy to Scan | ResumeElite",
        "The Metro manager resume template",
        "A free manager resume template with a diagonal two-tone header and ribbon section titles. Confident, easy to scan and ready as a PDF in minutes.",
        """
A confident layout for people who run teams: a diagonal two-tone header, ribbon
section titles and clear spacing between roles. It looks decisive without being loud,
which is the tone most management roles call for.
""",
        [
            ("Best for", "Team leads, store, office, operations and general managers"),
            ("Structure", "Two-tone header, ribbon headings, one main column"),
            ("Length", "One to two pages"),
            ("ATS", "Real text in one main column"),
        ],
        ["impact", "executive", "professional"],
        """
## What hiring managers look for in a manager

Three things: **the size of what you ran, what improved because of you, and how you
develop people.** Most manager resumes describe responsibilities ("Responsible for a
team of 15"). The good ones describe change.

## Writing each role

Start every role with one line of scope, then bullets about results:

```
Store Manager, Northside branch -- 24 staff, $6.2M annual sales
```

> Lifted sales per labour hour 14% by rebuilding the weekly rota around footfall data.
>
> Promoted 5 team members to supervisor in two years; staff turnover fell from 48% to 27%.
>
> Passed every head-office audit with no actions for three years running.

## Sections that help managers

- **Profile** -- three lines: years managing, type of team, best result.
- **Key skills** -- budgeting, hiring, scheduling, performance reviews, the systems
  you use.
- **Training** -- management courses or certifications, briefly.

## First-time managers

If you are applying for your first management role, use team-lead, supervisor,
training and project work as evidence. "Trained 8 new starters" and "covered the
manager's shifts during leave" are real management experience.

## Alternatives

[Executive](/templates/executive-resume-template/) is more formal for senior roles.
[Impact](/templates/achievement-resume-template/) puts even more weight on numbers.
""",
        [
            ("What should a manager resume include?",
             "The scope of each role (team size, budget, revenue), measurable improvements, how you developed people, the systems you used, and relevant training."),
            ("How long should a manager resume be?",
             "One page up to about ten years of experience, two pages beyond that. Older roles can be reduced to one line each."),
            ("I have never been a manager. Can I still apply?",
             "Yes. Supervising shifts, training new staff, leading projects and covering for a manager are all evidence of management ability. Name them clearly."),
        ],
    ),

    # ------------------------------------------------------------------ profile
    _page(
        "profile", "linkedin-style-resume-template", MODERN,
        "LinkedIn-Style Resume Template, Free Profile CV | ResumeElite",
        "The Profile resume template",
        "A free profile-style resume template: cover banner, overlapping photo and card sections everyone already knows how to read. Live editor and PDF download.",
        """
A resume laid out like a professional social profile: a cover banner across the top,
your photo overlapping it, then your headline, about section and experience as cards.
Everyone already knows how to read this layout, so recruiters find what they need at
once.
""",
        [
            ("Best for", "Recruiting, sales, marketing, consulting, networking roles"),
            ("Structure", "Cover banner, overlapping photo, card sections"),
            ("Length", "One to two pages"),
            ("ATS", "Real text; card sections read in order"),
        ],
        ["notion", "modern", "professional"],
        """
## Why the profile layout works

Recruiters spend much of their day on professional networking profiles. A resume that
follows the same order -- headline, about, experience, education, skills -- is
instantly familiar. They know exactly where to look for your current role, your
location and your skills.

It is also an easy way to keep your resume and your online profile consistent, which
recruiters notice when they check both.

## Filling it in

- **Headline** -- not just your job title. "B2B account executive, SaaS, closing
  $40-120K deals" tells the reader far more.
- **About** -- three or four lines in the first person if you like: what you do, your
  strongest result and what you want next.
- **Experience cards** -- title, company, dates and location, then two to four bullets
  each.
- **Skills** -- ten to fifteen, matching the words in the job advert.

## Keep it a resume, not a copy of your profile

Your online profile can be long; your resume should not. Cut older roles to one line,
remove endorsements and anything you would not say in an interview, and tailor the
headline to each job.

## Photo

The overlapping photo is part of this design, but the template rebalances if you leave
it out. See [photos on resumes](/blog/resume-photo-on-resume/) for country norms.
""",
        [
            ("Can I just send my LinkedIn profile instead of a resume?",
             "Most employers still ask for a resume file. This template lets you keep the familiar profile layout in a PDF you can attach to any application."),
            ("Should my resume match my online profile?",
             "Job titles, employers and dates should match exactly. The resume can be shorter and more tailored to each job."),
            ("Do I need a photo for this template?",
             "No. The layout adjusts if you leave the photo out, which is recommended for the US, UK, Canada and Australia."),
        ],
    ),

    # ------------------------------------------------------------------ elite
    _page(
        "elite", "elite-resume-template", PRO,
        "Elite Resume Template, Free Premium CV Design | ResumeElite",
        "The Elite Flagship resume template",
        "Our flagship free resume template: an asymmetric premium layout with a dark gold-accented header band and sidebar. For senior and high-stakes applications.",
        """
The flagship design of ResumeElite: an asymmetric layout with a dark header band,
fine gold accents and a structured sidebar. It is made for applications where the
resume has to look as senior as the role -- director, partner, senior consultant,
executive search.
""",
        [
            ("Best for", "Senior managers, directors, consultants, finance"),
            ("Structure", "Dark header band, asymmetric sidebar, main column"),
            ("Length", "Two pages"),
            ("ATS", "Real text; use Executive for strict portals"),
        ],
        ["modern-executive", "executive", "luxe"],
        """
## What makes a resume look senior

Senior resumes are not longer or louder; they are more selective. They show scope
(budget, headcount, markets), they show a few large results instead of many small
tasks, and they use space generously. The Elite layout is built around that: a strong
header, a sidebar for credentials and a main column with room for fewer, bigger
statements.

## How to fill it in

- **Header band** -- name, the title you are targeting and a one-line positioning
  statement, such as "Commercial director, consumer goods, EMEA".
- **Sidebar** -- contact, core competencies, board or advisory roles, education and
  languages.
- **Executive summary** -- four lines: scope, specialism, two signature results.
- **Experience** -- for each role, a scope line, then three or four results with
  numbers. Roles older than fifteen years can be grouped as "Earlier career".

## Why a dark header with gold

Dark navy or charcoal with a restrained metallic accent signals quality the same way a
well-made business card does. Keep the accent subtle: it should frame your name, not
compete with it.

## When to choose Executive instead

Executive search firms and board appointments often run resumes through a database.
[Executive](/templates/executive-resume-template/) and
[Modern Executive](/templates/ceo-resume-template/) are quieter and parse even more
predictably; your content moves across in one click.
""",
        [
            ("What is the Elite resume template?",
             "ResumeElite's flagship design: an asymmetric premium layout with a dark header band, gold accents and a sidebar, made for senior applications."),
            ("Is the Elite template free?",
             "Yes. You can fill it in, preview it and download it as a PDF without signing up or paying."),
            ("How long should a senior resume be?",
             "Two pages is normal for senior roles. Older roles can be summarised in a short 'Earlier career' section."),
            ("Is it ATS-friendly?",
             "The text is real and selectable. For executive search databases and strict portals, the Executive template is the quieter, safer option."),
        ],
    ),
]
