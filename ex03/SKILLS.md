# SKILLS.md — Communications
<!--
    This is your Communications SKILLS.md.
    Do not overwrite your journalist or HR files.
    You now have 3 SKILLS.md files and will need all of them.

    Fill in each section as you complete the exercises.
    Raw data (test results, prompts pasted) goes in README.md.
    This file is for your insights, decisions, and reflections only.
-->

## Persona Combination
<!--
    Fill this in after Exercise 00.
    The 3 test results go in README.md — not here.
-->

**What worked, what conflicted, how Test C compares (3 sentences):**
What worked was keeping the clean, uppercase labeled-field layout in plain text with zero invented placeholders while bringing in small touches of energy like "tight product team of 4" and a closing question hook. What conflicted was the journalist persona's playful, punchy style—short rhythmic lines, creative headings, emojis, and encouraging copy—clashing with the HR prompt's strict, stripped-down structure, which forced most of that warmth and personality to be cut. Compared to the other two, Test C is much more ATS-friendly and disciplined than Test B and slightly livelier than Test A, though it still reads mostly like a formal listing with light marketing polish rather than an even blend of both voices.

**Which instruction the AI prioritized in Test C (1 sentence):**
The AI clearly prioritized the HR structure constraints over the journalist writing style, preserving rigid uppercase labels, concise plain-text formatting, and strict adherence to the brief while compressing the journalist voice into a one-line tagline and a brief closing hook.

---

## Instruction Hierarchy
<!--
    Fill this in after Exercise 01.
    The prompts and results go in README.md — not here.
-->

**What changed and why hierarchy matters (2 sentences):**
Without a priority rule, Step 1 spent line 1 purely on the hook, pushed the job title to line 2, and crowded "Apply now!" onto the end of the required-skills line, whereas Step 2 merged the hook and title into line 1, isolated the skills line cleanly, and gave the call to action its own fifth line. Making the hierarchy explicit matters because it stops the model from guessing which rule to compromise when constraints compete, guaranteeing predictable, scannable output across repeated runs.

**Which instruction takes priority in a job posting, and why (1 sentence):**
Structure and HR accuracy constraints should generally take priority over writing style in a job posting, because a posting that drops key details or loses scannability hurts ATS parsing and candidate clarity, while engaging style can still live cleanly inside a strict layout.

---

## Chosen Format
<!--
    Finalized system prompt from Exercise 01, kept here for Exercise 02.
-->

```text
You are writing a job posting for a tech company. Follow both of these rules:
- HR rule: Keep the entire job posting to a maximum of 5 lines total. It must be short, scannable, and clearly include all key details from the brief (position, team, contract, and required skills).
- Journalist rule: Open with a compelling, energetic opening sentence that hooks the reader and makes them genuinely want to apply. Do not sound corporate or stiff.

PRIORITY RULE: If these two rules conflict, the HR rule ALWAYS takes strict priority. Never exceed 5 lines total, and never drop any required brief details. Fit the engaging opening hook into line 1 only if it still respects the 5-line limit and keeps the posting scannable.

Output plain text only with no Markdown symbols.
```

---

## First Posting
<!--
    Fill this in after Exercise 02.
    The system prompt and style reference go in README.md — not here.
-->

**Why I chose that specific excerpt as style reference (1 sentence):**
I chose the `## Bio` excerpt from my journalist `SKILLS.md` because it captures my fast, direct, hook-first newsroom voice in third person—so the model can imitate the pacing and clarity without signing the job posting with my name or copying a specific football story.

**How the style reference changed the output (2 sentences):**
Compared to my earlier run using only generic style descriptions (like "makes the role sound worth applying for"), adding a concrete excerpt gave the model a real rhythm to imitate—producing a tight, punchy title ("Backend Developer – Own Critical Data Pipeline"), a crisp two-sentence pitch, and a direct closing line ("Take charge of our data pipeline today—apply now.") instead of padded corporate clichés. Paired with the explicit hierarchy, plain-text, and anti-hallucination rules, it kept the fast, no-filler energy of the journalist bio without leaking any football terms, raw `**` Markdown markers, or invented claims like "fast-growing" or "Senior."

---

## Publish It
<!--
    Fill this in after Exercise 03.
    Which job was hardest and what changed for the language version go in README.md.
-->

**What surprised me about how the AI handled the language change (2 sentences):**
What surprised me most is that even though `SECOND_LANGUAGE_RULE` explicitly told the model to write the entire posting—including titles, field labels, and section headers—in Arabic, it only translated the pitch, bullet points, and closing sentence while leaving the job titles, `Team:`/`Contract:`/`Start:`/`Salary:` lines, and `REQUIREMENTS:`/`NICE TO HAVE:` headers in English (which also flipped their colons to the left under RTL alignment). The overall structure, zero-Markdown rule, and punchy direct tone held well across all six postings, though the Arabic Backend Developer closing slightly drifted from the brief by saying "من الصفر" ("from scratch") instead of rebuilding an existing data pipeline.

**3 tips for consistent content across different inputs:**
1. **Lock down formatting and negative rules before layering on style:** Explicitly forbid Markdown symbols (`**`, `#`), invented claims, and empty optional fields (like omitting `Salary` when absent), and specify exact capitalization/title patterns—otherwise different inputs drift easily (as seen when only `Brand Designer` kept a title tagline and `Head of Customer Success` produced lowercase bullets).
2. **Pair one concrete style sample with a clear priority hierarchy:** Using a real excerpt in `STYLE_REFERENCE` plus a strict rule that structure and accuracy outrank voice keeps technical, creative, and management roles sounding like the same company without leaking source-domain words or breaking ATS scannability.
3. **Treat a second language as localization, not a single sentence swap:** Never assume "translate everything" is enough—provide the exact translated field labels directly in your prompt, account for layout differences like RTL punctuation flipping in CSS, and verify that key facts don't drift in meaning (such as "rebuilding" shifting to "from scratch").

