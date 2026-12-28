"""Paleta de colores de la taxonomía MATH para las respuestas de los exámenes.
Es la paleta del material de Geometría Analítica I (tabla 1 del manuscrito «Colorea tu solución»),
usada igual en todos los cursos. Un solo lugar: construir.py y guia-colores.py la importan."""

# clave, nombre de la categoría, grupo, nombre del color, borde, fondo, qué hace el estudiante, ejemplo breve
CATS = [
 ('factual', 'Conocimiento factual', 'A', 'Amarillo', 'F2C200', 'FFF8D0',
  'Recuerda definiciones, fórmulas o teoremas.',
  'Escribir el teorema de Pitágoras o la fórmula de la distancia.'),
 ('comprension', 'Comprensión', 'A', 'Rosa', 'EE7FA2', 'FDE6EE',
  'Entiende el significado de los símbolos y reconoce ejemplos y contraejemplos.',
  'Sustituir los datos en una fórmula sabiendo qué representa cada símbolo.'),
 ('rutinario', 'Uso rutinario de procedimientos', 'A', 'Azul', '2340E0', 'E6EAFD',
  'Aplica algoritmos ya practicados en clase.',
  'Resolver un ejercicio casi idéntico a otro ya resuelto en el aula.'),
 ('transferencia', 'Transferencia de información', 'B', 'Morado', '8E3BA8', 'F1E4F6',
  'Pasa la información de una representación a otra: verbal, simbólica, gráfica o tabular.',
  'Dibujar el triángulo a partir de las coordenadas de sus vértices.'),
 ('aplicacion', 'Aplicación en situaciones nuevas', 'B', 'Verde', '1E9E4F', 'E3F5EA',
  'Elige y aplica un método en un problema que no ha visto.',
  'Plantear un problema con enunciado verbal que no se parece a los de clase.'),
 ('justificacion', 'Justificación e interpretación', 'C', 'Naranja', 'F57C00', 'FFEBD6',
  'Justifica pasos y resultados e interpreta lo que significan.',
  'Explicar por qué un paso es válido o qué significa la solución en el problema.'),
 ('implicaciones', 'Implicaciones, conjeturas y comparaciones', 'C', 'Azul claro', '1EA7E1', 'E0F4FC',
  'Formula conjeturas e implicaciones y compara enfoques.',
  'Buscar un contraejemplo o comparar dos maneras de resolver.'),
 ('evaluacion', 'Evaluación', 'C', 'Gris', '6F7380', 'ECEDF0',
  'Juzga métodos o soluciones con criterios.',
  'Revisar el propio resultado o decir si un razonamiento es correcto.'),
]
COHERENCIA = ('coherencia', 'Coherencia y orden', '—', 'Verde olivo', '808000', 'F4F4D9',
  'Texto que da orden y sentido a la respuesta (no es una categoría de la taxonomía).',
  'Frases que anuncian lo que se hará y enlazan un paso con el siguiente.')

PREFIJOS = [('Conocimiento factual', 'factual'), ('Comprensi', 'comprension'), ('Uso rutinario', 'rutinario'),
            ('Transferencia', 'transferencia'), ('Aplicaci', 'aplicacion'), ('Justific', 'justificacion'),
            ('Implicaciones', 'implicaciones'), ('Evaluaci', 'evaluacion')]


def clave(nombre):
    for p, k in PREFIJOS:
        if nombre.startswith(p):
            return k
    raise SystemExit('Categoría MATH desconocida en {{%s}}' % nombre)
