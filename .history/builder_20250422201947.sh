#!/usr/bin/env bash

# Base directory
BASE_DIR="/c/dev/course-o-matic"

# Directories to create
dirs=(
  "$BASE_DIR/data"
  "$BASE_DIR/diagrams"
  "$BASE_DIR/screenshots"
  "$BASE_DIR/templates"
  "$BASE_DIR/logs"
  "$BASE_DIR/scripts"
)

# Files to create
files=(
  "$BASE_DIR/data/course.yaml"
  "$BASE_DIR/data/enriched_course.yaml"
  "$BASE_DIR/templates/lesson.jinja"
  "$BASE_DIR/templates/subpart.jinja"
  "$BASE_DIR/templates/section.jinja"
  "$BASE_DIR/templates/diagram_prompt.jinja"
  "$BASE_DIR/logs/automation.log"
  "$BASE_DIR/scripts/main.py"
  "$BASE_DIR/scripts/content_loader.py"
  "$BASE_DIR/scripts/enrich_content.py"
  "$BASE_DIR/scripts/utils.py"
  "$BASE_DIR/scripts/config.py"
  "$BASE_DIR/requirements.txt"
  "$BASE_DIR/.gitignore"
)

echo "Creating directories..."
for d in "${dirs[@]}"; do
  mkdir -p "$d"
  echo "  -> $d"
done

echo "Creating files..."
for f in "${files[@]}"; do
  # Create the file only if it doesn't exist
  if [ ! -e "$f" ]; then
    touch "$f"
    echo "  -> $f"
  else
    echo "  (exists) $f"
  fi
done

echo "Project scaffold created at $BASE_DIR"
