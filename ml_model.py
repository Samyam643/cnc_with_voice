def interpret_command(text):
    if "left" in text:
        return "LEFT"
    if "right" in text:
        return "RIGHT"
    if "up" in text:
        return "UP"
    if "down" in text:
        return "DOWN"
    if "home" in text:
        return "HOME"

    return "UNKNOWN"
