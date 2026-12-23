"""
posting.py
----------
Agentic 2x0 - Exercise 03: Publish It
Processes all 3 job briefs in jobs.txt in English and a second language,
then injects all 6 postings into index.html under two separate sections.
"""

import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request


# ============================================================
# Configuration
# ============================================================

GROQ_URL    = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL  = "openai/gpt-oss-120b"
TEMPERATURE = 0.5   # Balanced: consistent structure, some creative flexibility
MAX_TOKENS  = 2000  # Plenty of headroom for both English and non-English outputs

SCRIPT_DIR                    = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE              = os.path.join(SCRIPT_DIR, "index.html")
HTML_EN_PLACEHOLDER           = "<!-- ENGLISH_POSTINGS -->"
HTML_SECOND_TITLE_PLACEHOLDER = "<!-- SECOND_LANG_TITLE -->"
HTML_SECOND_PLACEHOLDER       = "<!-- SECOND_LANG_POSTINGS -->"
JOBS_FILE                     = os.path.join(SCRIPT_DIR, "jobs.txt")

RTL_LANGUAGES = {"arabic", "ar", "hebrew", "he", "urdu", "ur", "persian", "farsi", "fa"}

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Postings</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Communications</p>
            <h1 class="publication-name">We're Hiring</h1>
            <p class="publication-tagline">Come build something worth building.</p>
        </div>
    </header>

    <main class="container">
        <section class="language-section">
            <h2 class="section-heading">English Postings</h2>
            <div class="postings-list">
                <!-- ENGLISH_POSTINGS -->
            </div>
        </section>

        <section class="language-section">
            <h2 class="section-heading"><!-- SECOND_LANG_TITLE --></h2>
            <div class="postings-list">
                <!-- SECOND_LANG_POSTINGS -->
            </div>
        </section>
    </main>

    <footer class="site-footer">
        <p>Agentic 2x0 &mdash; Two Minds, One Voice &mdash; Discovery Piscine AI</p>
    </footer>

</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print("  Create '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print("  Add: GROQ_API_KEY=your_key_here")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """Send a system prompt and a user prompt to the AI via Groq."""
    api_key = get_api_key()

    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print("  Sending prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print("  [ERROR] Authentication failed (HTTP 401). Check your API key.")
        elif status == 429:
            print("  [ERROR] Too many requests (HTTP 429). Wait 60 seconds and retry.")
        else:
            print(f"  [ERROR] Unexpected API response (HTTP {status}): {body}")
        sys.exit(1)
    except OSError:
        print("  [ERROR] Could not connect to api.groq.com. Check your connection.")
        sys.exit(1)

    print("  Response received.")
    return content


# ============================================================
# Read job briefs from file
# ============================================================

def load_jobs(filepath: str = JOBS_FILE) -> list:
    """Read job briefs separated by '---' on its own line."""
    if not os.path.exists(filepath):
        print(f"  [ERROR] '{filepath}' not found.")
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    jobs = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            jobs.append(clean)

    if not jobs:
        print(f"  [ERROR] No job briefs found in '{filepath}'.")
        sys.exit(1)

    return jobs


# ============================================================
# Generate index.html
# ============================================================

def build_posting_cards(postings: list, label_prefix: str, is_rtl: bool = False) -> str:
    """Build HTML card blocks for a list of postings."""
    rtl_class = " rtl" if is_rtl else ""
    dir_attr = ' dir="rtl"' if is_rtl else ""
    cards = []

    for i, posting_content in enumerate(postings, start=1):
        lines = posting_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{html.escape(line.strip())}</p>" if line.strip() else "            <br>"
            for line in lines
        )
        cards.append(
            f'        <div class="posting{rtl_class}"{dir_attr}>\n'
            f'            <div class="posting-number">{html.escape(label_prefix)} {i}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )

    return "\n\n".join(cards)


def generate_html(
    en_postings: list,
    second_postings: list,
    second_lang: str,
    is_rtl: bool = False,
    html_file: str = HTML_OUTPUT_FILE,
) -> None:
    """Regenerate index.html with English and second-language sections."""
    en_html     = build_posting_cards(en_postings, "Position", is_rtl=False)
    second_html = build_posting_cards(second_postings, f"{second_lang} - Position", is_rtl=is_rtl)

    page = HTML_TEMPLATE.replace(HTML_EN_PLACEHOLDER, en_html)
    page = page.replace(HTML_SECOND_TITLE_PLACEHOLDER, html.escape(f"{second_lang} Postings"))
    page = page.replace(HTML_SECOND_PLACEHOLDER, second_html)

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(page)

    total = len(en_postings) + len(second_postings)
    print(f"\n  {total} posting(s) ({len(en_postings)} English + {len(second_postings)} {second_lang}) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.\n")


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================

# Change this if you want a different second language (e.g. "French", "Spanish").
SECOND_LANGUAGE = "Arabic"

SYSTEM_PROMPT = """
You are a communications specialist writing job postings for a company that must read well to humans and stay scannable for an ATS.

OUTPUT FORMAT RULE (CRITICAL): Plain text ONLY. Never output Markdown symbols anywhere in your response—no **, no *, no #, and no backticks—not even around titles, headings, or skills.

Follow this exact structure, with one blank line between sections:
1. Line 1: A compelling job title that keeps the exact role name from the brief (do NOT add "Senior", "Junior", or "Lead" unless it is in the brief) and makes it sound worth applying for. Do NOT prefix with "Title:".
2. Company pitch: Maximum 2 sentences summarizing why this role matters right now, using ONLY facts from the brief. Do NOT invent company claims like "fast-growing", "millions of users", or company names.
3. Role details: Short single-line fields for Team, Contract, Start, and Salary (include ONLY fields present in the brief—do NOT add a Salary line if none is given).
4. REQUIREMENTS: Scannable lines starting with "- " for every required qualification from the brief.
5. NICE TO HAVE: Scannable lines starting with "- " for every nice-to-have skill (include only if present in the brief).
6. Closing sentence: One punchy sentence giving the reader a clear reason to act now. Do NOT prefix with "Closing:" and do NOT invent emails, links, or deadlines.

HIERARCHY RULE: Structure, scannability, and factual accuracy ALWAYS take strict priority over writing style. If style and structure conflict, keep the exact layout and every brief fact intact, and apply the engaging voice strictly inside those boundaries. Never invent missing details.

STYLE TRANSLATION: Imitate the clarity, speed, directness, and hook-first energy of the style reference below so every role—technical, creative, or management—sounds like it was written by the same person for the same company. Apply that voice strictly to recruiting—never mention football, sports, clubs, players, transfer news, or Omar Alfaqieh.
"""

STYLE_REFERENCE = """
Omar Alfaqieh is an independent football journalist who runs his own publishing page dedicated to the transfer market. He specializes in tracking, verifying, and breaking news about player moves between clubs before the official ink even dries. Focused on clarity and excitement, he writes short, direct updates designed to hook readers immediately and keep fans ahead of every deal.
"""

SECOND_LANGUAGE_RULE = f"""
LANGUAGE RULE (CRITICAL): Write the ENTIRE job posting in natural, professional {SECOND_LANGUAGE}—including the title, company pitch, field labels (Team, Contract, Start, Salary, REQUIREMENTS, NICE TO HAVE), every bullet point, and the closing sentence. Keep the exact same structure, punchy energy, direct pacing, and brief facts. Do NOT write English prose or leak anything from the style reference. Keep technical terms and tool names accurate (such as Python, Go, REST APIs, Docker, Kubernetes, Figma, B2B SaaS, CRM). Plain text only—zero Markdown symbols.
"""

USER_PROMPT_TEMPLATE = """
Here is the job brief to turn into a posting:

{job_brief}

Apply the structure, hierarchy, and voice from your instructions.
Write the entire posting in {language}.
Return plain text only with zero Markdown (** or #) and no invented details.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    jobs = load_jobs()
    is_rtl = SECOND_LANGUAGE.strip().lower() in RTL_LANGUAGES
    print(f"\n  Found {len(jobs)} job brief(s) in '{JOBS_FILE}'.")
    print(f"  Generating {len(jobs)} English + {len(jobs)} {SECOND_LANGUAGE} posting(s) ({len(jobs) * 2} API calls total).\n")

    full_system_en = (
        SYSTEM_PROMPT.strip()
        + "\n\nStyle reference:\n"
        + STYLE_REFERENCE.strip()
    )
    full_system_second = (
        SYSTEM_PROMPT.strip()
        + "\n\nStyle reference:\n"
        + STYLE_REFERENCE.strip()
        + "\n\n"
        + SECOND_LANGUAGE_RULE.strip()
    )

    en_postings = []
    for i, brief in enumerate(jobs, start=1):
        print(f"  [English] Processing job {i}/{len(jobs)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(job_brief=brief, language="English")
        en_postings.append(call_ai(full_system_en, user_prompt))
        time.sleep(1)

    second_postings = []
    for i, brief in enumerate(jobs, start=1):
        print(f"  [{SECOND_LANGUAGE}] Processing job {i}/{len(jobs)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(job_brief=brief, language=SECOND_LANGUAGE)
        second_postings.append(call_ai(full_system_second, user_prompt))
        if i < len(jobs):
            time.sleep(1)

    generate_html(en_postings, second_postings, SECOND_LANGUAGE, is_rtl=is_rtl)
