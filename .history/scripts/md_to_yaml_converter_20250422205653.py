import re
import yaml
from pathlib import Path
from utils import log_info, log_error

def parse_markdown(md_content):
    """
    Parse course.md content and convert it to a structured dictionary
    that can be saved as YAML.
    """
    log_info("Starting markdown parsing")
    
    # Initialize course structure
    course_data = {
        "course": {
            "title": "Advanced AI Prompting",
            "description": "Learn how to craft effective prompts for AI models.",
            "lessons": []
        }
    }
    
    # Regular expressions for different heading levels
    lesson_pattern = re.compile(r'### \*\*Part (\d+): (.*?)\*\*')
    subpart_pattern = re.compile(r'#### \*\*(\d+\.\d+) (.*?)\*\*')
    section_pattern = re.compile(r'##### \*\*(\d+\.\d+\.\d+) (.*?)\*\*')
    
    # Patterns for content extraction
    bullet_point_pattern = re.compile(r'- (.*?)$', re.MULTILINE)
    example_pattern = re.compile(r'_Example(?:\s+\w+)?:_\s*>\s*"(.*?)"', re.DOTALL)
    
    lines = md_content.split('\n')
    current_lesson = None
    current_subpart = None
    current_section = None
    current_content = []
    
    for i, line in enumerate(lines):
        # Check for lesson heading
        lesson_match = lesson_pattern.match(line)
        if lesson_match:
            # Save the previous section content if it exists
            if current_section and current_content:
                current_section["content"] = '\n'.join(current_content)
                current_content = []
            
            lesson_id = lesson_match.group(1)
            lesson_title = lesson_match.group(2)
            
            # Extract lesson overview (usually follows the heading)
            overview = ""
            j = i + 1
            while j < len(lines) and not (lesson_pattern.match(lines[j]) or subpart_pattern.match(lines[j])):
                if lines[j].strip() and not lines[j].startswith('---'):
                    overview += lines[j] + "\n"
                j += 1
            
            current_lesson = {
                "id": f"lesson{lesson_id}",
                "title": lesson_title,
                "overview": overview.strip(),
                "metadata": {
                    "enriched": False,
                    "reviewed": False,
                    "notes": "Extracted from markdown"
                },
                "subparts": []
            }
            course_data["course"]["lessons"].append(current_lesson)
            continue
        
        # Check for subpart heading
        subpart_match = subpart_pattern.match(line)
        if subpart_match:
            # Save the previous section content if it exists
            if current_section and current_content:
                current_section["content"] = '\n'.join(current_content)
                current_content = []
            
            subpart_id = subpart_match.group(1).split('.')[-1]
            subpart_title = subpart_match.group(2)
            
            current_subpart = {
                "id": f"subpart{subpart_id}",
                "title": subpart_title,
                "sections": []
            }
            
            if current_lesson:
                current_lesson["subparts"].append(current_subpart)
            continue
        
        # Check for section heading
        section_match = section_pattern.match(line)
        if section_match:
            # Save the previous section content if it exists
            if current_section and current_content:
                current_section["content"] = '\n'.join(current_content)
                current_content = []
            
            section_id = section_match.group(1).split('.')[-1]
            section_title = section_match.group(2)
            
            current_section = {
                "id": f"sec{section_id}",
                "title": section_title,
                "metadata": {
                    "enriched": False,
                    "reviewed": False
                }
            }
            
            if current_subpart:
                current_subpart["sections"].append(current_section)
            continue
        
        # If we're within a section, collect content
        if current_section:
            current_content.append(line)
    
    # Handle the last section's content
    if current_section and current_content:
        current_section["content"] = '\n'.join(current_content)
    
    # Process content for each section to extract examples, bullet points, etc.
    for lesson in course_data["course"]["lessons"]:
        for subpart in lesson["subparts"]:
            for section in subpart["sections"]:
                content = section.get("content", "")
                
                # Extract bullet points
                bullet_points = bullet_point_pattern.findall(content)
                if bullet_points:
                    section["bullet_points"] = bullet_points
                
                # Extract examples
                examples = example_pattern.findall(content)
                if examples:
                    section["examples"] = [{"basic": ex} for ex in examples]
    
    log_info(f"Markdown parsing completed. Found {len(course_data['course']['lessons'])} lessons.")
    return course_data

def convert_markdown_to_yaml(md_file_path, yaml_file_path):
    """
    Convert a markdown file to a YAML file.
    """
    try:
        log_info(f"Converting {md_file_path} to {yaml_file_path}")
        
        # Read markdown file
        with open(md_file_path, 'r', encoding='utf-8') as md_file:
            md_content = md_file.read()
        
        # Parse markdown to structured data
        course_data = parse_markdown(md_content)
        
        # Save to YAML
        with open(yaml_file_path, 'w', encoding='utf-8') as yaml_file:
            yaml.dump(course_data, yaml_file, default_flow_style=False, sort_keys=False, allow_unicode=True)
        
        log_info(f"Successfully converted markdown to YAML: {yaml_file_path}")
        return True
        
    except Exception as e:
        log_error(f"Error converting markdown to YAML: {str(e)}")
        return False

if __name__ == "__main__":
    from config import SOURCE_MD, SOURCE_YAML
    convert_markdown_to_yaml(SOURCE_MD, SOURCE_YAML)
