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

        m_prob = Text("probability").scale(0.4).next_to(m, LEFT*0.5, buff=0.6).set_color(GREEN)
        m_wave = Text("wave\nfunction").scale(0.4).next_to(m, DOWN + LEFT * 1.0, buff=0.5).set_color(GREEN)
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

        self.play(
            Create(math_lines), Write(m_nodes), run_time=1.5
        )
        self.next_slide()

        self.play(
            Create(physics_lines), Write(phy_nodes), run_time=1.5
        )
        self.next_slide()

        self.play(
            Create(program_lines), Write(pr_nodes), run_time=1.5
        )
        self.next_slide()

        self.play(
            Create(engineering_lines), Write(eng_nodes), run_time=1.5
        )
        self.next_slide()

        self.play(
            Create(l_mp_cross),
        )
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
            l_mu, l_pu, l_eu, l_pru, l_mp_cross, l_m_prob, l_m_wave, l_m_state, l_phy_super, l_phy_entag, 
            l_pr_qc, l_pr_sim, l_pr_hw, l_eng_ti, l_eng_sc
        )
        all_other_text = VGroup(m, physics, program, eng, m_nodes, phy_nodes, pr_nodes, eng_nodes)
        elements_to_clear = VGroup(all_lines, all_other_text, math_ellipse, physics_ellipse)
        
        self.play(
            FadeOut(elements_to_clear),
            run_time=1.0
        )
        self.wait(0.5)

        # Transform "Understanding" to the top-right corner
        self.play(
            understanding.animate.to_corner(UP + LEFT).scale(0.5),
            run_time=1.5
        )
        self.wait(0.5)
        
        continuation_text = Text(
            "of Old Quantum Physics (1900 - 1925)", 
            t2c={'Old Quantum Physics': BLUE}
        ).scale(0.4)
        continuation_text.next_to(understanding, RIGHT * 1.2, buff=0.1)
        
        self.play(
            Write(continuation_text),
            run_time=2.0
        )
        self.wait(5)

        self._wait_n_clear()



class QuantumComputing(MovingCameraScene):
    # TODO
    def get_boxed_bits(self, value, length, height=0.5):
        boxes = Square(length)
        boxes.set_height(height)
        boxes.set_stroke(WHITE, 2)
        bits = BitString(value, length)
        for bit, box in zip(bits, boxes):
            bit.move_to(box)
        return VGroup(boxes, bits)

    def construct(self):
        # Titles
        classical, quantum = symbols = VGroup(
            get_classical_computer_symbol(),
            get_quantum_computer_symbol(),
        )

        for symbol, vect in zip(symbols, [LEFT, RIGHT]):
            symbol.set_height(1)
            symbol.move_to(vect * config.frame_width / 4)
            symbol.to_edge(UP, buff=MED_SMALL_BUFF)

        v_line = Line(UP, DOWN).set_height(config.frame_height)
        v_line.set_stroke(WHITE, 1)

        self.add(symbols)
        self.add(v_line)
        self.wait()


class Blackbody(Helper):
    def construct(self):
        return super().construct()
