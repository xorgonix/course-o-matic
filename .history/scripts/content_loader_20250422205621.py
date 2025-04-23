# content_loader.py
import yaml
import os
from utils import log_info, log_error

def load_course_structure(path):
    """Load course structure from YAML file."""
    try:
        log_info(f"Loading course structure from {path}")
        with open(path, 'r', encoding='utf-8') as file:
            content = yaml.safe_load(file)
        log_info(f"Successfully loaded course structure with {len(content.get('course', {}).get('lessons', []))} lessons")
        return content
    except Exception as e:
        log_error(f"Error loading course structure: {str(e)}")
        raise

def save_course_structure(data, path):
    """Save course structure to YAML file."""
    try:
        # Ensure directory exists
        os.makedirs(os.path.dirname(path), exist_ok=True)
        
        log_info(f"Saving enriched course structure to {path}")
        with open(path, 'w', encoding='utf-8') as file:
            yaml.dump(data, file, default_flow_style=False, sort_keys=False, allow_unicode=True)
        log_info("Course structure saved successfully")
    except Exception as e:
        log_error(f"Error saving course structure: {str(e)}")
        raise

def markdown_to_yaml(md_path, yaml_path):
    """Convert markdown to YAML structure."""
    from md_to_yaml_converter import convert_markdown_to_yaml
    
    log_info(f"Converting markdown from {md_path} to YAML at {yaml_path}")
    success = convert_markdown_to_yaml(md_path, yaml_path)
    
    if success:
        log_info("Markdown to YAML conversion completed successfully")
    else:
        log_error("Markdown to YAML conversion failed")
        
    return success