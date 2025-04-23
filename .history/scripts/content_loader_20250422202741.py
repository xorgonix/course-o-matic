# content_loader.py
import yaml

def load_course_structure(path):
    with open(path, 'r') as f:
        return yaml.safe_load(f)

def save_course_structure(data, path):
    with open(path, 'w') as f:
        yaml.dump(data, f)