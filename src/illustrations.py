"""Twelve original editorial illustrations for WORLD PULSE v2, drawn
programmatically with PIL. Every scene depicts a real selected story, in a
flat editorial style: solid shapes, limited palette, strong silhouettes, no
text inside scenes. Design space is 320x140; each function scales its
drawing to the requested (w, h). All twelve compositions are new for v2 —
different framing, light and motifs from the v1 scenes for the same stories.
"""

from PIL import Image, ImageDraw


def _mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


class Scene:
    """A painter working in a 320x140 design space, scaled to (w, h)."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.sx = w / 320.0
        self.sy = h / 140.0
        self.img = Image.new("RGB", (w, h))
        self.d = ImageDraw.Draw(self.img, "RGBA")
        self.ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.od = ImageDraw.Draw(self.ov)

    def X(self, x):
        return x * self.sx

    def Y(self, y):
        return y * self.sy

    def box(self, x0, y0, x1, y1, fill, outline=None, width=1):
        self.d.rectangle([self.X(x0), self.Y(y0), self.X(x1), self.Y(y1)],
                         fill=fill, outline=outline,
                         width=max(1, int(width * self.sx)))

    def oval(self, x0, y0, x1, y1, fill, outline=None, width=1):
        self.d.ellipse([self.X(x0), self.Y(y0), self.X(x1), self.Y(y1)],
                       fill=fill, outline=outline,
                       width=max(1, int(width * self.sx)))

    def disc(self, cx, cy, r, fill, outline=None, width=1):
        self.oval(cx - r, cy - r, cx + r, cy + r, fill, outline, width)

    def shape(self, pts, fill, outline=None):
        self.d.polygon([(self.X(x), self.Y(y)) for x, y in pts],
                       fill=fill, outline=outline)

    def stroke(self, pts, fill, width=1):
        self.d.line([(self.X(x), self.Y(y)) for x, y in pts], fill=fill,
                    width=max(1, int(width * self.sx)))

    def arc(self, x0, y0, x1, y1, a0, a1, fill, width=1):
        self.d.arc([self.X(x0), self.Y(y0), self.X(x1), self.Y(y1)], a0, a1,
                   fill=fill, width=max(1, int(width * self.sx)))

    def gradient(self, top, bottom, upto=140):
        for yy in range(0, int(upto), 2):
            c = _mix(top, bottom, yy / max(1, upto))
            self.d.rectangle([0, self.Y(yy), self.w, self.Y(yy + 2)], fill=c)

    def floor(self, y0, color):
        self.box(0, y0, 320, 140, color)

    def plume(self, cx, y_top, y_bot, wdt, color=(90, 90, 96, 150)):
        """A translucent rising smoke plume, widening as it climbs."""
        steps = 6
        for i in range(steps):
            t = i / (steps - 1)
            y = y_bot - (y_bot - y_top) * t
            r = (wdt / 2) * (0.7 + 0.9 * t)
            x = cx + (i % 2) * 4 - 4
            self.od.ellipse([self.X(x - r), self.Y(y - r * 0.7),
                             self.X(x + r), self.Y(y + r * 0.7)], fill=color)

    def finish(self):
        self.img = Image.alpha_composite(
            self.img.convert("RGBA"), self.ov).convert("RGB")
        return self.img


def _flame(p, cx, base, s=1.0):
    p.shape([(cx - 14 * s, base), (cx - 6 * s, base - 26 * s),
             (cx, base - 12 * s), (cx + 7 * s, base - 30 * s),
             (cx + 15 * s, base)], (255, 122, 26))
    p.shape([(cx - 8 * s, base), (cx - 3 * s, base - 16 * s),
             (cx + 2 * s, base - 8 * s), (cx + 8 * s, base)], (255, 205, 80))


def _flag_us(p, x, y, w, h):
    """A small waving U.S. flag at (x, y), w wide, h tall."""
    p.box(x, y, x + w, y + h, (255, 255, 255))
    for i in range(7):
        p.box(x, y + i * h / 7, x + w, y + (i + 1) * h / 7,
              (178, 34, 52) if i % 2 == 0 else (255, 255, 255))
    p.box(x, y, x + w * 0.4, y + h * 0.55, (32, 52, 110))


def hormuz(w, h):
    """Night over the strait: a warship sweeps a searchlight skyward as a
    jet banks away under the moon."""
    p = Scene(w, h)
    p.gradient((8, 14, 34), (28, 48, 84), 96)
    # stars
    for sx, sy in ((30, 18), (70, 30), (120, 14), (170, 26), (210, 12),
                   (250, 34), (292, 20), (40, 44), (150, 40)):
        p.disc(sx, sy, 1, (220, 225, 235))
    p.disc(282, 30, 14, (235, 236, 224))
    p.disc(282, 30, 20, (200, 205, 198))
    # searchlight beam from the ship
    p.shape([(96, 108), (190, 22), (214, 30)], (240, 232, 170))
    # sea
    p.box(0, 96, 320, 140, (12, 34, 60))
    for yy in (106, 120, 132):
        p.stroke([(0, yy), (320, yy)], (70, 115, 155), 1)
    # warship silhouette, low in the water
    p.shape([(52, 96), (238, 96), (224, 116), (66, 116)], (16, 18, 26))
    p.box(52, 92, 238, 98, (16, 18, 26))
    p.box(120, 76, 132, 92, (16, 18, 26))
    p.box(150, 70, 168, 92, (24, 28, 38))
    p.stroke([(96, 76), (96, 60)], (200, 205, 210), 2)
    p.disc(96, 58, 4, (255, 240, 170))
    # jet banking away, contrail behind
    p.stroke([(216, 46), (258, 40)], (255, 255, 255), 2)
    p.shape([(260, 32), (290, 40), (260, 48), (268, 40)], (22, 24, 32))
    p.shape([(268, 40), (278, 28), (284, 40)], (22, 24, 32))
    p.shape([(268, 40), (278, 52), (284, 40)], (22, 24, 32))
    return p.finish()


def papua(w, h):
    """Street level in a highland town at dusk: rooftops in the foreground,
    smoke columns rising over them, the mountain ridge behind."""
    p = Scene(w, h)
    p.gradient((196, 162, 118), (148, 122, 96), 140)
    # mountain ridge
    p.shape([(0, 66), (70, 36), (140, 60), (210, 34), (280, 58), (320, 44),
             (320, 140), (0, 140)], (88, 94, 82))
    p.shape([(0, 84), (90, 58), (170, 82), (250, 60), (320, 80), (320, 140),
             (0, 140)], (68, 74, 62))
    # street and rooftops, large in the foreground
    p.floor(118, (46, 40, 36))
    for x, rw, rh, c in ((8, 52, 22, (148, 68, 52)), (66, 46, 18, (116, 86, 58)),
                         (118, 56, 24, (148, 68, 52)), (180, 48, 19, (110, 78, 58)),
                         (234, 50, 22, (142, 64, 50)), (288, 44, 18, (116, 86, 58))):
        p.shape([(x, 118), (x + rw / 2, 118 - rh), (x + rw, 118)], c)
        p.box(x + 3, 118, x + rw - 3, 132, (56, 48, 42))
    # fire glow between two roofs + smoke columns
    p.oval(150, 100, 178, 120, (255, 140, 40))
    _flame(p, 164, 120, 0.9)
    p.plume(60, 10, 92, 24)
    p.plume(250, 18, 96, 22)
    p.plume(164, 4, 88, 28, (70, 66, 62, 170))
    return p.finish()


def fort_hood(w, h):
    """Dawn at the base: the flag flies over the headquarters block as the
    sun comes up behind it."""
    p = Scene(w, h)
    p.gradient((240, 214, 168), (196, 158, 110), 140)
    p.disc(268, 92, 18, (255, 226, 160))
    p.disc(268, 92, 26, (255, 210, 140))
    # headquarters block with columns
    p.box(120, 58, 260, 118, (52, 54, 66))
    p.shape([(130, 58), (190, 40), (250, 58)], (64, 66, 78))
    p.disc(190, 50, 4, (201, 162, 39))
    for x in (132, 154, 176, 198, 220, 242):
        p.box(x, 66, x + 10, 118, (88, 90, 102))
    for x in (136, 164, 192, 220):
        p.box(x, 74, x + 8, 86, (40, 44, 56))
    p.floor(118, (70, 72, 80))
    # flagpole + flag, left
    p.box(56, 16, 60, 118, (48, 48, 56))
    p.disc(58, 14, 3, (201, 162, 39))
    _flag_us(p, 60, 20, 62, 34)
    # a lone sentry silhouette on the parade ground
    p.disc(92, 100, 4, (30, 30, 36))
    p.shape([(86, 118), (89, 104), (95, 104), (98, 118)], (30, 30, 36))
    return p.finish()


def waltz(w, h):
    """Inside the briefing room: podium and microphones before a blue
    backdrop with the seal, flags on either side."""
    p = Scene(w, h)
    p.gradient((28, 52, 96), (24, 42, 80), 140)
    # backdrop curtain folds
    for x in range(0, 320, 40):
        p.stroke([(x, 0), (x + 12, 140)], (40, 66, 118), 3)
    # seal: gold ring, navy centre, star
    p.disc(160, 52, 30, (201, 162, 39))
    p.disc(160, 52, 25, (16, 32, 66))
    p.shape([(160, 34), (165, 46), (178, 46), (167, 54), (171, 67),
             (160, 59), (149, 67), (153, 54), (142, 46), (155, 46)],
            (240, 214, 130))
    # flags left and right
    for fx in (36, 268):
        p.box(fx, 34, fx + 2, 118, (60, 60, 66))
        _flag_us(p, fx + 2, 38, 34, 22)
    # podium
    p.shape([(120, 104), (200, 104), (208, 134), (112, 134)], (74, 52, 36))
    p.box(120, 100, 200, 106, (96, 64, 40))
    p.disc(160, 112, 8, (201, 162, 39))
    p.stroke([(146, 100), (142, 88)], (30, 30, 36), 2)
    p.stroke([(174, 100), (178, 88)], (30, 30, 36), 2)
    p.disc(142, 86, 3, (30, 30, 36))
    p.disc(178, 86, 3, (30, 30, 36))
    p.floor(134, (40, 40, 48))
    return p.finish()


def mercosur(w, h):
    """Down the length of a summit hall: the long table runs to the far
    wall, where three flags stand behind the chair."""
    p = Scene(w, h)
    p.gradient((238, 228, 196), (214, 196, 150), 140)
    # far wall + flags
    p.box(0, 0, 320, 66, (228, 214, 172))
    for x, kind in ((128, "bra"), (152, "arg"), (176, "uru")):
        p.box(x + 10, 18, x + 12, 66, (60, 52, 40))
        if kind == "bra":
            p.box(x + 12, 20, x + 44, 42, (0, 130, 70))
            p.shape([(x + 28, 23), (x + 40, 31), (x + 28, 39), (x + 16, 31)],
                    (255, 220, 0))
            p.disc(x + 28, 31, 5, (0, 40, 120))
        elif kind == "arg":
            p.box(x + 12, 20, x + 44, 27, (116, 190, 230))
            p.box(x + 12, 27, x + 44, 34, (255, 255, 255))
            p.box(x + 12, 34, x + 44, 42, (116, 190, 230))
            p.disc(x + 28, 31, 3, (255, 210, 60))
        else:
            for i in range(4):
                p.box(x + 12, 20 + i * 6, x + 44, 20 + i * 6 + 3,
                      (255, 255, 255) if i % 2 == 0 else (0, 90, 170))
            p.box(x + 12, 20, x + 24, 31, (255, 255, 255))
            p.disc(x + 18, 26, 3, (255, 210, 60))
    # long table in perspective
    p.shape([(110, 66), (210, 66), (300, 140), (20, 140)], (74, 48, 30))
    p.box(110, 62, 210, 68, (96, 64, 40))
    # documents and glasses along the table
    for x, y in ((140, 84), (170, 96), (150, 112), (185, 122)):
        p.shape([(x, y), (x + 18, y), (x + 21, y + 8), (x + 3, y + 8)],
                (245, 242, 230))
    # chairs along both sides
    for x, y in ((96, 84), (224, 84), (72, 110), (248, 110)):
        p.box(x, y, x + 18, y + 22, (52, 40, 28))
    p.floor(140, (120, 88, 58))
    return p.finish()


def shadow_fleet(w, h):
    """A tanker under a cold moon, a patrol boat closing in with its
    searchlight, radar arcs overhead."""
    p = Scene(w, h)
    p.gradient((10, 20, 40), (18, 38, 66), 90)
    p.disc(272, 26, 12, (230, 232, 220))
    # radar arcs
    p.arc(60, -30, 220, 70, 200, 340, (120, 150, 190), 1)
    p.arc(90, -10, 190, 50, 200, 340, (120, 150, 190), 1)
    # sea
    p.box(0, 90, 320, 140, (14, 42, 68))
    for yy in (102, 116, 130):
        p.stroke([(0, yy), (320, yy)], (60, 110, 150), 1)
    # tanker
    p.shape([(52, 98), (268, 98), (252, 124), (68, 124)], (12, 14, 20))
    p.box(52, 120, 268, 126, (140, 40, 36))
    for x, c in ((76, (90, 60, 50)), (104, (70, 80, 90)), (132, (110, 70, 50)),
                 (160, (80, 90, 80)), (188, (100, 70, 60)), (216, (70, 80, 90))):
        p.box(x, 84, x + 24, 98, c)
    p.box(238, 72, 258, 98, (180, 180, 170))
    p.box(238, 68, 258, 74, (200, 60, 50))
    # patrol boat alongside, bow left, searchlight on the tanker
    p.shape([(20, 118), (86, 118), (78, 130), (28, 130)], (220, 225, 230))
    p.box(34, 104, 52, 118, (200, 60, 50))
    p.shape([(52, 108), (150, 92), (160, 96)], (240, 230, 170))
    p.stroke([(20, 132), (300, 132)], (200, 215, 230), 2)
    return p.finish()


def gambia(w, h):
    """Election day: a queue of voters waits by a row of ballot drums under
    a baobab tree."""
    p = Scene(w, h)
    p.gradient((240, 226, 192), (212, 194, 148), 140)
    p.disc(286, 24, 12, (255, 210, 90))
    # baobab tree, right
    p.box(252, 46, 262, 104, (96, 72, 48))
    p.shape([(236, 52), (252, 34), (258, 20), (266, 34), (282, 48), (268, 56),
             (252, 52)], (110, 140, 70))
    p.shape([(240, 60), (258, 44), (276, 58), (262, 66), (246, 66)],
            (110, 140, 70))
    p.floor(104, (168, 138, 96))
    # queue of three voters
    for x in (36, 66, 96):
        p.disc(x + 8, 66, 8, (40, 34, 30))
        p.shape([(x, 104), (x + 4, 74), (x + 12, 74), (x + 16, 104)],
                (46, 52, 74))
    # row of three ballot drums
    for x in (140, 178, 216):
        p.box(x, 72, x + 30, 104, (150, 152, 158))
        p.oval(x - 2, 66, x + 32, 78, (190, 192, 196))
        p.oval(x + 8, 69, x + 22, 75, (60, 62, 66))
    # a marble dropping into the first drum
    p.disc(155, 52, 6, (30, 90, 170))
    p.stroke([(155, 30), (155, 42)], (120, 120, 120), 1)
    return p.finish()


def reko_diq(w, h):
    """The open pit at dusk, seen from the side: terraced benches, a dump
    truck on a bench, a watchtower with its floodlight on."""
    p = Scene(w, h)
    p.gradient((216, 196, 158), (186, 162, 120), 70)
    # mountain wall behind
    p.shape([(0, 70), (70, 34), (140, 62), (210, 30), (280, 60), (320, 44),
             (320, 140), (0, 140)], (122, 104, 82))
    # terraced benches stepping down to the pit floor
    for i, (y0, y1, c) in enumerate(((70, 88, (146, 96, 52)),
                                     (88, 104, (128, 82, 44)),
                                     (104, 120, (112, 70, 38)),
                                     (120, 136, (96, 60, 34)))):
        p.box(40 + i * 6, y0, 300 - i * 6, y1, c)
    # dump truck on the second bench
    p.box(150, 76, 196, 92, (40, 44, 52))
    p.box(196, 82, 210, 92, (40, 44, 52))
    p.disc(162, 94, 6, (20, 20, 24))
    p.disc(188, 94, 6, (20, 20, 24))
    # watchtower with floodlight, left
    p.box(52, 40, 60, 104, (60, 48, 36))
    p.box(44, 32, 68, 42, (60, 48, 36))
    p.shape([(68, 36), (120, 26), (126, 32)], (255, 240, 170))
    p.disc(66, 36, 4, (255, 240, 170))
    # dust over the pit floor
    p.oval(220, 118, 300, 134, (220, 205, 170))
    return p.finish()


def gaza_storm(w, h):
    """The flooded camp: tents stand in grey water, their shapes reflected
    below, rain falling through a low sky."""
    p = Scene(w, h)
    p.gradient((112, 114, 126), (146, 148, 156), 76)
    # low storm clouds
    for cx, cy, r in ((70, 24, 32), (160, 16, 40), (250, 26, 34), (300, 18, 28)):
        p.oval(cx - r, cy - r * 0.55, cx + r, cy + r * 0.55, (96, 98, 110))
    # rain
    for x in range(10, 320, 26):
        p.stroke([(x, 58), (x - 8, 88)], (168, 178, 192), 1)
    # flood water fills the lower half; tents reflected in it
    p.box(0, 76, 320, 140, (104, 134, 164))
    for yy in (92, 108, 124):
        p.stroke([(0, yy), (320, yy)], (166, 192, 214), 1)
    # tents above the waterline, tilted by the storm
    for x, tilt, c in ((36, -6, (216, 203, 176)), (128, 5, (200, 186, 158)),
                       (222, -4, (216, 203, 176))):
        p.shape([(x, 92), (x + 26, 92 - 26 + tilt), (x + 52, 92)], c,
                outline=(90, 80, 66))
        p.stroke([(x + 26, 92 - 26 + tilt), (x + 26, 92)], (90, 80, 66), 1)
    # their reflections, fainter, upside down in the water
    for x, c in ((36, (170, 160, 140)), (128, (160, 148, 128)),
                 (222, (170, 160, 140))):
        p.shape([(x, 96), (x + 26, 96 + 18), (x + 52, 96)], c)
    # a leaning pole in the water
    p.stroke([(290, 56), (300, 100)], (70, 60, 50), 2)
    return p.finish()


def tunnel_fire(w, h):
    """From the road: the tunnel mouth glows orange, a truck waits ahead,
    an emergency light bar flashes above the smoke."""
    p = Scene(w, h)
    p.gradient((52, 52, 62), (96, 94, 98), 140)
    # mountain mass
    p.shape([(0, 140), (0, 60), (90, 18), (200, 30), (320, 12), (320, 140)],
            (44, 44, 52))
    # road in perspective
    p.shape([(0, 140), (96, 96), (224, 96), (320, 140)], (70, 70, 78))
    p.stroke([(0, 140), (110, 96)], (220, 220, 210), 1)
    p.stroke([(320, 140), (210, 96)], (220, 220, 210), 1)
    p.stroke([(160, 140), (160, 96)], (200, 200, 190), 1)
    # tunnel mouth with fire glow
    p.oval(108, 52, 212, 100, (30, 28, 34))
    p.oval(124, 64, 196, 100, (255, 130, 30))
    p.oval(138, 76, 182, 100, (255, 205, 90))
    _flame(p, 160, 100, 1.0)
    # truck from behind, stopped on the road
    p.box(228, 104, 272, 128, (30, 32, 38))
    p.box(272, 110, 286, 128, (30, 32, 38))
    p.box(236, 112, 248, 118, (255, 80, 60))
    p.box(256, 112, 268, 118, (255, 80, 60))
    # emergency light bar above the tunnel + smoke
    p.box(138, 40, 182, 46, (30, 30, 36))
    p.disc(148, 43, 4, (255, 60, 50))
    p.disc(172, 43, 4, (60, 140, 255))
    p.plume(160, 4, 40, 28, (110, 108, 108, 160))
    return p.finish()


def sarov(w, h):
    """The research centre at night: blocky halls, a tower with a red
    beacon, searchlights crossing, smoke over the fence."""
    p = Scene(w, h)
    p.gradient((24, 28, 48), (64, 60, 78), 96)
    # stars
    for sx, sy in ((26, 16), (80, 26), (140, 12), (230, 20), (296, 14)):
        p.disc(sx, sy, 1, (210, 215, 225))
    # searchlight beams
    p.shape([(60, 96), (150, 20), (168, 26)], (240, 232, 170))
    p.shape([(280, 96), (200, 24), (186, 30)], (240, 232, 170))
    # facility halls
    p.box(24, 70, 110, 118, (52, 54, 62))
    p.box(120, 82, 180, 118, (62, 64, 72))
    p.box(230, 66, 300, 118, (52, 54, 62))
    for x in (36, 54, 72, 90):
        p.box(x, 80, x + 8, 90, (220, 200, 120))
    for x in (242, 260, 278):
        p.box(x, 76, x + 8, 86, (220, 200, 120))
    # tower with red beacon
    p.box(186, 40, 198, 118, (60, 62, 70))
    p.disc(192, 36, 5, (255, 60, 50))
    p.disc(192, 36, 9, (255, 120, 90))
    # smoke over the middle hall + fence
    p.plume(150, 10, 78, 30, (96, 94, 96, 170))
    for x in range(10, 320, 22):
        p.stroke([(x, 118), (x, 132)], (30, 30, 36), 1)
    p.stroke([(0, 120), (320, 120)], (30, 30, 36), 1)
    p.floor(132, (38, 38, 44))
    return p.finish()


def kyiv_skyline(w, h):
    """Apartment blocks at dusk: one tower stands damaged, smoke rising,
    car headlights on the street below."""
    p = Scene(w, h)
    p.gradient((168, 162, 178), (210, 196, 178), 140)
    p.disc(286, 26, 12, (255, 214, 140))
    # skyline blocks
    for x, wt, ht, c in ((10, 52, 62, (96, 104, 122)), (68, 44, 78, (110, 118, 136)),
                         (118, 58, 88, (90, 98, 116)), (182, 46, 70, (104, 112, 130)),
                         (234, 54, 82, (92, 100, 118)), (292, 28, 58, (104, 112, 130))):
        p.box(x, 122 - ht, x + wt, 122, c)
        for wy in range(122 - ht + 8, 118, 14):
            for wx in range(x + 6, x + wt - 6, 12):
                p.box(wx, wy, wx + 6, wy + 8, (220, 200, 120))
    # damaged tower: jagged top, smoke, orange glow at the break
    p.shape([(118, 34), (130, 44), (140, 36), (152, 46), (164, 38), (176, 46),
             (176, 122), (118, 122)], (70, 76, 90))
    p.oval(138, 40, 168, 56, (255, 150, 40))
    p.plume(150, 2, 40, 24, (80, 80, 84, 165))
    # street + cars with headlights
    p.floor(122, (64, 64, 68))
    for x, c in ((40, (200, 60, 50)), (220, (40, 90, 160))):
        p.box(x, 126, x + 34, 136, c)
        p.disc(x + 8, 137, 3, (20, 20, 24))
        p.disc(x + 26, 137, 3, (20, 20, 24))
    p.disc(76, 131, 3, (255, 240, 170))
    p.disc(218, 131, 3, (255, 240, 170))
    return p.finish()


ILLUSTRATIONS = {
    "hormuz": hormuz,
    "papua": papua,
    "forthood": fort_hood,
    "waltz": waltz,
    "mercosur": mercosur,
    "shadowfleet": shadow_fleet,
    "gambia": gambia,
    "rekodiq": reko_diq,
    "gaza": gaza_storm,
    "tunnel": tunnel_fire,
    "sarov": sarov,
    "kyiv": kyiv_skyline,
}
