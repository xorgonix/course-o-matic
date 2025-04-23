import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv(Path(__file__).parent.parent / ".env")

# Project root directory
PROJECT_ROOT = Path(__file__).parent.parent

# Data paths
DATA_DIR = PROJECT_ROOT / "data"
SOURCE_YAML = DATA_DIR / "course.yaml"
SOURCE_MD = DATA_DIR / "course.md"
ENRICHED_YAML = DATA_DIR / "enriched_course.yaml"

# Output directories
DIAGRAMS_DIR = PROJECT_ROOT / "diagrams"
SCREENSHOTS_DIR = PROJECT_ROOT / "screenshots"
TEMPLATES_DIR = PROJECT_ROOT / "templates"
LOGS_DIR = PROJECT_ROOT / "logs"

# Template files
LESSON_TEMPLATE = "lesson.jinja"
SUBPART_TEMPLATE = "subpart.jinja"
SECTION_TEMPLATE = "section.jinja"
DIAGRAM_PROMPT_TEMPLATE = "diagram_prompt.jinja"

# Log file
LOG_FILE = LOGS_DIR / "automation.log"

# API keys
DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY")
DEEPSEEK_BASE_URL = "https://api.deepseek.com"

if not DEEPSEEK_API_KEY:
    print("Warning: DEEPSEEK_API_KEY not found in .env file")