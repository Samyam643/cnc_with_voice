def generate_gcode(intent):

    if intent == "DRAW_SQUARE":
        return [
            "G21",
            "G90",
            "G1 X10 Y10 F1000",
            "G1 X50 Y10",
            "G1 X50 Y50",
            "G1 X10 Y50",
            "G1 X10 Y10"
        ]

    if intent == "HOME":
        return ["$H"]

    if intent == "DRAW_CIRCLE":
        return [
            "G21",
            "G90",
            "G2 X30 Y30 I10 J0"
        ]

    return []
