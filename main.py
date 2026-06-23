import numpy as np
from manim import *

class AllDerivations(Scene):
    def construct(self):
        # ============ INTRO ============
        # Please read repository description first, as why I made this in the first place.
        title = Text("Derivation of Statistical Formulas\nfor Grouped Data", font_size=40, color=GOLD)
        subtitle = Text("Mean · Mode · Median", font_size=28, color=BLUE)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(subtitle, shift=UP))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))

        # ============ DATA TABLE ============
        self.show_data_table()
        self.wait(1)
        self.clear()

        # ============ MEAN ============
        self.derive_mean()
        self.clear()

        # ============ MODE ============
        self.derive_mode()
        self.clear()

        # ============ MEDIAN ============
        self.derive_median()
        self.clear()

        # ============ SUMMARY ============
        self.show_summary()

    def show_data_table(self):
        title = Text("Sample Grouped Frequency Distribution", font_size=28, color=GOLD).to_edge(UP)
        self.play(Write(title))

        data = [
            ["10 – 20", "3", "15"],
            ["20 – 30", "5", "25"],
            ["30 – 40", "8", "35"],
            ["40 – 50", "12", "45"],
            ["50 – 60", "10", "55"],
            ["60 – 70", "7", "65"],
            ["70 – 80", "5", "75"],
        ]
        table = Table(
            data,
            col_labels=[Text("Class", font_size=18), Text("Freq (f)", font_size=18), Text("Midpoint (x)", font_size=18)],
            include_outer_lines=True,
            line_config={"stroke_width": 1},
            element_to_mobject_config={"font_size": 18},
        ).scale(0.75).shift(DOWN * 0.3)

        self.play(Create(table), run_time=2)

        note = MathTex(r"N = \sum f = 50", font_size=24, color=YELLOW).next_to(table, DOWN)
        self.play(Write(note))
        self.wait(2)

    # ---------- HISTOGRAM HELPER ----------
    def build_histogram(self, ax, frequencies, boundaries, colors):
        bars = VGroup()
        for i, (freq, color) in enumerate(zip(frequencies, colors)):
            bl = np.array(ax.c2p(boundaries[i], 0))
            tr = np.array(ax.c2p(boundaries[i + 1], freq))
            rect = Rectangle(
                width=abs(tr[0] - bl[0]),
                height=abs(tr[1] - bl[1]),
                fill_color=color,
                fill_opacity=0.5,
                stroke_color=WHITE,
                stroke_width=1.5,
            )
            rect.move_to((bl + tr) / 2)
            bars.add(rect)
        return bars

    # ===================== MEAN =====================
    def derive_mean(self):
        title = Text("Part 1 — Derivation of the Mean", font_size=32, color=BLUE).to_edge(UP)
        self.play(Write(title))

        freqs = [3, 5, 8, 12, 10, 7, 5]
        bounds = [10, 20, 30, 40, 50, 60, 70, 80]
        mids = [15, 25, 35, 45, 55, 65, 75]
        colors = [RED_E, ORANGE, YELLOW, GREEN, TEAL, BLUE, PURPLE]

        ax = Axes(
            x_range=[10, 80, 10],
            y_range=[0, 14, 2],
            x_length=8,
            y_length=4,
            axis_config={"include_numbers": True, "font_size": 18},
            x_axis_config={"numbers_to_include": bounds},
        ).shift(DOWN * 0.5 + LEFT * 0.5)

        x_label = Text("x", font_size=20).next_to(ax.x_axis, RIGHT, buff=0.1)
        y_label = Text("f", font_size=20).next_to(ax.y_axis, UP, buff=0.1)

        self.play(Create(ax), Write(x_label), Write(y_label))

        bars = self.build_histogram(ax, freqs, bounds, colors)
        self.play(
            LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.12),
            run_time=1.5,
        )

        # Midpoint dots with fx labels
        dot_group = VGroup()
        fx_group = VGroup()
        for i, (m, f, c) in enumerate(zip(mids, freqs, colors)):
            d = Dot(ax.c2p(m, f), radius=0.05, color=c)
            dot_group.add(d)
            lbl = MathTex(
                str(f) + r"\!\times\!" + str(m),
                font_size=12, color=c,
            )
            lbl.next_to(bars[i], UP, buff=0.05)
            fx_group.add(lbl)

        self.play(FadeIn(dot_group), FadeIn(fx_group))
        self.wait(0.5)

        # Highlight one bar to explain concept
        highlight = SurroundingRectangle(bars[3], color=YELLOW, buff=0.03)
        explain = MathTex(r"f_4 \times x_4 = 12 \times 45 = 540", font_size=20, color=YELLOW)
        explain.next_to(bars[3], UR, buff=0.2)
        self.play(Create(highlight), Write(explain))
        self.wait(1)
        self.play(FadeOut(highlight), FadeOut(explain))

        # Balance-point triangle at the mean
        mean_val = sum(f * x for f, x in zip(freqs, mids)) / sum(freqs)
        tri = Triangle(fill_color=RED, fill_opacity=1, stroke_color=RED).scale(0.15)
        tri.move_to(np.array(ax.c2p(mean_val, 0)) + DOWN * 0.25)
        mean_dash = DashedLine(
            ax.c2p(mean_val, 0), ax.c2p(mean_val, 13),
            color=RED, stroke_width=1.5,
        )
        mean_sym = MathTex(r"\bar{x}", font_size=24, color=RED).next_to(mean_dash, UP, buff=0.05)

        balance_text = Text("Mean = Balance Point", font_size=18, color=RED)
        balance_text.next_to(tri, DOWN, buff=0.3)

        self.play(FadeIn(tri), Create(mean_dash), Write(mean_sym), Write(balance_text))
        self.wait(1)
        self.play(FadeOut(balance_text))

        # Shrink graph left
        graph_group = VGroup(ax, bars, dot_group, fx_group, tri, mean_dash, mean_sym, x_label, y_label)
        self.play(graph_group.animate.scale(0.55).to_edge(LEFT).shift(UP * 0.2))

        # Derivation column
        d_title = Text("Derivation:", font_size=22, color=BLUE)
        d_title.to_edge(RIGHT, buff=1.5).shift(UP * 2.5)
        self.play(Write(d_title))

        steps = VGroup(
            MathTex(r"\text{Ungrouped: } \bar{x}=\frac{\sum x_i}{N}", font_size=18),
            MathTex(r"\text{Each midpoint } x_i \text{ repeats } f_i \text{ times}", font_size=18),
            MathTex(r"\Rightarrow \sum x_i = \sum f_i \, x_i", font_size=20),
            MathTex(r"\text{and } N = \sum f_i", font_size=18),
        )
        steps.arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        steps.next_to(d_title, DOWN, aligned_edge=LEFT, buff=0.25)
        for s in steps:
            self.play(Write(s), run_time=0.6)

        final = MathTex(
            r"\boxed{\bar{x}=\frac{\sum f_i \, x_i}{\sum f_i}=\frac{\sum f_i \, x_i}{N}}",
            font_size=24, color=GREEN,
        )
        final.next_to(steps, DOWN, buff=0.3)
        fbox = SurroundingRectangle(final, color=GREEN, buff=0.12)
        self.play(Write(final), Create(fbox))

        num = MathTex(r"= \frac{2250}{50} = 45", font_size=20, color=YELLOW)
        num.next_to(fbox, DOWN, buff=0.2)
        self.play(Write(num))
        self.wait(3)

    # ===================== MODE =====================
    def derive_mode(self):
        title = Text("Part 2 — Derivation of the Mode", font_size=32, color=BLUE).to_edge(UP)
        self.play(Write(title))

        freqs = [3, 5, 8, 12, 10, 7, 5]
        bounds = [10, 20, 30, 40, 50, 60, 70, 80]
        colors = [RED_E, ORANGE, YELLOW, GREEN, TEAL, BLUE, PURPLE]

        ax = Axes(
            x_range=[10, 80, 10],
            y_range=[0, 14, 2],
            x_length=9,
            y_length=4.5,
            axis_config={"include_numbers": True, "font_size": 18},
            x_axis_config={"numbers_to_include": bounds},
        ).shift(DOWN * 0.4)
        self.play(Create(ax))

        bars = self.build_histogram(ax, freqs, bounds, colors)
        self.play(
            LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.12),
            run_time=1.5,
        )

        # Highlight modal class
        hl = SurroundingRectangle(bars[3], color=YELLOW, buff=0, stroke_width=3)
        modal_text = Text("Modal Class (highest f)", font_size=16, color=YELLOW)
        modal_text.next_to(bars[3], UP, buff=0.4)
        self.play(Create(hl), Write(modal_text))
        self.wait(0.5)
        self.play(FadeOut(modal_text))

        f1l = MathTex(r"f_1=8", font_size=16, color=YELLOW).next_to(bars[2], UP, buff=0.05)
        fml = MathTex(r"f_m=12", font_size=16, color=GREEN).next_to(bars[3], UP, buff=0.05)
        f2l = MathTex(r"f_2=10", font_size=16, color=YELLOW).next_to(bars[4], UP, buff=0.05)
        self.play(Write(f1l), Write(fml), Write(f2l))

        L, h, fm, f1, f2 = 40, 10, 12, 8, 10

        # Diagonal construction
        P = np.array(ax.c2p(L, fm))
        Q = np.array(ax.c2p(L + h, fm))
        R = np.array(ax.c2p(L, f1))
        S = np.array(ax.c2p(L + h, f2))

        d1 = Line(P, S, color=RED, stroke_width=3)
        d2 = Line(R, Q, color=BLUE_B, stroke_width=3)

        d1_lbl = Text("Line 1", font_size=12, color=RED).next_to(d1.get_center(), UL, buff=0.1)
        d2_lbl = Text("Line 2", font_size=12, color=BLUE_B).next_to(d2.get_center(), UR, buff=0.1)

        self.play(Create(d1), Create(d2), Write(d1_lbl), Write(d2_lbl))
        self.wait(0.5)

        delta1 = fm - f1  # 4
        delta2 = fm - f2  # 2
        mode_x = L + h * delta1 / (delta1 + delta2)
        mode_y = fm + (f2 - fm) / h * (mode_x - L)

        ip = np.array(ax.c2p(mode_x, mode_y))
        idot = Dot(ip, color=YELLOW, radius=0.07)
        perp = DashedLine(ip, ax.c2p(mode_x, 0), color=YELLOW, stroke_width=2)
        mdot = Dot(ax.c2p(mode_x, 0), color=YELLOW, radius=0.07)
        mlbl = MathTex(r"\text{Mode}", font_size=16, color=YELLOW).next_to(mdot, DOWN, buff=0.12)
        self.play(Create(idot), Create(perp), Create(mdot), Write(mlbl))
        self.wait(0.5)

        graph = VGroup(ax, bars, hl, f1l, fml, f2l, d1, d2, d1_lbl, d2_lbl, idot, perp, mdot, mlbl)
        self.play(graph.animate.scale(0.5).to_edge(LEFT).shift(UP * 0.3))

        dt = Text("Derivation (Similar Triangles):", font_size=20, color=BLUE)
        dt.to_edge(RIGHT, buff=0.7).shift(UP * 2.8)
        self.play(Write(dt))

        # Draw the explanatory similar-triangle diagram
        tri_group = VGroup()
        # Simplified diagram showing the two triangles
        tri_origin = np.array([2.5, 0.5, 0])

        pA = tri_origin + LEFT * 1.5
        pB = tri_origin + RIGHT * 1.5
        pTop_l = tri_origin + LEFT * 1.5 + UP * 2.0   # Δ1 height
        pTop_r = tri_origin + RIGHT * 1.5 + UP * 1.0  # Δ2 height

        tri_base = Line(pA, pB, color=WHITE, stroke_width=2)
        tri_left = Line(pA, pTop_l, color=WHITE, stroke_width=1.5)
        tri_right = Line(pB, pTop_r, color=WHITE, stroke_width=1.5)

        diag_1 = Line(pTop_l, pB, color=RED, stroke_width=2.5)
        diag_2 = Line(pA, pTop_r, color=BLUE_B, stroke_width=2.5)

        # Intersection
        # parametric: pTop_l + t*(pB - pTop_l) = pA + s*(pTop_r - pA)
        # Solving: t = Δ1/(Δ1+Δ2) for x-proportion
        t_val = delta1 / (delta1 + delta2)
        pInter = pTop_l + t_val * (pB - pTop_l)
        inter_d = Dot(pInter, color=YELLOW, radius=0.06)
        perp_d = DashedLine(pInter, np.array([pInter[0], pA[1], 0]), color=YELLOW, stroke_width=1.5)

        # Labels
        d_lbl = MathTex(r"d", font_size=16, color=ORANGE)
        d_lbl.next_to(Line(pA, np.array([pInter[0], pA[1], 0])), DOWN, buff=0.05)
        hd_lbl = MathTex(r"h-d", font_size=16, color=ORANGE)
        hd_lbl.next_to(Line(np.array([pInter[0], pA[1], 0]), pB), DOWN, buff=0.05)
        d1_height = MathTex(r"\Delta_1", font_size=16, color=RED).next_to(tri_left, LEFT, buff=0.05)
        d2_height = MathTex(r"\Delta_2", font_size=16, color=BLUE_B).next_to(tri_right, RIGHT, buff=0.05)
        h_lbl = MathTex(r"h", font_size=16, color=WHITE).next_to(tri_base, DOWN, buff=0.15)

        tri_group.add(tri_base, tri_left, tri_right, diag_1, diag_2, inter_d, perp_d,
                      d_lbl, hd_lbl, d1_height, d2_height, h_lbl)
        tri_group.scale(0.7).next_to(dt, DOWN, buff=0.25).shift(LEFT * 0.3)

        self.play(
            LaggedStart(
                Create(tri_base), Create(tri_left), Create(tri_right),
                Create(diag_1), Create(diag_2),
                Create(inter_d), Create(perp_d),
                Write(d_lbl), Write(hd_lbl), Write(d1_height), Write(d2_height), Write(h_lbl),
                lag_ratio=0.1,
            ),
            run_time=2,
        )
        self.wait(0.5)

        steps = VGroup(
            MathTex(r"\Delta_1 = f_m - f_1", font_size=17),
            MathTex(r"\Delta_2 = f_m - f_2", font_size=17),
            MathTex(r"\frac{d}{h-d}=\frac{\Delta_1}{\Delta_2}", font_size=19, color=YELLOW),
            MathTex(r"d\,\Delta_2 = (h-d)\,\Delta_1", font_size=17),
            MathTex(r"d(\Delta_1+\Delta_2) = h\,\Delta_1", font_size=17),
            MathTex(r"d = \frac{h\,\Delta_1}{\Delta_1+\Delta_2}", font_size=19),
        )
        steps.arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        steps.next_to(tri_group, DOWN, buff=0.2).align_to(tri_group, LEFT)
        for s in steps:
            self.play(Write(s), run_time=0.5)

        final = MathTex(
            r"\boxed{\text{Mode}=L+\frac{\Delta_1}{\Delta_1+\Delta_2} \times h}",
            font_size=22, color=GREEN,
        )
        final.next_to(steps, DOWN, buff=0.2)
        fb = SurroundingRectangle(final, color=GREEN, buff=0.1)
        self.play(Write(final), Create(fb))

        chk = MathTex(r"= 40+\frac{4}{6}\times10 = 46.\overline{6}", font_size=18, color=YELLOW)
        chk.next_to(fb, DOWN, buff=0.12)
        self.play(Write(chk))
        self.wait(3)

    # ===================== MEDIAN =====================
    def derive_median(self):
        title = Text("Part 3 — Derivation of the Median", font_size=32, color=BLUE).to_edge(UP)
        self.play(Write(title))

        freqs = [3, 5, 8, 12, 10, 7, 5]
        bounds = [10, 20, 30, 40, 50, 60, 70, 80]
        cf = [3, 8, 16, 28, 38, 45, 50]
        N = 50

        ax = Axes(
            x_range=[10, 80, 10],
            y_range=[0, 55, 5],
            x_length=8,
            y_length=5,
            axis_config={"include_numbers": True, "font_size": 16},
            x_axis_config={"numbers_to_include": bounds},
            y_axis_config={"numbers_to_include": list(range(0, 55, 10))},
        ).shift(DOWN * 0.3)

        x_label = Text("x", font_size=18).next_to(ax.x_axis, RIGHT, buff=0.1)
        y_label = Text("CF", font_size=18).next_to(ax.y_axis, UP, buff=0.1)

        self.play(Create(ax), Write(x_label), Write(y_label))

        # Ogive
        pts = [(10, 0)] + [(bounds[i + 1], cf[i]) for i in range(7)]
        coords = [np.array(ax.c2p(x, y)) for x, y in pts]
        dots = VGroup(*[Dot(c, radius=0.05, color=YELLOW) for c in coords])
        lines = VGroup(*[
            Line(coords[i], coords[i + 1], color=YELLOW, stroke_width=2.5)
            for i in range(len(coords) - 1)
        ])

        ogive_lbl = Text("Ogive (Less-than)", font_size=16, color=YELLOW)
        ogive_lbl.next_to(dots[-1], UR, buff=0.1)

        self.play(Create(dots), Create(lines), Write(ogive_lbl), run_time=1.5)

        # N/2 line
        n2 = N / 2
        n2_line = DashedLine(
            ax.c2p(10, n2), ax.c2p(80, n2),
            color=RED, stroke_width=1.5,
        )
        n2_lbl = MathTex(r"\frac{N}{2}=25", font_size=18, color=RED)
        n2_lbl.next_to(ax.c2p(10, n2), LEFT, buff=0.1)
        self.play(Create(n2_line), Write(n2_lbl))

        # Median intersection
        med = 40 + (25 - 16) / 12 * 10  # 47.5
        ip = np.array(ax.c2p(med, n2))
        idot = Dot(ip, color=GREEN, radius=0.07)
        hl_line = DashedLine(ax.c2p(10, n2), ip, color=GREEN, stroke_width=1.5)
        vl_line = DashedLine(ip, ax.c2p(med, 0), color=GREEN, stroke_width=1.5)
        md = Dot(ax.c2p(med, 0), color=GREEN, radius=0.07)
        ml = MathTex(r"\text{Median}", font_size=16, color=GREEN)
        ml.next_to(md, DOWN, buff=0.12)

        self.play(Create(hl_line), Create(idot))
        self.play(Create(vl_line), Create(md), Write(ml))

        # Highlight median-class segment
        seg = Line(
            ax.c2p(40, 16), ax.c2p(50, 28),
            color=WHITE, stroke_width=5,
        )
        seg_lbl = Text("Median class segment", font_size=13, color=WHITE)
        seg_lbl.next_to(seg, RIGHT, buff=0.1)
        self.play(Create(seg), Write(seg_lbl))
        self.wait(1)

        graph = VGroup(
            ax, dots, lines, ogive_lbl, n2_line, n2_lbl,
            hl_line, vl_line, idot, md, ml, seg, seg_lbl, x_label, y_label,
        )
        self.play(graph.animate.scale(0.48).to_edge(LEFT).shift(UP * 0.5), FadeOut(title))

        # --- Zoomed similar-triangle diagram ---
        dt = Text("Linear Interpolation (Similar △):", font_size=18, color=BLUE)
        dt.to_edge(RIGHT, buff=0.5).shift(UP * 3)
        self.play(Write(dt))

        # Draw a clean right-triangle diagram
        origin = np.array([3.0, 1.0, 0])
        w = 3.5
        h_total = 2.5

        pA = origin  # (L, CF)
        pB = origin + RIGHT * w + UP * h_total  # (L+h, CF+f_m)
        pP_base = origin + RIGHT * (w * 9 / 12)  # d along base
        pP = origin + RIGHT * (w * 9 / 12) + UP * (h_total * 9 / 12)  # on line

        # The ogive segment
        seg_line = Line(pA, pB, color=YELLOW, stroke_width=3)
        seg_A = Dot(pA, color=WHITE, radius=0.05)
        seg_B = Dot(pB, color=WHITE, radius=0.05)
        seg_P = Dot(pP, color=GREEN, radius=0.06)

        # Horizontal from left to P
        pH = np.array([pA[0], pP[1], 0])
        h_dash = DashedLine(pH, pP, color=RED_B, stroke_width=1.5)
        # Vertical from P down to base level
        pV = np.array([pP[0], pA[1], 0])
        v_dash = DashedLine(pP, pV, color=RED_B, stroke_width=1.5)

        # Labels
        A_lbl = MathTex(r"(L,\;CF)", font_size=14).next_to(pA, DL, buff=0.08)
        B_lbl = MathTex(r"(L\!+\!h,\;CF\!+\!f_m)", font_size=14).next_to(pB, UR, buff=0.08)
        P_lbl = MathTex(r"\left(M,\;\frac{N}{2}\right)", font_size=14, color=GREEN).next_to(pP, RIGHT, buff=0.1)

        d_dim = MathTex(r"d", font_size=16, color=ORANGE).next_to(
            Line(pA, pV), DOWN, buff=0.05,
        )
        h_dim = MathTex(r"h", font_size=16, color=ORANGE).next_to(
            Line(pA, np.array([pB[0], pA[1], 0])), DOWN, buff=0.15,
        )
        dy_dim = MathTex(r"\frac{N}{2}\!-\!CF", font_size=12, color=ORANGE)
        dy_dim.next_to(h_dash, UP, buff=0.05)
        fm_dim = MathTex(r"f_m", font_size=16, color=ORANGE)
        fm_dim.next_to(Line(np.array([pB[0], pA[1], 0]), pB), RIGHT, buff=0.05)

        tri_grp = VGroup(
            seg_line, seg_A, seg_B, seg_P,
            h_dash, v_dash,
            A_lbl, B_lbl, P_lbl,
            d_dim, h_dim, dy_dim, fm_dim,
        )
        tri_grp.scale(0.85).next_to(dt, DOWN, buff=0.2)

        self.play(
            LaggedStart(
                Create(seg_line), Create(seg_A), Create(seg_B), Create(seg_P),
                Create(h_dash), Create(v_dash),
                Write(A_lbl), Write(B_lbl), Write(P_lbl),
                Write(d_dim), Write(h_dim), Write(dy_dim), Write(fm_dim),
                lag_ratio=0.08,
            ),
            run_time=2,
        )
        self.wait(0.5)

        # Derivation steps
        steps = VGroup(
            MathTex(r"\text{By similar triangles:}", font_size=16, color=YELLOW),
            MathTex(r"\frac{d}{h} = \frac{\frac{N}{2} - CF}{f_m}", font_size=20),
            MathTex(r"d = \frac{h\left(\frac{N}{2} - CF\right)}{f_m}", font_size=20),
            MathTex(r"\text{Median} = L + d", font_size=18),
        )
        steps.arrange(DOWN, aligned_edge=LEFT, buff=0.13)
        steps.next_to(tri_grp, DOWN, buff=0.25).align_to(tri_grp, LEFT)
        for s in steps:
            self.play(Write(s), run_time=0.5)

        final = MathTex(
            r"\boxed{\text{Median} = L + \frac{\frac{N}{2} - CF}{f_m} \times h}",
            font_size=22, color=GREEN,
        )
        final.next_to(steps, DOWN, buff=0.2)
        fb = SurroundingRectangle(final, color=GREEN, buff=0.1)
        self.play(Write(final), Create(fb))

        # Where definitions
        where = VGroup(
            MathTex(r"L = \text{lower boundary of median class}", font_size=13),
            MathTex(r"CF = \text{cum. freq. before median class}", font_size=13),
            MathTex(r"f_m = \text{frequency of median class}", font_size=13),
            MathTex(r"h = \text{class width}", font_size=13),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        where.next_to(fb, DOWN, buff=0.15)
        self.play(Write(where), run_time=1)

        chk = MathTex(
            r"= 40 + \frac{25 - 16}{12} \times 10 = 47.5",
            font_size=18, color=YELLOW,
        )
        chk.next_to(where, DOWN, buff=0.12)
        self.play(Write(chk))
        self.wait(3)

    # ===================== SUMMARY =====================
    def show_summary(self):
        title = Text("Summary of Formulas", font_size=36, color=GOLD).to_edge(UP)
        self.play(Write(title))

        mean_grp = VGroup(
            Text("Mean", font_size=28, color=BLUE),
            MathTex(r"\bar{x} = \frac{\sum f_i \, x_i}{N}", font_size=32),
        ).arrange(DOWN, buff=0.2)

        mode_grp = VGroup(
            Text("Mode", font_size=28, color=RED),
            MathTex(r"\text{Mo} = L + \frac{\Delta_1}{\Delta_1 + \Delta_2} \, h", font_size=32),
        ).arrange(DOWN, buff=0.2)

        median_grp = VGroup(
            Text("Median", font_size=28, color=GREEN),
            MathTex(r"\text{Md} = L + \frac{\frac{N}{2} - CF}{f_m} \, h", font_size=32),
        ).arrange(DOWN, buff=0.2)

        formulas = VGroup(mean_grp, mode_grp, median_grp).arrange(DOWN, buff=0.6).shift(DOWN * 0.3)

        boxes = VGroup(*[
            SurroundingRectangle(f, color=f[0].get_color(), buff=0.2, corner_radius=0.1)
            for f in formulas
        ])

        for f, b in zip(formulas, boxes):
            self.play(Write(f), Create(b), run_time=1)
            self.wait(0.5)

        # Final note
        note = Text(
            "All derived from geometric interpolation on histograms & ogives",
            font_size=16, color=GREY_B,
        ).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(note))
        self.wait(3)
