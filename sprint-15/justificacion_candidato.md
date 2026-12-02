# Justificación del modelo candidato

| Modelo | Métrica (accuracy) | Tiempo | Explicabilidad | Comentario |
| :--- | :--- | :--- | :--- | :--- |
| Baseline | 0.811 | $\approx 0.03\text{ s}$ | — | Referencia mínima |
| Regresión logística | 0.811 | $\approx 0.05\text{ s}$ | Alta | Sencilla y rápida |
| Bosque aleatorio | 0.811 | $\approx 0.5\text{ s}$ | Media | Solapa con la logística |
| Red neuronal (MLP) | 0.811 | $\approx 0.3\text{ s}$ | Baja | Solapa con la logística; más compleja |

**Explicación del modelo (Importancia por permutación)**
 **Análisis de variables**
 A partir del análisis de importancia por permutación sobre el conjunto de entrenamiento, se observa que:

**isla** es la variable más crítica para el modelo; al desordenarla, el rendimiento (caída de métrica) se reduce de manera más notable (~0.09).Le siguen de cerca variables como centro, municipio y modalidad, que también aportan información relevante para que el modelo tome su decisión predictiva sobre el nivel de los ciclos formativos.

### Conclusión
Elegi la **Regresión logística** porque, al comprobar el solape estadístico con los demás modelos, vemos que la diferencia de rendimiento es mínima y entra dentro del ruido. Al rendir prácticamente igual, priorizamos la simplicidad, la velocidad de entrenamiento y la explicabilidad que ofrece la regresión frente a modelos de caja negra.
