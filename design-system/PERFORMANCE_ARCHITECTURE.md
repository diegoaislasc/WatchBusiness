# Arquitectura de Rendimiento: Dawn Heritage

Este documento registra los hallazgos críticos de rendimiento y establece las reglas de arquitectura frontend (basadas en estándares expertos) para el desarrollo continuo de **Dawn | Protagonist Horology**. Debe consultarse antes de añadir nuevas funcionalidades de diseño o animaciones complejas.

---

## 1. El Problema Original: "La Tormenta de Repintado"
Durante las iteraciones iniciales, el *scroll* vertical presentaba severas caídas de fotogramas (frame drops) y fricción. El análisis de causa raíz (RCA) reveló que el problema no era el tamaño del DOM ni de las imágenes, sino una combinación de **operaciones bloqueantes en el hilo principal** y **estrías en el compositor gráfico (Compositor Thread)**:

1. **Conflicto de Motores:** Utilizar `Lenis` (Smooth Scroll JS) y `GSAP ScrollTrigger` en paralelo generaba llamadas dobles a `requestAnimationFrame`, duplicando los cálculos físicos por fotograma.
2. **Pseudo-Elementos Fijos (`::before`):** La implementación de la textura granulada (Film Grain) usando un bloque con `position: fixed` sobre todo el viewport obligaba al navegador a repintar absolutamente toda la pantalla con cada pixel de scroll.
3. **Propiedades "Compositor Killers":** El abuso de `mix-blend-difference` en tipografías gigantes y `backdrop-filter: blur()` en el menú fijo destrozaban la aceleración por hardware, obligando al CPU a calcular transparencias matemáticamente en tiempo real.

---

## 2. La Solución Aplicada: Paradigma de "Cero Fricción NATIVA"
Se reconstruyó la interfaz eliminando las librerías de scroll-hijacking y adoptando estándares nativos del navegador.

### A. Scroll Físico (CSS Snap)
En lugar de forzar el scroll con JavaScript, delegamos la física al motor del sistema operativo mediante CSS nativo.
* **Técnica:** Se implementó `scroll-snap-type: y mandatory;` en el contenedor padre y `scroll-snap-align: start;` en cada sección.
* **Resultado:** 60-120 FPS estables, con un efecto de "imán" perfecto que encaja con la narrativa cinemática.

### B. Observabilidad Nativa (Intersection Observer API)
En lugar de usar GSAP para calcular la posición en píxeles del usuario, usamos la API nativa `IntersectionObserver`.
* **Técnica:** El navegador dispara eventos ligeros *únicamente* cuando un elemento entra o sale del viewport.
* **Resultado:** Cero carga en el hilo principal mientras el usuario scrollea; la animación solo se ejecuta una vez cuando el nodo es visible.

### C. Aceleración por GPU
Todo elemento que cambie visualmente debe ser promovido a la capa de la GPU.
* **Técnica:** Uso exhaustivo de la propiedad `will-change: transform, opacity;` y transiciones limpias con `transform: translateY()` en lugar de modificar propiedades de layout (como margins o top/left).

### D. Renderizado del Grano (Film Grain)
* **Técnica:** El grano pasó de ser un elemento fijo en el DOM a ser un `background-image` anclado al `<body>` interactuando con `background-blend-mode: screen;`. Al ser parte del *background*, el navegador lo compone de manera hiper-eficiente.

---

## 3. Reglas de Oro para Futuros Desarrollos

Cualquier nuevo desarrollador o iteración de diseño debe seguir estas reglas:

1. **NO librerías de Scroll:** Queda estrictamente prohibido reinstalar librerías como Lenis, Locomotive Scroll o SmoothScroll. Todo scroll debe ser nativo (CSS).
2. **Evitar Repintados:** Si agregas animaciones, usa ÚNICAMENTE `transform` y `opacity`. Animar propiedades como `width`, `height`, `padding`, o `box-shadow` provocará *Layout Thrashing*.
3. **Cuidado con los Filtros:** Limitar el uso de `backdrop-filter` y `mix-blend-mode`. Úsalos solo en elementos muy pequeños y estáticos. Jamás los apliques en contenedores grandes que pasen por encima del scroll.
4. **Imágenes Ligeras:** Todas las imágenes que se agreguen en el futuro deberán llevar el atributo nativo `loading="lazy"` para deferir su carga y mantener la inicialización rápida.
5. **Clip-Path Consciente:** Las revelaciones con `clip-path` son elegantes pero pesadas. Asegúrate siempre de combinarlas con `will-change: clip-path` para aliviar el motor de render.

> **Meta final:** Cada interacción en Dawn debe sentirse como presionar el cronógrafo de un reloj mecánico suizo: **Táctil, instantáneo y sin esfuerzo.**
