# Cómo ahorrar tokens al generar videos con código

Guía práctica para hacer más videos (material entregado por el usuario).

## Reglas de sesión (modo ahorro)
1. Sin subagentes ni agentes en paralelo. Una escena a la vez.
2. No investigar ni reescribir el guion: ya está aprobado. Usar solo los datos dados.
3. Leer solo los archivos necesarios para la escena actual.
4. Reusar lo existente (personaje, fondos, componentes, escenas anteriores) antes de dibujar algo nuevo.
5. Lo realista va como imagen entregada. Claude solo anima: acercamientos, paneos, luz, cifras, etiquetas y texto.
6. Cada palabra clave mueve algo en pantalla. Nada quieto más de un segundo.
7. Para revisar: máximo 3 fotogramas por escena, juntos en una sola imagen pequeña. Más rondas solo si algo está roto.
8. Sin pasadas de pulido ni mejoras no pedidas.
9. Antes del video completo, prueba de 5 segundos de la escena más difícil.
10. Hooks extra sobre el mismo visual: cambia solo voz y texto.
11. Cuerpo sin hook y hooks sueltos se recortan del video completo con ffmpeg, sin volver a renderizar.
12. Respuestas cortas: qué se hizo en 2 líneas.
13. Al terminar cada escena, avisar para limpiar con /clear.

## Ficha de escena
```
ESCENA 3 · segundos 12 a 18
Frase: ...
Imagen: escena3-espejo.png
En "palabra": acercamiento lento a la cara
En "palabra": aparece la cifra contando
En "palabra": etiqueta con el nombre de la parte
```

## Antes de abrir Claude
- Guion, hooks y datos aprobados en un chat aparte.
- Una ficha por escena.
- Imágenes y voces generadas en tanda, con el mismo personaje.
- Video de 60 a 75 segundos, 8 a 10 escenas.
- Claude Code con Sonnet y esfuerzo bajo; Haiku para tareas simples.
- Trabajo pesado justo cuando se recarga el plan.

## Antes de pedir un video nuevo (multiplicar sin renderizar)
- Cortes de 15 a 40 segundos del video existente.
- Hook nuevo sobre el mismo cuerpo.
- Mismo video con otra voz.
- Escenas ya renderizadas reusadas como clips en CapCut.
