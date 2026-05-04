# Feature Plan: The Deconstructed Caliber (Hero Animation)

Este documento define la narrativa, la viabilidad técnica y los pasos de implementación para la actualización principal de la pantalla de inicio de **Dawn | Protagonist Horology**, asegurando que cumpla con los estándares de rendimiento establecidos en `PERFORMANCE_ARCHITECTURE.md`.

---

## 1. Concepto y Narrativa Visual
**El Objetivo:** Transformar el Hero estático en una experiencia inmersiva de "Scrollytelling" de ultra-alta gama (estilo Apple) para introducir el concepto de *Protagonist Horology*.

**La Secuencia (UX):**
1. **Estado de Reposo:** El usuario entra a la página y observa el texto "REFLECT THE AURA" frente a un modelo fotorealista de un reloj mecánico clásico flotando en la oscuridad (completamente ensamblado).
2. **Scroll Inicial (Fase Sticky):** El usuario hace scroll hacia abajo, pero la página no desciende. En su lugar, el reloj comienza a desensamblarse en cámara lenta (Exploded View). El cristal, las manecillas, la esfera y los engranajes se separan en los 3 ejes (X, Y, Z).
3. **La Transición:** Los componentes microscópicos (engranajes, espirales) se desplazan hacia los márgenes de la pantalla, formando un "túnel" visual de polvo dorado. 
4. **Liberación del Scroll:** Una vez que el reloj está completamente desensamblado, la pantalla deja de estar "atrapada" y el usuario desciende suavemente hacia el carrusel de personajes (`01-wolf-of-wall-street`).

---

## 2. Arquitectura Técnica
Para mantener los **60fps** y no violar la regla de "Cero Fricción", rechazamos cargar un motor físico pesado (como Cannon.js) en el Hilo Principal. 

**La Estrategia Elegida:** `Canvas Image Sequence`
* Renderizaremos previamente una animación 3D de la explosión del reloj en software externo (Blender/Cinema4D).
* Exportaremos la animación como una secuencia de fotogramas (ej. 100 imágenes WebP hiper-comprimidas).
* Usaremos un `<canvas>` nativo de HTML5.
* **El Motor:** Un pequeño script en `requestAnimationFrame` leerá el porcentaje de `window.scrollY` y pintará el fotograma correspondiente en el canvas. (Ej: Scroll al 0% = Foto 1; Scroll al 50% = Foto 50).

**Beneficios:**
* Rendimiento inmaculado (el GPU solo pinta imágenes, no calcula física 3D en tiempo real).
* Permite fotorrealismo extremo (Raytracing) que los modelos `.glb` en la web no pueden alcanzar sin freír el CPU.

---

## 3. Hoja de Ruta de Implementación (Next Steps)

Para llevar esta característica a la vida real, debemos seguir estas 3 fases secuenciales:

### Fase 1: Migración de Entorno (Requisito Previo)
Actualmente el proyecto es un archivo `index.html` plano con Tailwind por CDN. Manejar más de 100 imágenes estáticas requiere un servidor de desarrollo moderno para pre-cargarlas en memoria sin parpadeos.
* **Acción:** Inicializar un entorno **Vite** o **Next.js**.
* **Acción:** Instalar Tailwind CSS localmente para minificar el código de producción.

### Fase 2: Obtención del Asset 3D
* **Acción:** Conseguir un asset de reloj desensamblándose (un video corto o crear la animación en Blender).
* **Acción:** Extraer la secuencia de fotogramas (usando un script de Python o FFmpeg) en formato `.webp` para que el tamaño no supere los 3MB en total.

### Fase 3: Programación del Canvas Scrollytelling
* **Acción:** Crear un contenedor `<section class="h-[300vh]">` para darle espacio al scroll.
* **Acción:** Configurar un `position: sticky` interno con el `<canvas>` al 100% del viewport.
* **Acción:** Escribir la lógica JS nativa que pre-carga las imágenes en un `Array` y dibuja el fotograma correcto usando `ctx.drawImage()`.
