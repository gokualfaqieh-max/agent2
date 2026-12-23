# Agentic 2x0 — Exercise 01: Who Goes First?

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

