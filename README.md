# Impacto económico de El Niño en el Perú | Solow extendido
Simulación ilustrativa de choques climáticos en un modelo de Solow con capital privado y público (base, choque, prevención, reconstrucción). Tema de Macroeconomía Dinámica (UNI).

## Objetivo
Explorar, con una simulación ilustrativa, cómo un choque climático tipo El Niño (caída de productividad y destrucción de capital) afecta al producto en un modelo de Solow con capital privado y público, y cómo cambian las brechas con prevención o reconstrucción.

## Metodología
- Función de producción Y = A·Kp^0.35·Kg^0.15·L^0.50 con L = A = 1 en estado estacionario inicial.
- Inversión como proporción del producto (privada 17 %, pública 6 %) y depreciación trimestral (2.5 % y 1.5 %).
- Choque en el trimestre 8: productividad −4 %, capital privado −2.5 %, capital público −9 %.
- Cuatro escenarios sobre 80 trimestres: **base**, **choque**, **prevención** (choque a la mitad de severidad) y **reconstrucción** (inversión pública +2.5 p.p. del producto durante los trimestres 9 a 16).
- Parámetros hipotéticos; sin calibración empírica ni identificación causal.

## Herramientas
Python, NumPy, pandas, Matplotlib.

## Resultados reproducidos (brecha del producto respecto al escenario base)
| Escenario | Brecha mínima (t = 8) | t = 16 | t = 80 |
|---|---|---|---|
| Choque | −6.18 % | −2.17 % | −1.25 % |
| Prevención | −3.10 % | −1.07 % | −0.62 % |
| Reconstrucción | −6.18 % | −1.51 % | −0.74 % |

Los porcentajes son **únicamente simulados** y dependen de parámetros hipotéticos; no deben leerse como estimaciones del impacto real de El Niño.

![Escenarios](escenarios.png)

## Reproducción
```bash
pip install -r requirements.txt
python analisis.py
```

## Contexto académico y coautoría
Ejercicio independiente sobre una pregunta estudiada en el curso Macroeconomía Dinámica (FEE61L, Universidad Nacional de Ingeniería, 2026). El trabajo académico grupal fue elaborado por Hector Jose Cachay Veliz, Katherine Bellastefany Lavando Acevedo, Alessandra Nayumy Pozo Polinar y Ander Leonel Ruiz Gutierrez. **El informe grupal no se incluye** ni se afirma que este código replique sus resultados.

## Autoría y estado de validación
Ejercicio de aprendizaje preparado con asistencia de IA y publicado con fines académicos y de portafolio. Los resultados de este repositorio se reprodujeron ejecutando el código incluido (8 de diciembre de 2026); la revisión y réplica personal de la autora continúa. No constituye asesoramiento financiero, modelo de decisión crediticia ni publicación científica.
