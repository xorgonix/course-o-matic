#!/usr/bin/env python3
import sys
import argparse
from pathlib import Path

from config import SOURCE_YAML, ENRICHED_YAML, SOURCE_MD
from utils import log_info, log_error
from enrich_content import enrich
from content_loader import markdown_to_yaml

def parse_args():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Course-o-Matic: Tool to automate the enrichment of AI prompting courses"
    )
    
    # Add an epilog mentioning the DeepSeek API key
    parser.epilog = "Note: Ensure DEEPSEEK_API_KEY environment variable is set."
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Enrich command
    enrich_parser = subparsers.add_parser("enrich", help="Enrich course content with diagrams and screenshots")
    enrich_parser.add_argument(
        "--source", 
        "-s", 
        default=str(SOURCE_YAML),
        help=f"Source YAML file path (default: {SOURCE_YAML})"
    )
    enrich_parser.add_argument(
        "--output", 
        "-o", 
        default=str(ENRICHED_YAML),
        help=f"Output enriched YAML file path (default: {ENRICHED_YAML})"
    )
    
    # Convert command
    convert_parser = subparsers.add_parser("convert", help="Convert markdown to YAML format")
    convert_parser.add_argument(
        "--source", 
        "-s", 
        default=str(SOURCE_MD),
        help=f"Source markdown file path (default: {SOURCE_MD})"
    )
    convert_parser.add_argument(
        "--output", 
        "-o", 
        default=str(SOURCE_YAML),
        help=f"Output YAML file path (default: {SOURCE_YAML})"
    )
    
    return parser.parse_args()

def main():
    """Main entry point for the Course-o-Matic CLI."""
    args = parse_args()
    
    if args.command == "enrich":
        log_info("Starting enrichment process")
        success = enrich(args.source, args.output)
        
        if success:
            log_info(f"Enrichment completed successfully. Output saved to {args.output}")
            return 0
        else:
            log_error("Enrichment failed")
            return 1
            
    elif args.command == "convert":
        log_info("Starting markdown to YAML conversion")
        success = markdown_to_yaml(args.source, args.output)
        
        if success:
            log_info(f"Conversion completed successfully. Output saved to {args.output}")
            return 0
        else:
            log_error("Conversion failed")
            return 1
            
    else:
        print("Please specify a valid command. Use --help for more information.")
        return 1

if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        log_info("Process interrupted by user")
        sys.exit(130)
    except Exception as e:
        log_error(f"Unexpected error: {str(e)}")
        sys.exit(1)