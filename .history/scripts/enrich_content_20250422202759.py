# enrich_content.py
from content_loader import load_course_structure, save_course_structure
from utils import render_template, log_info, log_error
from config import COURSE_YAML_PATH, ENRICHED_YAML_PATH

def enrich():
    # Load original course
    course = load_course_structure(COURSE_YAML_PATH)
    log_info("Loaded course structure")

    # TODO: iterate lessons, subparts, sections to enrich content
    # For now, just mark as enriched
    for lesson in course.get('course', {}).get('lessons', []):
        lesson.setdefault('metadata', {})['enriched'] = True
        for subpart in lesson.get('subparts', []):
            subpart.setdefault('metadata', {})['enriched'] = True
            for section in subpart.get('sections', []):
                section.setdefault('metadata', {})['enriched'] = True

    # Save enriched
    save_course_structure(course, ENRICHED_YAML_PATH)
    log_info(f"Saved enriched course to {ENRICHED_YAML_PATH}")