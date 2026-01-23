# TrasterOne - Contexto del Proyecto

**Estado:** Primera reunión completada (13 ene 2026)
**Contactos:**
- Javier Tuya - javier.tuya@trasterone.com (cofundador, negocio)
- Luis Hernández (desarrollo técnico)

---

## Qué es TrasterOne

Plataforma de comparación de trasteros a nivel nacional. Marketplace B2B que conecta usuarios que buscan trasteros con operadores (dueños de centros de trasteros).

**Datos clave:**
- ~1.800 centros en base de datos (esperan llegar a 2.400 en 1-2 meses)
- ~900 empresas operadoras
- 120 usuarios registrados (~250 centros)
- **75 centros de pago** (suscripción activa)
- ~50.000 visitas mensuales a centros
- ~5 consultas diarias por WhatsApp

---

## Modelo de Negocio

- Listado gratuito para todos los operadores
- **Suscripción mensual por centro** = mejor posicionamiento en búsquedas
- Valor: más visibilidad → más leads → más alquileres
- Los que pagan aparecen primero en resultados de búsqueda

---

## Stack Técnico

- **Frontend:** React
- **Backend:** Next.js
- **Base de datos:** PostgreSQL con geolocalización (PostGIS)
- **Hosting:** Servidor propio en online.net, usando Kubernetes
- **Automatización:** N8N instalado (sin uso actual)
- **Código:** En GitHub (nos darán acceso)

---

## Lo que Necesitan (Automatizaciones)

### 1. Chatbot IA para WhatsApp
**Problema:** Javier dedica tiempo a responder manualmente ~5 consultas diarias de WhatsApp tipo "busco trastero en Arganzuela".

**Solución:**
- Bot que entienda ubicación y necesidades del usuario
- Consulte la base de datos geolocalizada
- Recomiende centros priorizando los de pago
- Pueda consultar webs de operadores para info adicional (promociones, condiciones)
- Solo responda preguntas relacionadas con trasteros

### 2. Proceso de Follow-up y Cierre de Leads
**Problema:** Se pierden leads porque:
- Operadores no conocen la plataforma y no responden
- No hay seguimiento post-contacto
- No se redirige a alternativas si el primer contacto falla

**Solución:**
- Seguimiento automático a las 24-48h del formulario de contacto
- Preguntar al usuario: "¿Te han contactado? ¿Has cerrado?"
- Si no → sugerir centros alternativos (priorizando los de pago)
- Tipo Booking: "No reservaste, ¿te interesan estas opciones?"
- Dar más valor a los suscriptores de pago

---

## Reglas de Negocio Importantes

1. **Siempre priorizar centros de pago** en recomendaciones
2. **Geolocalización:** Las sugerencias deben estar en radio razonable (1-5 km), no Alcorcón si busca en Salamanca
3. **Valor al suscriptor:** El que paga debe sentirse "querido" con más leads

---

## Próximos Pasos

1. **Ellos:** Luis Hdez nos da acceso al repo de GitHub
2. **Nosotros:** Revisar código y plataforma, probar como usuario
3. **Nosotros:** Preparar propuesta con las dos automatizaciones
4. **Después:** Implementar agentes conectados a su base de datos

---

## Notas de la Reunión

- Javier asistió al curso de Cloud Code en Cámara de Comercio pero no pudo implementar por límite de uso gratuito
- Llevan 2 años perfeccionando la plataforma, ahora es momento de escalar
- No han hecho publicidad masiva todavía - primero querían que funcionara bien
- La nueva versión de la plataforma está enfocada en mobile
