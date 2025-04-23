```python
import os
import time
from pathlib import Path
from openai import OpenAI
from playwright.sync_api import sync_playwright

from config import (
    DEEPSEEK_API_KEY, DEEPSEEK_BASE_URL, DIAGRAMS_DIR, SCREENSHOTS_DIR, 
    DIAGRAM_PROMPT_TEMPLATE
)
from utils import log_info, log_error, render_template
from content_loader import load_course_structure, save_course_structure

# Initialize DeepSeek client using OpenAI SDK
client = OpenAI(api_key=DEEPSEEK_API_KEY, base_url=DEEPSEEK_BASE_URL)

def generate_mermaid_diagram(title, content):
    """Generate Mermaid diagram code using DeepSeek API."""
    try:
        if not DEEPSEEK_API_KEY:
            log_error("DeepSeek API key not found")
            return None
            
        # Prepare prompt using template
        prompt = render_template(DIAGRAM_PROMPT_TEMPLATE, {
            'title': title,
            'content': content
        })
        
        log_info(f"Generating diagram for: {title}")
        
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "You are a technical documentation assistant. Create clear, valid Mermaid diagram code based on the provided description."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=1000,
            stream=False
        )
        
        # Extract mermaid code from response
        mermaid_text = response.choices[0].message.content
        
        # Clean up the response to extract just the Mermaid code
        if "```mermaid" in mermaid_text:
            mermaid_code = mermaid_text.split("```mermaid")[1]
            if "```" in mermaid_code:
                mermaid_code = mermaid_code.split("```")[0]
            return mermaid_code.strip()
        
        return mermaid_text.strip()
    except Exception as e:
        log_error(f"Error generating diagram: {str(e)}")
        return None

def save_mermaid_file(section_id, mermaid_code):
    """Save Mermaid diagram code to file."""
    try:
        os.makedirs(DIAGRAMS_DIR, exist_ok=True)
        file_path = Path(DIAGRAMS_DIR) / f"{section_id}.mmd"
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(mermaid_code)
            
        log_info(f"Mermaid diagram saved to {file_path}")
        return file_path
    except Exception as e:
        log_error(f"Error saving Mermaid file: {str(e)}")
        return None

def capture_screenshot(section_id, content):
    """Capture a screenshot of content using Playwright."""
    try:
        os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
        file_path = Path(SCREENSHOTS_DIR) / f"{section_id}.png"
        
        # This is a placeholder function - in a real implementation,
        # you would render the content in a browser and capture it
        log_info(f"Capturing screenshot for section {section_id}")
        
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            
            # Create a simple HTML page with the content
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <title>Section {section_id}</title>
                <style>
                    body {{ font-family: Arial, sans-serif; margin: 40px; }}
                    pre {{ background-color: #f4f4f4; padding: 10px; }}
                </style>
            </head>
            <body>
                <h1>Section {section_id}</h1>
                <div>{content}</div>
            </body>
            </html>
            """
            
            page.set_content(html_content)
            page.screenshot(path=str(file_path))
            browser.close()
            
        log_info(f"Screenshot saved to {file_path}")
        return {"file_path": str(file_path)}
    except Exception as e:
        log_error(f"Error capturing screenshot: {str(e)}")
        return None

def enrich_section(section, lesson_id, subpart_id):
    """Enrich a single section with diagrams and screenshots."""
    section_id = f"{lesson_id}_{subpart_id}_{section['id']}"
    
    log_info(f"Enriching section: {section_id} - {section.get('title', '')}")
    
    # Initialize metadata if not present
    if 'metadata' not in section:
        section['metadata'] = {}
    
    # Add notes if not present
    if 'notes' not in section['metadata']:
        section['metadata']['notes'] = "Auto-enriched by Course-o-Matic"
    
    # Generate diagram if not already present
    if not section.get('diagram', {}).get('mermaid_code'):
        mermaid_code = generate_mermaid_diagram(
            section.get('title', ''),
            section.get('content', '')
        )
        
        if mermaid_code:
            # Save to file
            file_path = save_mermaid_file(section_id, mermaid_code)
            
            # Update section with diagram info
            if 'diagram' not in section:
                section['diagram'] = {}
            section['diagram']['mermaid_code'] = mermaid_code
            section['diagram']['file_path'] = str(file_path)
    
    # Capture screenshot if not already present
    if not section.get('screenshots'):
        screenshot = capture_screenshot(section_id, section.get('content', ''))
        if screenshot:
            if 'screenshots' not in section:
                section['screenshots'] = []
            section['screenshots'].append(screenshot)
    
    # Mark as enriched
    section['metadata']['enriched'] = True
    
    log_info(f"Section {section_id} enrichment complete")
    return section

def enrich(source_path, output_path):
    """Main enrichment workflow."""
    try:
        log_info(f"Starting enrichment process from {source_path} to {output_path}")
        
        # Load course structure
        course_data = load_course_structure(source_path)
        
        # Check if course data is valid
        if not course_data or 'course' not in course_data:
            log_error("Invalid course data structure")
            return False
        
        # Process each lesson
        for lesson in course_data['course'].get('lessons', []):
            lesson_id = lesson.get('id')
            log_info(f"Processing lesson {lesson_id}: {lesson.get('title', '')}")
            
            # Process each subpart
            for subpart in lesson.get('subparts', []):
                subpart_id = subpart.get('id')
                log_info(f"Processing subpart {subpart_id}: {subpart.get('title', '')}")
                
                # Process each section
                for section in subpart.get('sections', []):
                    section = enrich_section(section, lesson_id, subpart_id)
                    # Add slight delay to avoid API rate limits
                    time.sleep(0.5)
        
        # Save enriched course structure
        save_course_structure(course_data, output_path)
        log_info("Enrichment process completed successfully")
        return True
    
    except Exception as e:
        log_error(f"Error during enrichment process: {str(e)}")
        return False
```