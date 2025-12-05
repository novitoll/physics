SCENES =
SCENES += QubitSuperposition
SCENES += QuantumComputing
SCENES += Abstraction
SCENES += BlackbodyRadiationSetup
SCENES += UltravioletCatastrophe
SCENES += BohrHydrogenModel
SCENES += DeBroglieWaves
SCENES += Schrodinger
SCENES += HeisenbergUncertainty
SCENES += BornRuleVisualization
SCENES += DiracNotation
SCENES += SuperpositionGraph
SCENES += BellInequalityVisualization

# RENDERER = --renderer opengl
# --renderer cairo
RENDERER = 

QUALITY = 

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

.PHONY: render
render:
	manim-slides render $(RENDERER) $(QUALITY) main.py $(SCENES)

.PHONY: run
run:
	manim-slides $(SCENES)
