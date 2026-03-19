from manim import *

config.background_color = WHITE


def build_polea_movil(scene, offset=ORIGIN, scale=1.0):
    R = 0.45 * scale
    s = scale

    techo = Line(
        np.array([-1.5 * s, 2.5 * s, 0]) + offset,
        np.array([1.5 * s, 2.5 * s, 0]) + offset,
        color=BLACK
    )
    marcas = VGroup(*[
        Line(ORIGIN, DOWN * 0.2 * s + LEFT * 0.2 * s, color=BLACK)
        .shift(techo.get_start() + RIGHT * i * 0.3 * s)
        for i in range(11)
    ])

    PF = np.array([-0.8 * s, 1.6 * s, 0]) + offset
    polea_fija = Circle(radius=R, color=BLACK, fill_opacity=0).move_to(PF)
    eje_fija = Dot(PF, color=BLACK, radius=0.06 * s)
    soporte_fija = Line(np.array([-0.8 * s, 2.5 * s, 0]) + offset, PF, color=BLACK)

    PM = np.array([0.8 * s, -0.2 * s, 0]) + offset
    polea_movil = Circle(radius=R, color=BLACK, fill_opacity=0).move_to(PM)
    eje_movil = Dot(PM, color=BLACK, radius=0.06 * s)

    px_der_movil = PM[0] + R
    cuerda_techo_movil = Line(
        np.array([px_der_movil, 2.5 * s + offset[1], 0]),
        np.array([px_der_movil, PM[1], 0]),
        color=BLACK
    )
    cuerda_movil_fija = Line(PM + LEFT * R, PF + RIGHT * R, color=BLACK)

    punto_inicio_F = PF + LEFT * R
    dir_cable = np.array([-1.0, -0.7, 0])
    dir_cable = dir_cable / np.linalg.norm(dir_cable)
    punto_F = punto_inicio_F + dir_cable * 2.2 * s

    cuerda_fija_F = Line(punto_inicio_F, punto_F, color=BLACK)
    flecha_F = Arrow(punto_F, punto_F + dir_cable * 0.75 * s, color=BLACK, buff=0, stroke_width=4)
    etiq_F = Text("F", font_size=int(24 * s), color=BLACK)
    etiq_F.next_to(flecha_F.get_end(), DOWN + LEFT, buff=0.1 * s)

    cuerda_carga = Line(PM + DOWN * R, PM + DOWN * R * 2.2, color=BLACK)
    peso = Square(side_length=0.65 * s, color=BLACK, fill_opacity=0)
    peso.next_to(cuerda_carga.get_end(), DOWN, buff=0)
    etiq_W = Text("W", font_size=int(24 * s), color=BLACK)
    etiq_W.next_to(peso, RIGHT, buff=0.12 * s)
    flecha_W = Arrow(peso.get_bottom(), peso.get_bottom() + DOWN * 0.6 * s, color=BLACK, buff=0, stroke_width=4)

    objects = dict(
        techo=techo, marcas=marcas,
        soporte_fija=soporte_fija, polea_fija=polea_fija, eje_fija=eje_fija,
        polea_movil=polea_movil, eje_movil=eje_movil,
        cuerda_techo_movil=cuerda_techo_movil, cuerda_movil_fija=cuerda_movil_fija,
        cuerda_fija_F=cuerda_fija_F, cuerda_carga=cuerda_carga,
        peso=peso, etiq_W=etiq_W, flecha_W=flecha_W,
        flecha_F=flecha_F, etiq_F=etiq_F,
        PF=PF, PM=PM, px_der_movil=px_der_movil,
        punto_inicio_F=punto_inicio_F, punto_F=punto_F, dir_cable=dir_cable,
        R=R, s=s, offset=offset
    )

    scene.play(
        Create(techo), Create(marcas),
        Create(soporte_fija), Create(polea_fija), Create(eje_fija),
        Create(polea_movil), Create(eje_movil),
        Create(cuerda_techo_movil), Create(cuerda_movil_fija),
        Create(cuerda_fija_F), Create(cuerda_carga),
        Create(peso), Write(etiq_W), Create(flecha_W),
        Create(flecha_F), Write(etiq_F),
    )

    return objects


def animate_polea_movil(scene, objects):
    R = objects['R']
    s = objects['s']
    offset = objects['offset']
    PF = objects['PF']
    PM = objects['PM']
    px_der_movil = objects['px_der_movil']
    punto_inicio_F = objects['punto_inicio_F']
    punto_F = objects['punto_F']
    dir_cable = objects['dir_cable']

    subida = UP * 1.2 * s
    punto_F_nuevo = punto_F + dir_cable * 1.2 * s

    grupo_movil = VGroup(
        objects['polea_movil'], objects['eje_movil'],
        objects['cuerda_carga'], objects['peso'],
        objects['etiq_W'], objects['flecha_W']
    )
    grupo_flecha = VGroup(objects['flecha_F'], objects['etiq_F'])

    return [
        grupo_movil.animate.shift(subida),
        objects['cuerda_fija_F'].animate.put_start_and_end_on(punto_inicio_F, punto_F_nuevo),
        grupo_flecha.animate.shift(dir_cable * 1.2 * s),
        objects['cuerda_techo_movil'].animate.put_start_and_end_on(
            np.array([px_der_movil, 2.5 * s + offset[1], 0]),
            np.array([px_der_movil, PM[1] + subida[1], 0])
        ),
        objects['cuerda_movil_fija'].animate.put_start_and_end_on(
            PM + LEFT * R + subida,
            PF + RIGHT * R
        ),
    ]


class PoleyaMovil(Scene):
    def construct(self):
        titulo = Text("Polea Móvil", font_size=40, color=BLACK)
        titulo.to_edge(UP, buff=0.4)
        self.play(Write(titulo))
        self.wait(0.5)

        objects = build_polea_movil(self, offset=ORIGIN, scale=1.0)
        self.wait(0.5)
        self.play(*animate_polea_movil(self, objects), run_time=2.5, rate_func=smooth)
        self.wait(2)