# Justificación del modelo candidato

| Modelo | Métrica (accuracy) | Tiempo | Explicabilidad | Comentario |
| :--- | :--- | :--- | :--- | :--- |
| Baseline | 0.811 | $\approx 0.03\text{ s}$ | — | Referencia mínima |
| Regresión logística | 0.811 | $\approx 0.05\text{ s}$ | Alta | Sencilla y rápida |
| Bosque aleatorio | 0.811 | $\approx 0.5\text{ s}$ | Media | Solapa con la logística |
| Red neuronal (MLP) | 0.811 | $\approx 0.3\text{ s}$ | Baja | Solapa con la logística; más compleja |

### Conclusión
Elegi la **Regresión logística** porque, al comprobar el solape estadístico con los demás modelos, vemos que la diferencia de rendimiento es mínima y entra dentro del ruido. Al rendir prácticamente igual, priorizamos la simplicidad, la velocidad de entrenamiento y la explicabilidad que ofrece la regresión frente a modelos de caja negra.
