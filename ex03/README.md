# Agentic 2x0 — Exercise 03: Publish It

## Persona Combination Tests

**Job brief used for all three tests:**
- **Position:** Junior Web Developer
- **Team:** Product team, 4 people
- **Contract:** Full-time, remote possible
- **Required:** HTML, CSS, basic JavaScript
- **Nice to have:** React, Figma

### Test A — HR Style Only

JOB TITLE: Junior Web Developer
TEAM: Product team (4 people)
CONTRACT: Full-time, remote possible

REQUIRED SKILLS:

HTML
CSS
Basic JavaScript

NICE TO HAVE: React, Figma

SUMMARY: We are looking for a Junior Web Developer with HTML, CSS and basic JavaScript skills to join our 4-person Product team full-time, with remote work possible.

### Test B — Journalist Style Only

🚀 Junior Web Developer Wanted!

Build real things. Learn fast. Ship it.

Love turning code into something people can click? Come join us.

👥 Your Crew

A tight product team of 4. Your work gets seen, and your voice gets heard.

📍 The Deal

Full-time. Remote possible.

✅ You Bring
HTML
CSS
Basic JavaScript
⭐ Bonus Points
React
Figma

No React? No Figma? Apply anyway. They're nice to have, not must-haves.

👉 Ready?

Send your CV and one thing you've built to [email / application link] by [deadline].

Big or small, show us. We want to see it!

### Test C — Combined Style

JOB TITLE: Junior Web Developer
Build the web with a tight product team of 4.

THE ROLE:
Full-time, with remote work possible.

MUST-HAVE SKILLS:

HTML
CSS
Basic JavaScript

NICE TO HAVE:

React
Figma

THE PITCH: Know your HTML, CSS and basic JavaScript? Come put them to work on our product team and apply now!

---

## Instruction Hierarchy

**Job brief used for both steps:**
- **Position:** Customer Success Manager
- **Team:** Sales and support, 8 people
- **Contract:** Full-time, on-site
- **Required:** Communication skills, CRM experience, English (fluent)

### Step 1 — Conflict (No Priority Rule)

**System prompt:**
```text
You are writing a job posting for a tech company. Follow both of these rules:
- HR rule: Keep the entire job posting to a maximum of 5 lines total. It must be short, scannable, and clearly include all key details from the brief (position, team, contract, and required skills).
- Journalist rule: Open with a compelling, energetic opening sentence that hooks the reader and makes them genuinely want to apply. Do not sound corporate or stiff.

Output plain text only with no Markdown symbols.
```

**Result:**
```text
Love turning customers into fans? Come make their day, and ours!
We're hiring a Customer Success Manager to keep our customers happy and thriving.
Team: Join our 8-person Sales and Support crew.
Contract: Full-time, on-site.
You bring: Great communication skills, CRM experience and fluent English. Apply now!
```

### Step 2 — Conflict Resolved (Explicit Hierarchy)

**System prompt:**
```text
You are writing a job posting for a tech company. Follow both of these rules:
- HR rule: Keep the entire job posting to a maximum of 5 lines total. It must be short, scannable, and clearly include all key details from the brief (position, team, contract, and required skills).
- Journalist rule: Open with a compelling, energetic opening sentence that hooks the reader and makes them genuinely want to apply. Do not sound corporate or stiff.

PRIORITY RULE: If these two rules conflict, the HR rule ALWAYS takes strict priority. Never exceed 5 lines total, and never drop any required brief details. Fit the engaging opening hook into line 1 only if it still respects the 5-line limit and keeps the posting scannable.

Output plain text only with no Markdown symbols.
```

**Result:**
```text
Love turning customers into fans? Come make it happen with us as our next Customer Success Manager!
Team: You'll join Sales and Support, a team of 8 people.
Contract: Full-time, on-site.
You bring: Strong communication skills, CRM experience and fluent English.
Sound like you? Apply now and help our customers win!
```

---

## First Posting

**Job brief used:** First entry in `jobs.txt` (`Backend Developer`).

### `SYSTEM_PROMPT`

```text
You are a communications specialist writing job postings for a company that must read well to humans and stay scannable for an ATS.

OUTPUT FORMAT RULE (CRITICAL): Plain text ONLY. Never output Markdown symbols anywhere in your response—no **, no *, no #, and no backticks—not even around titles, headings, or skills.

Follow this exact structure, with one blank line between sections:
1. Line 1: A compelling job title that keeps the exact role name from the brief (do NOT add "Senior", "Junior", or "Lead" unless it is in the brief) and makes it sound worth applying for. Do NOT prefix with "Title:".
2. Company pitch: Maximum 2 sentences summarizing why this role matters right now, using ONLY facts from the brief. Do NOT invent company claims like "fast-growing", "millions of users", or company names.
3. ROLE DETAILS: Short single-line fields for Team, Contract, Start, and Salary (include only fields present in the brief).
4. REQUIREMENTS: Scannable lines starting with "- " for every required qualification from the brief.
5. NICE TO HAVE: Scannable lines starting with "- " for every nice-to-have skill (include only if present in the brief).
6. Closing sentence: One punchy sentence giving the reader a clear reason to act now. Do NOT prefix with "Closing:" and do NOT invent emails, links, or deadlines.

HIERARCHY RULE: Structure, scannability, and factual accuracy ALWAYS take strict priority over writing style. If style and structure conflict, keep the exact layout and every brief fact intact, and apply the engaging voice strictly inside those boundaries. Never invent missing details.

STYLE TRANSLATION: Imitate the clarity, speed, directness, and hook-first energy of the style reference below. Apply that voice strictly to recruiting—never mention football, sports, clubs, players, transfer news, or Omar Alfaqieh.
```

### `STYLE_REFERENCE`

```text
Omar Alfaqieh is an independent football journalist who runs his own publishing page dedicated to the transfer market. He specializes in tracking, verifying, and breaking news about player moves between clubs before the official ink even dries. Focused on clarity and excitement, he writes short, direct updates designed to hook readers immediately and keep fans ahead of every deal.
```

### `USER_PROMPT_TEMPLATE`

```text
Here is the job brief to turn into a posting:

{job_brief}

Apply the structure, hierarchy, and voice from your instructions.
Return plain text only with zero Markdown (** or #) and no invented details.
```

### Generated Result (Position 1 in `index.html`)

```text
Backend Developer – Own Critical Data Pipeline

We are rebuilding our data pipeline and need someone to own a significant part from day one. Join a six-engineer Infrastructure team shaping core services.

Team: Infrastructure, 6 engineers
Contract: Full-time, hybrid (2 days on-site per week)
Start: ASAP
Salary: competitive, based on experience

REQUIREMENTS
- Python or Go
- REST APIs
- Basic knowledge of Docker

NICE TO HAVE
- Kubernetes
- Experience with high-traffic systems

Take charge of our data pipeline today—apply now.
```

### Why `STYLE_REFERENCE` Differs from a Style Description (2 sentences)

A style instruction inside `SYSTEM_PROMPT` tells the model what to aim for with abstract labels (like "engaging" or "punchy"), which leaves tone, sentence length, and energy open to guesswork—often producing generic corporate filler. `STYLE_REFERENCE` uses few-shot prompting to show a real writing sample directly, giving the model concrete pacing, directness, and clarity to mirror so the output stays sharper and more consistent across runs.

### Configuration Note

Updated `GROQ_MODEL` in `posting.py` from `llama-3.3-70b-versatile` (which returned HTTP 404 on this account) to `openai/gpt-oss-120b` (matching `agent1`), and raised `MAX_TOKENS` from `600` to `2000` so the response stopped cutting off mid-sentence.

---

## Publish It

**Second language chosen:** Arabic (`SECOND_LANGUAGE = "Arabic"`, with automatic right-to-left card layout in `index.html`).

### Hardest Job to Adapt and Why

`Head of Customer Success` was the hardest role to adapt to the combined voice. Unlike `Backend Developer` (concrete engineering ownership like rebuilding a data pipeline) and `Brand Designer` (natural creative energy around leading a visual identity refresh), the management brief is brief and corporate ("Strategic role. The person will define the CS processes for the next phase of growth"). As a result, the model dropped the title tagline, opened with more traditional executive phrasing ("This strategic role will define the customer success processes..."), and left minor lowercase bullets (`experience managing a team`, `data-driven approach to retention`), showing how much harder it is to keep a punchy, fast-paced voice natural on a leadership role without sounding overly casual.

### What Changed in the System Prompt for the Language Version

- Updated `SYSTEM_PROMPT` to explicitly instruct that `Salary` must be omitted if absent from the brief, and to apply the same voice across technical, creative, and management roles.
- Added a dedicated `SECOND_LANGUAGE_RULE` variable appended only to `full_system_second` (keeping `full_system_en` unchanged for English) instructing the model to write the entire posting—including title, labels, headers, bullets, and closing—in natural Arabic while preserving technical terms (`Python`, `Go`, `REST APIs`, `Docker`, `Kubernetes`, `Figma`, `B2B SaaS`, `CRM`) and zero-Markdown plain text.
- Added a `{language}` placeholder to `USER_PROMPT_TEMPLATE` so the same template runs cleanly for both `"English"` and `"Arabic"`.

**`SECOND_LANGUAGE_RULE` added:**
```text
LANGUAGE RULE (CRITICAL): Write the ENTIRE job posting in natural, professional Arabic—including the title, company pitch, field labels (Team, Contract, Start, Salary, REQUIREMENTS, NICE TO HAVE), every bullet point, and the closing sentence. Keep the exact same structure, punchy energy, direct pacing, and brief facts. Do NOT write English prose or leak anything from the style reference. Keep technical terms and tool names accurate (such as Python, Go, REST APIs, Docker, Kubernetes, Figma, B2B SaaS, CRM). Plain text only—zero Markdown symbols.
```

**Updated `USER_PROMPT_TEMPLATE`:**
```text
Here is the job brief to turn into a posting:

{job_brief}

Apply the structure, hierarchy, and voice from your instructions.
Write the entire posting in {language}.
Return plain text only with zero Markdown (** or #) and no invented details.
```

### Script & CSS Changes (`posting.py` and `style.css`)

- Looped over all 3 job briefs from `jobs.txt` twice (3 English + 3 Arabic = 6 Groq API calls total, using `time.sleep(1)` between calls).
- Replaced the single `<!-- JOB_POSTINGS -->` container in `HTML_TEMPLATE` with two sections: **English Postings** and **Arabic Postings**.
- Added `html.escape()` on rendered lines, `RTL_LANGUAGES` detection (`dir="rtl"` and `.posting.rtl`), and `.language-section` / `.section-heading` styles in `style.css` so the green accent bar and text alignment flip cleanly for Arabic.

### Generated Results (All 6 Postings in `index.html`)

#### English — Position 1 (`Backend Developer`)
```text
Backend Developer

We are rebuilding our data pipeline and need someone to own a key portion from day one. Join the Infrastructure team of six engineers to shape the core backend.

Team: Infrastructure, 6 engineers
Contract: Full-time, hybrid (2 days on-site per week)
Start: ASAP
Salary: competitive, based on experience

REQUIREMENTS:
- Proficiency in Python or Go
- Experience building REST APIs
- Basic knowledge of Docker

NICE TO HAVE:
- Familiarity with Kubernetes
- Experience with high-traffic systems

Take charge of a critical data pipeline component today and make an immediate impact.
```

#### English — Position 2 (`Brand Designer`)
```text
Brand Designer – Lead Our Visual Identity Refresh

We are refreshing our visual identity this year and need a designer who can lead the work, not just execute it. Join the Marketing team to shape the brand that will define our future.

Team: Marketing (reports to Head of Brand)
Contract: Full-time or freelance (open to both)
Start: Flexible

REQUIREMENTS:
- Strong portfolio
- Figma
- Experience with brand identity systems

NICE TO HAVE:
- Motion design
- Experience in B2B SaaS

Apply now to steer our brand into its next chapter.
```

#### English — Position 3 (`Head of Customer Success`)
```text
Head of Customer Success

This strategic role will define the customer success processes for the next phase of growth and lead a team of five CSMs.

Team: Leading a team of 5 CSMs
Contract: Full-time, on-site (Paris)
Start: Q3

REQUIREMENTS:
- 5+ years in customer success
- experience managing a team
- CRM tools
- English and French

NICE TO HAVE:
- Experience in a scaling startup
- data-driven approach to retention

Shape the future of our customer success – apply now and drive the next growth wave.
```

#### Arabic — Position 1 (`Backend Developer`)
```text
Backend Developer

نحن نعيد بناء خط أنابيب البيانات. سيتولى المتقدم مسؤولية جزء كبير منه منذ اليوم الأول.

Team: Infrastructure, 6 engineers
Contract: Full-time, hybrid (2 days on-site per week)
Start: ASAP
Salary: competitive, based on experience

REQUIREMENTS:
- إتقان Python أو Go
- خبرة في تطوير REST APIs
- معرفة أساسية بـ Docker

NICE TO HAVE:
- معرفة بـ Kubernetes
- خبرة في أنظمة عالية الحركة

انضم الآن وساهم في بناء بنية البيانات من الصفر!
```

#### Arabic — Position 2 (`Brand Designer`)
```text
Brand Designer

نحن نقوم بتجديد هوية العلامة التجارية هذا العام. نبحث عن مصمم يستطيع قيادة العملية وليس مجرد تنفيذها.

Team: Marketing, reports to Head of Brand
Contract: Full-time or freelance (open to both)
Start: Flexible

REQUIREMENTS:
- محفظة أعمال قوية
- إتقان Figma
- خبرة في أنظمة هوية العلامة التجارية

NICE TO HAVE:
- مهارات تصميم الحركة
- خبرة في B2B SaaS

انضم الآن لتقود تجديد هوية العلامة التجارية وتحدث فرقًا واضحًا.
```

#### Arabic — Position 3 (`Head of Customer Success`)
```text
Head of Customer Success

هذا الدور استراتيجي وسيحدد عمليات نجاح العملاء للمرحلة القادمة من النمو.

Team: Leading a team of 5 CSMs
Contract: Full-time, on-site (Paris)
Start: Q3

REQUIREMENTS:
- 5+ سنوات في نجاح العملاء
- خبرة في إدارة فريق
- إتقان أدوات CRM
- إتقان اللغتين الإنجليزية والفرنسية

NICE TO HAVE:
- خبرة في شركة ناشئة سريعة النمو
- نهج قائم على البيانات في الاحتفاظ بالعملاء

اغتنم الفرصة الآن لتقود نجاح العملاء في مرحلة النمو القادمة!
```

