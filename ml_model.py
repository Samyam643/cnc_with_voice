def predict_intent(text):
    if "square" in text:
        return "DRAW_SQUARE"
    elif "home" in text:
        return "HOME"
    elif "circle" in text:
        return "DRAW_CIRCLE"
    else:
        return "UNKNOWN"
