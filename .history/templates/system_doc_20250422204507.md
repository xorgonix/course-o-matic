# System Build Specification for Course-o-Matic

This document outlines the complete system build specification for the **Course-o-Matic** project. Use this spec with GitHub Copilot in VSCode to scaffold, populate, and refine the project.

---

## 1. Project Overview

`Course-o-Matic` is a CLI-based Python tool to automate the enrichment of an AI prompting course. It:

- Parses a YAML/Markdown source (`course.md` / `course.yaml`).
- Generates Mermaid diagrams via the OpenAI API.
- Captures screenshots of prompt interactions using Playwright.
- Tracks enrichment status and author notes in metadata.
- Outputs an enriched YAML and optionally rendered Markdown.

Phase 1 focuses on a proof-of-concept: directory scaffolding, basic logging, prompt templating with Jinja2, and minimal enrichment steps.

---

## 2. Directory Structure

```text
C:/dev/course-o-matic
├── data/
│   ├── course.yaml          # Source content structure in YAML
│   ├── enriched_course.yaml # Output enriched content
│   └── course.md            # Fallback markdown source for manual editing
├── diagrams/                # Auto-generated Mermaid files (.mmd)
├── screenshots/             # Auto-captured prompt screenshots
├── templates/               # Jinja2 templates
│   ├── lesson.jinja
│   ├── subpart.jinja
│   ├── section.jinja
│   └── diagram_prompt.jinja
├── logs/
│   └── automation.log       # Minimal logging file
├── scripts/                 # Core Python scripts
│   ├── main.py              # CLI entry point
│   ├── config.py            # Configuration constants and paths
│   ├── utils.py             # Logging & templating helpers
│   ├── content_loader.py    # YAML load/save
│   └── enrich_content.py    # Enrichment workflow
├── .gitignore               # Git ignore rules
├── requirements.txt         # Python dependencies
└── init_project.sh          # Bash script to scaffold directories & files
```

**Action**: Ensure this layout exists. Use `init_project.sh` to generate if not.

---

## 3. File Specifications

### 3.1 `init_project.sh`
- Creates all directories and blank files.
- Usage:
  ```bash
  chmod +x init_project.sh
  ./init_project.sh
  ```

### 3.2 `.gitignore`
- Excludes Python caches, logs/, diagrams/, screenshots/, `.env`, virtual environments, IDE configs, etc.

### 3.3 `requirements.txt`
- Minimum contents:
  ```text
  PyYAML
  openai
  playwright
  jinja2
  ```

### 3.4 `data/course.yaml`
- Defines `course:` root, `lessons:`, each with `id`, `title`, `overview`, `metadata`, `subparts[]`, and nested `sections[]`.
- Metadata fields: `enriched: false`, `reviewed: false`, `notes: "..."`.

### 3.5 `data/enriched_course.yaml`
- Same structure as `course.yaml` with enrichment flags set to true and generated diagram code, screenshots, and notes preserved.

### 3.6 `templates/lesson.jinja`
```jinja
# Lesson {{ lesson.id }}: {{ lesson.title }}

## Overview
{{ lesson.overview }}

{% for subpart in lesson.subparts %}
{{ subpart.rendered_content }}
{% endfor %}
```

### 3.7 `templates/subpart.jinja`
```jinja
### {{ subpart.id }} {{ subpart.title }}

{% for section in subpart.sections %}
{{ section.rendered_content }}
{% endfor %}
```

### 3.8 `templates/section.jinja`
```jinja
#### {{ section.id }} {{ section.title }}

{{ section.content }}

{% if section.examples %}
**Examples:**
{% for ex in section.examples %}
- **Basic:** {{ ex.basic }}
- **Advanced:** {{ ex.advanced }}
{% endfor %}
{% endif %}

{% if section.bullet_points %}
**Key Points:**
{% for p in section.bullet_points %}
- {{ p }}
{% endfor %}
{% endif %}

{% if section.diagram.mermaid_code %}
**Diagram:**
```mermaid
{{ section.diagram.mermaid_code }}
```
{% endif %}

{% if section.screenshots %}
**Screenshots:**
{% for shot in section.screenshots %}
![Screenshot]({{ shot.file_path }})
{% endfor %}
{% endif %}

{% if section.metadata.notes %}
**Notes:** {{ section.metadata.notes }}
{% endif %}
```

### 3.9 `templates/diagram_prompt.jinja`
```jinja
Create a Mermaid diagram clearly illustrating "{{ title }}".

Explanation:
{{ content }}
```

### 3.10 `scripts/config.py`
- Contains constants for paths and reads `OPENAI_API_KEY` from environment.

### 3.11 `scripts/utils.py`
- Sets up basic logging to `logs/automation.log`.
- Defines `render_template(template_name, context) -> str`.
- `log_info()` and `log_error()` wrappers.

### 3.12 `scripts/content_loader.py`
- Functions: `load_course_structure(path) -> dict` and `save_course_structure(data, path)` using PyYAML.

### 3.13 `scripts/enrich_content.py`
- Implements `enrich()`:
  1. Loads YAML.
  2. Iterates lessons → subparts → sections.
  3. Marks metadata.enriched = true.
  4. (Stubs) Insert diagram/screenshots generation.
  5. Saves enriched YAML.

### 3.14 `scripts/main.py`
- CLI entry point:
  ```bash
  python main.py <command>
  ```
- Supports `enrich` command.
- Catches and logs errors.

---

## 4. VSCode + Copilot Setup

1. **Open** `C:/dev/course-o-matic` in VSCode.
2. Ensure the **Python** extension is installed.
3. Install Playwright browsers:
   ```bash
   pip install -r requirements.txt
   playwright install
   ```
4. Enable GitHub Copilot in VSCode settings.
5. In each file stub, trigger Copilot suggestions to flesh out:
   - API calls (OpenAI) in `enrich_content.py`.
   - Playwright screenshot code.
   - Jinja rendering in `utils.py`.

Use Copilot to auto-complete loops, error handling, and any repetitive boilerplate.

---

## 5. Next Steps

1. **Populate** Jinja templates with real content logic.
2. **Implement** diagram generation using OpenAI in `enrich_content.py`.
3. **Add** basic Playwright screenshot capture.
4. **Test** CLI: `python scripts/main.py enrich`.
5. **Iterate**: refine prompts, add error handling, and update metadata notes as you review.

Keep this spec open as you code—update it as the system evolves.

---

*End of Build Specification*

