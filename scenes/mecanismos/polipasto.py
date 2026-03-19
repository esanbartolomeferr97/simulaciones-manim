from manim import *

config.background_color = WHITE


def build_polipasto(scene, offset=ORIGIN, scale=1.0):
    s = scale
    TY = 2.5 * s

    techo = Line(
        np.array([-2.2 * s, TY, 0]) + offset,
        np.array([2.2 * s, TY, 0]) + offset,
        color=BLACK
    )
    marcas = VGroup(*[
        Line(ORIGIN, DOWN * 0.2 * s + LEFT * 0.2 * s, color=BLACK)
        .shift(techo.get_start() + RIGHT * i * 0.27 * s)
        for i in range(17)
    ])

    R = 0.28 * s
    SEP = R / 2
    PASO_X = R
    PASO_Y = 2 * R + SEP * 3

    P1_Y = offset[1] - 1.5 * s
    P1 = np.array([-1.2 * s, P1_Y, 0]) + offset
    P2 = np.array([P1[0] + PASO_X, P1[1] + PASO_Y, 0])
    P3 = np.array([P2[0] + PASO_X, P2[1] + PASO_Y, 0])
    P4 = np.array([P3[0] + PASO_X, P3[1] + PASO_Y, 0])

    p4 = Circle(radius=R, color=BLACK, fill_opacity=0).move_to(P4)
    eje_p4 = Dot(P4, color=BLACK, radius=0.05 * s)
    sop_p4 = Line(P4 + UP * R, np.array([P4[0], TY + offset[1], 0]), color=BLACK)

    p1 = Circle(radius=R, color=BLACK, fill_opacity=0).move_to(P1)
    eje_p1 = Dot(P1, color=BLACK, radius=0.05 * s)
    p2 = Circle(radius=R, color=BLACK, fill_opacity=0).move_to(P2)
    eje_p2 = Dot(P2, color=BLACK, radius=0.05 * s)
    p3 = Circle(radius=R, color=BLACK, fill_opacity=0).move_to(P3)
    eje_p3 = Dot(P3, color=BLACK, radius=0.05 * s)

    ct1 = Line(np.array([P1[0] - R, TY + offset[1], 0]), P1 + LEFT * R, color=BLACK)
    ct2 = Line(np.array([P2[0] - R, TY + offset[1], 0]), P2 + LEFT * R, color=BLACK)
    ct3 = Line(np.array([P3[0] - R, TY + offset[1], 0]), P3 + LEFT * R, color=BLACK)

    c12 = Line(np.array([P2[0], P1[1], 0]), np.array([P2[0], P2[1] - R, 0]), color=BLACK)
    c23 = Line(np.array([P3[0], P2[1], 0]), np.array([P3[0], P3[1] - R, 0]), color=BLACK)
    c34 = Line(np.array([P4[0], P3[1], 0]), np.array([P4[0], P4[1] - R, 0]), color=BLACK)

    punto_F_ini = P4 + RIGHT * R
    punto_F_fin = np.array([P4[0] + R, P1[1] - 0.2 * s, 0])
    cab_F = Line(punto_F_ini, punto_F_fin, color=BLACK)
    flecha_F = Arrow(punto_F_fin, punto_F_fin + DOWN * 0.6 * s, color=BLACK, buff=0, stroke_width=3)
    etiq_F = Text("F", font_size=int(22 * s), color=BLACK)
    etiq_F.next_to(flecha_F.get_end(), RIGHT, buff=0.12 * s)

    cab_carga = Line(P1 + DOWN * R, P1 + DOWN * R * 2.0, color=BLACK)
    carga = Rectangle(width=0.8 * s, height=0.4 * s, color=BLACK, fill_opacity=0)
    carga.next_to(cab_carga.get_end(), DOWN, buff=0)
    etiq_W = Text("W", font_size=int(22 * s), color=BLACK)
    etiq_W.next_to(carga, RIGHT, buff=0.12 * s)
    flecha_W = Arrow(carga.get_bottom(), carga.get_bottom() + DOWN * 0.5 * s, color=BLACK, buff=0, stroke_width=3)

    objects = dict(
        techo=techo, marcas=marcas,
        p4=p4, eje_p4=eje_p4, sop_p4=sop_p4,
        p1=p1, eje_p1=eje_p1, p2=p2, eje_p2=eje_p2, p3=p3, eje_p3=eje_p3,
        ct1=ct1, ct2=ct2, ct3=ct3,
        c12=c12, c23=c23, c34=c34,
        cab_F=cab_F, flecha_F=flecha_F, etiq_F=etiq_F,
        cab_carga=cab_carga, carga=carga, etiq_W=etiq_W, flecha_W=flecha_W,
        P1=P1, P2=P2, P3=P3, P4=P4,
        punto_F_ini=punto_F_ini, punto_F_fin=punto_F_fin,
        R=R, SEP=SEP, PASO_Y=PASO_Y, s=s, TY=TY, offset=offset
    )

    scene.play(
        Create(techo), Create(marcas),
        Create(sop_p4), Create(p4), Create(eje_p4),
        Create(p1), Create(eje_p1),
        Create(p2), Create(eje_p2),
        Create(p3), Create(eje_p3),
        Create(ct1), Create(ct2), Create(ct3),
        Create(c12), Create(c23), Create(c34),
        Create(cab_F), Create(cab_carga),
        Create(carga), Write(etiq_W), Create(flecha_W),
        Create(flecha_F), Write(etiq_F),
    )

    return objects


def animate_polipasto(scene, objects):
    R = objects['R']
    SEP = objects['SEP']
    PASO_Y = objects['PASO_Y']
    s = objects['s']
    TY = objects['TY']
    offset = objects['offset']
    P1 = objects['P1']
    P2 = objects['P2']
    P3 = objects['P3']
    P4 = objects['P4']
    punto_F_ini = objects['punto_F_ini']
    punto_F_fin = objects['punto_F_fin']

    max_subida = PASO_Y - 2 * R - SEP
    subida = UP * min(0.35 * s, max_subida)

    grupo_movil = VGroup(
        objects['p1'], objects['eje_p1'],
        objects['p2'], objects['eje_p2'],
        objects['p3'], objects['eje_p3'],
        objects['carga'], objects['etiq_W'],
        objects['flecha_W'], objects['cab_carga']
    )
    grupo_flecha = VGroup(objects['flecha_F'], objects['etiq_F'])

    return [
        grupo_movil.animate.shift(subida),
        objects['ct1'].animate.put_start_and_end_on(
            np.array([P1[0] - R, TY + offset[1], 0]),
            P1 + LEFT * R + subida
        ),
        objects['ct2'].animate.put_start_and_end_on(
            np.array([P2[0] - R, TY + offset[1], 0]),
            P2 + LEFT * R + subida
        ),
        objects['ct3'].animate.put_start_and_end_on(
            np.array([P3[0] - R, TY + offset[1], 0]),
            P3 + LEFT * R + subida
        ),
        objects['c12'].animate.put_start_and_end_on(
            np.array([P2[0], P1[1] + subida[1], 0]),
            np.array([P2[0], P2[1] - R + subida[1], 0])
        ),
        objects['c23'].animate.put_start_and_end_on(
            np.array([P3[0], P2[1] + subida[1], 0]),
            np.array([P3[0], P3[1] - R + subida[1], 0])
        ),
        objects['c34'].animate.put_start_and_end_on(
            np.array([P4[0], P3[1] + subida[1], 0]),
            np.array([P4[0], P4[1] - R, 0])
        ),
        objects['cab_F'].animate.put_start_and_end_on(
            punto_F_ini,
            np.array([P4[0] + R, punto_F_fin[1] - subida[1], 0])
        ),
        grupo_flecha.animate.shift(DOWN * subida[1]),
    ]


class Polipasto(Scene):
    def construct(self):
        titulo = Text("Polipasto", font_size=40, color=BLACK)
        titulo.to_edge(UP, buff=0.4)
        self.play(Write(titulo))
        self.wait(0.5)

        objects = build_polipasto(self, offset=ORIGIN, scale=1.0)
        self.wait(0.5)
        self.play(*animate_polipasto(self, objects), run_time=2.5, rate_func=smooth)
        self.wait(2)