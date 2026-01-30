def find_timestamp(text, keyword):
    lines = text.split(".")
    for i, line in enumerate(lines):
        if keyword.lower() in line.lower():
            return f"{i * 10} seconds"
    return "Timestamp not found"
