# Vision Document: Dawn | Protagonist Horology Redesign

## 1. Executive Summary
**Dawn** evoluciona de ser un catálogo de relojes vintage a una plataforma de curaduría de **identidad cinematográfica**. El objetivo es que el coleccionista no compre un objeto, sino el "rol" de su personaje favorito. El diseño debe evocar la mística de una sala de cine clásica mezclada con la sofisticación técnica de un atelier moderno.

---

## 2. Visual Identity & Aesthetics
### 2.1 The "Cinematic Grit" Concept
- **Atmósfera:** Low-key lighting. Fondos en negro profundo (`#0a0a0a`) para maximizar el contraste con el oro (`#D4AF37`).
- **Texturas:** Incorporación de un sutil grano de película (film grain) mediante un overlay CSS para dar sensación de celuloide.
- **Tipografía:** 
    - **Títulos:** *Poiret One* (Monumental, estilo créditos de apertura).
    - **Cuerpo:** *Didact Gothic* (Limpieza técnica de guion original).

### 2.2 UI Patterns
- **Liquid Glass:** Mantener transparencias de alto nivel para simular el cristal de zafiro.
- **Micro-interacciones:** Cada click o hover debe sentirse como una "reacción" mecánica.

---

## 3. Information Architecture (The Storyboard)

### Section 1: The Cold Open (Hero)
- **Visual:** El reloj más icónico de la colección con un efecto de profundidad (Z-layering).
- **Copy:** "Ingeniería que protagoniza historias."
- **Interacción:** El texto de fondo se desplaza a una velocidad distinta al reloj (Parallax agresivo).

### Section 2: The Casting Call (Horizontal Gallery)
Aquí es donde implementamos el nicho **Protagonist Horology**. La galería no se divide por marcas, sino por **Arquetipos**:
1. **The Disruptor:** *Jordan Belfort* (Tag Heuer Professional).
2. **The Strategist:** *Michael Corleone* (Omega Constellation).
3. **The Maverick:** *Pete Mitchell* (Porsche Design Chrono).
4. **The Outlaw:** *Tony Montana* (Omega La Magique).

### Section 3: The Script (Technical Deep Dive)
- **Foco:** Desglose anatómico de los calibres.
- **Narrativa:** "¿Por qué este reloj fue elegido para este personaje?". Explicar la conexión entre la complicación técnica y la personalidad del protagonista.

### Section 4: The Final Scene (CTA)
- **Concepto:** "Encuentra tu rol".
- **Servicio:** Concierge especializado en localizar piezas vistas en pantalla.

---

## 4. Technical Specifications
- **Framework:** HTML5 / Tailwind CSS.
- **Motion Engine:** GSAP (GreenSock) + ScrollTrigger.
- **Scroll Engine:** Lenis (Smooth scrolling para sensación premium).
- **Icons:** Lucide Icons (Stroke-width: 1px para elegancia).

---

## 5. Implementation Roadmap

### Phase 1: Structural Update (Current)
- [x] Renombrar marca a "Dawn".
- [x] Establecer ADN de "Protagonist Horology".
- [x] Implementar Smooth Scroll y Horizontal Gallery.

### Phase 2: Content Injection
- [ ] Sustituir placeholders por imágenes de la lista de Instagram.
- [ ] Redactar copys específicos para cada "Arquetipo".
- [ ] Configurar los *Pins Interactivos* con anécdotas de las películas.

### Phase 3: Cinematic Polish
- [ ] Añadir overlay de grano de película.
- [ ] Implementar efectos de máscara de texto (Reveal animations).
- [ ] Optimización de rendimiento para animaciones GSAP.

---

**Dawn Heritage | 2026**
*"Own the screen's legacy."*
