import numpy as np

from manim import *
from helpers import *


class QubitSuperposition(Helper):
    def construct(self):
        self._0_intro()
        self._1_qubit_superposition()
        self._2_qiskit_code()

    def _0_intro(self):
        title = Paragraph("Mathematical Framework\nof Quantum Physics", font_size=48,
                          alignment="center")
        title.to_edge(UP)
        self.add(title)

        text = Text("Sabyrzhan Tasbolatov", color=GREY)
        text.next_to(title, DOWN, buff=2.0)
        self.add(text)
        self._wait_n_clear()

    def _1_qubit_superposition(self):
        title = Title("1-qubit understanding")
        self.add(title)

        # Show formula
        formula = MathTex(
            R"""
            |\psi\rangle=\alpha|0\rangle+\beta|1\rangle, \quad|\alpha|^2+|\beta|^2=1
            """
        )
        self.play(Write(formula))
        self.wait()

        # Show text below formula
        text = Text("This doesn't tell us much yet", t2c={"yet": RED}, font_size=24)
        text.next_to(formula, DOWN, buff=0.5)
        self.add(text)
        self.wait()

        # Show yellow framebox around the first part of the formula
        framebox1 = SurroundingRectangle(formula[0], color=YELLOW, buff = .1)
        self.play(
            Create(framebox1),
        )
        self._wait_n_clear()

    def _2_qiskit_code(self):
        title = Title("3-qubits understanding")
        self.add(title)

        code = R"""from qiskit import QuantumCircuit
circ = QuantumCircuit(3)
# H gate on qubit 0, putting this qubit in a superposition of |0> + |1>.
circ.h(0)
# A CX (CNOT) gate on control qubit 0 and target qubit 1 generating a Bell state.
circ.cx(0, 1)
# CX (CNOT) gate on control qubit 0 and target qubit 2 resulting in a GHZ state.
circ.cx(0, 2)
        """
        rendered_code = Code(
            add_line_numbers=False,
            formatter_style="vs",
            code_string=code,
            language="python",
            background="rectangle",
        ).scale(0.8).to_edge(UP, buff=1.5)

        self.add(rendered_code)
        self.wait()

        # Show math interpretation
        formula = MathTex(
            R"""
            |\psi\rangle=(|000\rangle+|111\rangle) / \sqrt{2}
            """
        )
        formula.next_to(rendered_code, DOWN, buff=0.7)
        self.play(Write(formula))
        self.wait()

        txt = Text("3-qubit Greenberger-Horne-Zeilinger (GHZ) State", font_size=20)
        txt.next_to(formula, DOWN, buff=0.5)
        self.play(FadeIn(txt))
        self._wait_n_clear()


class Abstraction(Helper):
    def construct(self):
        self._1_show_abs()

    def _1_show_abs(self):
        # 1. Central Node
        understanding = Text("Understanding").scale(0.8)

        distance_v = 1.25
        distance_h = 2.0

        # 2. Math Group (Top-Left)
        m = Text("Math").scale(0.6).set_color(GREEN)
        m.move_to(understanding.get_center() + UP * distance_v + LEFT * distance_h)

        m_prob = Text("Probability").scale(0.4).next_to(m, LEFT*0.5, buff=0.6).set_color(GREEN)
        m_wave = Text("Wave\nfunction").scale(0.4).next_to(m, DOWN + LEFT * 1.0, buff=0.5).set_color(GREEN)
        m_state = Text("State\nVector").scale(0.4).next_to(m, UP, buff=0.5).set_color(GREEN)
        m_nodes = VGroup(m_prob, m_wave, m_state)

        # 3. Physics Group (Top-Right)
        physics = Text("Physics").scale(0.6).set_color(BLUE)
        physics.move_to(understanding.get_center() + UP * distance_v + RIGHT * distance_h)

        phy_super = Text("Superposition").scale(0.4).next_to(physics, UP, buff=0.6).set_color(BLUE)
        phy_entag = Text("Entanglement").scale(0.4).next_to(physics, RIGHT * 1.0, buff=0.5).set_color(BLUE)
        phy_nodes = VGroup(phy_super, phy_entag)

        # 4. Program Group (Bottom-Left)
        program = Text("Program").scale(0.6).set_color(PURPLE)
        program.move_to(understanding.get_center() + DOWN * distance_v + LEFT * distance_h)

        pr_qc = Text("Quantum\nCircuits").scale(0.4).next_to(program, DOWN + LEFT * 0.5, buff=0.6).set_color(PURPLE)
        pr_sim = Text("Simulation").scale(0.4).next_to(pr_qc, LEFT * 1.0, buff=0.5).set_color(PURPLE)
        pr_hw = Text("Hardware").scale(0.4).next_to(pr_qc, RIGHT * 1.0, buff=0.5).set_color(PURPLE)
        pr_nodes = VGroup(pr_qc, pr_sim, pr_hw)

        # 5. Engineering Group (Bottom-Right)
        eng = Text("Engineering").scale(0.6).set_color(RED)
        eng.move_to(understanding.get_center() + DOWN * distance_v + RIGHT * distance_h)

        eng_tr_ions = Text("Trapped\nIons").scale(0.4).next_to(eng, UP + RIGHT * 0.5, buff=0.6).set_color(RED)
        eng_supercond = Text("Superconductor").scale(0.4).next_to(eng, DOWN * 1.0, buff=0.5).set_color(RED)
        eng_nodes = VGroup(eng_tr_ions, eng_supercond)

        # Main connections to Understanding
        l_mu = Line(m.get_bottom(), understanding.get_top())
        l_pu = Line(physics.get_bottom(), understanding.get_top())
        l_eu = Line(eng.get_top(), understanding.get_bottom())
        l_pru = Line(program.get_top(), understanding.get_bottom())

        # Cross-connection (Math to Physics - straight line across the top)
        l_mp_cross = Line(m.get_right(), physics.get_left())
        l_mpr_cross = Line(m.get_bottom(), program.get_top())
        l_pre_cross = Line(program.get_right(), eng.get_left())
        l_eph_cross = Line(eng.get_top(), physics.get_bottom())
        l_cross = VGroup(l_mp_cross, l_mpr_cross, l_pre_cross, l_eph_cross)

        # Sub-Node connections
        l_m_prob = Line(m.get_left(), m_prob.get_right())
        l_m_wave = Line(m.get_left(), m_wave.get_top())
        l_m_state = Line(m.get_top(), m_state.get_bottom())

        l_phy_super = Line(physics.get_top(), phy_super.get_bottom())
        l_phy_entag = Line(physics.get_right(), phy_entag.get_left())

        l_pr_qc = Line(program.get_bottom(), pr_qc.get_top())
        l_pr_sim = Line(program.get_bottom(), pr_sim.get_top())
        l_pr_hw = Line(program.get_bottom(), pr_hw.get_top())

        l_eng_ti = Line(eng.get_top(), eng_tr_ions.get_left())
        l_eng_sc = Line(eng.get_bottom(), eng_supercond.get_top())

        # Group all lines for animation
        main_lines = VGroup(l_mu, l_pu, l_eu, l_pru)
        math_lines = VGroup(l_m_prob, l_m_wave, l_m_state)
        physics_lines = VGroup(l_phy_super, l_phy_entag)
        program_lines = VGroup(l_pr_qc, l_pr_sim, l_pr_hw)
        engineering_lines = VGroup(l_eng_ti, l_eng_sc)

        # Animation Sequence
        self.play(Write(understanding))
        self.wait(0.5)

        self.play(
            Create(main_lines),
            Write(m), Write(physics), Write(eng), Write(program),
            run_time=2
        )
        self.next_slide()

        self.play(Create(math_lines), Write(m_nodes), run_time=1.5)
        self.next_slide()

        self.play(Create(physics_lines), Write(phy_nodes), run_time=1.5)
        self.next_slide()

        self.play(Create(program_lines), Write(pr_nodes), run_time=1.5)
        self.next_slide()

        self.play(Create(engineering_lines), Write(eng_nodes), run_time=1.5)
        self.next_slide()

        self.play(Create(l_cross))
        self.next_slide()

        # Highlight Math and Physics
        math_ellipse = Ellipse(
            width=m.width + 0.5,
            height=m.height + 0.3,
            color=YELLOW,
            stroke_width=5
        ).move_to(m.get_center())

        physics_ellipse = Ellipse(
            width=physics.width + 0.5,
            height=physics.height + 0.3,
            color=YELLOW,
            stroke_width=5
        ).move_to(physics.get_center())
        self.play(
            Create(math_ellipse),
            Create(physics_ellipse),
            run_time=1.5
        )

        # Clear everything except "Understanding"
        all_lines = VGroup(
            l_mu, l_pu, l_eu, l_pru, l_m_prob, l_m_wave, l_m_state, l_phy_super, l_phy_entag,
            l_pr_qc, l_pr_sim, l_pr_hw, l_eng_ti, l_eng_sc
        )
        all_other_text = VGroup(m, physics, program, eng, m_nodes, phy_nodes, pr_nodes, eng_nodes)
        elements_to_clear = VGroup(all_lines, l_cross, all_other_text, math_ellipse, physics_ellipse)

        self.play(FadeOut(elements_to_clear), run_time=1.0)
        self.wait(0.5)

        # Transform "Understanding" to the top-right corner
        self.play(understanding.animate.to_corner(UP + LEFT).scale(0.5), run_time=1.5)
        self.wait(0.5)

        continuation_text = Text(
            "of Old Quantum Physics (1900 - 1925)",
            t2c={'Old Quantum Physics': BLUE}
        ).scale(0.4)
        continuation_text.next_to(understanding, RIGHT * 1.2, buff=0.1)

        self.play(Write(continuation_text), run_time=2.0)
        self.wait()

        self.play(FadeOut(understanding, continuation_text), run_time=1.0)
        self._wait_n_clear()


class QuantumComputing(Slide):
    def construct(self):
        # NOTE: it was hard to replicate the code from 3b1b to manim-community,
        # so I've decided to paste a screenshot with a logo of 3b1b.
        img = ImageMobject("./3b1b.png")
        img.scale(0.8)
        self.add(img)
        self.wait()


class BlackbodyRadiationSetup(Helper):
    """
    A visualization of the classic Blackbody Radiation experiment setup.
    It shows heat being applied, radiation escaping a small aperture, 
    and being measured by a detector.
    """
    def construct(self):
        # The Blackbody Chamber
        blackbody_rect = Rectangle(width=3, height=5, color=GREEN, stroke_width=4)
        blackbody_rect.to_edge(LEFT).shift(RIGHT * 1.5)

        # The Aperture/Opening (a small black ellipse placed on the edge)
        aperture_center = blackbody_rect.get_right()
        aperture = Ellipse(width=0.4, height=0.6, color=BLACK, fill_opacity=1)
        aperture.move_to(aperture_center).shift(LEFT * 0.02) # Slightly inside

        # The Detector Screen
        detector_rect = Rectangle(width=0.2, height=4, color=BLUE, stroke_width=4)
        detector_rect.to_edge(RIGHT).shift(LEFT * 1.5)

        # Labels
        label_blackbody = Text("Blackbody", color=GREEN).scale(0.7).next_to(blackbody_rect, UP, buff=0.3)
        label_opening = Text("Opening", color=WHITE).scale(0.5).next_to(aperture, UP, buff=0.5).shift(RIGHT * 1.0)
        label_detector = Text("Detector", color=BLUE).scale(0.7).next_to(detector_rect, RIGHT * 0.2 , buff=0.3)
        label_heat = Text("Heat", color=ORANGE).scale(0.7).next_to(blackbody_rect, DOWN).shift(LEFT*0.5)
        label_radiation = Text("Radiation", color=YELLOW).scale(0.7).next_to(blackbody_rect, DOWN).shift(RIGHT*5)

        # Heat Arrows (Entering the bottom of the blackbody)
        heat_arrows = VGroup(*[
            Arrow(
                start=blackbody_rect.get_bottom() + LEFT * 0.5 + RIGHT * i * 0.3 + DOWN * 0.7,
                end=blackbody_rect.get_bottom() + LEFT * 0.5 + RIGHT * i * 0.3 + UP * 0.7,
                buff=0.1, max_stroke_width_to_length_ratio=0.1, color=ORANGE,
                max_tip_length_to_length_ratio=0.2, stroke_width=6
            ).shift(DOWN * 0.3) for i in range(4)
        ])

        # Radiation Rays (Exiting the opening towards the detector)
        ray_points = [
            aperture_center + UP * 0.25,
            aperture_center + UP * 0.1,
            aperture_center,
            aperture_center + DOWN * 0.1,
            aperture_center + DOWN * 0.25,
        ]

        # Determine the x-coordinate for the detector's left edge
        detector_x_left = detector_rect.get_left()[0]

        rays = VGroup(*[
            Line(
                start_point,
                # Endpoint is on the detector's left edge, maintaining the ray's initial y-coordinate
                np.array([detector_x_left, start_point[1], 0]),
                color=YELLOW, stroke_width=4
            ).set_opacity(0)
            for start_point in ray_points
        ])

        # Phase 1: Setup the structure
        self.play(Create(blackbody_rect), Write(label_blackbody), run_time=1.5)
        self.play(Create(detector_rect), Write(label_detector), run_time=1.0)
        self.next_slide()

        # Phase 2: Show Heating and the Opening
        self.play(FadeIn(aperture, scale=0.5), Write(label_opening), Write(label_heat), run_time=1.0)
        self.next_slide()

        self.play(
            LaggedStart(*[
                GrowArrow(arrow) for arrow in heat_arrows
            ], lag_ratio=0.2),
            run_time=2.0
        )
        self.wait(0.5)

        # Phase 3: Show Radiation Emission
        self.play(Write(label_radiation),run_time=0.5)

        # Make the rays visible and animate the flow of radiation (rays remain visible)
        self.play(
            LaggedStart(*[
                rays[i].animate.set_opacity(1) for i in range(len(rays))
            ], lag_ratio=0.1),
            run_time=1.0
        )

        self._wait_n_clear()


class UltravioletCatastrophe(Helper):
    def construct(self):
        # Define the ranges for the axes
        x_range = [0, 10, 1] # Frequency (nu)
        y_range = [0, 3.5, 0.5] # Intensity P_nu(T)

        # Create the axes object
        axes = Axes(
            x_range=x_range,
            y_range=y_range,
            x_length=8,
            y_length=6,
            axis_config={"color": WHITE, "stroke_width": 2},
        )
        axes.to_edge(LEFT).shift( DOWN * 0.5) # Position the axes

        # Axis labels
        x_label = Tex("Frequency $\\nu \\to$", color=ORANGE).scale(0.8).next_to(axes.x_axis, RIGHT, buff=0.1)
        y_label = Tex("Intensity $\\rho_\\nu(T) \\uparrow$", color=BLUE_A).scale(0.8).next_to(axes.y_axis, UP + RIGHT, buff=0.1)

        # Rayleigh-Jeans Law (Classical Limit) - approaches infinity as frequency increases
        # P_nu(T) proportional to nu^2 * T
        def rayleigh_jeans(nu, T_factor=0.3):
            return T_factor * nu**2

        # Planck's Law (simplified for visualization)
        # P_nu(T) proportional to nu^3 / (exp(nu/T) - 1)
        # We'll use different T_factors to represent T1, T2, T3
        def planck_law(nu, T_factor):
            if nu == 0: # Avoid division by zero
                return 0
            # A simplified visual approximation for the curve shape
            # Adjust these parameters to match the visual feel of the reference image
            exponent_term = np.exp(nu / T_factor) - 1
            if exponent_term == 0: return 0
            return (nu**3) / exponent_term / 15 # Scaling factor to fit in graph


        # Classical Limit (Rayleigh-Jeans)
        # First, create the continuous curve using axes.plot
        classical_continuous = axes.plot(
            lambda nu: rayleigh_jeans(nu, T_factor=0.3),
            x_range=[0.01, axes.x_range[1], 0.05], # Start slightly above 0 to avoid zero issues
            color=TEAL_A,
            stroke_opacity=0.8,
            stroke_width=2,
        )

        classical_curve = DashedVMobject(classical_continuous, num_dashes=100)
        classical_curve.set_color(TEAL_A)
        classical_curve.set_stroke(width=2)

        # Planck Curves for different temperatures T1 < T2 < T3
        # T1 (Green - lowest peak, lower temp)
        planck_curve_t1 = axes.plot(
            lambda nu: planck_law(nu, T_factor=2.5), # Smaller T_factor for lower temperature
            x_range=[0.01, axes.x_range[1], 0.05],
            color=GREEN, stroke_width=4
        )

        # T2 (Purple - medium peak)
        planck_curve_t2 = axes.plot(
            lambda nu: planck_law(nu, T_factor=2.8), # Medium T_factor
            x_range=[0.01, axes.x_range[1], 0.05],
            color=PURPLE, stroke_width=4
        )

        # T3 (Yellow - highest peak, highest temp)
        planck_curve_t3 = axes.plot(
            lambda nu: planck_law(nu, T_factor=3.1), # Larger T_factor for higher temperature
            x_range=[0.01, axes.x_range[1], 0.05],
            color=YELLOW, stroke_width=4
        )

        # --- 4. Labels for Curves ---
        x_coord_value = 7.0
        y_coord_value = 3.0
        label_position = axes.coords_to_point(x_coord_value, y_coord_value)

        label_classical = Text("Classical Limit", color=TEAL_A).scale(0.6)\
            .next_to(label_position, UP + LEFT * 0.2, buff=0.1)

        # The Mobjects are split reliably: T3 (0), > (1), T2 (2), > (3), T1 (4)
        temp_labels = MathTex("T_3", ">", "T_2", ">", "T_1").scale(0.7)
        temp_labels.submobjects[0].set_color(YELLOW)
        temp_labels.submobjects[2].set_color(PURPLE)
        temp_labels.submobjects[4].set_color(GREEN)
        temp_labels.next_to(axes.y_axis, RIGHT, buff=0.5).next_to(planck_curve_t1, RIGHT)

        # --- 5. Animation Sequence ---
        # Phase 1: Draw Axes and Labels
        self.play(Create(axes), Write(x_label), Write(y_label), run_time=2)
        # self.wait(0.5)

        # Phase 2: Draw Classical Limit
        self.play(Create(classical_curve), Write(label_classical), run_time=2)
        # self.wait(0.5)

        rayleigh_jeans_form = MathTex(
            R"""
            \rho_\nu(T)=\frac{8 \pi k_B T}{c^3} \nu^2
            """,
            tex_to_color_map={
                R"\nu^2": RED,
            }
        ).to_corner(UR)
        self.play(Write(rayleigh_jeans_form))
        self.next_slide()

        # Max Planck assumption
        energy_quant_form = MathTex(
            R"""
            E = nh\nu, n \in \mathbb{Z}
            """
        ).next_to(rayleigh_jeans_form, DOWN, buff=1.0)
        self.play(Write(energy_quant_form))
        self.next_slide()

        planck_form = MathTex(
            R"""
            \rho_\nu(T)=\frac{8 \pi h}{c^3} \frac{\nu^3}{e^{(h \nu / k_B T)}-1}
            """,
            font_size=42,
            tex_to_color_map={
                R"e": RED,
            }
        ).next_to(energy_quant_form, DOWN, buff=0.5)
        planck_const = MathTex(
            R"""
            h=6.626  \times 10^{-34} \mathrm{~J} \cdot sec
            """,
            color=GREEN,
            font_size=42,
        ).next_to(planck_form, DOWN, buff=0.5)
        self.play(Write(planck_form), Write(planck_const))
        self.next_slide()

        # Phase 3: Draw Planck Curves (from T1 to T3)
        self.play(Create(planck_curve_t1), run_time=1.5)
        self.play(Create(planck_curve_t2), run_time=1.5)
        self.play(Create(planck_curve_t3), run_time=1.5)

        # Phase 4: Add Temperature Labels
        self.play(Write(temp_labels), run_time=1)
        self.wait(2)


class BohrHydrogenModel(Helper):
    def construct(self):
        self.electron = None
        self.next_slide(loop=True)
        self.show()
        self.next_slide()

    def show(self):
        t = Text("Bohr Hydrogen model").to_edge(UL).scale(0.5)
        self.add(t)

        # Nucleus (Proton: Blue Positive Charge)
        nucleus = Circle(radius=0.3, color=BLUE, fill_opacity=1)
        plus_sign = Tex("+").scale(1.5).move_to(nucleus.get_center())
        nucleus_group = VGroup(nucleus, plus_sign)

        r1 = 1.5  # n=1 (Ground State)
        r2 = 3.0  # n=2 (Excited State)

        shell1 = Circle(radius=r1, color=WHITE, stroke_width=2)
        shell2 = Circle(radius=r2, color=WHITE, stroke_width=2)

        # Shell labels
        label_n1 = MathTex("n=1", color=GREEN).scale(0.8).next_to(shell1, DOWN, buff=0.1)
        label_n2 = MathTex("n=2", color=GREEN).scale(0.8).next_to(shell2, DOWN, buff=0.1)

        # Add E1 and E2 labels
        label_e1 = MathTex("E_1", color=RED).scale(0.7).next_to(shell1, LEFT, buff=0.1)
        label_e2 = MathTex("E_2", color=RED).scale(0.7).next_to(shell2, LEFT, buff=0.1)

        # Electron (Starting at n=1)
        self.electron = Dot(color=BLUE_A, radius=0.15).move_to(r1 * RIGHT)

        # Define the Photon Wave Mobject
        def create_wavy_line(start_point, end_point, amplitude=0.15, frequency=10, color=YELLOW):
            """Creates a wavy line (VMobject) between two points."""
            path = VMobject(color=color, stroke_width=6)

            # Use 50 points to ensure smooth wave
            points = np.linspace(start_point, end_point, 50)

            # Calculate the direction vector and its normal (for the wave's oscillation)
            # Ensure it works in 3D too, by taking only xy-plane component of cross product
            direction_vec = end_point - start_point
            unit_direction = direction_vec / np.linalg.norm(direction_vec) if np.linalg.norm(direction_vec) != 0 else np.array([1, 0, 0])

            # The oscillation direction is perpendicular to the travel direction (in the xy plane)
            oscillation_direction = np.cross(unit_direction, OUT)[:3] # Use OUT (Z_AXIS) for 2D cross product

            new_points = []
            for i, p in enumerate(points):
                # Calculate the displacement based on sine wave
                displacement = amplitude * np.sin(frequency * i / 50 * 2 * PI) * oscillation_direction
                new_points.append(p + displacement)

            path.set_points_as_corners(new_points)
            return path

        # Incoming Photon Path (from Left to n=1)
        start_in = LEFT * 5
        end_in = r1 * RIGHT # Point of collision
        incoming_photon_path = create_wavy_line(start_in, end_in, color=YELLOW, frequency=10)

        # Photon Mobject (dot moving along the path)
        incoming_photon_ray = Dot(color=YELLOW, radius=0.15).move_to(start_in)
        incoming_label = MathTex("h\\nu", color=YELLOW).scale(0.8).next_to(start_in, LEFT)

        # Outgoing Photon Path (from n=2, pointing Up)
        start_out = r2 * UP
        end_out = r2 * UP + 4 * UP
        outgoing_photon_path = create_wavy_line(start_out, end_out, color=ORANGE, frequency=10)

        # Photon Mobject (dot moving along the path)
        outgoing_photon_ray = Dot(color=ORANGE, radius=0.15).move_to(start_out)
        outgoing_label = MathTex("h\\nu", color=ORANGE).scale(0.8).next_to(end_out, UP)

        # Phase 1: Draw the Atom and Initial Orbit (n=1)
        self.play(
            FadeIn(nucleus_group, scale=0.5),
            Create(shell1),
            Create(shell2),
            Write(VGroup(label_n1, label_n2, label_e1, label_e2)),
            run_time=2
        )
        # Position electron at start of rotation
        self.electron.move_to(r1 * RIGHT)
        self.play(FadeIn(self.electron), run_time=0.5)
        self.wait(0.5)

        # Start orbiting on n=1 using Rotate for smoother animation
        self.play(
            Rotate(self.electron, angle=2 * PI * 2, about_point=ORIGIN), # Rotate 2 times
            run_time=3,
            rate_func=linear
        )

        # Phase 2: Absorption (n=1 to n=2)
        # Set electron position back to r1*RIGHT for collision point
        self.play(self.electron.animate.move_to(r1 * RIGHT), run_time=0.5)

        # Draw incoming wave path and label
        self.play(
            Create(incoming_photon_path),
            Write(incoming_label),
            run_time=1
        )

        # Animate photon ray moving along the wavy path to the atom
        self.play(
            MoveAlongPath(incoming_photon_ray, incoming_photon_path),
            run_time=1.5,
            rate_func=linear
        )

        # Jump (Absorption event)
        self.play(
            self.electron.animate.move_to(r2 * UP),
            # Animate only the electron_dot for color change
            # electron_dot.animate.set_color(ORANGE),
            # The photon ray/path disappears on contact
            FadeOut(incoming_photon_path, incoming_photon_ray, incoming_label),
            run_time=1.0,
            rate_func=smooth
        )
        self.wait(0.5)

        # Start orbiting on n=2 using Rotate
        self.play(
            Rotate(self.electron, angle=2 * PI * 1.5, about_point=ORIGIN), # Rotate 1.5 times clockwise
            run_time=3,
            rate_func=linear
        )

        # Phase 3: Emission (n=2 to n=1)

        # Set electron position back to r2*UP for emission point
        self.play(self.electron.animate.move_to(r2 * UP), run_time=0.5)

        # Draw outgoing wave path and label
        self.play(
            Create(outgoing_photon_path),
            Write(outgoing_label.next_to(outgoing_photon_path.get_end(), UP)), # Update label position
            run_time=1
        )

        self.play(
            self.electron.animate.move_to(r1 * LEFT),
            # Animate only the electron_dot for color change
            # electron_dot.animate.set_color(BLUE_A),
            # Simultaneously emit the photon outwards along the wavy path
            MoveAlongPath(outgoing_photon_ray, outgoing_photon_path),
            run_time=1.5,
            rate_func=smooth
        )

        # Clean up outgoing photon and start final orbit
        self.remove(outgoing_photon_path, outgoing_photon_ray, outgoing_label)

        # Add the equation for energy difference
        equation = MathTex("E_2 - E_1 = h\\nu", color=WHITE).scale(1.2).to_edge(DR, buff=0.5)
        self.play(Write(equation), run_time=1)
        self.wait()

        # Transform Bohr Hydrogen model to the top-left corner as n=1 wavelength
        # hydrogen = VGroup(nucleus_group, shell1)
        # self.play(hydrogen.animate.to_corner(UP + LEFT).scale(0.5), run_time=1.5)


class DeBroglieWaves(Helper):
    """
    Visualizes the de Broglie standing waves for an electron confined to a circular orbit,
    showing how only integer wavelengths (n=3, 4, 5, 6) lead to stable, non-destructive interference.
    """
    def construct(self):
        t = Text("de Broglie waves for electron interference").to_edge(UL).scale(0.5)
        self.add(t)

        RADIUS = 1.3
        ORBIT_COLOR = GREY

        # The circular orbit (where the electron is confined)
        orbit = Circle(radius=RADIUS, color=ORBIT_COLOR)
        nucleus = Dot(point=ORIGIN, color=BLACK, radius=0.08)
        nucleus_label = Tex("+", color=RED).scale(0.5).next_to(nucleus, LEFT, buff=0.1)

        # --- Visualization for each Quantum Number n ---
        quantum_numbers = [3, 4, 5, 6]

        # Adjusted positions to fit smaller circles and closer grouping
        grid_positions = [
            UP * 1.5 + LEFT * 4,  # n=3
            UP * 1.5 + RIGHT * 4, # n=4
            DOWN * 1.5 + LEFT * 4, # n=5
            DOWN * 1.5 + RIGHT * 4 # n=6
        ]

        # Create a list to store all Mobjects for final animation
        all_elements = []

        # --- Animation: Draw one at a time using slides, keeping them visible ---
        for i, n in enumerate(quantum_numbers):
            wave = self.get_de_broglie_wave(n, RADIUS)

            # Create local components and move them to the grid position
            local_orbit = orbit.copy().move_to(grid_positions[i])
            local_nucleus = nucleus.copy().move_to(grid_positions[i])
            local_nucleus_label = nucleus_label.copy().move_to(grid_positions[i])

            # Label for the quantum number
            n_label = MathTex(f"n={n}", color=YELLOW).scale(0.8)
            n_label.next_to(local_orbit, LEFT, buff=0.3)

            # Wave must be moved to the correct position after creation
            wave.move_to(local_orbit.get_center())

            # Group all elements for the current state
            state_group = VGroup(local_orbit, local_nucleus, local_nucleus_label, n_label, wave)
            all_elements.append(state_group)

            # Draw the current state and keep it on screen
            self.play(
                Create(local_orbit),
                # FadeIn(local_nucleus),
                Write(local_nucleus_label),
                Create(wave),
                Write(n_label),
                run_time=1.5
            )

        # Show the de Broglie condition
        de_broglie_equation = VGroup(
            MathTex("2\\pi r", "=", "\\n\\lambda", color=WHITE,
                        tex_to_color_map={R"\lambda": PINK, R"n": YELLOW}),
            MathTex(
                R"""n\lambda=\frac{n h}{p}=\frac{n h}{m v}""",
                color=WHITE,
                tex_to_color_map={"\lambda": PINK}),
        ).arrange(DOWN, buff=0.5).to_edge(ORIGIN)

        # Show the equation
        self.play(Write(de_broglie_equation), run_time=1.5)
        self.next_slide()

        # Transform all circles into one atom circle with probability density around,
        self.play(FadeOut(de_broglie_equation))
        all_elements_vgroup = VGroup(*all_elements)

        wave = self.get_de_broglie_wave(n, RADIUS)
        nucleus_label = Tex("+", color=RED).to_edge(ORIGIN)
        nucleus_label.stroke_width = 20
        local_orbit = orbit.copy().to_edge(ORIGIN)
        local_nucleus = nucleus.copy().to_edge(ORIGIN)
        wave.move_to(local_orbit.get_center())
        state_group_vg = VGroup(nucleus_label, local_nucleus)

        self.play(Transform(all_elements_vgroup, state_group_vg))
        # self.wait(3)
        # self.next_slide()

        dot = Dot(color=RED).move_to(wave.get_start())
        rolling_circle = VGroup(wave, dot)
        rolling_circle.add_updater(lambda m: m.rotate(-0.3))
        trace = TracedPath(wave.get_start, dissipating_time=0.5, stroke_opacity=[0, 1], stroke_color=WHITE)
        self.add(trace, rolling_circle)
        self.next_slide(loop=True)
        self.play(rolling_circle.animate, run_time=4, rate_func=linear)
        self.next_slide()


class Schrodinger(Helper):
    def construct(self):
        self.show_pic()
        self.clear()
        self.classical_wave_function()
        self.ode_pde_review()
        self.separation_of_variables()
        self.wave_equations_oscillations()
        self.wave_eq__de_brogile_eq_schrodinger_eq()
        self.show_tise()

    def show_pic(self):
        # Erwin_Schrödinger
        img1 = ImageMobject("./villa_arosa.jpg")
        img1.scale(1.5).to_corner(UL)
        img2 = ImageMobject("./Erwin_Schrodinger.jpg")
        img2.scale(0.135).to_edge(DL)
        self.play(FadeIn(img1, img2))

        quote = Paragraph("If matter is wave,\nthen it should act\nas the wave function...", alignment="center")
        quote.scale(0.5).to_edge(ORIGIN + DOWN * 3.5)
        quote_around = Ellipse(4, 3)
        quote_around.move_to(quote.get_center())
        line = Arrow(img2.get_right(), quote_around.get_left())
        self.play(FadeIn(quote, quote_around, line))
        self.wait()

        letter = Text("""At  the  moment  I  am  struggling  with  a  new  atomic  theory.
If  only  I  knew  more  mathematics!
I  am  very  optimistic  about  this  thing
and  expect  that  if  I  can  only...  solve  it,
it  will  be  very  beautiful.

-  E. Schrödinger  to  Wilhelm  Wien  on  December  27  in  1925""", font_size=18, slant=ITALIC, stroke_width=2, line_spacing=1.0)
        letter.to_corner(UR)
        self.play(FadeIn(letter))
        self._wait_n_clear()

    def classical_wave_function(self):
        L = 6.0 # Length of the string in Manim units (from x=-3 to x=3)
        A = 1.0 # Maximum Amplitude of the vibration
        v = 5.0 # Wave speed (sets the frequency)
        omega = (PI * v) / L # Angular frequency for the fundamental mode (n=1)
        X_MIN, X_MAX = -L / 2, L / 2

        # Total duration for 5 oscillations (based on 4s per observed period)
        T_PERIOD = 4.0
        T_TOTAL =  5 * T_PERIOD

        # --- Setup Axes and Boundaries ---
        # The axes are purely visual reference for position (x)
        axes = Axes(
            x_range=[X_MIN, X_MAX, 1],
            y_range=[-A * 1.5, A * 1.5, 1],
            x_length=L + 1,
            y_length=A * 3,
            axis_config={"include_numbers": False, "font_size": 24}
        ).to_edge(DOWN)

        # Move the origin of the axes to the center of the screen
        axes.move_to(ORIGIN)

        # Dashed line representing the equilibrium position (u=0)
        equilibrium_line = DashedLine(
            start=axes.c2p(X_MIN, 0),
            end=axes.c2p(X_MAX, 0),
            color=GRAY_A
        )

        # Fixed endpoints (nodes)
        left_node = Dot(axes.c2p(X_MIN, 0), color=WHITE, radius=0.05)
        right_node = Dot(axes.c2p(X_MAX, 0), color=WHITE, radius=0.05)

        # Labels
        title = Tex(r"1-D Vibrating String")
        title.to_edge(UP, buff=0.5).scale(0.8)
        form = MathTex(R"""
                \frac{\partial^2 u(x, t)}{\partial x^2}=\frac{1}{v^2} \frac{\partial^2 u(x, t)}{\partial t^2}
                """, color=YELLOW)
        form.to_edge(DOWN)
        self.add(form)

        x_label = axes.get_x_axis_label("x")
        x_label.next_to(right_node, RIGHT)
        u_label = axes.get_y_axis_label("u(x,t)").next_to(left_node, UP)

        self.play(
            FadeIn(title),
            Create(axes.x_axis),
            Create(equilibrium_line),
            FadeIn(left_node, right_node, x_label, u_label),
            run_time=1.5
        )
        self.wait(0.5)

        # --- Wave Function Definition ---
        # This function calculates the displacement u for a given position x and time t
        def get_string_displacement(x, t):
            # The 't' here is the value from the ValueTracker
            x_mapped = x - X_MIN

            # Calculate the displacement
            # Note: We use the value 't' directly here as the time variable
            return A * np.sin(PI * x_mapped / L) * np.cos(omega * t)

        # --- ValueTracker for Smooth Time Control ---
        # ValueTracker will explicitly store the 'time' variable for the function
        time_tracker = ValueTracker(0)

        # --- Creating the Animated String ---
        # 'always_redraw' links the graph to the ValueTracker's value
        vibrating_string = always_redraw(
            lambda: axes.plot(
                lambda x: get_string_displacement(x, time_tracker.get_value()),
                color=RED,
                stroke_width=6
            )
        )

        # 1. Add the string Mobject (starts at t=0)
        self.add(vibrating_string)

        # 2. Animate the time tracker's value from 0 to 20 over 20 seconds.
        # This is what drives the smooth, continuous oscillation for 5 periods.
        self.next_slide(loop=True)
        self.play(
            time_tracker.animate.set_value(T_TOTAL),
            run_time=T_TOTAL,
            rate_func=linear # Ensures constant frequency
        )
        self._wait_n_clear()

    def ode_pde_review(self):
        # --- Titles and Setup ---
        ode_title = Text("Ordinary Differential Equation (ODE)").to_edge(UP).shift(LEFT * 3).scale(0.4).set_color(BLUE)
        pde_title = Text("Partial Differential Equation (PDE)").to_edge(UP).shift(RIGHT * 3).scale(0.4).set_color(GREEN)

        ode_eq = MathTex(r"\frac{dy}{dt} = k \cdot y").next_to(ode_title, DOWN, buff=0.5).scale(0.9).set_color(BLUE)
        pde_eq = MathTex(r"\frac{\partial u}{\partial t} = \alpha \frac{\partial^2 u}{\partial x^2}").next_to(pde_title, DOWN, buff=0.5).scale(0.9).set_color(GREEN)

        self.play(
            Write(ode_title), Write(ode_eq),
            Write(pde_title), Write(pde_eq)
        )
        self.wait(1)

        # ODE Axes (Time vs. Population/Value)
        ode_axes = Axes(
            x_range=[0, 8, 2], y_range=[0, 5, 1], x_length=4, y_length=3,
            axis_config={"include_numbers": True, "font_size": 20}
        ).shift(LEFT * 3 + DOWN * 0.5)

        ode_label = Text("Single Independent Variable (t)", color=BLUE).next_to(ode_axes, DOWN).scale(0.45).set_color(WHITE)
        self.play(Write(ode_label))

        ode_axes.get_x_axis().set_opacity(0.5).set_color(WHITE)
        ode_axes.get_y_axis().set_opacity(0.5).set_color(WHITE)

        ode_axes_labels = ode_axes.get_axis_labels(x_label="t", y_label="y").scale(0.7)

        # Function: Exponential growth (y = e^(0.5*t))
        def ode_func(t):
            return np.exp(0.5 * t) - 1

        # ode_curve = ode_axes.plot(ode_func, color=YELLOW, x_range=[0, 4.5])
        ode_curve = ode_axes.plot(ode_func, color=YELLOW, x_range=[0, 3.5])

        # Animate ODE curve creation
        self.play(
            Create(ode_axes), FadeIn(ode_axes_labels),
            Create(ode_curve),
            run_time=2
        )
        self.wait(1)

        # --- 2. PDE Intuition (Evolving Field) ---
        # pde_label = Text("Multiple Independent Variables (x, t)").next_to(pde_eq, DOWN, buff=0.5).scale(0.6).set_color(GREEN)
        # self.play(Write(pde_label))

        # PDE Axes (x-axis for space, y-axis for value u(x,t))
        pde_axes = Axes(
            x_range=[-3, 3, 1], y_range=[0, 2, 1], x_length=4, y_length=3,
            axis_config={"include_numbers": True, "font_size": 20}
        ).shift(RIGHT * 3 + DOWN * 0.5)

        pde_axes.get_x_axis().set_opacity(0.5).set_color(WHITE)
        pde_axes.get_y_axis().set_opacity(0.5).set_color(WHITE)

        pde_axes_labels = pde_axes.get_axis_labels(x_label="x", y_label="u(x,t)").scale(0.7)

        self.play(
            Create(pde_axes), FadeIn(pde_axes_labels),
            run_time=1.5
        )

        # Function: Heat equation (Gaussian decay)
        def pde_func(x, t):
            # Simulates heat diffusing away from the center (t is used for decay)
            return 1.5 * np.exp(-0.5 * t) * np.exp(-x**2)

        # ValueTracker for PDE time component
        pde_time_tracker = ValueTracker(0.1)

        # Graph that changes based on pde_time_tracker value
        pde_graph = always_redraw(
            lambda: pde_axes.plot(
                lambda x: pde_func(x, pde_time_tracker.get_value()),
                color=ORANGE,
                stroke_width=5
            )
        )

        self.add(pde_graph)

        # Animate the PDE solution evolving over "time"
        pde_description = Text("Evolution of u(x) over Time (t)").next_to(pde_axes, DOWN).scale(0.45).set_color(WHITE)
        self.play(Write(pde_description))

        self.next_slide(loop=True)
        self.play(
            pde_time_tracker.animate.set_value(5.0),
            run_time=4,
            rate_func=linear
        )
        self._wait_n_clear()

    def separation_of_variables(self):
        form1 = MathTex(R"""
                \frac{\partial^2 u(x, t)}{\partial x^2}=\frac{1}{v^2} \frac{\partial^2 u(x, t)}{\partial t^2}
                """)
        form1.to_edge(UP + LEFT * 0.5, buff=0.5)
        self.play(Write(form1))

        txt = Text("Separation of variables", font_size=18)
        txt.to_edge(UR)
        self.play(FadeIn(txt))

        form2 = MathTex(
            r"u(x, t) =",
            r"X(x)",   # Index 1: Spatial part
            r"T(t)"    # Index 2: Time part
        ).scale(1.0).set_color_by_tex_to_color_map({
            "X(x)": YELLOW,
            "T(t)": PURPLE_A
        }).next_to(txt, DOWN).shift(LEFT)

        spatial_brace = Brace(form2[1], direction=DOWN)
        time_brace = Brace(form2[2], direction=DOWN)
        spatial_text = Text("spatial", color=YELLOW).next_to(spatial_brace, DOWN).scale(0.4)
        time_text = Text("time", color=PURPLE_A).next_to(time_brace, DOWN).scale(0.4)
        txt_vg = VGroup(txt, spatial_brace, time_brace, spatial_text, time_text)

        self.play(
            FadeIn(form2),
            GrowFromCenter(spatial_brace),
            FadeIn(spatial_text),
            GrowFromCenter(time_brace),
            FadeIn(time_text)
        )
        self.next_slide()

        form3 = MathTex(
            R"""
            \frac{\partial^2(X(x) T(t))}{\partial x^2}=\frac{1}{v^2} \frac{\partial^2(X(x) T(t))}{\partial t^2}
            """,
        ).next_to(form1, DOWN * 1.25, buff=0.5).shift(RIGHT)
        self.play(FadeIn(form3))
        self.next_slide()

        form4 = MathTex(
            R"""
            / \frac{1}{X(x) T(t)}
            """,
            color=RED
        ).scale(0.8).next_to(form3, RIGHT).shift(RIGHT)
        self.play(FadeIn(form4))
        self.next_slide()

        form5 = MathTex(
            R"""
            T(t) \frac{d^2 X(x)}{d x^2}=\frac{X(x)}{v^2} \frac{d^2 T(t)}{d t^2}
            """,
            color=GREEN
        ).next_to(form3, DOWN * 1.25, buff=0.5)
        self.play(FadeIn(form5))
        self.next_slide()

        form6 = MathTex(
            r"\frac{1}{X(x)} \frac{d^2 X(x)}{d x^2}=",
            r"\frac{1}{v^2 T(t)} \frac{d^2 T(t)}{d t^2}",
            color=GREEN
        ).next_to(form5, DOWN * 1.25, buff=0.5)
        self.play(FadeIn(form6))
        self.next_slide()

        # FadeOut and Transform
        self.play(FadeOut(VGroup(form1, form2, form3, form4, form5, *txt_vg)))
        self.play(form6.animate.to_corner(UL), run_time=1.5)
        self.next_slide()

        spatial_brace = Brace(form6[0], direction=DOWN)
        time_brace = Brace(form6[1], direction=DOWN)
        spatial_text = Text("spatial", color=YELLOW).next_to(spatial_brace, DOWN).scale(0.4)
        time_text = Text("time", color=PURPLE_A).next_to(time_brace, DOWN).scale(0.4)
        vg_t = VGroup(time_brace, time_text, form6[1])
        vg_s = VGroup(spatial_brace, spatial_text, form6[0])

        self.play(
            GrowFromCenter(spatial_brace),
            FadeIn(spatial_text),
            GrowFromCenter(time_brace),
            FadeIn(time_text)
        )
        self.next_slide()

        # equal to coef
        form70 = MathTex(R"=", color=GREEN).next_to(form6, RIGHT)
        form7 = MathTex(
            R"""
            -\beta^2
            """,
            color=BLUE,
        ).next_to(form70, RIGHT)
        self.play(Write(form7))
        self.next_slide()

        # hide right side
        self.play(FadeOut(vg_t, form70))
        self.play(form7.animate.shift(LEFT * 3.6))

        # spatial - multiply each side
        form8 = MathTex(R"* X(x)", color=YELLOW).next_to(form7, RIGHT).shift(RIGHT)
        self.play(FadeIn(form8))
        self.next_slide()

        form9 = MathTex(
            r"\frac{d^2 X(x)}{d x^2}=",
            r"-\beta^2 X(x)",
            color=RED,
        ).next_to(spatial_text, DOWN * 1.5).shift(RIGHT)
        self.play(FadeIn(form9))

        form10 = MathTex(
            r"\frac{d^2 T(t)}{d t^2}=",
            r"-\beta^2 v^2 T(t)",
            color=RED,
        ).next_to(form9, RIGHT).shift(RIGHT)
        self.play(FadeIn(form10))
        self.wait()

        framebox1 = SurroundingRectangle(VGroup(form9, form10), color=YELLOW, buff = .1)
        self.play(Create(framebox1))
        self._wait_n_clear()

    def wave_equations_oscillations(self):
        form9 = MathTex(
            r"\frac{d^2 X(x)}{d x^2}=",
            r"-\beta^2 X(x)",
            color=RED,
        ).scale(0.8).to_corner(UL)
        self.play(FadeIn(form9))
        self.wait()

        #### sinus
        # --- Constants for the Vibrating String Simulation ---
        L = 6.0         # Length of the string (from x=-3 to x=3)
        A = 0.5         # Maximum Amplitude for the visualization
        v = 2.0         # Wave speed (determines frequency)
        X_MIN, X_MAX = -L / 2, L / 2

        MODES = [1, 2, 3, 4]
        T_PERIOD = 4.0  # Time for one observed period (arbitrary for visual clarity)
        T_TOTAL = 5 * T_PERIOD # Total duration for 5 oscillations (20.0 seconds)

        # Shared time tracker for synchronized animation
        time_tracker = ValueTracker(0)

        # Group to hold the 2x2 grid of visualizations
        grid = VGroup()

        for n in MODES:
            # --- Setup Axes for Sub-Plot ---
            axes = Axes(
                x_range=[X_MIN, X_MAX, 1],
                y_range=[-A * 1.5, A * 1.5, 1],
                x_length=3.0, # Smaller length for grid layout
                y_length=2.0,
                axis_config={"include_numbers": False}
            )

            # Dashed line representing the equilibrium position (u=0)
            equilibrium_line = DashedLine(
                start=axes.c2p(X_MIN, 0),
                end=axes.c2p(X_MAX, 0),
                color=GRAY_A,
                stroke_width=1.5
            )

            # Fixed endpoints (nodes)
            left_node = Dot(axes.c2p(X_MIN, 0), color=WHITE, radius=0.03)
            right_node = Dot(axes.c2p(X_MAX, 0), color=WHITE, radius=0.03)

            # Labels for the mode
            label_text = r"\sin \left( \frac{"
            if n == 1:
                label_text += r"\pi}{L} x"
            else:
                label_text += str(n) + r"\pi}{L} x"
            label_text += r" \right)"
            mode_label = MathTex(label_text, color=BLUE_B).next_to(axes, UP, buff=0.2).scale(0.7)

            # --- Wave Function Definition Parameters for Mode n ---
            # Calculate the mode-specific angular frequency
            omega_n = (n * PI * v) / L

            # --- Creating the Animated String using lambda capture ---
            # We now capture axes, n, and omega_n using default arguments.
            # This ensures each always_redraw Mobject is bound to its unique axes instance.
            vibrating_string = always_redraw(
                # Capture axes, n, and omega_n for this iteration
                lambda current_axes=axes, n_val=n, omega_n_val=omega_n: current_axes.plot(
                    # The displacement function u(x, t)
                    lambda x: (A * np.sin(n_val * PI * (x - X_MIN) / L) * np.cos(omega_n_val * time_tracker.get_value())),
                    color=YELLOW,
                    stroke_width=4
                )
            )

            # Group all elements for this mode
            mode_group = VGroup(axes, equilibrium_line, left_node, right_node, vibrating_string, mode_label)
            grid.add(mode_group)

        # Arrange the 4 mode groups in a 2x2 grid and center them
        grid.arrange_in_grid(rows=2, cols=2, buff=1.2)
        grid.center().shift(DOWN*0.3)

        # Initial draw of all elements
        self.play(
            LaggedStart(*[FadeIn(group, shift=UP) for group in grid]),
            run_time=2.0
        )
        self.wait(0.5)

        # 2. Animate the time tracker's value for T_TOTAL seconds.
        # This drives the smooth, continuous oscillation for 5 periods.
        self.next_slide(loop=True) # Optional for Manim Slides, but keeps the animation in a single loop
        self.play(
            time_tracker.animate.set_value(T_TOTAL),
            run_time=T_TOTAL,
            rate_func=linear # Ensures constant frequency
        )
        self._wait_n_clear()

    def wave_eq__de_brogile_eq_schrodinger_eq(self):
        ALIGN_FACTOR = 5.0

        # Formula 0
        form = MathTex(
            r"\frac{d^2 X(x)}{d x^2}",
            r"=",
            r"-",
            r"\beta^2 X(x)",
            color=WHITE,
        ).scale(0.8).to_edge(UP)
        self.play(FadeIn(form))
        self.wait()

        plus = MathTex(r"+").scale(0.8).next_to(form[0])

        self.play(
            VGroup(form[2], form[3]).animate.shift(LEFT * 0.3),
            form[1].animate.shift(RIGHT * 2.0),
            ReplacementTransform(form[2], plus),
        )
        zero = MathTex(r"0").scale(0.8).next_to(form[1])
        txt1 = Paragraph("Time independent\nclassical wave eq.",
                        font_size=18,
                        color=GRAY,
                        alignment="center")
        txt1.next_to(form[0], LEFT * ALIGN_FACTOR)
        self.play(FadeIn(zero, txt1))
        self.next_slide()

        # Form1. Replace with psi symbol
        form1 = MathTex(
            r"\frac{d^2 \psi(x)}{d x^2}",
            r"+",
            r"\beta^2",
            r"\psi(x)",
            r"=0",
        ).scale(0.8).next_to(form, DOWN)\
            .set_color_by_tex(r"d^2 \psi(x)", RED)\
            .set_color_by_tex(r"\psi(x)", RED)
        txt2 = Paragraph("Use psi as wave eq.",
                         color=GREY, font_size=18).next_to(form1, LEFT * ALIGN_FACTOR)
        self.play(FadeIn(form1, txt2))
        self.next_slide()

        # Form2. Replace coef. from de Broglie
        form2 = MathTex(
            r"\frac{d^2 \psi(x)}{d x^2}",
            r"+",
            r"\frac{4\pi^2}{\lambda^2}",
            r"\psi(x)",
            r"=0",
        ).scale(0.8).next_to(form1, DOWN)\
            .set_color_by_tex(r"d^2 \psi(x)", RED)\
            .set_color_by_tex(r"\psi(x)", RED)\
            .set_color_by_tex(r"\frac{4\pi^2}{\lambda^2}", BLUE)

        # Show the de Broglie condition
        de_broglie_equation = VGroup(
            MathTex(r"2\pi r", r"=", r"n\lambda", color=GREY),
            MathTex(r"\beta=\frac{2\pi}{\lambda}", color=GREY),
        ).arrange(DOWN, buff=0.1).scale(0.8).next_to(form2, LEFT * ALIGN_FACTOR)
        self.play(FadeIn(form2, de_broglie_equation))

        # Show atom wave to remind
        wave = self.get_de_broglie_wave(6, 1.3)
        nucleus_label = Tex("+", color=RED).next_to(form2, DOWN * ALIGN_FACTOR)
        nucleus_label.stroke_width = 20
        orbit = Circle(radius=1.3, color=WHITE)
        local_orbit = orbit.copy().move_to(nucleus_label.get_center())
        wave.move_to(local_orbit.get_center())
        state_group_vg = VGroup(nucleus_label, wave)
        self.play(FadeIn(state_group_vg))
        self.next_slide()
        # Hide atom wave
        self.play(FadeOut(state_group_vg))


        # Form3. lambda
        form3 = VGroup(
            MathTex(r"\lambda = \frac{h}{p} = \frac{h}{m V}", color=GREY),
            MathTex(r"\hbar = \frac{h}{2\pi}", color=GREY, tex_to_color_map={r"\hbar": GREEN}),
        ).arrange(DOWN, buff=0.1).scale(0.8).next_to(form2, DOWN * 2.0 + (LEFT * ALIGN_FACTOR))
        arrow = Arrow(form3.get_right(), form2[2].get_bottom(), color=WHITE, stroke_width=3)
        self.play(FadeIn(form3), Create(arrow))
        self.next_slide()

        form4 = MathTex(r"\frac{4\pi^2 p^2}{h^2} = \frac{p^2}{\hbar^2}", color=WHITE, tex_to_color_map={r"\hbar": GREEN})
        form4.scale(0.8).next_to(form2, DOWN * 2.0).shift(RIGHT)
        self.play(FadeIn(form4))
        self.next_slide()


        # Energy
        form5 = MathTex(
            r"E = ",
            r"\frac{p^2}{2 m}",
            r"+",
            r"V",
            # r"p=\sqrt{2 m(E-V)}",
            color=PINK,
        )
        form5.scale(0.8).next_to(form4, DOWN)

        kinetic_bracek = Brace(form5[1], direction=DOWN)
        pot_brace = Brace(form5[3], direction=DOWN)
        kinetic_text = Text("kinetic", color=YELLOW).next_to(kinetic_bracek, DOWN * 0.7).scale(0.3)
        pot_text = Text("potential", color=PURPLE_A).next_to(pot_brace, DOWN * 1.5).scale(0.3)
        total = Text("Total Energy", color=YELLOW).next_to(form5, RIGHT).scale(0.4)

        self.play(
            FadeIn(form5, total),
            GrowFromCenter(kinetic_bracek),
            FadeIn(kinetic_text),
            GrowFromCenter(pot_brace),
            FadeIn(pot_text)
        )
        self.next_slide()

        # Continue on form4
        form6 = MathTex(r"= \frac{2 m (E - V)}{\hbar^2}", color=BLUE, tex_to_color_map={r"\hbar": GREEN})
        form6.scale(0.8).next_to(form4, RIGHT)
        self.play(Write(form6))
        self.next_slide()

        # Gather all together
        vg_del = VGroup(kinetic_bracek, pot_brace, kinetic_text, pot_text, total)
        self.play(FadeOut(vg_del))
        form7 = MathTex(
            r"\frac{d^2 \psi(x)}{d x^2}",
            r"+",
            r"\frac{2 m (E - V(x))}{\hbar^2}",
            r"\psi(x)",
            r"=0",
        ).scale(0.8).next_to(form5, DOWN)\
            .set_color_by_tex(r"\psi(x)", RED)\
            .set_color_by_tex(r"\hbar", GREEN)\
            .set_color_by_tex(r"\frac{2 m (E - V(x))}{\hbar^2}", BLUE)
        self.play(Write(form7))
        self.next_slide()

        # Schrodigner TISE
        self.play(form7.animate.to_edge(LEFT))
        tise = MathTex(
            r"-",
            r"\frac{\hbar^2}{2 m}",
            r"\frac{d^2 \psi(x)}{d x^2}",
            r"+",
            r"V(x)",
            r"\psi(x)",
            r"=E",
            r"\psi(x)",
        ).scale(0.8).next_to(form5, DOWN).shift(RIGHT * 2.5)\
            .set_color_by_tex(r"\psi(x)", RED)\
            .set_color_by_tex(r"\hbar", GREEN)
        framebox1 = SurroundingRectangle(tise, color=YELLOW, buff = .1)
        self.play(FadeIn(tise))
        self.play(Create(framebox1))
        self._wait_n_clear()

    def show_tise(self):
        title = Title("Time Independent Schrödinger Equation (TISE)")
        tise = MathTex(
            r"-",
            r"\frac{\hbar^2}{2 m}",
            r"\frac{d^2 \psi(x)}{d x^2}",
            r"+",
            r"V(x)",
            r"\psi(x)",
            r"=E",
            r"\psi(x)",
        ).scale(0.8).next_to(title, DOWN)\
            .set_color_by_tex(r"\psi(x)", RED)\
            .set_color_by_tex(r"V(x)", BLUE)\
            .set_color_by_tex(r"\hbar", GREEN)

        descr = Text("""
                    TISE  is  used  to  find  the  energy  (E)  eigenvalues,
                    eigenfunctions  (stationary  states).  Applicable  to  systems
                    where  V(x)  does  not change  over  time,  such  as 
                    an  electron  in  the  hydrogen  atom.""",
                color=YELLOW, font_size=18)
        descr.next_to(tise, DOWN)

        self.play(Create(title), FadeIn(tise, descr))
        self.next_slide()

        # Hide descr
        self.play(FadeOut(descr))
        laplacian = MathTex(
            r"\nabla^2=\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}+\frac{\partial^2}{\partial z^2}",
        ).scale(0.8).next_to(tise, DOWN)
        laplacian.set_color_by_tex(r"\nabla", PURPLE)
        txt = Text("Laplacian operator for 3-D", color=YELLOW, font_size=20).next_to(laplacian, RIGHT)
        self.play(FadeIn(laplacian, txt))
        self.next_slide()

        # With Laplacian
        tise2 = MathTex(
            r"- \frac{\hbar^2}{2 m} \nabla^2",
            r"\Psi",
            r"+",
            r"V",
            r"\Psi",
            r"=E",
            r"\Psi",
        ).scale(0.8).next_to(laplacian, DOWN).shift(LEFT)\
            .set_color_by_tex(r"\Psi", RED)\
            .set_color_by_tex(r"V", BLUE)\
            .set_color_by_tex(r"\nabla", PURPLE)\
            .set_color_by_tex(r"\hbar", GREEN)
        self.play(FadeIn(tise2))
        self.next_slide()

        # Hamiltonian
        kin_br = Brace(tise2[0], direction=DOWN)
        pot_br = Brace(tise2[3], direction=DOWN)
        kin_tx = Text("kinetic", color=GREEN).next_to(kin_br, DOWN).scale(0.4)
        po_tx = Text("potential", color=BLUE).next_to(pot_br, DOWN).scale(0.4)
        txt_vg = VGroup(kin_br, pot_br, kin_tx, po_tx)

        self.play(
            GrowFromCenter(kin_br),
            FadeIn(kin_tx),
            GrowFromCenter(pot_br),
            FadeIn(po_tx)
        )
        self.next_slide()

        H = MathTex(
            r"\hat{H} = \hat{T} + \hat{V}",
            tex_to_color_map={
                r"\hat{H}": TEAL,
                r"\hat{T}": GREEN,
                r"\hat{V}": BLUE,
            }
        ).next_to(tise2, RIGHT * 3.0)
        txt2 = Text("Hamiltonian", color=YELLOW, font_size=20)
        txt2.next_to(H, DOWN)
        self.play(FadeIn(H, txt2))
        self.next_slide()

        form1 = MathTex(
            r"\hat{T}",
            r"\Psi",
            r"+",
            r"\hat{V}",
            r"\Psi",
            r"=E",
            r"\Psi",
            tex_to_color_map={
                r"\Psi": RED,
                r"\hat{T}": GREEN,
                r"\hat{V}": BLUE,
            },
        ).next_to(kin_tx, DOWN + RIGHT)
        form2 = MathTex(
            r"\hat{H}",
            r"\Psi",
            r"=E",
            r"\Psi",
            tex_to_color_map={
                r"\Psi": RED,
                r"\hat{H}": TEAL,
            },
        ).next_to(form1, DOWN)
        self.play(FadeIn(form1, form2))
        self.next_slide()

        img = ImageMobject("./tise_wiki.png")
        img.to_corner(DL)
        self.play(FadeIn(img))
        self._wait_n_clear()


class HeisenbergUncertainty(MovingCameraScene, Helper):
    def construct(self):
        self.next_slide(loop=True)
        self.show_electron_wave()
        self.next_slide()
        self.show_formula()

    def show_electron_wave(self):
        self.camera.frame.save_state()

        # create the axes and the curve
        ax = Axes(x_range=[-1, 10], y_range=[-1, 10])
        graph = ax.plot(lambda x: np.sin(x), color=BLUE, x_range=[0, 3 * PI])

        # create dots based on the graph
        moving_dot = Dot(ax.i2gp(graph.t_min, graph), color=ORANGE)
        dot_1 = Dot(ax.i2gp(graph.t_min, graph))
        dot_2 = Dot(ax.i2gp(graph.t_max, graph))

        self.add(ax, graph, dot_1, dot_2, moving_dot)
        self.play(self.camera.frame.animate.scale(0.5).move_to(moving_dot))

        def update_curve(mob):
            mob.move_to(moving_dot.get_center())

        self.camera.frame.add_updater(update_curve)
        self.play(MoveAlongPath(moving_dot, graph, rate_func=linear))
        self.camera.frame.remove_updater(update_curve)
        self.play(Restore(self.camera.frame))
        self.wait()

    def show_formula(self):
        form = MathTex(
            r"\Delta x \Delta p \geq \frac{\hbar}{2}",
        )
        form.to_edge(UP)
        txt = Text("Heisenberg   Uncertainty   (1927)", font_size=18, color=YELLOW)
        txt.next_to(form, DOWN)
        descr = VGroup(
            MathTex(r"\Delta x \uparrow   \Delta p \downarrow"),
            MathTex(r"\Delta p \uparrow   \Delta x \downarrow"),
        ).arrange(DOWN).next_to(txt, DOWN)
        self.play(FadeIn(form, txt, descr))
        self.next_slide()


class BornRuleVisualization(Helper):
    def construct(self):
        self.show_intro()
        self.show_all()

    def show_intro(self):
        title = Title("Wave Function vs. Probability Density", font_size=36)
        self.play(Write(title), run_time=1.0)

        form_psi = MathTex(
            r"\Psi_n(x, t)",
            font_size=42, color=YELLOW
        ).next_to(title, DOWN).shift(LEFT)
        txt_psi = Text("Wave function", color=YELLOW).scale(0.4)
        txt_psi.next_to(form_psi, RIGHT * 4.0)

        form_prob = MathTex(
            r"\int_{-\infty}^{\infty} |\Psi(x)|^2 \,dx = 1",
            font_size=42, color=RED
        ).next_to(form_psi, DOWN)
        txt_prob = Text("Probability density (Max Born rule)", color=YELLOW).scale(0.4)
        txt_prob.next_to(form_prob, RIGHT * 2.0)

        self.play(Write(form_psi), Write(form_prob))
        vg = VGroup(txt_prob, txt_psi)
        self.play(FadeIn(vg))
        self.next_slide()

        # NOTE: SHOW PROB, DIRTY COPY_PASTE !!!!!!!
        L = 6.0         # Length of the string/box (from x=-L/2 to x=L/2)
        A = 0.5         # Maximum Amplitude for the wave function Psi
        A_PROB = A**2   # Maximum Amplitude for the probability density |Psi|^2
        v = 2.0         # Wave speed (determines frequency)
        X_MIN, X_MAX = -L / 2, L / 2
        n = 1

        # MODES = [1, 2, 3, 4]
        T_PERIOD = 4.0  # Time for one observed period
        T_TOTAL = 5 * T_PERIOD # Total duration for 5 full oscillations (20.0 seconds)

        # Shared time tracker for synchronized animation
        time_tracker = ValueTracker(0)

        full_grid = VGroup()

        axes_wave = Axes(
            x_range=[X_MIN, X_MAX, 1],
            y_range=[-A * 1.2, A * 1.2, 1], # Adjusted y_range for clarity
            x_length=3.0,
            y_length=1.5,
            axis_config={"include_numbers": False, "stroke_color": GRAY_C}
        ).shift(UP * 1.5)

        # Label: Sine function expression
        label_text = r"\sin \left( \frac{"
        if n == 1:
            label_text += r"\pi}{L} x"
        else:
            label_text += str(n) + r"\pi}{L} x"
        label_text += r" \right)"
        mode_label = MathTex(label_text, color=BLUE_B).next_to(axes_wave, UP, buff=0.1).scale(0.6)

        # --- Wave Function Definition ---
        omega_n = (n * PI * v) / L

        def get_wave_displacement(x, t, n_val=n, omega_n_val=omega_n):
            x_mapped = x - X_MIN
            return A * np.sin(n_val * PI * x_mapped / L) * np.cos(omega_n_val * t)

        vibrating_string = always_redraw(
            # Capture current axes, n, and omega_n
            lambda current_axes=axes_wave, n_val=n, omega_n_val=omega_n: current_axes.plot(
                lambda x: get_wave_displacement(x, time_tracker.get_value(), n_val, omega_n_val),
                color=YELLOW,
                stroke_width=4
            )
        )
        wave_group = VGroup(axes_wave, mode_label, vibrating_string)
        full_grid.add(wave_group)

        # --- 2. Probability Density Axes (Bottom Row) ---
        axes_prob = Axes(
            x_range=[X_MIN, X_MAX, 1],
            y_range=[0, A_PROB * 1.5, 1], # Probability is positive, starts at 0
            x_length=3.0,
            y_length=1.5,
            axis_config={"include_numbers": False, "stroke_color": GRAY_C}
        )

        # Dashed line for equilibrium (now the x-axis)
        equilibrium_line = DashedLine(
            start=axes_prob.c2p(X_MIN, 0),
            end=axes_prob.c2p(X_MAX, 0),
            color=GRAY_A,
            stroke_width=1.5
        )

        # --- Probability Density Definition ---
        def get_prob_density(x, t, n_val=n, omega_n_val=omega_n):
            # Probability density is the square of the amplitude (Max Born Rule)
            x_mapped = x - X_MIN
            psi = A * np.sin(n_val * PI * x_mapped / L) * np.cos(omega_n_val * t)
            return psi**2

        prob_curve = always_redraw(
            # Capture current axes, n, and omega_n
            lambda current_axes=axes_prob, n_val=n, omega_n_val=omega_n: current_axes.plot(
                lambda x: get_prob_density(x, time_tracker.get_value(), n_val, omega_n_val),
                color=RED,
                fill_opacity=0.3, # Fill area for probability
                fill_color=RED,
                stroke_width=3
            )
        )

        area = axes_prob.get_area(prob_curve, [X_MIN/3, X_MAX/3], color=GREEN, opacity=0.5)

        prob_group = VGroup(axes_prob, equilibrium_line, prob_curve, area)
        full_grid.add(prob_group)

        full_grid.arrange_in_grid(rows=1, cols=2, buff=(1.0, 1.0))
        full_grid.center().shift(DOWN * 1.2)

        # Initial draw of all elements
        self.play(
            LaggedStart(*[FadeIn(group) for group in full_grid], lag_ratio=0.1),
            run_time=3.0
        )

        # --- Animate Movement (5 periods) ---
        self.next_slide(loop=True)
        self.play(
            time_tracker.animate.set_value(T_TOTAL),
            run_time=T_TOTAL,
            rate_func=linear
        )
        self._wait_n_clear()



    def show_all(self):
        L = 6.0         # Length of the string/box (from x=-L/2 to x=L/2)
        A = 0.5         # Maximum Amplitude for the wave function Psi
        A_PROB = A**2   # Maximum Amplitude for the probability density |Psi|^2
        v = 2.0         # Wave speed (determines frequency)
        X_MIN, X_MAX = -L / 2, L / 2

        MODES = [1, 2, 3, 4]
        T_PERIOD = 4.0  # Time for one observed period
        T_TOTAL = 5 * T_PERIOD # Total duration for 5 full oscillations (20.0 seconds)

        # Shared time tracker for synchronized animation
        time_tracker = ValueTracker(0)

        full_grid = VGroup()

        for n in MODES:
            # --- 1. Wave Function Axes (Top Row) ---
            axes_wave = Axes(
                x_range=[X_MIN, X_MAX, 1],
                y_range=[-A * 1.2, A * 1.2, 1], # Adjusted y_range for clarity
                x_length=3.0,
                y_length=1.5,
                axis_config={"include_numbers": False, "stroke_color": GRAY_C}
            ).shift(UP * 1.5)

            # Label: Sine function expression
            label_text = r"\sin \left( \frac{"
            if n == 1:
                label_text += r"\pi}{L} x"
            else:
                label_text += str(n) + r"\pi}{L} x"
            label_text += r" \right)"
            mode_label = MathTex(label_text, color=BLUE_B).next_to(axes_wave, UP, buff=0.1).scale(0.6)

            # --- Wave Function Definition ---
            omega_n = (n * PI * v) / L

            def get_wave_displacement(x, t, n_val=n, omega_n_val=omega_n):
                x_mapped = x - X_MIN
                return A * np.sin(n_val * PI * x_mapped / L) * np.cos(omega_n_val * t)

            vibrating_string = always_redraw(
                # Capture current axes, n, and omega_n
                lambda current_axes=axes_wave, n_val=n, omega_n_val=omega_n: current_axes.plot(
                    lambda x: get_wave_displacement(x, time_tracker.get_value(), n_val, omega_n_val),
                    color=YELLOW,
                    stroke_width=4
                )
            )
            wave_group = VGroup(axes_wave, mode_label, vibrating_string)
            full_grid.add(wave_group)

            # --- 2. Probability Density Axes (Bottom Row) ---
            axes_prob = Axes(
                x_range=[X_MIN, X_MAX, 1],
                y_range=[0, A_PROB * 1.5, 1], # Probability is positive, starts at 0
                x_length=3.0,
                y_length=1.5,
                axis_config={"include_numbers": False, "stroke_color": GRAY_C}
            )

            # Dashed line for equilibrium (now the x-axis)
            equilibrium_line = DashedLine(
                start=axes_prob.c2p(X_MIN, 0),
                end=axes_prob.c2p(X_MAX, 0),
                color=GRAY_A,
                stroke_width=1.5
            )

            # --- Probability Density Definition ---
            def get_prob_density(x, t, n_val=n, omega_n_val=omega_n):
                # Probability density is the square of the amplitude (Max Born Rule)
                x_mapped = x - X_MIN
                psi = A * np.sin(n_val * PI * x_mapped / L) * np.cos(omega_n_val * t)
                return psi**2

            prob_curve = always_redraw(
                # Capture current axes, n, and omega_n
                lambda current_axes=axes_prob, n_val=n, omega_n_val=omega_n: current_axes.plot(
                    lambda x: get_prob_density(x, time_tracker.get_value(), n_val, omega_n_val),
                    color=RED,
                    fill_opacity=0.3, # Fill area for probability
                    fill_color=RED,
                    stroke_width=3
                )
            )

            prob_group = VGroup(axes_prob, equilibrium_line, prob_curve)
            full_grid.add(prob_group)

        # Arrange the 8 plots (4 wave, 4 probability) in a 2x4 grid
        # We need 2 rows (Wave/Prob) and 4 columns (n=1 to n=4)
        full_grid.arrange_in_grid(rows=2, cols=4, buff=(1.0, 1.0))
        full_grid.center().shift(UP * 0.2)

        # Initial draw of all elements
        self.play(
            LaggedStart(*[FadeIn(group) for group in full_grid], lag_ratio=0.1),
            run_time=3.0
        )

        # --- Animate Movement (5 periods) ---
        self.next_slide(loop=True)
        self.play(
            time_tracker.animate.set_value(T_TOTAL),
            run_time=T_TOTAL,
            rate_func=linear
        )
        self.next_slide()


class DiracNotation(Helper):
    def construct(self):
        title = Title("Dirac \"bra-ket\" notation")
        self.play(Create(title))

        # Ket
        txt = Text("\"ket\" notation", color=YELLOW, font_size=22)
        txt.next_to(title, DOWN * 5.0).to_edge(LEFT)
        ket = MathTex(
            r"\left| \Psi \right\rangle = "
        )
        ket.next_to(txt, RIGHT)
        self.play(FadeIn(ket, txt))

        ket1 = MathTex(
            r"\begin{pmatrix} c_1 \\ c_2 \\ \vdots \\ c_n \end{pmatrix}",
        ).scale(0.8)
        ket1.next_to(ket, RIGHT * 1.5)
        self.add(ket1)
        self.next_slide()

        # Bra
        txt2 = Text("\"bra\" notation", color=YELLOW, font_size=22)
        txt2.next_to(ket, DOWN * 5.0).to_edge(LEFT)
        bra = MathTex(
            r"\left\langle \Psi^\star \right| = ",
        )
        bra.next_to(txt2, RIGHT)
        self.play(FadeIn(bra, txt2))

        bra1 = MathTex(
            r"\begin{pmatrix} r_1^* & r_2^* & \cdots & r_n^* \end{pmatrix}",
        ).scale(0.8)
        bra1.next_to(bra, RIGHT * 1.5)
        self.add(bra1)
        self.next_slide()

        braket = MathTex(
            r"\left\langle \Psi^\star \middle| \Psi \right\rangle",
        ).scale(0.8)
        braket.next_to(bra1, DOWN * 1.5)
        txt3 = Text("\"bra-key\" or Inner Product", color=YELLOW, font_size=22)
        txt3.next_to(braket, RIGHT * 4.0).to_edge(LEFT)
        self.play(FadeIn(braket, txt3))
        self.next_slide()

        form2 = MathTex(
            r"\hat{H}",
            r"\left| \Psi \right\rangle",
            r"=E",
            r"\left| \Psi \right\rangle",
            tex_to_color_map={
                r"\left| \Psi \right\rangle": RED,
                r"\hat{H}": TEAL,
            },
        ).next_to(braket, DOWN)
        self.play(FadeIn(form2))
        self.next_slide()

        self._wait_n_clear()


class SuperpositionGraph(Helper):
    def construct(self):
        title = Title("Superposition and Schrödinger's cat")
        self.play(Create(title))

        form = MathTex(
            r"|Q\rangle=\sqrt{\frac{1}{2}}|Y\rangle+\sqrt{\frac{1}{2}}|N\rangle",
        ).next_to(title, DOWN).to_edge(LEFT)

        self.play(FadeIn(form))

        # Source: https://www.youtube.com/watch?v=xoKDuc5uE5s
        img1 = ImageMobject("./cat.png")
        img1.next_to(form, DOWN)
        self.add(img1)
        img2 = ImageMobject("./cat1.png")
        img2.next_to(img1, RIGHT)
        self.add(img2)

        txt3 = Text("Copenhagen Interpretation", color=ORANGE, font_size=32)
        txt3.to_edge(DOWN)
        self.play(Create(txt3))

        self.next_slide()
        self.wait()



class BellInequalityVisualization(Slide):
    """
    Visualizes the setup, classical limit, and quantum violation of Bell's Inequality 
    using the CHSH formulation.
    """

    def construct(self):

        # --- Constants ---
        QUANTUM_MAX = 2 * np.sqrt(2) # Approx 2.828
        CLASSICAL_MAX = 2.0

        # --- Scene 1: Introduction and Setup ---

        title = Text("Bell's Inequality and Entanglement (CHSH Test)", font_size=40).to_edge(UP)
        self.play(Write(title))
        self.next_slide()

        # 1. Setup: Entangled Source, Alice, and Bob
        source = Dot(color=YELLOW).move_to(ORIGIN)
        source_label = Text("Source (Entangled Pair)", font_size=32).next_to(source, DOWN)

        alice_pos = LEFT * 5
        bob_pos = RIGHT * 5

        alice = Circle(radius=0.7, color=BLUE).move_to(alice_pos)
        alice_label = Text("Alice's Lab", font_size=30).next_to(alice, UP)

        bob = Circle(radius=0.7, color=RED).move_to(bob_pos)
        bob_label = Text("Bob's Lab", font_size=30).next_to(bob, UP)

        self.play(
            FadeIn(source, source_label),
            FadeIn(alice, alice_label),
            FadeIn(bob, bob_label)
        )
        self.next_slide()

        # Animate particle transmission
        p1 = Dot(color=BLUE_A).move_to(source.get_center())
        p2 = Dot(color=RED_A).move_to(source.get_center())

        self.play(
            p1.animate.move_to(alice.get_center()),
            p2.animate.move_to(bob.get_center()),
            run_time=1.5
        )
        self.wait(0.5)

        self.play(FadeOut(p1, p2))
        self.next_slide()

        # 2. Measurement Settings

        # Alice's settings (a, a')
        a_label = MathTex(r"a, a'", color=BLUE).scale(1.2).next_to(alice, DOWN)

        # Bob's settings (b, b')
        b_label = MathTex(r"b, b'", color=RED).scale(1.2).next_to(bob, DOWN)

        self.play(Write(a_label), Write(b_label))
        self.next_slide()

        # 3. The Bell Parameter S (CHSH form)

        S_eq = MathTex(
            r"S = E(a, b) - E(a, b') + E(a', b) + E(a', b')",
            font_size=40
        ).move_to(ORIGIN).shift(DOWN * 1.5)

        E_def = MathTex(
            r"E(a, b) = P(A=B|a, b) - P(A\neq B|a, b)",
            font_size=30
        ).next_to(S_eq, DOWN, buff=0.5).set_color(YELLOW)

        self.play(Write(S_eq), Write(E_def))
        self.next_slide()

        # --- Scene 2: Classical vs. Quantum Limits ---

        self.play(
            FadeOut(source, source_label, alice, alice_label, bob, bob_label, a_label, b_label, E_def, title),
            S_eq.animate.move_to(UP * 2)
        )

        # 4. Classical Limit (Local Realism)
        classical_box = SurroundingRectangle(S_eq, color=GRAY, buff=0.5)

        classical_limit_text = MathTex(
            r"|S| \le 2",
            font_size=80,
            color=GREEN
        ).move_to(ORIGIN).shift(DOWN * 0.5)

        classical_realism = Text("Classical (Local Realism) Boundary:", font_size=30).next_to(classical_limit_text, UP, buff=0.5)

        self.play(
            Create(classical_box),
            Write(classical_realism),
            Write(classical_limit_text),
            run_time=2
        )
        self.next_slide()

        # 5. Quantum Prediction and Violation

        quantum_limit_text = MathTex(
            r"|S| \le 2\sqrt{2} \approx 2.828",
            font_size=80,
            color=RED
        ).move_to(ORIGIN).shift(DOWN * 0.5)

        quantum_label = Text("Quantum Mechanical Maximum (Tsirelson Bound):", font_size=30).next_to(quantum_limit_text, UP, buff=0.5).set_color(RED)

        # Replace the classical limit with the quantum limit
        self.play(
            Transform(classical_limit_text, quantum_limit_text),
            Transform(classical_realism, quantum_label),
            classical_box.animate.set_color(RED),
            run_time=1.5
        )
        self.next_slide()

        # 6. Visualization of the Violation

        # Create a number line to show the boundary
        num_line = NumberLine(
            x_range=[-3, 3, 1],
            length=10,
            color=WHITE,
            include_numbers=True,
        ).shift(DOWN * 2)

        # Highlight Classical Range (-2 to 2)
        classical_range = Rectangle(
            width=4,
            height=0.5,
            color=GREEN,
            fill_opacity=0.5
        ).move_to(num_line.n2p(0)).shift(UP * 0.3)

        # Highlight Quantum Maximum (2.828)
        quantum_max_point = Triangle(fill_opacity=1, color=RED).scale(0.15).move_to(num_line.n2p(QUANTUM_MAX)).shift(UP * 0.3)
        quantum_min_point = Triangle(fill_opacity=1, color=RED).scale(0.15).move_to(num_line.n2p(-QUANTUM_MAX)).shift(UP * 0.3)

        self.play(
            FadeOut(S_eq, classical_box, classical_limit_text, classical_realism),
            Create(num_line),
            FadeIn(classical_range),
            Write(Text("Classical Limit (|S| ≤ 2)").next_to(classical_range, UP, buff=0.1).set_color(GREEN))
        )
        self.next_slide()

        self.play(
            FadeIn(quantum_max_point),
            FadeIn(quantum_min_point),
            Write(Text("Quantum Test Results").next_to(quantum_max_point, DOWN * 2.0 + LEFT, buff=0.1).shift(DOWN).scale(0.4).set_color(RED))
        )

        self.wait(2)
        self.next_slide()


