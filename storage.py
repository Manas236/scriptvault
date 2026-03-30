def process_data(data):
    if not data:
        return None
    return [item.strip() for item in data if isinstance(item, str)]