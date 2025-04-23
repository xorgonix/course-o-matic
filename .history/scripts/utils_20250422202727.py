# utils.py
import logging
from jinja2 import Environment, FileSystemLoader
from config import TEMPLATES_DIR, LOG_FILE

# Setup basic logging
logging.basicConfig(filename=LOG_FILE, level=logging.INFO,
                    format='%(asctime)s %(levelname)s:%(message)s')

def log_info(message):
    print(f"[INFO] {message}")
    logging.info(message)

def log_error(message):
    print(f"[ERROR] {message}")
    logging.error(message)

# Setup Jinja environment
env = Environment(loader=FileSystemLoader(TEMPLATES_DIR))

def render_template(template_name, context):
    template = env.get_template(template_name)
    return template.render(context)