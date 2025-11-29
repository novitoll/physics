SCENES =
SCENES += QubitSuperposition
SCENES += QuantumComputing
SCENES += Abstraction

# RENDERER = --renderer opengl
RENDERER = --renderer cairo

QUALITY = -qm

.PHONY: clean
clean:
	rm -rf media slides

.PHONY: scene
scene:
	manim-slides render $(RENDERER) $(QUALITY) main.py $(NAME)
	manim-slides $(NAME)

.PHONY: scene-run
scene-run:
	manim-slides $(NAME)

.PHONY: run
run:
	manim-slides render $(RENDERER) $(QUALITY) main.py $(SCENES)
	manim-slides $(SCENES)
