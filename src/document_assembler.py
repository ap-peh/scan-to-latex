import os
import logging

logger = logging.getLogger(__name__)

def assemble_document(latex_fragments: list[str], output_path: str):
    """Assemble page LaTeX fragments into a complete document."""
    logger.info(f"Assembling {len(latex_fragments)} fragments into {output_path}")
    content = []
    
    # LaTeX document header
    content.append(r"\documentclass{article}")
    content.append(r"\usepackage[utf8]{inputenc}")
    content.append(r"\usepackage[T1]{fontenc}")
    content.append(r"\begin{document}")
    content.append("")
    
    # Add each page content
    for fragment_path in latex_fragments:
        with open(fragment_path, 'r', encoding='utf-8') as f:
            page_content = f.read().strip()
            # Remove document wrapper if present
            if r"\begin{document}" in page_content:
                # Extract content between \begin{document} and \end{document}
                start = page_content.find(r"\begin{document}")
                end = page_content.find(r"\end{document}")
                if start != -1 and end != -1:
                    page_content = page_content[start + len(r"\begin{document}"):end].strip()
            content.append(page_content)
            content.append("")  # Page separator
    
    # LaTeX document footer
    content.append(r"\end{document}")
    
    # Write assembled document
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(content))
    
    logger.info(f"Document assembly completed: {output_path}")