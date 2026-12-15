from game_logic import BOARD_SIZE, color_rgba, match_points
def test_board_size(): assert BOARD_SIZE==30
def test_colors(): assert color_rgba(0)[0]==1 and color_rgba(99)==[1,1,1,1]
def test_match_scoring():
    assert match_points([2,2,2])==30
    assert match_points([2])==0
    assert match_points([2,3])==0
    assert match_points([])==0
