import re
from urllib.parse import urlparse

def sanitize_input(text: str) -> str:
    if not text:
        return ""
    text = text[:10000]
    text = re.sub(r'<(script|iframe|object|embed).*?>.*?</>', '', text, flags=re.IGNORECASE | re.DOTALL)
    return text.strip()

def validate_url(url: str) -> bool:
    try:
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https"):
            return False
        if parsed.hostname in ("localhost", "127.0.0.1", "0.0.0.0"):
            return False
        return True
    except Exception:
        return False

def validate_file_type(content_type: str, filename: str) -> bool:
    allowed_types = ["application/pdf", "text/plain", "text/markdown", "application/json"]
    allowed_exts = [".pdf", ".txt", ".md", ".json"]
    
    if content_type not in allowed_types:
        return False
    
    if not any(filename.lower().endswith(ext) for ext in allowed_exts):
        return False
        
    return True