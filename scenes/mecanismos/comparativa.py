from manim import *
from polea_fija import build_polea_fija, animate_polea_fija
from polea_movil import build_polea_movil, animate_polea_movil
from polea_compuesta import build_polea_compuesta, animate_polea_compuesta
from polipasto import build_polipasto, animate_polipasto

config.background_color = WHITE


class Comparativa(Scene):
    def construct(self):

        # ── TÍTULO ───────────────────────────────────────────────
        titulo = Text("Comparativa de Poleas", font_size=28, color=BLACK)
        titulo.to_edge(UP, buff=0.2)
        self.play(Write(titulo))
        self.wait(0.3)

        # ── ESCALA Y OFFSETS ─────────────────────────────────────
        scale = 0.5
        offsets = [
            np.array([-5.2, -0.3, 0]),
            np.array([-1.8, -0.3, 0]),
            np.array([1.5, -0.3, 0]),
            np.array([4.8, -0.3, 0]),
        ]
        nombres = ["Polea Fija", "Polea Móvil", "Polea Compuesta", "Polipasto"]

        # ── LABELS Y SEPARADORES ─────────────────────────────────
        labels = VGroup(*[
            Text(n, font_size=18, color=BLACK).move_to(np.array([offsets[i][0], -3.3, 0]))
            for i, n in enumerate(nombres)
        ])
        separadores = VGroup(*[
            Line(np.array([x, 3.2, 0]), np.array([x, -3.6, 0]), color=GRAY, stroke_width=0.8)
            for x in [-3.5, -0.2, 3.1]
        ])
        self.play(Create(separadores), Write(labels))
        self.wait(0.2)

        # ── CONSTRUCCIÓN SIMULTÁNEA ──────────────────────────────
        obj1 = build_polea_fija(self, offset=offsets[0], scale=scale)
        obj2 = build_polea_movil(self, offset=offsets[1], scale=scale)
        obj3 = build_polea_compuesta(self, offset=offsets[2], scale=scale)
        obj4 = build_polipasto(self, offset=offsets[3], scale=scale)
        self.wait(0.5)

        # ── ANIMACIÓN SIMULTÁNEA ─────────────────────────────────
        self.play(
            *animate_polea_fija(self, obj1),
            *animate_polea_movil(self, obj2),
            *animate_polea_compuesta(self, obj3),
            *animate_polipasto(self, obj4),
            run_time=2.5,
            rate_func=smooth
        )
        self.wait(2)