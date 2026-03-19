from manim import *

config.background_color = WHITE


def build_polea_compuesta(scene, offset=ORIGIN, scale=1.0):
    R = 0.4 * scale
    s = scale
    TY = 2.5 * s

    techo = Line(
        np.array([-1.5 * s, TY, 0]) + offset,
        np.array([1.5 * s, TY, 0]) + offset,
        color=BLACK
    )
    marcas = VGroup(*[
        Line(ORIGIN, DOWN * 0.2 * s + LEFT * 0.2 * s, color=BLACK)
        .shift(techo.get_start() + RIGHT * i * 0.27 * s)
        for i in range(12)
    ])

    PF_IZQ = np.array([-0.7 * s, 1.6 * s, 0]) + offset
    PF_DER = np.array([0.3 * s, 1.6 * s, 0]) + offset
    PM_IZQ = np.array([-0.2 * s, -0.3 * s, 0]) + offset
    PM_DER = np.array([0.8 * s, -0.3 * s, 0]) + offset

    pf_izq = Circle(radius=R, color=BLACK, fill_opacity=0).move_to(PF_IZQ)
    eje_pf_izq = Dot(PF_IZQ, color=BLACK, radius=0.06 * s)
    sop_pf_izq = Line(PF_IZQ + UP * R, np.array([PF_IZQ[0], TY + offset[1], 0]), color=BLACK)

    pf_der = Circle(radius=R, color=BLACK, fill_opacity=0).move_to(PF_DER)
    eje_pf_der = Dot(PF_DER, color=BLACK, radius=0.06 * s)
    sop_pf_der = Line(PF_DER + UP * R, np.array([PF_DER[0], TY + offset[1], 0]), color=BLACK)

    pm_izq = Circle(radius=R, color=BLACK, fill_opacity=0).move_to(PM_IZQ)
    eje_pm_izq = Dot(PM_IZQ, color=BLACK, radius=0.06 * s)

    pm_der = Circle(radius=R, color=BLACK, fill_opacity=0).move_to(PM_DER)
    eje_pm_der = Dot(PM_DER, color=BLACK, radius=0.06 * s)

    c1 = Line(np.array([PM_DER[0] + R, TY + offset[1], 0]), PM_DER + RIGHT * R, color=BLACK)
    c2 = Line(PM_DER + LEFT * R, PF_DER + RIGHT * R, color=BLACK)
    c3 = Line(PF_DER + LEFT * R, PM_IZQ + RIGHT * R, color=BLACK)
    c4 = Line(PM_IZQ + LEFT * R, PF_IZQ + RIGHT * R, color=BLACK)

    dir_F = np.array([-1.0, -0.7, 0])
    dir_F = dir_F / np.linalg.norm(dir_F)
    punto_inicio_F = PF_IZQ + LEFT * R
    punto_F = punto_inicio_F + dir_F * 1.8 * s

    c5 = Line(punto_inicio_F, punto_F, color=BLACK)
    flecha_F = Arrow(punto_F, punto_F + dir_F * 0.7 * s, color=BLACK, buff=0, stroke_width=4)
    etiq_F = Text("F", font_size=int(24 * s), color=BLACK)
    etiq_F.next_to(flecha_F.get_end(), DOWN + LEFT, buff=0.1 * s)

    carga = Rectangle(width=1.4 * s, height=0.5 * s, color=BLACK, fill_opacity=0)
    carga.move_to(np.array([0.3 * s, -1.6 * s, 0]) + offset)
    etiq_W = Text("W", font_size=int(24 * s), color=BLACK)
    etiq_W.next_to(carga, RIGHT, buff=0.15 * s)

    c_pm_izq_carga = Line(PM_IZQ + DOWN * R, np.array([PM_IZQ[0], carga.get_top()[1], 0]), color=BLACK)
    c_pm_der_carga = Line(PM_DER + DOWN * R, np.array([PM_DER[0], carga.get_top()[1], 0]), color=BLACK)
    flecha_W = Arrow(carga.get_bottom(), carga.get_bottom() + DOWN * 0.6 * s, color=BLACK, buff=0, stroke_width=4)

    objects = dict(
        techo=techo, marcas=marcas,
        pf_izq=pf_izq, eje_pf_izq=eje_pf_izq, sop_pf_izq=sop_pf_izq,
        pf_der=pf_der, eje_pf_der=eje_pf_der, sop_pf_der=sop_pf_der,
        pm_izq=pm_izq, eje_pm_izq=eje_pm_izq,
        pm_der=pm_der, eje_pm_der=eje_pm_der,
        c1=c1, c2=c2, c3=c3, c4=c4, c5=c5,
        c_pm_izq_carga=c_pm_izq_carga, c_pm_der_carga=c_pm_der_carga,
        carga=carga, etiq_W=etiq_W, flecha_W=flecha_W,
        flecha_F=flecha_F, etiq_F=etiq_F,
        PF_IZQ=PF_IZQ, PF_DER=PF_DER, PM_IZQ=PM_IZQ, PM_DER=PM_DER,
        punto_inicio_F=punto_inicio_F, punto_F=punto_F, dir_F=dir_F,
        R=R, s=s, TY=TY, offset=offset
    )

    scene.play(
        Create(techo), Create(marcas),
        Create(sop_pf_izq), Create(pf_izq), Create(eje_pf_izq),
        Create(sop_pf_der), Create(pf_der), Create(eje_pf_der),
        Create(pm_izq), Create(eje_pm_izq),
        Create(pm_der), Create(eje_pm_der),
        Create(c1), Create(c2), Create(c3), Create(c4), Create(c5),
        Create(c_pm_izq_carga), Create(c_pm_der_carga),
        Create(carga), Write(etiq_W), Create(flecha_W),
        Create(flecha_F), Write(etiq_F),
    )

    return objects


def animate_polea_compuesta(scene, objects):
    R = objects['R']
    s = objects['s']
    TY = objects['TY']
    offset = objects['offset']
    PF_IZQ = objects['PF_IZQ']
    PF_DER = objects['PF_DER']
    PM_IZQ = objects['PM_IZQ']
    PM_DER = objects['PM_DER']
    punto_inicio_F = objects['punto_inicio_F']
    punto_F = objects['punto_F']
    dir_F = objects['dir_F']

    subida = UP * 1.0 * s
    grupo_movil = VGroup(
        objects['pm_izq'], objects['eje_pm_izq'],
        objects['pm_der'], objects['eje_pm_der'],
        objects['carga'], objects['etiq_W'], objects['flecha_W'],
        objects['c_pm_izq_carga'], objects['c_pm_der_carga']
    )
    grupo_flecha = VGroup(objects['flecha_F'], objects['etiq_F'])

    return [
        grupo_movil.animate.shift(subida),
        objects['c5'].animate.put_start_and_end_on(punto_inicio_F, punto_F + dir_F * 1.0 * s),
        grupo_flecha.animate.shift(dir_F * 1.0 * s),
        objects['c1'].animate.put_start_and_end_on(
            np.array([PM_DER[0] + R, TY + offset[1], 0]),
            PM_DER + RIGHT * R + subida
        ),
        objects['c2'].animate.put_start_and_end_on(PM_DER + LEFT * R + subida, PF_DER + RIGHT * R),
        objects['c3'].animate.put_start_and_end_on(PF_DER + LEFT * R, PM_IZQ + RIGHT * R + subida),
        objects['c4'].animate.put_start_and_end_on(PM_IZQ + LEFT * R + subida, PF_IZQ + RIGHT * R),
    ]


class PoleyaCompuesta(Scene):
    def construct(self):
        titulo = Text("Polea Compuesta", font_size=40, color=BLACK)
        titulo.to_edge(UP, buff=0.4)
        self.play(Write(titulo))
        self.wait(0.5)

        objects = build_polea_compuesta(self, offset=ORIGIN, scale=1.0)
        self.wait(0.5)
        self.play(*animate_polea_compuesta(self, objects), run_time=2.5, rate_func=smooth)
        self.wait(2)