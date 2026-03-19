from manim import *

config.background_color = WHITE


def build_polea_fija(scene, offset=ORIGIN, scale=1.0):
    R = 0.45 * scale
    s = scale

    techo = Line(
        np.array([-1.0 * s, 2.5 * s, 0]) + offset,
        np.array([1.0 * s, 2.5 * s, 0]) + offset,
        color=BLACK
    )
    marcas = VGroup(*[
        Line(ORIGIN, DOWN * 0.2 * s + LEFT * 0.2 * s, color=BLACK)
        .shift(techo.get_start() + RIGHT * i * 0.25 * s)
        for i in range(9)
    ])

    centro = np.array([0, 1.8 * s, 0]) + offset
    polea = Circle(radius=R, color=BLACK, fill_opacity=0).move_to(centro)
    eje = Dot(centro, color=BLACK, radius=0.06 * s)
    soporte = Line(np.array([0, 2.5 * s, 0]) + offset, centro, color=BLACK)

    cuerda_izq = Line(centro + LEFT * R, centro + LEFT * R + DOWN * 2.8 * s, color=BLACK)
    cuerda_der = Line(centro + RIGHT * R, centro + RIGHT * R + DOWN * 2.8 * s, color=BLACK)

    peso = Square(side_length=0.65 * s, color=BLACK, fill_opacity=0)
    peso.next_to(cuerda_izq.get_end(), DOWN, buff=0)
    etiq_W = Text("W", font_size=int(24 * s), color=BLACK)
    etiq_W.next_to(peso, RIGHT, buff=0.12 * s)

    extremo = cuerda_der.get_end()
    flecha_F = Arrow(extremo, extremo + DOWN * 0.8 * s, color=BLACK, buff=0, stroke_width=4)
    etiq_F = Text("F", font_size=int(24 * s), color=BLACK)
    etiq_F.next_to(flecha_F, RIGHT, buff=0.12 * s)

    # Devuelve todos los objetos y datos necesarios para animar
    objects = dict(
        techo=techo, marcas=marcas, soporte=soporte, polea=polea, eje=eje,
        cuerda_izq=cuerda_izq, cuerda_der=cuerda_der,
        peso=peso, etiq_W=etiq_W, flecha_F=flecha_F, etiq_F=etiq_F,
        centro=centro, R=R, s=s
    )

    scene.play(
        Create(techo), Create(marcas),
        Create(soporte), Create(polea), Create(eje),
        Create(cuerda_izq), Create(cuerda_der),
        Create(peso), Write(etiq_W),
        Create(flecha_F), Write(etiq_F),
    )

    return objects


def animate_polea_fija(scene, objects):
    centro = objects['centro']
    R = objects['R']
    s = objects['s']
    peso = objects['peso']
    etiq_W = objects['etiq_W']
    cuerda_izq = objects['cuerda_izq']
    cuerda_der = objects['cuerda_der']
    flecha_F = objects['flecha_F']
    etiq_F = objects['etiq_F']

    subida = UP * 1.2 * s
    return [
        peso.animate.shift(subida),
        etiq_W.animate.shift(subida),
        cuerda_izq.animate.put_start_and_end_on(
            centro + LEFT * R,
            centro + LEFT * R + DOWN * 1.6 * s
        ),
        flecha_F.animate.shift(DOWN * 1.2 * s),
        etiq_F.animate.shift(DOWN * 1.2 * s),
        cuerda_der.animate.put_start_and_end_on(
            centro + RIGHT * R,
            centro + RIGHT * R + DOWN * 4.0 * s
        ),
    ]


class PoleyaFija(Scene):
    def construct(self):
        titulo = Text("Polea Fija", font_size=40, color=BLACK)
        titulo.to_edge(UP, buff=0.4)
        self.play(Write(titulo))
        self.wait(0.5)

        objects = build_polea_fija(self, offset=ORIGIN, scale=1.0)
        self.wait(0.5)
        self.play(*animate_polea_fija(self, objects), run_time=2.5, rate_func=smooth)
        self.wait(2)