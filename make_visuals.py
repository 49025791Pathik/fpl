#!/usr/bin/env python3
"""
PotFPL — GW35 Wildcard Twitter Visual Generator
Creates high-quality squad visuals for Twitter/X posts
"""

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, math

OUT_DIR = "/home/claude/fpl_gw35_v3"
os.makedirs(OUT_DIR, exist_ok=True)

# ─────────────────────────────────
# COLOUR PALETTE
# ─────────────────────────────────
BG          = (8,  13,  25)
BG2         = (15, 22,  40)
SURFACE     = (20, 30,  52)
SURFACE2    = (28, 40,  65)
BORDER      = (40, 60,  90)
GOLD        = (245,200, 66)
GOLD_DARK   = (120, 85, 10)
CYAN        = (0,  212,255)
MAGENTA     = (255, 60,120)
GREEN       = (0,  230,118)
MUTED       = (110,140,170)
WHITE       = (235,245,255)
DGW_GREEN   = (0,  180, 80)
CONF_ORANGE = (255,110, 50)

TEAM_COLORS = {
    "Arsenal":     ((218, 20,  40),(255, 80, 90)),
    "Man City":    (( 80,170,255),(130,200,255)),
    "Crys. Palace":(( 27, 91,194),( 80,140,255)),
    "Brighton":    (( 0,  87,184),( 60,140,230)),
    "Leeds":       ((200,160,  0),(255,210,  0)),
    "Aston Villa": ((120, 0,  60),(180, 40,100)),
    "Chelsea":     ((  3, 70,148),( 60,130,210)),
    "Man Utd":     ((218, 40, 28),(255, 80, 70)),
    "Brentford":   ((220, 10,  20),(255, 80, 70)),
    "Nottm Forest":((200, 10,  10),(255, 60, 50)),
    "Everton":     ((  0, 40,150),( 50,100,220)),
    "Liverpool":   ((200, 16, 46),(255, 60, 90)),
    "West Ham":    ((122, 38, 58),(180, 80,110)),
}

# ─────────────────────────────────
# PLAYER DATA
# ─────────────────────────────────
SQUADS = {
    "A": {
        "title": "SQUAD A — WC35 + BB36",
        "subtitle": "Volume: 6 DGW36 Doublers",
        "chip_label": "🔵 BENCH BOOST GW36",
        "chip_color": CYAN,
        "budget": "£99.8m",
        "rows": [
            # (name, team, pos, price, rationale, captain, dgw, conf)
            [("Raya",        "Arsenal",      "GKP","£6.1m","50%+ CS prob FUL(H)", False,False,False)],
            [("Gabriel",     "Arsenal",      "DEF","£6.5m","185pts season top DEF",False,False,False),
             ("O'Reilly",    "Man City",     "DEF","£5.1m","4G1A last 7, DGW36 2×",False,True,False),
             ("Muñoz",       "Crys. Palace", "DEF","£5.8m","4G3A DGW36 EVE(H)",   False,True,True),
             ("Van Dijk",    "Liverpool",    "DEF","£6.7m","DefCon 47 last 5 GWs", False,False,False)],
            [("B.Fernandes", "Man Utd",      "MID","£10.4m","5A last 6, C vs LIV(H)",True,False,False),
             ("Cherki",      "Man City",     "MID","£5.7m","DGW36 2×, 2× 10pt hauls",False,True,False),
             ("Rogers",      "Aston Villa",  "MID","£6.4m","TOT(H) FDR 2, Villa UCL",False,False,False),
             ("Saka",        "Arsenal",      "MID","£10.2m","Fit back, title race ARS",False,False,False),
             ("D-Hall",      "Everton",      "MID","£5.1m","DGW36 bench EVE(H)",   False,True,False)],
            [("Haaland",     "Man City",     "FWD","£14.5m","212pts #1, TC target DGW",False,True,False),
             ("Thiago",      "Brentford",    "FWD","£7.0m","8G season, WHU(H) diff", False,False,False),
             ("Cal-Lewin",   "Leeds",        "FWD","£6.1m","BUR(H) relegated, xG 1.6",False,False,False)],
        ],
        "bench_ids": ["Verbruggen","Tavernier","D-Hall","Cal-Lewin"],
        "bench_notes": {
            "Verbruggen": "BHA GKP, no CL",
            "Tavernier":  "NFO diff 7%",
            "D-Hall":     "DGW36 bench ✓",
            "Cal-Lewin":  "BUR(H) FDR 1"
        }
    },
    "B": {
        "title": "SQUAD B — WC35 + TC36",
        "subtitle": "Ceiling: Triple Captain Haaland DGW36",
        "chip_label": "🔴 TRIPLE CAPTAIN GW36",
        "chip_color": MAGENTA,
        "budget": "£103.0m",
        "rows": [
            [("Raya",        "Arsenal",      "GKP","£6.1m","ARS title run clean sheets",False,False,False)],
            [("Gabriel",     "Arsenal",      "DEF","£6.5m","Top DEF scorer all season",False,False,False),
             ("O'Reilly",    "Man City",     "DEF","£5.1m","DGW36 starter, 4G 1A last 7",False,True,False),
             ("Van Dijk",    "Liverpool",    "DEF","£6.7m","DefCon king, UCL motivation",False,False,False),
             ("Muñoz",       "Crys. Palace", "DEF","£5.8m","DGW36 CRY, EVE(H) CS pick",False,True,True)],
            [("B.Fernandes", "Man Utd",      "MID","£10.4m","OTF captain vs LIV big game",True,False,False),
             ("Cherki",      "Man City",     "MID","£5.7m","2× City DGW36 games",        False,True,False),
             ("Saka",        "Arsenal",      "MID","£10.2m","Arsenal title race engine",   False,False,False),
             ("Gross",       "Brighton",     "MID","£5.5m","Most A last 6 bar Bruno",     False,False,False),
             ("Bowen",       "West Ham",     "MID","£7.8m","Relegation fire, <10% own",   False,False,False)],
            [("Haaland",     "Man City",     "FWD","£14.5m","TC GW36: 21-28pt ceiling",  False,True,False),
             ("Gyokeres",    "Arsenal",      "FWD","£9.1m","Scored UCL SF vs Atletico",   False,False,False),
             ("Thiago",      "Brentford",    "FWD","£7.0m","Captaincy diff WHU(H)",       False,False,False)],
        ],
        "bench_ids": ["Verbruggen","Tavernier","Gross","Gyokeres"],
        "bench_notes": {
            "Verbruggen": "Budget GKP BHA",
            "Tavernier":  "NFO diff 7%",
            "Gross":      "Set-piece taker",
            "Gyokeres":   "Arsenal FWD flex"
        }
    }
}

# ─────────────────────────────────
# HELPERS
# ─────────────────────────────────
def load_font(size, bold=False):
    try:
        paths = [
            f"/usr/share/fonts/truetype/liberation/LiberationSans{'Bold' if bold else '-Regular'}.ttf",
            f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if bold else ''}.ttf",
            "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf" if bold else
            "/usr/share/fonts/truetype/freefont/FreeSans.ttf",
        ]
        for p in paths:
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    except:
        pass
    return ImageFont.load_default()

def draw_rounded_rect(draw, xy, radius, fill, outline=None, width=1):
    x1,y1,x2,y2 = xy
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

def hex_to_rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2],16) for i in (0,2,4))

def lerp_color(c1, c2, t):
    return tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(3))

def draw_jersey(draw, cx, cy, r, team, is_bench=False):
    """Draw a stylised jersey/circle for a player"""
    colors = TEAM_COLORS.get(team, (SURFACE2, BORDER))
    c1, c2 = colors
    if is_bench:
        c1 = lerp_color(c1, BG2, 0.45)
        c2 = lerp_color(c2, BG2, 0.45)
    
    # Outer glow
    for g in range(4, 0, -1):
        alpha = 40 - g*8
        glow = Image.new('RGBA', (r*2+20, r*2+20), (0,0,0,0))
        gd = ImageDraw.Draw(glow)
        gd.ellipse([g, g, r*2+20-g, r*2+20-g], fill=(*c2[:3], alpha))
        # draw composite separately
    
    # Main circle gradient (simulate with two halves)
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=c1, outline=(*BORDER, 255), width=2)
    # top lighter half
    draw.chord([cx-r+3, cy-r+3, cx+r-3, cy], start=180, end=360, fill=c2)

def draw_player_card(draw, img, cx, cy, player, font_sm, font_xs, font_xxs, is_bench=False, show_captain=False, show_tc=False, show_dgw=False, show_conf=False):
    name, team, pos, price, rationale, captain, dgw, conf = player
    
    card_w, card_h = 130, 145
    x1, y1 = cx - card_w//2, cy - card_h//2
    x2, y2 = x1 + card_w, y1 + card_h
    
    # Card background
    alpha = 160 if not is_bench else 100
    card_surf = Image.new('RGBA', (card_w, card_h), (0,0,0,0))
    cd = ImageDraw.Draw(card_surf)
    
    # Border glow if captain
    if show_captain or show_tc:
        bd_color = MAGENTA if show_tc else GOLD
        cd.rounded_rectangle([0,0,card_w-1,card_h-1], radius=12, fill=(*SURFACE2, alpha), outline=bd_color, width=2)
    else:
        cd.rounded_rectangle([0,0,card_w-1,card_h-1], radius=12, fill=(*SURFACE, alpha if not is_bench else 80), outline=(*BORDER, 200), width=1)
    
    img.paste(card_surf, (x1, y1), card_surf)
    
    # Jersey circle
    jy = y1 + 42
    draw_jersey(draw, cx, jy, 26, team, is_bench)
    
    # Pos label on jersey
    pos_font = font_xxs
    pos_w = pos_font.getlength(pos)
    draw.text((cx - pos_w//2, jy-8), pos, font=pos_font, fill=WHITE)
    
    # DGW badge
    if dgw:
        bx, by = x1+4, y1+4
        draw.rounded_rectangle([bx, by, bx+22, by+14], radius=4, fill=DGW_GREEN)
        draw.text((bx+2, by+1), "2×", font=font_xxs, fill=WHITE)
    
    # CONF badge
    if conf:
        bx2, by2 = x2-26, y1+4
        draw.rounded_rectangle([bx2, by2, bx2+22, by2+14], radius=4, fill=CONF_ORANGE)
        draw.text((bx2+2, by2+1), "CL", font=font_xxs, fill=WHITE)
    
    # Captain badge
    if show_captain or show_tc:
        label = "TC" if show_tc else "C"
        badge_color = MAGENTA if show_tc else GOLD
        bx3, by3 = x2-22, y1+22
        draw.ellipse([bx3, by3, bx3+18, by3+18], fill=badge_color)
        lbl_font = font_xxs
        lw = lbl_font.getlength(label)
        draw.text((bx3+(18-lw)//2, by3+2), label, font=lbl_font, fill=(0,0,0) if not show_tc else WHITE)
    
    # Name
    name_display = name[:11] + "…" if len(name) > 11 else name
    nw = font_sm.getlength(name_display)
    name_color = WHITE if not is_bench else MUTED
    draw.text((cx - nw//2, y1+72), name_display, font=font_sm, fill=name_color)
    
    # Team
    tm_short = team.replace("Crys. Palace","Palace").replace("Man City","City").replace("Man Utd","Utd").replace("Aston Villa","Villa").replace("Nottm Forest","Forest").replace("Crys. Palace","Palace")
    tw = font_xs.getlength(tm_short)
    draw.text((cx - tw//2, y1+90), tm_short, font=font_xs, fill=MUTED)
    
    # Price
    pw = font_xs.getlength(price)
    draw.text((cx - pw//2, y1+106), price, font=font_xs, fill=(*GOLD[:3],))
    
    # Rationale (tiny, clipped)
    rat_short = rationale[:22] if len(rationale) > 22 else rationale
    rw = font_xxs.getlength(rat_short)
    draw.text((cx - rw//2, y1+122), rat_short, font=font_xxs, fill=(*CYAN[:3],))

def draw_pitch_bg(draw, x, y, w, h):
    """Draw a simplified pitch background"""
    # Pitch surface (alternating stripes)
    stripe_h = h // 8
    for i in range(8):
        c = (18,55,18) if i%2==0 else (22,62,22)
        draw.rectangle([x, y+i*stripe_h, x+w, y+(i+1)*stripe_h], fill=c)
    
    # Pitch border
    draw.rectangle([x, y, x+w, y+h], outline=(255,255,255,80), width=2)
    # Centre circle
    cx2, cy2 = x+w//2, y+h//2
    draw.ellipse([cx2-w//10, cy2-w//10, cx2+w//10, cy2+w//10], outline=(255,255,255,50), width=1)
    # Centre line
    draw.line([x, cy2, x+w, cy2], fill=(255,255,255,50), width=1)
    # Penalty boxes
    pb_w, pb_h = w//2, h//8
    draw.rectangle([x+(w-pb_w)//2, y, x+(w+pb_w)//2, y+pb_h], outline=(255,255,255,40), width=1)
    draw.rectangle([x+(w-pb_w)//2, y+h-pb_h, x+(w+pb_w)//2, y+h], outline=(255,255,255,40), width=1)

def generate_squad_image(squad_key):
    sq = SQUADS[squad_key]
    
    W, H = 1200, 1400
    img = Image.new('RGB', (W, H), BG)
    draw = ImageDraw.Draw(img)
    
    # Background gradient
    for y in range(H):
        t = y/H
        c = lerp_color(BG, (12,20,38), t)
        draw.line([(0,y),(W,y)], fill=c)
    
    # ── HEADER ──
    header_h = 110
    draw.rectangle([0, 0, W, header_h], fill=BG2)
    draw.rectangle([0, header_h-2, W, header_h], fill=GOLD)
    
    # Brand
    f_brand = load_font(30, bold=True)
    draw.text((32, 22), "PotFPL", font=f_brand, fill=GOLD)
    draw.text((32, 58), "GW35 Wildcard Analysis", font=load_font(16, False), fill=MUTED)
    
    # Title right side
    f_title = load_font(22, bold=True)
    f_sub = load_font(14, False)
    title_w = f_title.getlength(sq['title'])
    draw.text((W-title_w-28, 20), sq['title'], font=f_title, fill=WHITE)
    sub_w = f_sub.getlength(sq['subtitle'])
    draw.text((W-sub_w-28, 52), sq['subtitle'], font=f_sub, fill=MUTED)
    
    # Chip badge
    chip_label = sq['chip_label']
    chip_color = sq['chip_color']
    cl_w = load_font(13, True).getlength(chip_label)
    chip_x = W - cl_w - 54
    draw.rounded_rectangle([chip_x-10, 72, W-20, 96], radius=8, fill=BG, outline=chip_color, width=2)
    draw.text((chip_x-4, 75), chip_label, font=load_font(13, True), fill=chip_color)
    
    # ── PITCH ──
    pitch_x, pitch_y = 20, header_h + 12
    pitch_w, pitch_h = W - 40, 900
    draw_pitch_bg(draw, pitch_x, pitch_y, pitch_w, pitch_h)
    
    # Fonts
    f_name = load_font(15, True)
    f_team = load_font(12, False)
    f_xs = load_font(11, False)
    f_xxs = load_font(10, False)
    
    # ── PLAYER ROWS ──
    rows = sq['rows']
    row_ys = [
        pitch_y + 80,   # GKP
        pitch_y + 240,  # DEF
        pitch_y + 440,  # MID
        pitch_y + 650,  # FWD
    ]
    
    squad_id_to_player = {}
    for row in rows:
        for p in row:
            squad_id_to_player[p[0]] = p
    
    for ri, (row, ry) in enumerate(zip(rows, row_ys)):
        n = len(row)
        spacing = pitch_w // (n+1)
        for pi, player in enumerate(row):
            cx = pitch_x + spacing * (pi+1)
            name, team, pos, price, rationale, captain, dgw, conf = player
            is_captain = captain
            is_tc = sq.get('tc_player') == name
            # for squad B, Haaland is TC
            if squad_key == 'B' and name == 'Haaland':
                is_tc = True
                is_captain = False
            draw_player_card(draw, img, cx, ry, player, f_name, f_team, f_xxs,
                             show_captain=is_captain, show_tc=is_tc, show_dgw=dgw, show_conf=conf)
    
    # ── BENCH SECTION ──
    bench_y = pitch_y + pitch_h + 20
    bench_label_h = 36
    draw.rectangle([pitch_x, bench_y, pitch_x+pitch_w, bench_y+bench_label_h], fill=SURFACE2)
    bl = "— BENCH (DGW36 doublers bench-boosted) —" if squad_key == 'A' else "— BENCH —"
    bl_w = load_font(13, False).getlength(bl)
    draw.text((W//2 - bl_w//2, bench_y+9), bl, font=load_font(13, False), fill=MUTED)
    
    bench_row_y = bench_y + bench_label_h + 70
    bench_players = sq.get('bench_ids', [])
    bench_notes = sq.get('bench_notes', {})
    
    # Build bench player objects from rows
    all_players = {}
    for row in rows:
        for p in row:
            all_players[p[0]] = p
    
    bench_spacing = pitch_w // (len(bench_players)+1)
    for bi, bp_name in enumerate(bench_players):
        bcx = pitch_x + bench_spacing * (bi+1)
        # Find player data
        player_obj = all_players.get(bp_name)
        if not player_obj:
            # Create minimal bench player
            player_obj = (bp_name, "Brighton", "DEF", "£–", bench_notes.get(bp_name,""), False, False, False)
        draw_player_card(draw, img, bcx, bench_row_y, player_obj, f_name, f_team, f_xxs, is_bench=True)
        # Bench note
        note = bench_notes.get(bp_name, "")
        if note:
            nw = f_xs.getlength(note)
            draw.text((bcx - nw//2, bench_row_y+75), note, font=f_xs, fill=MUTED)
    
    # ── STATS STRIP ──
    stats_y = bench_row_y + 140
    draw.rectangle([pitch_x, stats_y, pitch_x+pitch_w, stats_y+70], fill=SURFACE)
    
    stats = [
        ("Budget", sq['budget']),
        ("DGW36 Players", "6" if squad_key=='A' else "3"),
        ("Strategy", "BB36 Vol." if squad_key=='A' else "TC36 Ceil."),
        ("Deadline", "Fri 1 May 18:30"),
    ]
    stat_w = pitch_w // len(stats)
    for si, (label, val) in enumerate(stats):
        sx = pitch_x + stat_w * si + stat_w//2
        v_w = load_font(18, True).getlength(val)
        l_w = f_xs.getlength(label)
        draw.text((sx - v_w//2, stats_y+8), val, font=load_font(18, True), fill=GOLD)
        draw.text((sx - l_w//2, stats_y+38), label, font=f_xs, fill=MUTED)
    
    # ── FOOTER ──
    draw.rectangle([0, H-52, W, H], fill=BG2)
    draw.rectangle([0, H-52, W, H-50], fill=GOLD)
    footer_txt = "🐦 @PotFPL  |  GW35-38 Run-In Strategy  |  Data: FFScout · AllAboutFPL · FPL Official"
    fw = f_team.getlength(footer_txt)
    draw.text((W//2 - fw//2, H-34), footer_txt, font=f_team, fill=MUTED)
    
    out_path = f"{OUT_DIR}/twitter_squad_{squad_key}.png"
    img.save(out_path, "PNG", optimize=True, quality=95)
    print(f"✅ Saved: {out_path}")
    return out_path

# Also generate Verbruggen for Squad B's bench
SQUADS['B']['rows'][0].append  # already have Raya as GKP

if __name__ == "__main__":
    print("Generating FPL GW35 Twitter Visuals...")
    for sq in ['A', 'B']:
        generate_squad_image(sq)
    print("\nAll visuals generated!")
