"""Named crop boxes (x0, y0, x1, y1) into the two concept sheets in trailer/reference/."""
K = "knight_sheet.png"
C = "cast_sheet.png"

CROPS = {
    # Knight sheet
    "logo":            (K, (8, 8, 232, 128)),
    "knight_front":    (K, (228, 0, 462, 488)),
    "knight_34":       (K, (466, 0, 690, 488)),
    "knight_side":     (K, (690, 0, 862, 488)),
    "knight_back":     (K, (862, 0, 1082, 488)),
    "knight_turn":     (K, (228, 0, 1082, 488)),
    "knight_face":     (K, (1086, 0, 1402, 482)),
    "knight_eyes":     (K, (1110, 120, 1380, 300)),
    "knight_angry":    (K, (1406, 198, 1530, 276)),
    "knight_resolute": (K, (1406, 100, 1530, 180)),
    "armor_variants":  (K, (6, 546, 754, 800)),
    "helmets":         (K, (770, 548, 1204, 656)),
    "equipment":       (K, (770, 690, 1204, 816)),
    "weapons":         (K, (1214, 548, 1534, 816)),
    "shield":          (K, (1400, 560, 1534, 816)),
    "swords":          (K, (1214, 560, 1310, 816)),
    "editor":          (K, (6, 862, 814, 1000)),
    "editor_eyes":     (K, (688, 862, 812, 960)),
    "editor_skin":     (K, (470, 862, 690, 960)),
    "bodies":          (K, (824, 862, 1158, 1000)),
    "cape_lion":       (K, (1036, 692, 1110, 812)),
    # Cast sheet
    "elira":           (C, (0, 56, 136, 274)),
    "elira_outfits":   (C, (258, 60, 622, 260)),
    "aldric":          (C, (774, 56, 905, 274)),
    "aldric_outfits":  (C, (1020, 60, 1396, 260)),
    "rowan":           (C, (0, 280, 138, 500)),
    "mira":            (C, (774, 280, 918, 500)),
    "borin":           (C, (0, 506, 150, 728)),
    "selene":          (C, (774, 506, 905, 728)),
    "malrec":          (C, (0, 732, 152, 990)),
    "isolde":          (C, (774, 732, 905, 990)),
}
