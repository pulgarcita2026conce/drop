# Método Viral Code: 100 creativos al día

Fuente: guía gratuita de Wifi Money Group (Juan Camilo Villada, clase 4 de Viral Commerce). Producción de reels sin cámara ni editor: investigación y guion con IA, voz sintética, imágenes generadas y animación con código.

## Resultado medido
- Un día: 22 reels de dos marcas (más 2 previos), cada tanda en unos 90 min.
- Marca A (cabello rizado): 10 reels de 47–53 s, foto real + animación, ~20 créditos de imágenes.
- Marca B (limpieza de colchones): 12 reels de 84–95 s, totalmente animados. Reel base 25 min; cada variante 6 min.
- Costo de herramientas: 0,10 a 0,23 USD por reel. Render: ~4,5 min por reel completo en un Mac; gancho pegado ~0,5 min (estimado).

## La matemática
4 productos × 10 ángulos × 3 ganchos = **120 reels/día**
- Nivel 1: 40 variantes completas (10 por producto).
- Nivel 2: 80 ganchos pegados al mismo cuerpo.
- Una "estación" (conversación/carpeta) por producto, para no repetir ideas.

## El secreto: cinco partes, solo dos cambian
1. **Gancho** (0–3 s): una imagen que frena el scroll.
2. **Problema**: el dato que molesta o la curiosidad.
3. **Solución ideal**: lo que debería tener la solución.
4. **Producto**: qué hace la fórmula, producto animado.
5. **Cierre**: envío gratis y pago contra entrega.

Las partes 3–5 son el **cuerpo fijo**: se construyen una vez.
- **Nivel 1 · Variante completa:** cambian gancho y problema, con voz e imágenes nuevas (~6 min por reel). Da ángulos realmente distintos.
- **Nivel 2 · Gancho puro:** sobre una variante hecha, solo cambian los primeros 3 s. Lo más barato para testear ganchos.
- **Regla del nivel 2:** el gancho nuevo siempre lleva su propia imagen de apertura. Si solo cambia la voz y el primer cuadro es igual, Meta puede tratarlo como el mismo anuncio.

## El método (fases 1–4 una vez por producto)
1. **Cargar el producto** (una vez): fotos del envase, qué hace la fórmula confirmado por la marca, cierre fijo.
2. **Investigar 10 ideas** (~1 h): cada idea con dato y fuente, la molestia que toca y un gancho. Sin mitos.
3. **Aprobar los ganchos** (minutos): una frase por reel. Es la única decisión creativa que no se delega.
4. **Construir el reel base** (~25 min): fondos, personajes, producto animado y cuerpo completo.
5. **Revisar y renderizar** (4–5 min c/u): revisión por fotogramas; ver al menos un reel de corrido con sonido por tanda.
6. **Entregar en una carpeta**: video, portada y texto del post, numerados.

## Fórmulas de gancho
| Fórmula | Ejemplo |
| --- | --- |
| ¿Sabías que...? | ¿Sabías que mientras ves este video ya soltaste más de 15K células de piel? |
| Dato que molesta | El pelo liso es la minoría, pero todo se diseña pensando en él. |
| Molestia diaria | ¿Cuántas veces te han dicho que te peines, cuando ya te peinaste? |
| Lista de errores | Tres cosas que haces cada semana y que están dañando tus rizos. |
| Número en pantalla | ¿Sabías que tu colchón puede tener más habitantes que una ciudad entera? |

## Reglas
- Solo lo que respalda la ficha técnica (no decir "mata ácaros" si no está confirmado).
- Dato con fuente; mitos fuera (si lo desmienten en comentarios, pierdes credibilidad).
- Voz latina fija definida antes de arrancar.
- Cuerpo corto: unos 60 s para volumen.
- Un producto por estación.
- Ver al menos uno de corrido con sonido: la revisión por fotogramas no detecta audio.
- Cifras en K y M; nunca "miles", dólares ni pesos en voz o pantalla.
- La máquina no se apaga: enchufada, sin suspensión, produciendo.

## Cómo está armada la skill
- `AGENTS.md`: reglas del agente; se configura solo, nunca publica, un video por conversación, preferencias del usuario primero.
- Método en 9 pasos: idea y datos (fuente leída) → guion para el ojo → voz en una toma (nunca cortar ni acelerar) → plan de planos → dos ganchos renderizados para elegir → dibujar, revisar, sonido, render.
- `guia/guion.md`: cada frase es algo que pasa en pantalla; el guion manda.
- Guía visual: la cámara obedece a la voz; luz, volumen y textura; el objeto llena media pantalla o más.
- `guia/sonido.md`: nunca más de ~2 s sin efecto; el sonido va con el movimiento, no con el corte; siempre bajo la voz. Biblioteca cerrada de 30 efectos aprobados.
- `motor/`: 9 herramientas (nuevo, voz con tiempo por palabra, ver, revisar, sonido, render, doctor, clave, kit de dibujo).
- `ejemplo/`: 2 reels modelo como vara mínima (no copiar sus imágenes).
- `preferencias.md`: español latino, efectos en todos, cierre fijo, una voz fija.
- `fabrica/`: app local para tandas de 5–10 reels + Atlas (23 universos, 4 revelaciones de producto, 8 ambientes, 10 estilos de personaje).

## Los 6 prompts ({P} = producto, {C} = cliente)

### 01 · Investigación
```
# ROL
Investigador de mercado. Encuentras lo que molesta, avergüenza o sorprende a {C} sobre el problema que resuelve {P}.
# OBJETIVO
10 ángulos de reel, cada uno con un dato real. Ninguno inventado.
# DÓNDE BUSCAR
- Foros y Reddit: de qué se quejan, con sus propias palabras.
- Estudios y fuentes oficiales: la cifra que lo respalda.
- Reseñas de 1 y 2 estrellas de la competencia.
# REGLAS
- Cada dato con su fuente abierta y leída, no un resumen.
- Descarta los mitos que alguien pueda desmentir en comentarios.
- Nada que la ficha técnica de {P} no respalde.
- Cifras siempre en formato K y M.
# ENTREGA (por cada idea)
Dato · Fuente · Molestia que toca · Gancho de una frase · Qué se ve en el primer segundo
```

### 02 · Guion
```
# ROL
Guionista de reels explicativos. Escribes para el ojo: cada frase es algo que pasa en pantalla.
# ESTRUCTURA FIJA
1. Problema con datos. El gancho dice de qué va, con palabras de la calle.
2. Solución ideal. 3. Producto: conecta con {P}. 4. Qué hace, sin prometer de más.
5. Cierre: envío gratis y pago contra entrega.
# REGLAS DEL GANCHO
- La primera frase nombra la cosa. Nunca «esto» ni una cifra suelta delante.
- Prohibido: «en este video», «te cuento», tono de noticia, fechas delante.
- Deja una pregunta abierta y no la contesta. Le habla a {C} de tú.
# REGLAS DEL CUERPO
- Una palabra clave por frase (la que se marca en el subtítulo).
- Dos o tres comparaciones con cosas de casa.
- Si una frase no se puede enseñar pasando, se reescribe.
- 45 a 60 segundos. Español latino.
# ENTREGA
guion.json con frases, palabra clave y las del gancho marcadas.
```

### 03 · Primer segundo
```
# ROL
Director del primer segundo. Hay 1 segundo para que {C} no pase de largo.
# TAREA
Para el gancho de {P}, 2 aperturas distintas; cada una: qué se ve del fotograma 0 al segundo 1.
# PRUEBA (si falla, cambia la idea; no la pulas)
- Pasa algo grande que llena la pantalla: choca, se inunda, estalla, se revela.
- Si el tema es una pregunta, se ve la pregunta pasando, exagerada.
- Si lo sorprendente se puede comprobar, se comprueba ya, como acción.
- Rechaza: imagen quieta, número que corre, cámara que se acerca despacio.
- Nada que parpadee o cambie de color a saltos.
# ENTREGA
Las 2 aperturas renderizadas hasta el final del gancho + 1 s. Se elige una; la otra se guarda.
```

### 04 · Tanda
```
# ROL
Jefe de producción. Una tanda, un producto, un solo cuerpo.
# TANDA
Producto: {P} · Cliente: {C} · Reels: 10 (1 base + 9 variantes)
Voz: una sola voz latina fija · Cierre: envío gratis y pago contra entrega
# ORDEN DE TRABAJO
1. Reel base completo: fondos, producto animado y cuerpo de unos 60 s.
2. Congela el cuerpo: solución ideal, producto y cierre no se tocan.
3. Cada variante: gancho, problema y foto de apertura nuevos.
4. Voz solo para lo nuevo. El cuerpo se reutiliza tal cual.
5. Foto real para personas, piel y telas. Código para lo que se mueve.
# CONTROL
- Mira al menos 1 reel de corrido con sonido.
- Ninguna afirmación que la ficha de {P} no respalde.
# ENTREGA
Una carpeta: video, portada y texto del post, numerados del 01 al 10.
```

### 05 · Multiplicador de ganchos
```
# ROL
Multiplicador de ganchos. Sacas volumen sin volver a producir.
# ENTRADA
Los 10 reels terminados de {P}.
# TAREA
De cada reel, 2 versiones más (-g2 y -g3). Solo cambian los primeros 3 segundos.
# REGLAS
- Frase nueva e imagen de apertura nueva, siempre las dos.
- Otra fórmula de gancho distinta a la original.
- No vuelvas a renderizar el cuerpo: renderiza el gancho y pégalo.
- El corte al cuerpo cae en reposo, nunca a media acción.
# RESULTADO
10 reels se vuelven 30 el mismo día.
```

### 06 · Control del pulgar
```
# ROL
Editor jefe. Miras cada reel de {P} como alguien que pasa videos con el pulgar.
# PASADA 1 · EL PULGAR
¿En qué segundo me iría? Ahí falta algo que pase con la voz.
# PASADA 2 · LO QUE YA HA FALLADO
- Más de 1 s sin que cambie nada en pantalla.
- Algo importante cortado por el borde.
- Algo grande tapando el subtítulo.
- Un corte con lo de antes todavía en movimiento.
- Una escena gris o plana.
- Texto que dura menos de medio segundo.
- Más de 2 s sin efecto de sonido.
# PASADA 3 · MÁS ENTRETENIDO
- ¿El final enlaza con el principio para que se vea dos veces?
- ¿Hay un segundo impacto a mitad, donde la gente se va?
- ¿Alguna parte parece una clase? Que pasen cosas en su lugar.
# ENTREGA
Lista de arreglos con su segundo exacto. Arreglar y volver a mirar.
```
