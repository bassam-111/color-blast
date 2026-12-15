"""Pure Color Blast rules, no Kivy imports (headless-testable)."""
COLORS = {0:[1,0.2,0.2,1],1:[0.2,0.7,1,1],2:[0.2,1,0.4,1],3:[1,1,0.2,1],4:[1,0.6,0.2,1],5:[1,0.2,0.8,1]}
BOARD_COLS, BOARD_ROWS = 5, 6
BOARD_SIZE = BOARD_COLS * BOARD_ROWS
POINTS_PER_BLOCK = 10
def color_rgba(value):
    return list(COLORS.get(value, [1,1,1,1]))
def match_points(selected_values):
    values=list(selected_values)
    if len(values)<2 or any(v!=values[0] for v in values):
        return 0
    return len(values)*POINTS_PER_BLOCK
