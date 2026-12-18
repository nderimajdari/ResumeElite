# -*- coding: utf-8 -*-
"""
Guide pages for the professional and technical templates that had no page yet
(Classic, Elegant, Tech, Terminal, Modern Executive ...). Several are written for a
job search ("civil engineer resume template", "receptionist resume template") where
the design suits that role. Same shape as content.TEMPLATE_PAGES; content.py
appends STYLE_PAGES_C.
"""

from content_formats import _page, ATS, PRO, MODERN, CREATIVE, TECH, ACADEMIC  # noqa: F401

STYLE_PAGES_C = [
    # ------------------------------------------------------------------ blueprint
    _page(
        "blueprint", "civil-engineer-resume-template", TECH,
        "Civil Engineer Resume Template, Free | ResumeElite",
        "The Blueprint civil engineer resume template",
        "A free civil engineer resume template with a drafting-grid header, mono labels and numbered sections. Room for projects, licences and software. PDF download.",
        """
A drafting-grid header, monospaced labels and numbered sections, like a title block on
a set of drawings. Blueprint is made for civil, structural and other technical
engineers whose resume needs to show projects, licences and software clearly.
""",
        [
            ("Best for", "Civil, structural, geotechnical, site and design engineers"),
            ("Structure", "Grid header, numbered sections, project entries"),
            ("Length", "One to two pages"),
            ("ATS", "Real text in one main column"),
        ],
        ["engineering", "swiss", "classic"],
        """
## What an engineering manager checks

Licence status, project types and scale, the design stages you have worked on, and
software. Civil engineering resumes are judged on concrete evidence: which bridge,
which road scheme, which building, what you designed or supervised.

## How to describe projects

Give each important project one line of scope, then your contribution:

```
A12 junction upgrade -- $18M, 2.4 km, detailed design and site supervision
```

> Designed drainage for 2.4 km of carriageway; approved first time by the highway
> authority.
>
> Supervised 3 subcontractors on site; delivered 2 weeks ahead of programme.

## Sections that matter

- **Licences and memberships** -- PE, EIT/FE, CEng, ICE, ASCE, or your country's
  equivalent, with status.
- **Software** -- AutoCAD, Civil 3D, Revit, MicroStation, SAP2000, ETABS, STAAD,
  HEC-RAS, as relevant.
- **Codes and standards** -- Eurocodes, AASHTO, ACI, whatever your market uses.
- **Site experience** -- many employers want both design and site exposure. Say which
  you have.

## Graduates

Lead with your degree, your final-year design project and placements. Name the
project and your part in it.

## Alternatives

[Engineering](/templates/engineering-resume-template/) is a bolder design for
mechanical and industrial engineers. [Classic](/templates/classic-resume-template/) is
the conservative choice for government and large consultancies.
""",
        [
            ("What should a civil engineer resume include?",
             "Licence status and memberships, projects with type, value and scale, your role at each design or construction stage, software, relevant codes, and education."),
            ("How long should a civil engineering resume be?",
             "One page for graduates, two pages for experienced engineers. A separate project list can be attached for senior roles."),
            ("Should I include my PE or EIT status?",
             "Yes, near the top. Licence status is one of the first things employers check."),
        ],
    ),

    # ------------------------------------------------------------------ terminal
    _page(
        "terminal", "web-developer-resume-template", TECH,
        "Web Developer Resume Template, Free | ResumeElite",
        "The Terminal web developer resume template",
        "A free web developer resume template in a dark IDE style, monospace type and code-comment headings. For front-end, back-end and full-stack developers.",
        """
A dark IDE look, monospace type and section headings written like code comments.
Terminal is the developer resume that looks like where developers work, and it is
built for front-end, back-end and full-stack web developers.
""",
        [
            ("Best for", "Front-end, back-end, full-stack, indie developers"),
            ("Structure", "Dark editor theme, comment headings, stack rail"),
            ("Length", "One page"),
            ("ATS", "Real text; use Software Engineer for portals"),
        ],
        ["midnight", "software-engineer", "mono"],
        """
## What a web developer resume needs

Stack, shipped work and evidence. Hiring managers for web roles look for the
technologies they use, real projects that are live or on GitHub, and signs you can
work in a team: code review, testing, deployment.

## How to fill it in

- **Header** -- name, title ("Full-stack developer, React and Node") and links: GitHub,
  portfolio, live projects.
- **Stack** -- grouped: languages, front-end, back-end, databases, cloud and DevOps,
  testing.

```
Front-end   React, Next.js, TypeScript, Tailwind
Back-end    Node.js, Express, PostgreSQL, Prisma
DevOps      Docker, GitHub Actions, Vercel, AWS
```

- **Experience** -- what you built and what changed: "Rebuilt the checkout in Next.js;
  page load from 4.1 s to 1.3 s, conversion up 9%."
- **Projects** -- for juniors, the most important section. Two or three projects with
  a link, the stack and one line on what is interesting about each.

## Self-taught and bootcamp developers

Put projects above experience, and describe them like jobs: problem, stack, result,
link. A live project with real users beats a list of courses.

## Portals

The dark design is for direct applications, referrals and your own site. For
corporate portals, switch to
[Software Engineer](/templates/software-engineer-resume-template/), which keeps your
content.
""",
        [
            ("What should a web developer resume include?",
             "Your stack grouped by type, links to GitHub and live projects, experience with measurable results, and two or three strong projects."),
            ("Should I include projects if I have work experience?",
             "Yes, if they show skills your jobs do not. Keep them short and link to them."),
            ("Is a dark developer resume a good idea?",
             "For startups, agencies and developer-led hiring, yes. For corporate portals, use a light single-column template."),
        ],
    ),

    # ------------------------------------------------------------------ tech
    _page(
        "tech", "it-resume-template", TECH,
        "IT Resume Template, Free (Support, Admin, Network) | ResumeElite",
        "The Tech IT resume template",
        "A free IT resume template: a two-column technical layout that puts your skills, certifications and systems up front. For IT support, sysadmin and network roles.",
        """
A two-column technical layout that puts your systems, certifications and skills up
front. Tech is built for IT support, system administration, network and cloud roles,
where the reader wants to see what you can run before what you have done.
""",
        [
            ("Best for", "IT support, helpdesk, sysadmin, network, cloud"),
            ("Structure", "Two columns, skills and certifications first"),
            ("Length", "One to two pages"),
            ("ATS", "Real text with standard headings"),
        ],
        ["software-engineer", "qa-engineer", "blueprint"],
        """
## What IT hiring managers check

Certifications, systems and scale. They want to know which operating systems,
platforms and tools you support, what certifications you hold and how big the
environment was.

## Sections for an IT resume

- **Certifications** -- CompTIA A+, Network+, Security+, CCNA, Microsoft (AZ-900,
  MD-102), AWS, ITIL. Put them high; many job adverts filter on them.
- **Technical skills** -- grouped by area:

```
Systems     Windows Server, Active Directory, Intune, Linux
Network     TCP/IP, VLANs, VPN, Cisco, Fortinet
Cloud       Microsoft 365, Azure, AWS
Tools       ServiceNow, Jira, PowerShell
```

- **Experience** -- with scale and results: "Supported 450 users across 3 sites;
  first-contact resolution 78%", "Migrated 220 mailboxes to Microsoft 365 with no
  downtime."

## Entry-level IT

Home labs, certifications in progress, volunteer IT work and customer service roles
all count. Describe your home lab like a project: what you built and what you learned.

## Alternatives

[Software Engineer](/templates/software-engineer-resume-template/) for development
roles. [QA Engineer](/templates/qa-engineer-resume-template/) for testing.
""",
        [
            ("What should an IT resume include?",
             "Certifications, technical skills grouped by area, the size of environments you supported, measurable results such as resolution rates or migrations, and education."),
            ("How do I write an IT resume with no experience?",
             "Lead with certifications, a home lab described as a project, volunteer IT work and customer service experience."),
            ("Where should certifications go on an IT resume?",
             "Near the top. Many employers and portals filter on them."),
        ],
    ),

    # ------------------------------------------------------------------ startup
    _page(
        "startup", "startup-resume-template", TECH,
        "Startup Resume Template, Free (Projects First) | ResumeElite",
        "The Startup resume template",
        "A free startup resume template with a fast-scan layout for founders and early-stage teams: projects before history. Live editor and PDF download.",
        """
A fast-scan layout that puts what you have built before where you have worked. Startup
is for founders, early employees and anyone applying to small teams, where ownership
and speed matter more than titles.
""",
        [
            ("Best for", "Founders, early-stage hires, generalists, product"),
            ("Structure", "Projects first, compact experience"),
            ("Length", "One page"),
            ("ATS", "Real text in one main column"),
        ],
        ["bento", "product-manager", "impact"],
        """
## What startups read for

Ownership, speed and range. A founder hiring the fifth employee wants proof you can
take a problem from nothing to done without much help, and that you are comfortable
doing several jobs at once.

## How to fill it in

- **Built** -- your strongest projects first: products launched, features shipped,
  channels opened. Each with one line of result and a link.
- **Experience** -- compact. Company, one-line description of the company if it is not
  well known, your role and two or three results.
- **Skills** -- across functions, if you have them: product, code, design, growth,
  sales.

## Former founders

Name the company, what it did, how far it got and what you learned. "Co-founded a B2B
scheduling tool; grew to 40 paying customers and $8K MRR before closing in 2025" is a
strong line, even if the company did not survive.

## Joining a corporate after a startup

Translate startup language for a larger company: titles, team sizes and processes.
[Professional](/templates/professional-resume-template/) is a better fit for those
applications.
""",
        [
            ("How is a startup resume different?",
             "It puts projects and ownership first, keeps titles secondary and shows range across functions."),
            ("How do I list a failed startup on my resume?",
             "Honestly and concretely: what it did, how far it got in users or revenue, your role and what you learned."),
            ("Should a startup resume be one page?",
             "Yes. Founders read quickly; link to more detail."),
        ],
    ),

    # ------------------------------------------------------------------ modern-executive
    _page(
        "modern-executive", "ceo-resume-template", PRO,
        "CEO Resume Template, Free Executive CV | ResumeElite",
        "The Modern Executive CEO resume template",
        "A free CEO and C-suite resume template: premium columns, a divided contact grid and a quiet, authoritative tone. For CEOs, COOs, CFOs and directors.",
        """
Premium columns, a divided contact grid and a quiet, authoritative tone. Modern
Executive is made for CEOs, managing directors and other C-suite candidates, where the
resume must be brief, selective and serious.
""",
        [
            ("Best for", "CEO, COO, CFO, managing director, VP"),
            ("Structure", "Executive summary, columns, contact grid"),
            ("Length", "Two pages"),
            ("ATS", "Real text, conventional headings"),
        ],
        ["elite", "executive", "luxe"],
        """
## What boards and search firms look for

Scale, strategy and outcomes. A board or executive search consultant wants to see the
size of organisations you led, the strategic situations you faced (turnaround, growth,
merger, exit) and the measurable results.

## The executive summary

Four or five lines that position you clearly:

> CEO with 15 years leading mid-market industrial businesses in Europe. Led two
> turnarounds and one private-equity exit at 3.2x. Specialist in operational
> transformation and international expansion.

## Each role

Start with a scope line -- revenue, headcount, geography, ownership:

```
CEO, Northgate Components -- $240M revenue, 1,100 staff, 6 countries, PE-backed
```

Then three or four results, not responsibilities: revenue growth, margin improvement,
acquisitions, exits, culture or safety changes.

## Board roles and education

Non-executive and advisory roles go in their own section. Education and executive
programmes can be brief.

## Alternatives

[Elite Flagship](/templates/elite-resume-template/) is more striking.
[Executive](/templates/executive-resume-template/) is the traditional serif version.
""",
        [
            ("How long should a CEO resume be?",
             "Two pages. Roles more than fifteen years old can be summarised in one line each."),
            ("What should be in an executive summary?",
             "Your level, sector, the scale of organisations you have led, your strongest results and your specialism, in four or five lines."),
            ("Should a CEO resume list responsibilities?",
             "No. Give a one-line scope for each role, then results: growth, margin, transactions, transformations."),
        ],
    ),

    # ------------------------------------------------------------------ classic
    _page(
        "classic", "classic-resume-template", ATS,
        "Classic Resume Template, Free and ATS-Friendly | ResumeElite",
        "The Classic resume template",
        "A free classic resume template: clean single-column structure with an optional photo header. Safe, readable and ATS-friendly. Edit online, download a PDF.",
        """
A clean single column with an optional photo in the header. Classic is the resume
most employers expect: familiar, readable and safe for applicant tracking systems. If
you are not sure which template to use, this one will not let you down.
""",
        [
            ("Best for", "Any industry, public sector, first and second jobs"),
            ("Structure", "Single column, photo header optional"),
            ("Length", "One to two pages"),
            ("ATS", "Very safe: single column, standard headings"),
        ],
        ["simple", "professional", "traditional-serif"],
        """
## Why classic still wins

Recruiters read hundreds of resumes. A classic layout puts everything where they
expect it: name and contact at the top, then profile, experience, education, skills.
They do not have to search, so they spend their seconds on your content.

It is also the safest choice for online application systems, which read a single
column from top to bottom.

## How to fill it in

1. **Header** -- name, job title, city, email, phone, LinkedIn. A photo only where
   it is the custom.
2. **Profile** -- three lines: what you do, your experience, what you are looking for.
3. **Experience** -- newest first; title, employer, location, dates; three to five
   bullets that start with a verb and include a result.
4. **Education** -- degree, school, year.
5. **Skills and languages** -- short lists.

## Photo or no photo

Leave it out for the US, UK, Canada, Australia and Ireland. In Germany, Austria,
Switzerland, much of Eastern Europe, the Balkans and the Gulf, a professional photo is
still common. See [photo on a resume](/blog/resume-photo-on-resume/).

## Alternatives

[Simple](/templates/simple-resume-template/) is even plainer.
[Professional](/templates/professional-resume-template/) adds a timeline for more
visual structure.
""",
        [
            ("What is a classic resume format?",
             "A single-column, reverse-chronological resume with standard headings: contact details, profile, experience, education and skills."),
            ("Is the Classic template ATS-friendly?",
             "Yes. It is a single column of real text with standard section headings."),
            ("Should I add a photo?",
             "Only where it is customary, such as Germany, Austria, the Balkans and the Gulf. Leave it out for the US, UK, Canada and Australia."),
        ],
    ),

    # ------------------------------------------------------------------ elegant
    _page(
        "elegant", "elegant-resume-template", PRO,
        "Elegant Resume Template, Free Serif CV | ResumeElite",
        "The Elegant resume template",
        "A free elegant resume template with thin serif headings and hairline rules: understated and refined. For hospitality, beauty, events, law and senior roles.",
        """
Thin serif headings, hairline rules and plenty of space. Elegant is understated and
refined, and it suits roles where presentation is part of the job: hospitality,
events, beauty, luxury, law and senior administrative positions.
""",
        [
            ("Best for", "Hospitality, events, beauty, PA, law, senior admin"),
            ("Structure", "Single column, serif headings, hairline rules"),
            ("Length", "One to two pages"),
            ("ATS", "Single column, reads cleanly"),
        ],
        ["luxe", "zen", "hospitality"],
        """
## When elegance is the point

For an executive assistant, an events manager, a hotel guest-relations role or a
beauty professional, the resume is a sample of how you present things. A calm serif
layout with good spacing shows care before the reader reaches your experience.

## Writing to match

- **Measured tone.** No exclamation marks, no buzzwords. Clear, specific sentences.
- **Detail that shows standards.** "Coordinated travel and diaries for 3 directors
  across 4 time zones" or "Planned 40 corporate events a year for up to 600 guests".
- **Languages and software.** Often decisive in these roles; list them clearly.

## Design notes

Choose a deep accent -- navy, burgundy, forest green or charcoal. Bright colours
undercut the effect. The template works with or without a photo.

## Alternatives

[Luxe](/templates/luxury-resume-template/) adds gold details for luxury sectors.
[Hospitality](/templates/hospitality-resume-template/) is tailored to hotels and
restaurants.
""",
        [
            ("What makes a resume elegant?",
             "Restrained serif typography, consistent spacing, hairline rules and a single deep accent colour, with clear and measured writing."),
            ("Is the Elegant template ATS-friendly?",
             "Yes. It is one column of real text with standard headings."),
            ("Which jobs suit an elegant resume?",
             "Hospitality, events, beauty, luxury retail, executive and personal assistants, law and senior administrative roles."),
        ],
    ),

    # ------------------------------------------------------------------ modern-dark
    _page(
        "modern-dark", "digital-marketing-resume-template", MODERN,
        "Digital Marketing Resume Template, Free | ResumeElite",
        "The Modern Dark digital marketing resume template",
        "A free digital marketing resume template with a dark-panel header, solid icons and a bright accent. For SEO, paid media, social and growth marketers.",
        """
A dark-panel header with solid icons and a bright accent, on a clean light body. Modern
Dark is built for digital roles, and especially for digital marketers -- SEO, paid
media, social, email and growth -- who need to show channels, tools and numbers.
""",
        [
            ("Best for", "SEO, PPC, social media, email, growth marketing"),
            ("Structure", "Dark header, light body, skills sidebar"),
            ("Length", "One to two pages"),
            ("ATS", "Real text; body reads in order"),
        ],
        ["marketing", "impact", "aurora"],
        """
## What marketing managers want to see

Channels, budgets and results. A digital marketing resume should answer three
questions quickly: which channels have you run, with how much money, and what did it
produce?

## Writing results

> Managed $45K/month across Google and Meta Ads; cut cost per lead 38% in 6 months.
>
> Grew organic traffic from 12K to 85K monthly visits in 14 months through technical
> fixes and 120 new articles.
>
> Built a 6-email onboarding flow; trial-to-paid conversion up from 11% to 17%.

## Skills and tools

Group them so a manager can match them to the job advert:

```
Channels   SEO, Google Ads, Meta Ads, LinkedIn Ads, email, affiliates
Analytics  GA4, Search Console, Looker Studio, Hotjar
Tools      HubSpot, Klaviyo, Semrush, Ahrefs, Canva, WordPress
```

Add certifications such as Google Ads or HubSpot if you have them.

## Juniors

Run something of your own: a blog, a small shop, a social account, ads for a friend's
business. Real numbers from a small project beat a list of courses.

## Alternatives

[Marketing](/templates/marketing-resume-template/) is a brand-led design.
[Impact](/templates/achievement-resume-template/) puts even more weight on results.
""",
        [
            ("What should a digital marketing resume include?",
             "The channels you have run, budgets, measurable results such as traffic, leads, cost per acquisition or revenue, your tools and any certifications."),
            ("How do I get digital marketing experience?",
             "Run your own project -- a blog, a shop, a social account or ads for a small business -- and report the real numbers."),
            ("Should I list certifications?",
             "Yes, briefly. Google Ads, GA4, HubSpot and Meta certifications are common and recognised."),
        ],
    ),

    # ------------------------------------------------------------------ classic-blue
    _page(
        "classic-blue", "traditional-resume-template", PRO,
        "Traditional Resume Template, Free Blue Classic CV | ResumeElite",
        "The Classic Blue traditional resume template",
        "A free traditional resume template with a blue accent band: familiar, dependable and easy to read. For banking, insurance, administration and public sector.",
        """
A traditional resume structure with a single blue accent band. Familiar, dependable
and easy to read, it suits banks, insurance companies, public administration and any
employer that prefers a conventional application.
""",
        [
            ("Best for", "Banking, insurance, administration, public sector"),
            ("Structure", "Blue accent band, single column"),
            ("Length", "One to two pages"),
            ("ATS", "Single column, standard headings"),
        ],
        ["classic", "corporate", "minimal-formal"],
        """
## Why traditional still matters

Many employers -- banks, insurers, councils, ministries, schools and hospitals -- read
resumes the same way they have for decades. They want a recognisable order and no
surprises. A traditional layout respects that, and the single blue band adds just
enough colour to look current.

## The traditional order

1. Personal details
2. Profile
3. Work experience, newest first
4. Education and training
5. Skills, languages, IT skills
6. References available on request (optional)

Keep that order unless the advert asks for something different.

## Writing for conservative employers

- **Precise job titles and dates.** Month and year for every role.
- **Formal language.** No slang, no first-person jokes.
- **Qualifications in full.** Name the degree, institution and year; list professional
  qualifications separately.

## Alternatives

[Classic](/templates/classic-resume-template/) is the same idea without the colour band.
[Finance](/templates/finance-resume-template/) is tailored to banking.
""",
        [
            ("What is a traditional resume?",
             "A conventional, reverse-chronological resume with personal details, profile, experience, education and skills in the usual order, with minimal decoration."),
            ("Is a traditional resume outdated?",
             "No. Many banks, insurers and public employers still prefer it. A single accent colour keeps it looking current."),
            ("Should I write 'references available on request'?",
             "It is optional and increasingly omitted. Include it only if it is customary in your country or sector."),
        ],
    ),

    # ------------------------------------------------------------------ minimal-formal
    _page(
        "minimal-formal", "formal-resume-template", ATS,
        "Formal Resume Template, Free and ATS-Friendly | ResumeElite",
        "The Minimal Formal resume template",
        "A free formal resume template: minimal layout with an optional photo and a tightly ruled section grid. For formal applications, embassies and institutions.",
        """
A formal, minimal layout with an optional photo and a tightly ruled section grid. It
is designed for formal applications -- government, embassies, international
organisations, universities and large institutions -- where order and precision
matter.
""",
        [
            ("Best for", "Government, embassies, NGOs, universities, institutions"),
            ("Structure", "Ruled section grid, optional photo"),
            ("Length", "One to two pages"),
            ("ATS", "Real text with standard headings"),
        ],
        ["classic-blue", "europass", "traditional-serif"],
        """
## What formal applications need

Completeness and precision. Formal employers check that every required item is there:
full dates, exact titles, qualifications with institutions, language levels, and
sometimes nationality or date of birth where local rules require it.

## How to fill it in

- **Personal details** -- full name, address, phone, email. Add date of birth,
  nationality or a photo only if the advert or local custom asks for it.
- **Experience** -- month and year for start and end, title, employer, city, and
  concrete duties and results.
- **Education** -- degree, institution, city, years, and final grade if requested.
- **Languages** -- with CEFR levels (A1-C2) for international applications.
- **Computer skills** -- named software, not "good computer skills".

## International organisations

Many international and EU bodies have their own formats. If they ask for a specific
form, use it. If they accept any CV, this template or
[Europass](/templates/europass-cv-template/) both work well.

## Alternatives

[Europass](/templates/europass-cv-template/) for EU applications.
[Traditional Serif](/templates/phd-cv-template/) for academic institutions.
""",
        [
            ("What is a formal resume?",
             "A conservative, complete resume with precise dates, exact titles, qualifications and language levels, laid out in a clear, ruled structure."),
            ("Should a formal resume include a photo?",
             "Only if the advert or local custom requires it. The template works with or without one."),
            ("How do I list language levels?",
             "Use the CEFR scale: A1 and A2 basic, B1 and B2 independent, C1 and C2 proficient."),
        ],
    ),

    # ------------------------------------------------------------------ traditional-serif
    _page(
        "traditional-serif", "phd-cv-template", ACADEMIC,
        "PhD CV Template, Free Academic Serif CV | ResumeElite",
        "The Traditional Serif PhD CV template",
        "A free PhD CV template in book-style serif typography for PhD applications, doctoral candidates and postdocs. Sections for research, publications and teaching.",
        """
Book-style serif typography, conventional headings and clean ruled sections. Traditional
Serif reads like a well-set academic book, and it is a strong CV for PhD applications,
doctoral candidates and early postdoctoral researchers.
""",
        [
            ("Best for", "PhD applications, doctoral candidates, postdocs"),
            ("Structure", "Single column, serif type, academic sections"),
            ("Length", "Two pages, growing with publications"),
            ("ATS", "Single column, reads cleanly"),
        ],
        ["academic-cv", "latex-style", "harvard-style"],
        """
## Applying for a PhD

A PhD committee wants to know whether you can do research. Your CV should show
research experience, academic performance, relevant skills and the people who can
vouch for you.

## Sections for a PhD CV

1. **Education** -- degrees with institution, years, grade, and thesis title and
   supervisor.
2. **Research experience** -- research assistant roles, lab work, theses, with the
   question, the methods and the outcome.
3. **Publications and presentations** -- in a consistent citation style. Posters and
   conference talks count. Mark "submitted" or "in preparation" honestly.
4. **Awards and funding** -- scholarships, prizes, grants.
5. **Teaching** -- tutoring, demonstrating, teaching assistant work.
6. **Skills** -- methods, lab techniques, statistics, programming, languages.
7. **References** -- usually two or three academics, with full contact details.

## For doctoral candidates and postdocs

As your publication list grows, move publications higher and keep the education
section short. A postdoc CV usually leads with education, then research positions,
then publications.

## Alternatives

[Academic CV](/templates/academic-cv-template/) uses hanging-indent entries for long
publication lists. [LaTeX Style](/templates/latex-resume-template/) gives the classic
LaTeX look without writing code.
""",
        [
            ("What should a PhD application CV include?",
             "Education with thesis titles and supervisors, research experience, publications and presentations, awards and funding, teaching, skills and academic references."),
            ("How long should a PhD CV be?",
             "Usually two pages for applicants. It grows with publications and positions; length is not a problem in academia if every entry is relevant."),
            ("Should I include papers in preparation?",
             "Yes, if they are genuine, labelled clearly as 'in preparation' or 'submitted'."),
        ],
    ),

    # ------------------------------------------------------------------ modern-right
    _page(
        "modern-right", "receptionist-resume-template", PRO,
        "Receptionist Resume Template, Free | ResumeElite",
        "The Modern Right receptionist resume template",
        "A free receptionist resume template with a right-hand sidebar for contact, languages and software, and a wide main column. For front desk and office roles.",
        """
A wide main column for your experience and a dark right-hand sidebar with icon
contact rows, languages and software. Modern Right is clear and well organised, which
makes it a good receptionist and front-desk resume.
""",
        [
            ("Best for", "Receptionists, front desk, office and medical reception"),
            ("Structure", "Wide main column, right sidebar"),
            ("Length", "One page"),
            ("ATS", "Real text; main column read first"),
        ],
        ["admin-assistant", "customer-service", "classic"],
        """
## What employers look for in a receptionist

Reliability, communication and organisation. The person on the front desk is the
first impression of the business, so the employer wants evidence that you are calm,
friendly, organised and good with systems.

## Writing your experience

Use numbers to show volume and accuracy:

> Greeted 80-120 visitors a day and managed sign-in and security passes.
>
> Handled a 6-line switchboard and routed 150+ calls daily.
>
> Managed room bookings for 12 meeting rooms with no double-bookings in 18 months.

## The sidebar

- **Contact** -- phone, email, city.
- **Languages** -- with level. Very valuable on a front desk.
- **Software** -- Microsoft 365, booking systems, phone systems, CRM or practice
  management systems for medical and dental reception.
- **Key skills** -- scheduling, data entry, cash handling, first aid.

## Medical and hotel reception

For medical reception, mention patient booking systems, confidentiality and insurance
or billing. For hotel reception, use [Hospitality](/templates/hospitality-resume-template/).

## Alternatives

[Administrative Assistant](/templates/administrative-assistant-resume-template/) for
office support roles. [Customer Service](/templates/customer-service-resume-template/)
for contact centres.
""",
        [
            ("What should a receptionist resume include?",
             "Front-desk experience with visitor and call volumes, scheduling and booking systems, software, languages and customer-service skills."),
            ("How do I write a receptionist resume with no experience?",
             "Use retail, hospitality, call-centre or volunteer roles that involved greeting people, handling phones or managing bookings, and list your software skills."),
            ("Should languages go on a receptionist resume?",
             "Yes. Languages are often a deciding factor for front-desk roles."),
        ],
    ),

    # ------------------------------------------------------------------ clean-sidebar
    _page(
        "clean-sidebar", "human-resources-resume-template", PRO,
        "HR Resume Template, Free Human Resources CV | ResumeElite",
        "The Clean Sidebar HR resume template",
        "A free human resources resume template with a quiet grey sidebar, large name block and roomy main column. For HR generalists, recruiters and HR managers.",
        """
A quiet grey right sidebar, a large name block and a roomy main column. Clean Sidebar
is calm and well organised, which makes it a natural fit for human resources roles:
HR assistants, generalists, recruiters, payroll and HR managers.
""",
        [
            ("Best for", "HR assistants, generalists, recruiters, HR managers"),
            ("Structure", "Large name block, main column, grey sidebar"),
            ("Length", "One to two pages"),
            ("ATS", "Real text; main column read first"),
        ],
        ["professional", "modern-right", "classic"],
        """
## What HR managers look for

HR people read resumes all day, so they notice quickly whether yours is clear and
honest. They look for the HR areas you have covered, the size of the workforce you
supported, the systems you used and evidence of results.

## Writing HR results

> Recruited 65 hires in 12 months for a 400-person logistics company; time-to-hire
> down from 41 to 26 days.
>
> Rolled out a new HRIS for 900 employees across 5 sites, on schedule.
>
> Reduced first-year turnover from 34% to 21% with a structured onboarding programme.

## Sections for an HR resume

- **HR areas** -- recruitment, onboarding, employee relations, payroll, compensation
  and benefits, learning and development, compliance.
- **Systems** -- Workday, SAP SuccessFactors, BambooHR, Personio, ATS platforms,
  Excel.
- **Qualifications** -- CIPD, SHRM-CP/SCP, PHR, or local equivalents.
- **Employment law** -- the countries or jurisdictions you know.

## Recruiters

Show volume, quality and speed: roles filled, time-to-hire, offer acceptance rate,
hiring-manager satisfaction.

## Alternatives

[Professional](/templates/professional-resume-template/) for a more visual timeline.
[Modern Right](/templates/receptionist-resume-template/) uses a darker sidebar.
""",
        [
            ("What should an HR resume include?",
             "The HR areas you have covered, workforce size, HR systems, measurable results such as time-to-hire or turnover, qualifications such as CIPD or SHRM, and employment-law knowledge."),
            ("How do I get into HR with no experience?",
             "Highlight administration, recruiting for a society or team, onboarding new colleagues, scheduling and any HR courses or certificates."),
            ("Should recruiters use a different resume?",
             "The same template works; focus on hiring volume, time-to-hire, acceptance rates and the roles you specialise in."),
        ],
    ),
]
