# config.py
import os

# Configuration constants
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
COURSE_YAML_PATH = os.path.join("..", "data", "course.yaml")
ENRICHED_YAML_PATH = os.path.join("..", "data", "enriched_course.yaml")
DIAGRAMS_DIR = os.path.join("..", "diagrams")
SCREENSHOTS_DIR = os.path.join("..", "screenshots")
TEMPLATES_DIR = os.path.join("..", "templates")
LOG_FILE = os.path.join("..", "logs", "automation.log")