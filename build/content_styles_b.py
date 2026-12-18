# -*- coding: utf-8 -*-
"""
Guide pages for the creative and editorial templates (Bauhaus, Swiss, Gazette ...).
Same shape as content.TEMPLATE_PAGES; content.py appends STYLE_PAGES_B.
"""

from content_formats import _page, ATS, PRO, MODERN, CREATIVE, TECH  # noqa: F401

STYLE_PAGES_B = [
    # ------------------------------------------------------------------ bauhaus
    _page(
        "bauhaus", "bauhaus-resume-template", CREATIVE,
        "Bauhaus Resume Template, Free Geometric CV | ResumeElite",
        "The Bauhaus resume template",
        "A free Bauhaus resume template with primary-colour shapes, heavy black rules and stacked uppercase type. Design-school confident. Edit online, download a PDF.",
        """
Primary-colour circles and squares, heavy black rules and stacked uppercase type. The
Bauhaus style is a century old and still the backbone of modern graphic design; on a
resume it says you know where design comes from.
""",
        [
            ("Best for", "Graphic design, architecture students, art direction"),
            ("Structure", "Geometric header, heavy rules, grid body"),
            ("Length", "One page"),
            ("ATS", "Real text; send a plain version to portals"),
        ],
        ["swiss", "brutalist", "portfolio"],
        """
## A design reference people recognise

Bauhaus geometry -- red, yellow and blue shapes, black bars, sans-serif capitals -- is
instantly recognisable to anyone with a design education. For a graphic designer, an
art director or an architecture graduate, it is a confident visual reference that shows
you understand grid, hierarchy and colour.

## Keep the content strict

Bauhaus was about function. Follow that rule:

- **Few sections.** Profile, experience, selected projects, skills, education.
- **Short lines.** One-line bullets with a clear result.
- **A portfolio link in the header.** The resume introduces you; the portfolio gets
  you the interview.

## Who should not use it

Anyone applying outside design. The geometry is a strong statement, and to a
non-design reader it can look like decoration. For in-house design roles at large
companies, [Graphic Designer](/templates/graphic-designer-resume-template/) is a
calmer choice.

## Similar templates

[Swiss](/templates/swiss-style-resume-template/) uses the same modernist ideas with
almost no colour. [Brutalist](/templates/brutalist-resume-template/) is louder and
more web-native.
""",
        [
            ("What is a Bauhaus resume?",
             "A resume designed in the style of the Bauhaus school: primary colours, simple geometric shapes, heavy rules and sans-serif uppercase type."),
            ("Is a Bauhaus resume a good idea for designers?",
             "Yes. It shows a clear grasp of grid and hierarchy. Pair it with a strong portfolio link."),
            ("Can I use it for non-design jobs?",
             "It is not recommended. For other industries, choose Modern, Professional or Simple."),
        ],
    ),

    # ------------------------------------------------------------------ zen
    _page(
        "zen", "zen-minimalist-resume-template", CREATIVE,
        "Zen Minimalist Resume Template, Free | ResumeElite",
        "The Zen resume template",
        "A free Japanese-minimal resume template: one red sun, wide margins and quiet serif type. Calm, senior and easy to read. Live editor and PDF download.",
        """
One red sun, wide margins and quiet serif type. Zen takes the ideas of Japanese
minimal design -- space, restraint, a single accent -- and applies them to a resume.
The result is calm and very senior.
""",
        [
            ("Best for", "Senior professionals, architects, writers, consultants"),
            ("Structure", "Single column, wide margins, one accent mark"),
            ("Length", "One to two pages"),
            ("ATS", "Single column, reads cleanly"),
        ],
        ["minimal", "elegant", "luxe"],
        """
## Space as a signal

Most resumes try to fit as much as possible on the page. Zen does the opposite: wide
margins and generous line spacing tell the reader that what is there was chosen
carefully. It suits experienced people whose record speaks for itself, and anyone
whose work is about clarity -- architects, editors, strategists, researchers.

## Writing for a minimal layout

- **Cut ruthlessly.** If a bullet does not show a result or a skill the job needs,
  delete it.
- **One idea per line.** Long sentences break the calm of the page.
- **No skill bars or icons.** List skills as plain words, grouped by type.

## The red sun

The single red circle is the only decoration. It is drawn in your accent colour, so
you can change it to deep blue or forest green for a more conservative look.

## Alternatives

[Minimalist](/templates/minimalist-resume-template/) is minimal without the accent
mark. [Elegant](/templates/elegant-resume-template/) keeps the calm and adds thin
serif headings.
""",
        [
            ("What is a Japanese minimalist resume?",
             "A resume that uses wide margins, restrained typography and a single accent mark, inspired by Japanese design ideas of space and simplicity."),
            ("Is a minimalist resume too plain?",
             "Not for experienced candidates. A minimal design puts all the attention on your results, which is a strength if they are strong."),
            ("Is the Zen template ATS-friendly?",
             "Yes. It is one column of real text with standard headings."),
        ],
    ),

    # ------------------------------------------------------------------ gazette
    _page(
        "gazette", "newspaper-resume-template", CREATIVE,
        "Newspaper Resume Template, Free Editorial CV | ResumeElite",
        "The Gazette newspaper resume template",
        "A free newspaper resume template with a broadsheet masthead, ruled columns and a drop cap. Your career as front-page news. Edit online and download a PDF.",
        """
A broadsheet masthead with your name as the title, ruled columns, a drop cap on your
profile and headlines for your roles. The Gazette turns your career into a front page,
and it is a memorable way to apply for media, writing and communications jobs.
""",
        [
            ("Best for", "Journalism, PR, communications, copywriting, publishing"),
            ("Structure", "Masthead, multi-column body, drop cap"),
            ("Length", "One page"),
            ("ATS", "Columns can confuse old parsers; keep a plain copy"),
        ],
        ["editorial", "vogue", "retro"],
        """
## Who a newspaper resume is for

People who write for a living: reporters, editors, PR and communications officers,
copywriters, content strategists, publishing assistants. The format shows you think
in headlines and know how a page is structured, which is part of the job.

## Write it like a front page

- **Headlines for roles.** Instead of only "Communications Officer", add a short
  headline of what you achieved there: "Took the city's newsletter from 8,000 to
  31,000 readers".
- **Lead paragraph.** Your profile is the opening paragraph of the story: who, what,
  where, in three lines.
- **Short columns.** Newspaper columns are narrow; keep bullets short so they do not
  turn into blocks of text.
- **Clips.** Add a "Selected clips" section with two or three links to published work.

## Portals and plain copies

Multi-column layouts can be read in the wrong order by older applicant tracking
systems. Keep this design for direct applications, editors and agencies, and use
[Simple](/templates/simple-resume-template/) for large-company portals.
""",
        [
            ("Is a newspaper-style resume professional?",
             "For media, PR, publishing and copywriting, yes; it shows editorial thinking. For other industries, choose a conventional layout."),
            ("What should I put in the headlines?",
             "Your strongest result in each role, written as a short headline, alongside your real job title."),
            ("Will an ATS read the columns?",
             "Modern systems usually do, but older ones can mix the order. Keep a single-column copy for portals."),
        ],
    ),

    # ------------------------------------------------------------------ brutalist
    _page(
        "brutalist", "brutalist-resume-template", CREATIVE,
        "Brutalist Resume Template, Free Neo-Brutalism CV | ResumeElite",
        "The Brutalist resume template",
        "A free neo-brutalist resume template with thick rules, solid blocks and hard offset shadows. For portfolios that need to stand out. Live editor, PDF download.",
        """
Neo-brutalism: thick black outlines, flat colour blocks and hard offset shadows. It is
the style of many current indie product sites and design portfolios, and it is the
opposite of polite. Use it when standing out is the point.
""",
        [
            ("Best for", "Web designers, indie makers, creative developers"),
            ("Structure", "Bordered blocks, offset shadows, bold headings"),
            ("Length", "One page"),
            ("ATS", "Real text; send a plain copy to portals"),
        ],
        ["bento", "bauhaus", "terminal"],
        """
## Why brutalism

Neo-brutalist design is loud, honest and a little rough on purpose. It is popular with
indie developers, product designers and studios that want to look different from
polished corporate sites. A resume in this style tells those employers you share their
taste.

## Making it work

- **Strong content.** A loud design with weak content looks like a costume. Lead with
  real shipped work: products, sites, open-source projects, clients.
- **Few blocks.** Each bordered block should hold one section. Five or six is enough.
- **High-contrast accent.** Yellow, lime, hot pink or electric blue against black
  outlines. One colour.
- **Links.** Portfolio, GitHub, live projects.

## When not to

Anywhere conservative, and any application through an automated portal. Use
[Simple](/templates/simple-resume-template/) or
[Modern](/templates/modern-resume-template/) there, and keep this one for direct
messages, studios and startups.
""",
        [
            ("What is a neo-brutalist resume?",
             "A resume in the neo-brutalism style: thick black borders, flat colour blocks, hard offset shadows and bold type, popular in current web and product design."),
            ("Who should use a brutalist resume?",
             "Web and product designers, creative developers, indie makers and anyone applying to studios and startups that use this style themselves."),
            ("Is it ATS-friendly?",
             "The text is real. For automated portals use a single-column template."),
        ],
    ),

    # ------------------------------------------------------------------ swiss
    _page(
        "swiss", "swiss-style-resume-template", CREATIVE,
        "Swiss Style Resume Template, Free Typographic CV | ResumeElite",
        "The Swiss style resume template",
        "A free Swiss-style resume template in the International Typographic Style: numbered sections, hairline rules and a huge uppercase name. Edit online, download a PDF.",
        """
The International Typographic Style, or Swiss style: a strict grid, numbered sections,
hairline rules and a very large uppercase name. It is the most rational way to design a
page, and on a resume it looks precise and confident.
""",
        [
            ("Best for", "Designers, architects, engineers, UX, strategists"),
            ("Structure", "Grid, numbered sections, hairline rules"),
            ("Length", "One page"),
            ("ATS", "Real text in a clear order"),
        ],
        ["bauhaus", "minimal", "blueprint"],
        """
## The ideas behind Swiss design

Grid, alignment and type do all the work; decoration does none. Headings are numbered,
everything aligns to a few strong vertical lines, and the only contrast is size. A
reader can follow the page without thinking about it.

That makes the style useful far beyond design. Engineers, analysts and strategists can
use it for a resume that looks considered without looking artistic.

## Filling it in

1. **Name** -- set very large in uppercase. Keep the job title beneath it short.
2. **01 Profile** -- two lines.
3. **02 Experience** -- role, organisation, dates, then two to four results.
4. **03 Skills** -- grouped, one line per group.
5. **04 Education** -- degree, institution, year.

The section numbers are added automatically in the order you arrange sections.

## Alternatives

[Bauhaus](/templates/bauhaus-resume-template/) adds primary colour and shapes.
[Minimalist](/templates/minimalist-resume-template/) keeps the restraint with
conventional headings.
""",
        [
            ("What is a Swiss-style resume?",
             "A resume based on the International Typographic Style: a strict grid, sans-serif type, numbered sections and almost no decoration."),
            ("Is the Swiss style only for designers?",
             "No. Its clarity suits engineers, analysts, consultants and anyone who wants a precise, modern resume."),
            ("Can I remove the section numbers?",
             "The numbering is part of this design. For unnumbered headings with a similar feel, use Minimalist."),
        ],
    ),

    # ------------------------------------------------------------------ vogue
    _page(
        "vogue", "fashion-resume-template", CREATIVE,
        "Fashion Resume Template, Free Editorial CV | ResumeElite",
        "The Vogue fashion resume template",
        "A free fashion resume template with an editorial magazine masthead, two-column body and drop-cap profile. For fashion, beauty and luxury retail. PDF download.",
        """
An editorial magazine masthead, a two-column body and a drop-cap profile. This
template borrows the language of fashion publishing, and it suits people who want to
work in fashion, beauty, styling and luxury retail.
""",
        [
            ("Best for", "Fashion, styling, beauty, luxury retail, merchandising"),
            ("Structure", "Masthead, two-column body, drop cap"),
            ("Length", "One page"),
            ("ATS", "Real text; keep a plain copy for portals"),
        ],
        ["luxe", "gazette", "elegant"],
        """
## Why a fashion resume should look like fashion

Fashion employers judge taste from the first glance. A resume that looks like a
magazine page shows you understand their visual world before they have read your
experience. It works for design assistants, stylists, buyers, merchandisers, beauty
advisers and luxury sales associates.

## What to put in it

- **Profile** -- a short paragraph with a drop cap. Your specialism and the brands or
  type of house you have worked with.
- **Experience** -- brand or store, role, dates and results: sales targets, VIP
  clients, window displays, shoots.
- **Skills** -- styling, visual merchandising, CRM tools, languages, software such as
  Photoshop or Illustrator.
- **Portfolio or lookbook** -- a link in the header if your work is visual.

## Fashion retail resumes

For a luxury sales role, numbers still matter: "Top seller in a team of 9 for 4
consecutive quarters" beats any adjective. Add the languages you sell in.

## Alternatives

[Luxe](/templates/luxury-resume-template/) is quieter and more refined.
[Elegant](/templates/elegant-resume-template/) works for beauty and hospitality.
""",
        [
            ("What should a fashion resume include?",
             "Brands or stores you have worked with, measurable results such as sales or clients, styling or merchandising skills, software, languages and a portfolio or lookbook link."),
            ("Is a magazine-style resume a good idea?",
             "For fashion, beauty and luxury retail, yes. For other industries, use a conventional layout."),
            ("Does it work with a photo?",
             "The design works without a photo. Some fashion employers expect one; add it only if the advert asks."),
        ],
    ),

    # ------------------------------------------------------------------ luxe
    _page(
        "luxe", "luxury-resume-template", CREATIVE,
        "Luxury Resume Template, Free Ivory and Gold CV | ResumeElite",
        "The Luxe resume template",
        "A free luxury resume template in ivory and gold with minimal serif type and wide letter-spacing, for senior and luxury-sector roles. Live editor, PDF download.",
        """
Ivory paper, fine gold details, minimal serif type and wide letter-spacing. Luxe is
the quiet, expensive-looking resume: made for luxury hotels, jewellery and watch
houses, private banking, high-end property and senior roles where restraint signals
quality.
""",
        [
            ("Best for", "Luxury retail, five-star hospitality, private banking, property"),
            ("Structure", "Centred header, single column, gold hairlines"),
            ("Length", "One to two pages"),
            ("ATS", "Single column, reads cleanly"),
        ],
        ["elegant", "elite", "vogue"],
        """
## What luxury employers read for

Polish, discretion and clientele. In luxury retail, five-star hospitality, private
banking and premium property, how you present yourself is part of the service. A
resume that is calm, precise and beautifully spaced shows that before anyone reads it.

## Writing for a luxury role

- **Clients, not customers.** Describe the clientele you served and how: "Managed a
  book of 140 VIP clients across Europe and the Gulf."
- **Results with discretion.** Sales figures and retention rates, without naming
  private clients.
- **Languages.** In luxury sectors they are often decisive. List them with level.
- **Brand names.** The houses, hotels or banks you have worked for carry weight; make
  them easy to see.

## Design notes

The gold is a hairline, not a block. Keep the accent colour gold or a deep neutral
such as charcoal or navy; bright colours break the effect.

## Alternatives

[Elegant](/templates/elegant-resume-template/) is similar without the gold.
[Elite Flagship](/templates/elite-resume-template/) is stronger and more corporate.
""",
        [
            ("What is a luxury resume template?",
             "A refined resume design with neutral colours, fine metallic accents and elegant serif type, made for luxury retail, five-star hospitality, private banking and senior roles."),
            ("Is the gold printed as metallic?",
             "No. It is a gold-coloured accent that prints as a warm tone on any printer."),
            ("Is it ATS-friendly?",
             "Yes. It is a single column of real text with standard headings."),
        ],
    ),

    # ------------------------------------------------------------------ atelier
    _page(
        "atelier", "architect-resume-template", CREATIVE,
        "Architect Resume Template, Free Editorial CV | ResumeElite",
        "The Atelier architect resume template",
        "A free architect resume template with a vertical name spine, asymmetric editorial column and small-caps section labels. For architects and interior designers.",
        """
A vertical name spine, an asymmetric content column and small-caps section labels.
Atelier is laid out like an architecture studio's monograph, which makes it a natural
resume for architects, interior designers and landscape designers.
""",
        [
            ("Best for", "Architects, interior designers, landscape, urban design"),
            ("Structure", "Vertical name spine, asymmetric main column"),
            ("Length", "One to two pages"),
            ("ATS", "Real text; use Simple for large-firm portals"),
        ],
        ["swiss", "zen", "blueprint"],
        """
## What an architecture practice reads for

Projects, stage experience and software. A partner reviewing applications wants to
know which project types you have worked on, at which RIBA or equivalent stages, with
which tools, and whether your portfolio shows the quality they need.

## How to fill it in

- **Profile** -- your qualification level (Part 1, Part 2, licensed architect), years
  of experience and specialism.
- **Experience** -- practice, role and dates, then the projects: type, size, stages
  you worked on and your contribution.

```
Residential, 48 units, 5,200 m2 -- stages 2-4, planning drawings and detailing
```

- **Software** -- Revit, ArchiCAD, Rhino, AutoCAD, SketchUp, Enscape, Adobe suite.
- **Education** -- school and the key design studio or thesis project.
- **Portfolio** -- a link in the header. It matters more than the resume.

## Keep it to two pages

Architecture resumes grow long. Keep project lists to the most relevant five or six,
and let the portfolio carry the rest.

## Alternatives

[Swiss](/templates/swiss-style-resume-template/) is more rigid and grid-based.
[Blueprint](/templates/civil-engineer-resume-template/) suits engineers and technical
designers.
""",
        [
            ("What should an architect resume include?",
             "Qualification level, practices worked at, projects with type, size and stages, software skills, education and a portfolio link."),
            ("How long should an architecture resume be?",
             "One page for students and graduates, up to two pages for experienced architects. The portfolio carries the detail."),
            ("Should I list every project?",
             "No. Choose the five or six most relevant to the practice you are applying to."),
        ],
    ),

    # ------------------------------------------------------------------ infographic
    _page(
        "infographic", "infographic-resume-template", CREATIVE,
        "Infographic Resume Template, Free Visual CV | ResumeElite",
        "The Infographic resume template",
        "A free infographic resume template with a dual-column grid and a tinted sidebar for visual, data-led profiles. Live editor, accent colours and PDF download.",
        """
A visual resume for data-led profiles: a dual-column grid, a tinted sidebar and room
to show skills and numbers at a glance. It suits people whose work is about making
information easy to understand.
""",
        [
            ("Best for", "Marketing, data visualisation, design, communications"),
            ("Structure", "Dual-column grid, tinted sidebar"),
            ("Length", "One page"),
            ("ATS", "Real text; keep a plain copy for portals"),
        ],
        ["data-analyst", "creative", "spectrum"],
        """
## When an infographic resume makes sense

If your job is turning information into visuals -- data visualisation, marketing
analytics, information design, communications -- an infographic resume demonstrates
the skill directly. For most other jobs, the visuals distract from the content.

## Use visuals for facts, not opinions

The most common mistake with infographic resumes is a bar showing "Teamwork: 90%".
Nobody can measure that, and recruiters know it. Use the visual space for real facts:

- years in each role or industry
- real numbers from your work: audience size, revenue, budget
- tools grouped by type, as words, not percentages
- languages with recognised levels (B2, C1)

## Keep the words

Every important piece of information should also be in text. Applicant tracking
systems and screen readers cannot read a chart.

## Alternatives

[Data Analyst](/templates/data-analyst-resume-template/) is a role-specific version
with chart-mark headings. [Creative](/templates/creative-cv-template/) is visual without
the data focus.
""",
        [
            ("Are infographic resumes a good idea?",
             "For data visualisation, marketing and design roles, yes. For most other jobs, a conventional resume is clearer."),
            ("Should I use skill bars or percentages?",
             "No. They cannot be measured and recruiters tend to distrust them. List skills as words and show real numbers from your work."),
            ("Can ATS read an infographic resume?",
             "The text in this template is real, but anything shown only as a graphic is invisible to parsers. Keep key facts in words."),
        ],
    ),

    # ------------------------------------------------------------------ creative
    _page(
        "creative", "creative-cv-template", CREATIVE,
        "Creative CV Template, Free Colour-Block Design | ResumeElite",
        "The Creative CV template",
        "A free creative CV template with a colour-blocked header and playful section markers for agency and creative roles. Edit online, choose your colour, download a PDF.",
        """
A colour-blocked header and playful section markers on a clean page. Creative is the
all-round CV for agency, studio and in-house creative roles: it shows personality in
the header and stays easy to read below.
""",
        [
            ("Best for", "Agencies, content, junior designers, events, social media"),
            ("Structure", "Colour-block header, single main column"),
            ("Length", "One page"),
            ("ATS", "Single main column, reads in order"),
        ],
        ["bold", "gradient", "portfolio"],
        """
## A creative CV that still gets read

Many creative CV designs put style before content: icons for every heading, colour on
every line, skills as pie charts. This one keeps the creative part to the header and
the section markers, so the page feels lively but your experience is as easy to find
as on a plain CV.

## What creative employers look for

- **Work they can see.** A portfolio, showreel or social account link near the top.
- **Briefs and results.** "Concepted and shot a 6-part social campaign for a regional
  bakery chain; engagement up 3x" tells an agency more than "creative and passionate".
- **Tools.** Adobe suite, Figma, Canva, CapCut, Premiere, Blender -- whatever you
  actually use.
- **Collaboration.** Agencies work in teams. Mention who you worked with.

## Students and juniors

Put projects, competitions, freelance work and university societies in Experience.
A strong personal project is worth more than an unrelated part-time job.

## Alternatives

[Bold](/templates/bold-resume-template/) is higher contrast for confident profiles.
[Graphic Designer](/templates/graphic-designer-resume-template/) has a portfolio-led
sidebar.
""",
        [
            ("What makes a CV creative?",
             "A design that shows personality, usually in the header, colour or headings, combined with content that points to real creative work."),
            ("Is a creative CV ATS-friendly?",
             "This one is: the main content is a single column of real text with standard headings."),
            ("Should a creative CV be one page?",
             "Yes, usually. Your portfolio carries the detail; the CV introduces you."),
        ],
    ),

    # ------------------------------------------------------------------ bold
    _page(
        "bold", "bold-resume-template", CREATIVE,
        "Bold Resume Template, Free High-Contrast CV | ResumeElite",
        "The Bold resume template",
        "A free bold resume template with a high-contrast filled header and solid icons, for confident, senior profiles. Live editor, accent colours, instant PDF.",
        """
A filled, high-contrast header, solid icons and strong headings. Bold is for people
who want their resume to look as confident as they are: experienced salespeople,
marketers, team leads and anyone with a strong record to show.
""",
        [
            ("Best for", "Sales, marketing, business development, team leads"),
            ("Structure", "Filled header, icon contact row, main column"),
            ("Length", "One to two pages"),
            ("ATS", "Real text; headings are standard"),
        ],
        ["impact", "metro", "creative"],
        """
## When bold is the right call

A strong design raises expectations: the reader expects the content to be as strong
as the header. That makes Bold a good choice when you have clear, measurable results
-- quota attainment, revenue, growth -- and a risk if your experience is still thin.

## Making the content match

- **Lead with numbers.** "142% of quota in 2025" is the kind of line this design
  is built for.
- **Keep it tight.** Two to four bullets per role. A bold header followed by long
  paragraphs feels unbalanced.
- **Choose a strong accent.** Deep red, navy, black or emerald. Pastel accents weaken
  the design.

## Icons and parsing

The contact icons are decoration; the contact details beside them are real text.
Parsers read the email, phone and links normally.

## Alternatives

[Impact](/templates/achievement-resume-template/) is equally strong with less colour.
[Executive](/templates/executive-resume-template/) is more formal for senior
leadership roles.
""",
        [
            ("Who should use a bold resume?",
             "Candidates with strong, measurable results, especially in sales, marketing and business development, who want a confident first impression."),
            ("Do icons cause problems with ATS?",
             "Not here. The icons are decorative and the contact details next to them are real text."),
            ("What accent colour works best?",
             "Deep, strong colours such as navy, deep red, black or emerald."),
        ],
    ),

    # ------------------------------------------------------------------ nordic
    _page(
        "nordic", "scandinavian-resume-template", CREATIVE,
        "Scandinavian Resume Template, Free Nordic CV | ResumeElite",
        "The Nordic resume template",
        "A free Scandinavian resume template: hairline boxed section blocks in two columns on warm paper. Calm, modern and easy to read. Edit online and download a PDF.",
        """
Hairline-boxed sections in two columns on warm, paper-toned background. Nordic design
is calm, functional and quietly modern, and this template brings that feel to a
resume that works in almost any industry.
""",
        [
            ("Best for", "Design, sustainability, tech, education, healthcare"),
            ("Structure", "Two columns of boxed sections, warm paper"),
            ("Length", "One to two pages"),
            ("ATS", "Real text; boxed columns read in order"),
        ],
        ["zen", "minimal", "modern"],
        """
## Why Scandinavian design works on a resume

It is functional first. Clear boxes for each section, plenty of light, neutral
colours and nothing that does not need to be there. The result looks modern without
following a trend that will look dated next year.

## Applying in the Nordic countries

If you are applying to employers in Sweden, Norway, Denmark or Finland, a few local
habits help:

- **A personal profile matters.** Employers there often want a sense of who you are,
  not only what you have done. Three or four sentences are fine.
- **Photos are common but optional.** Many applicants include one; it is not required.
- **Keep it honest and modest.** Strong claims without evidence read badly. Let
  results speak.
- **Languages.** List every language with a clear level; English and a Nordic language
  are often both relevant.

## Filling the boxes

Left column: profile, experience. Right column: contact, skills, languages, education,
interests. Keep the right column to short items.

## Alternatives

[Zen](/templates/zen-minimalist-resume-template/) is even calmer.
[Modern](/templates/modern-resume-template/) is a familiar sidebar layout.
""",
        [
            ("What is a Scandinavian resume?",
             "A resume in the Nordic design style: neutral colours, clean structure, lots of space and functional, boxed sections."),
            ("Should I include a photo when applying in Scandinavia?",
             "It is common but not required. The template works with or without one."),
            ("Can I use this template outside the Nordic countries?",
             "Yes. The design is neutral enough for almost any industry and country."),
        ],
    ),

    # ------------------------------------------------------------------ timeline
    _page(
        "timeline", "timeline-resume-template", CREATIVE,
        "Timeline Resume Template, Free Career Timeline CV | ResumeElite",
        "The Timeline resume template",
        "A free timeline resume template with a connected spine that makes career progression obvious at a glance. Live editor, accent colours and PDF download.",
        """
A connected timeline spine runs down the page, with each role as a point on it. The
reader sees your career progression in one glance: where you started, how you moved
up and how long you stayed.
""",
        [
            ("Best for", "Steady career progression, promotions, long tenure"),
            ("Structure", "Vertical timeline spine, entries on one side"),
            ("Length", "One to two pages"),
            ("ATS", "Real text in date order"),
        ],
        ["professional", "chronological", "impact"],
        """
## When a timeline helps

A timeline makes progression visible. If you were promoted from assistant to manager
at one employer, or moved steadily up through bigger roles, the spine shows that story
before anyone reads the details.

It is less helpful if your history has long gaps or many short roles; a visual
timeline draws attention to both. In that case, a
[functional resume](/templates/functional-resume-template/) or a plain
[chronological](/templates/chronological-resume-template/) layout is kinder.

## Showing promotions

List promotions at the same employer as separate points on the timeline, each with its
own title and dates. That turns "8 years at one company" into a visible story of
growth:

```
2024 - now    Operations Manager
2021 - 2024   Shift Supervisor
2018 - 2021   Warehouse Associate
```

Give the most recent role the most bullets and the earliest the fewest.

## Alternatives

[Professional](/templates/professional-resume-template/) has a similar spine with dates
in a left rail. [Chronological](/templates/chronological-resume-template/) is the
portal-safe version.
""",
        [
            ("What is a timeline resume?",
             "A resume that shows your roles along a visual timeline, making the order and progression of your career easy to see."),
            ("How do I show promotions on a resume?",
             "List each position at the same employer as a separate entry with its own title and dates, most recent first."),
            ("Is a timeline resume good if I have gaps?",
             "It makes gaps more visible. If you have significant gaps, a functional or plain chronological layout may serve you better."),
        ],
    ),

    # ------------------------------------------------------------------ mono
    _page(
        "mono", "typewriter-resume-template", CREATIVE,
        "Typewriter Resume Template, Free Monospace CV | ResumeElite",
        "The Mono typewriter resume template",
        "A free typewriter resume template in monospace on warm paper with a dashed rule. Distinctive but still plain-text safe. Edit online, download a PDF.",
        """
Typewriter monospace on warm paper, with a dashed rule under each heading. Mono looks
like a carefully typed page, which makes it distinctive, and because it is just text
in one column, applicant tracking systems read it without trouble.
""",
        [
            ("Best for", "Writers, editors, developers, researchers, archivists"),
            ("Structure", "Single column, monospace type, dashed rules"),
            ("Length", "One to two pages"),
            ("ATS", "Very safe: plain text in one column"),
        ],
        ["terminal", "simple", "gazette"],
        """
## Distinctive and safe

Most distinctive resumes trade readability for style. Mono does not: it is a single
column of plain text, the format parsers like best. Only the typeface and the warm
paper tone make it stand out.

It suits writers and editors (the typewriter reference), developers (monospace is the
coding font), researchers, archivists and anyone who likes a quiet, literary look.

## Writing for monospace

Monospace letters are wider than normal type, so lines fill up quickly.

- **Keep bullets short.** One line each where you can.
- **Use fewer sections.** Profile, experience, skills, education, and one extra.
- **Align dates.** Monospace makes columns of dates line up naturally, which looks
  tidy.

## Alternatives

[Terminal](/templates/web-developer-resume-template/) is the dark, developer version of
the same idea. [Simple](/templates/simple-resume-template/) is the plainest option in a
normal typeface.
""",
        [
            ("What is a typewriter resume?",
             "A resume set in a monospace, typewriter-style font on a warm paper tone, giving a distinctive, literary look."),
            ("Is a monospace resume ATS-friendly?",
             "Yes. The font does not affect parsing, and this template is a single column of real text."),
            ("Is a typewriter font hard to read?",
             "Slightly slower than standard type in long blocks, so keep bullets short."),
        ],
    ),

    # ------------------------------------------------------------------ editorial
    _page(
        "editorial", "journalist-resume-template", CREATIVE,
        "Journalist Resume Template, Free Editorial CV | ResumeElite",
        "The Editorial journalist resume template",
        "A free journalist resume template with a magazine layout, rotated section label and wide serif nameplate. For reporters, editors and content writers.",
        """
A magazine layout with a wide serif nameplate and a rotated section label down the
margin. Editorial is made for people who write and edit for a living: reporters,
editors, content writers, communications staff.
""",
        [
            ("Best for", "Journalists, editors, content writers, communications"),
            ("Structure", "Serif nameplate, margin label, main column"),
            ("Length", "One to two pages"),
            ("ATS", "Real text in one main column"),
        ],
        ["gazette", "elegant", "mono"],
        """
## What editors look for

Clips, beats and deadlines. An editor wants to know what you cover, where you have
been published, how fast and how often you file, and whether you can find stories on
your own.

## How to fill it in

- **Profile** -- your beat or specialism and the outlets you have written for, in two
  lines.
- **Experience** -- publication, role, dates, and specific facts: "Filed 4-6 stories a
  week on local politics", "Broke the council procurement story, picked up by national
  press".
- **Selected clips** -- three to five links to your best published pieces, with
  headline and outlet.
- **Skills** -- CMS, shorthand, data journalism, photo and video, languages, SEO.

## Content and copywriting roles

For content marketing, list results too: organic traffic, newsletter growth, leads
from articles. Editors and marketing managers both like numbers.

## Alternatives

[Gazette](/templates/newspaper-resume-template/) is a full front-page newspaper design.
[Elegant](/templates/elegant-resume-template/) is quieter for publishing and agency
roles.
""",
        [
            ("What should a journalist resume include?",
             "Your beat, the outlets you have written for, filing volume, notable stories, links to three to five clips, and skills such as CMS, shorthand and data journalism."),
            ("Should I include links to my articles?",
             "Yes. Clips are often more important than the resume itself. Choose your best three to five."),
            ("Is this template good for content writers?",
             "Yes. Add measurable results such as traffic, subscribers or leads alongside your published work."),
        ],
    ),
]
