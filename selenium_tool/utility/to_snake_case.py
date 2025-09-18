import re

def to_snake_case(text: str) -> str:
    # Replace spaces and hyphens with underscores
    text = re.sub(r'[\s\-]+', '_', text)
    # Add underscore before camelCase or PascalCase boundaries
    text = re.sub(r'(.)([A-Z][a-z]+)', r'\1_\2', text)
    text = re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', text)
    # Lowercase everything
    return text.lower().strip('_')