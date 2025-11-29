from manim import *
from manim_slides.slide import Slide


class Helper(Slide, Scene):
    def _wait_n_clear(self, **kwargs):
        self.wait()
        self.next_section(**kwargs)
        self.clear()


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


