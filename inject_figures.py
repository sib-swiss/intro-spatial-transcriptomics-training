#!/usr/bin/env python3
"""Inject frozen figures into HTML output."""
import re
from pathlib import Path

def inject_figures_into_html():
    """Add figure images to HTML files from frozen cache."""
    
    freeze_base = Path("_freeze")
    site_base = Path("_site")
    
    # Build a mapping of exercise -> figures
    exercise_figures = {}
    for fig_dir in freeze_base.rglob("figure-html"):
        rel_path = str(fig_dir.parent.relative_to(freeze_base))
        figures = sorted([f.name for f in fig_dir.glob("*.png")])
        if figures:
            exercise_figures[rel_path] = figures
    
    print(f"Found {len(exercise_figures)} exercises with figures")
    
    # Process each HTML file
    for html_file in site_base.rglob("*.html"):
        if "_files" in str(html_file):
            continue
        
        content = html_file.read_text(encoding='utf-8')
        original_content = content
        
        # For each exercise in our mapping, check if this HTML is for that exercise
        for exercise, figures in exercise_figures.items():
            # Extract day and exercise name from path
            parts = exercise.split("/")
            if len(parts) >= 2:
                day_part = parts[0]  # day1, day2, day3
                exercise_part = parts[1]  # day1-1a_SpatialExperiment, etc
                
                # Check if this HTML matches this exercise
                html_name = html_file.stem  # e.g., day1-1a_SpatialExperiment
                
                if html_name == exercise_part:
                    # This HTML is for this exercise - inject figures
                    fig_div = '<div class="quarto-figure quarto-figure-center" style="margin: 1rem 0;">\n'
                    
                    for fig in figures:
                        fig_path = f"{exercise}_files/figure-html/{fig}"
                        fig_div += f'<figure class="figure">\n'
                        fig_div += f'  <img src="{fig_path}" class="img-fluid figure-img" alt="">\n'
                        fig_div += f'</figure>\n'
                    
                    fig_div += '</div>\n'
                    
                    # Find where to inject figures - look for the content div
                    # Inject after first occurrence of <main> or <article>
                    match = re.search(r'(<main[^>]*>|<article[^>]*>)', content)
                    if match:
                        # Insert after the opening tag
                        insert_pos = match.end()
                        content = content[:insert_pos] + '\n' + fig_div + content[insert_pos:]
                        print(f"✅ Injected {len(figures)} figures into {html_name}.html")
        
        # Only write if changed
        if content != original_content:
            html_file.write_text(content, encoding='utf-8')

if __name__ == "__main__":
    inject_figures_into_html()
    print("Done!")
