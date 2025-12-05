import random
from manim import *
from manim_slides.slide import Slide


class Helper(Slide, Scene):
    def _wait_n_clear(self, **kwargs):
        self.wait()
        self.next_section(**kwargs)
        self.clear()

    def get_de_broglie_wave(self, n, radius=1.3, phase_shift=0):
        """Generates points for a standing wave with n full wavelengths around the circumference."""
        points = []

        # The radius of oscillation is scaled to make the wave visible
        oscillation_amplitude = 0.15 # Reduced amplitude slightly for smaller radius

        # Use 360 points for a smooth circle/wave
        for i in range(360):
            phi = i * DEGREES # Angle in radians

            # The wave equation: deviation proportional to sin(n * phi + phase_shift)
            deviation = oscillation_amplitude * np.sin(n * phi + phase_shift)

            # Calculate the radial vector (x, y)
            x = (radius + deviation) * np.cos(phi)
            y = (radius + deviation) * np.sin(phi)

            points.append(np.array([x, y, 0]))

        points.append(points[0])
        return VMobject(stroke_width=3, color=PINK).set_points_as_corners(points)


# From http://github.com/3b1b/videos/blob/a4657fb8df3f2e902944bf26f4da526725c3532c/_2025/grover/qc_supplements.py#L21
def get_quantum_computer_symbol(height=2, color=GREY_B, symbol_tex=R"$|Q\rangle$", symbol_color=TEAL):
    chip = SVGMobject("../../cpu-chip.svg", height=height)
    chip.to_edge(RIGHT)
    chip.set_fill(GREY_C)
    # chip.set_shading(0.7, 0, 0)
    symbol = Tex(symbol_tex, height=0.4 * chip.height)
    symbol.set_fill(symbol_color)
    symbol.set_stroke(symbol_color, 1)
    symbol.move_to(chip)
    result = VGroup(chip, symbol)
    return result


def get_classical_computer_symbol(height=2, color=GREY_B, symbol_tex=R"$\mathcal{C}$", symbol_color=YELLOW):
    return get_quantum_computer_symbol(height, color, symbol_tex, symbol_color)

def get_bit_circuit(n_bits=4):
    circuit = SVGMobject("BitCircuit")
    circuit.set_stroke(WHITE, 2)
    circuit[-2:].set_fill(WHITE, 1)
    result = circuit.get_grid(1, n_bits, buff=0)
    return result

def generate_dot_shell(min_r, max_r, count, color, radius):
    """
    Generates a VGroup of dots randomly placed within a spherical shell [min_r, max_r].
    The radius sampling is adjusted to ensure uniform density in 3D volume,
    and guarantees no dots are generated below min_r.
    """
    dots = VGroup()

    # Calculate the volume factor difference to ensure uniform density 
    # within the shell [min_r, max_r]
    r_min_cubed = min_r**3
    r_max_cubed = max_r**3
    volume_diff = r_max_cubed - r_min_cubed

    for _ in range(count):
        # 1. Generate r_cubed in the range [r_min_cubed, r_max_cubed]
        # This ensures the resulting r will be in [min_r, max_r]
        r_cubed = r_min_cubed + volume_diff * random.random()
        
        # 2. Take the cube root to get the actual radius r
        r = np.cbrt(r_cubed)

        # Generate random angular coordinates (uniform distribution on a sphere)
        theta = 2 * PI * random.random()
        phi = np.arccos(2 * random.random() - 1)

        # Convert spherical to Cartesian coordinates (x, y, z)
        x = r * np.sin(phi) * np.cos(theta)
        y = r * np.sin(phi) * np.sin(theta)
        z = r * np.cos(phi)

        dot = Dot(point=[x, y, z], radius=radius, color=color)
        dot.set_opacity(0.4)
        dots.add(dot)
    return dots


class BitString(VGroup):
    def __init__(self, value, length=4, buff=SMALL_BUFF):
        self.length = length
        bit_mob = Integer(0)
        super().__init__(bit_mob.copy() for n in range(length))
        self.arrange(RIGHT, buff=buff)
        self.set_value(value)

    def set_value(self, value):
        bits = bin(value)[2:].zfill(self.length)
        for mob, bit in zip(self, bits):
            mob.set_value(int(bit))


