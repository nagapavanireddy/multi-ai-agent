def safe_get_text(data):
    if not data: return ''
    return str(data.get('query','')).strip()