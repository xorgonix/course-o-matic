# utils.py
import logging
import os
from jinja2 import Environment, FileSystemLoader
from config import TEMPLATES_DIR, LOG_FILE, PROJECT_ROOT

# Set up logging
def setup_logging():
    log_dir = os.path.dirname(LOG_FILE)
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
        
    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

# Add console handler to see logs in console as well
def add_console_handler():
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    console_handler.setFormatter(formatter)
    logging.getLogger().addHandler(console_handler)

# Convenience logging functions
def log_info(message):
    logging.info(message)

def log_error(message):
    logging.error(message)

# Initialize Jinja2 environment
def get_jinja_env():
    return Environment(
        loader=FileSystemLoader(TEMPLATES_DIR),
        trim_blocks=True,
        lstrip_blocks=True
    )

# Helper for rendering templates
def render_template(template_name, context):
    env = get_jinja_env()
    template = env.get_template(template_name)
    return template.render(**context)

# Initialize logging when module is imported
setup_logging()
add_console_handler()