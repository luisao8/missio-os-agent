# Proyecto Invero Capital - Contexto Completo

## El Cliente

**Invero Capital** - Consultora de real estate comercial en España (locales high street, retail, oficinas).

**Contactos:**
- **Iñigo Imedio** (i.imedio@inverocapital.es, +34 629 950 554) - Consultor High Street, favorable a tecnología, aliado interno
- **Borja Suárez** (borjasuarez@inverocapital.es, +34 657 444 762) - Socio Director, hace las preguntas técnicas
- **Edu** - Socio capitalista, decision maker final, escéptico, "vieja escuela", piensa en pequeño

**Oficina:** C/Serrano 98, bajo izq. 28006 Madrid
**Web:** www.inverocapital.es
**Tel:** +34 911 345 140

**Datos de negocio:**
- ~800 clientes (marcas, inversores, propietarios)
- ~1000 locales en cartera
- Usan **Microsoft 365** (Outlook, OneDrive, Teams, Word)
- **CRM actual: Salesprop** (1.440€/año) - CRM inmobiliario español

---

## Cronología del Proyecto

| Fecha | Evento |
|-------|--------|
| Mayo 2025 | Primera reunión con Iñigo |
| Julio 2025 | Primera propuesta de partnership tecnológico |
| Agosto 2025 | Reunión seguimiento |
| Septiembre 2025 | Propuesta "Sonar Invero" - sistema de alertas en tiempo real |
| Octubre 2025 | Presentación formal + documento de investigación 40+ fuentes de datos |
| 25 Nov 2025 | Reunión clave donde rechazaron propuesta grande |
| 4 Dic 2025 | Enviamos propuesta reformateada "Sistema Operativo Invero" |
| 5 Dic 2025 | **Borja responde pidiendo funcionalidades adicionales** |

---

## Propuesta Original Rechazada: "Cerebro Invero"

Sistema de inteligencia de mercado inmobiliario con:

1. **Sonar**: Alertas <10 min cuando sale oportunidad al mercado (via Lystos)
2. **Matching**: Conexión automática oportunidad-inversor
3. **Enriquecimiento**: Catastro, Foursquare, demográfico, footfall
4. **Valoración**: Scoring predictivo de oportunidades

**Por qué se rechazó (reunión 25 Nov):**
- Success fee 0.5% = LÍNEA ROJA de Edu ("o cero o nada")
- Mensual 1.500€ considerado alto
- Edu: "Un CRM no te cobra porcentaje de operaciones"
- Edu quiere contratar administrativa en vez de usar IA
- Comparación con CRM básico - no entienden diferenciación

**Citas clave de la reunión:**
> "Sí o sí, tiene que ser cero" (Iñigo sobre success fee)
> "Que se ponga a hacer fichas una persona" (Edu prefiere administrativa)
> "Él está pensando muy pequeño" (Iñigo sobre Edu)

---

## Propuesta Enviada (4 Dic): Sistema Operativo Invero

**Precio:** 10.000€ setup único + 0€ mensual nuestro

**Incluye:**
- Claude + MCPs para Microsoft 365 (Outlook, Calendar, OneDrive, Word, Teams)
- Skills personalizados para generar documentos
- Búsqueda inteligente en emails/documentos
- Resumen de reuniones
- Formación (2 sesiones) + 2 semanas soporte

**Costes recurrentes:**
- Nuestro: 0€/mes
- Licencias Claude: 450€/mes (5 usuarios x 90€) - lo pagan ellos directamente

**Comparativa en propuesta:**
- Administrativa: 25.000€/año
- Sistema Operativo: 15.400€ año 1 (10k + licencias)
- Ahorro 3 años: 48.800€

---

## Respuesta de Borja (5 Dic 2025)

### Funcionalidades adicionales solicitadas:

**1. Matching locales ↔ marcas/inversores**
> "Saca 5 locales que encajen con la demanda de PRIMOR"
> "Saca 5 inversores que puedan comprar SERRANO 226"

**2. Acciones proactivas sobre emails**
> "Tienes pendiente mandar mail de seguimiento a JD SPORTS del mail que enviaste hace 2 semanas y todavía no ha contestado"
> "¿Quieres que haga dossier del local que te ha mandado Mariano García?"

**3. Preguntas operativas:**
- Precio CRM Salesprop: 1.440€/año (para actualizar comparativa)
- ¿Mantenimiento después de semana 3?
- ¿Ejemplo de producto funcionando? (quieren demo)

---

## Estructura de Datos que Manejan

**Email de Borja (25 Nov) detallando su modelo de datos:**

### a) Locales comerciales
- ID del local
- Dirección, ciudad, zona, barrio
- m² planta calle / planta sótano / almacén
- Fachada (metros), altura, salida de humos, uso permitido
- Renta actual / potencial, precio de venta, gastos, IBI
- Estado: libre, alquilado, reservado, en negociación

### b) Propietarios
- Nombre / empresa
- Datos de contacto: teléfono, email
- Perfil: fondo, family office, particular, banco
- Preferencia: alquilar, vender, ambas
- Ticket mínimo/máximo, zonas de interés

### c) Marcas que buscan local
- Nombre de la marca / grupo
- Tipo de negocio: restauración, retail moda, supermercado, servicios
- Zonas prioritarias
- Requisitos: m² mínimos/máximos, condiciones técnicas (salida humos, terraza, esquina)
- Renta máxima / % sobre ventas
- Urgencia (alta, media, baja)
- Fecha última actualización del mandato

### d) Inversores que compran locales
- Nombre / tipo (REIT, fondo, family office, etc.)
- Ticket (min–max)
- Rentabilidades objetivo
- Tipología: high street, locales con inquilino, vacíos, portfolios
- Zonas/ciudades de interés
- Estrategia (core, value-add, oportunista)

---

## Investigación Técnica Realizada: "Cerebro Invero"

**Documento completo:** `clientes/Invero/invero_doc.txt` (1800+ líneas)

### Fuentes de datos identificadas (40+):

**POI y búsqueda local:**
- Foursquare Places API (100M+ establecimientos, check-ins, ratings)

**Movilidad y footfall:**
- Placer.ai (foot traffic, trade areas)
- GTFS transporte público Madrid

**Datos catastrales:**
- Catastro oficial (API gratuita)
- Goolzoom (Catastro + Registro + Mercado integrado)

**Demografía:**
- INE ADRH (renta por sección censal)
- Panel Indicadores Madrid (desempleo por barrio)

**Proveedores inmobiliarios:**
- **Lystos** (alertas <10 min, ~8.5k€/año) - SELECCIONADO
- Urban Data Analytics (190 indicadores, cada 12h)
- Casafari (alertas cada 5 min, global)

**Urbanismo:**
- Licencias obra Madrid (datos.madrid.es)
- Proyectos estratégicos (Madrid Nuevo Norte, etc.)

---

## Lo Que Realmente Quiere Invero

### Lo que piden literalmente:
1. **Matching**: "5 locales para PRIMOR" / "5 inversores para Serrano 226"
2. **Seguimiento proactivo**: "Tienes pendiente seguimiento a JD SPORTS"
3. **Sugerencias de acción**: "¿Quieres que haga dossier del local de Mariano?"

### Eso suena a CRM... pero ya tienen Salesprop

**Lo que Salesprop SÍ hace:**
- Guarda locales con datos
- Guarda clientes con criterios
- Guarda contactos

**Lo que Salesprop NO hace:**
- No habla con ellos (tienen que entrar a buscar)
- No conecta con su email (las relaciones viven en Outlook, no en el CRM)
- No recuerda contexto (qué se habló, qué se rechazó, por qué)
- No genera documentos
- No sugiere acciones

### La clave: No quieren un CRM. Quieren un asistente con memoria.

```
CRM = Base de datos que TÚ consultas
Lo que quieren = Asistente que TE consulta a ti
```

Un asistente que:
1. **SABE** todo lo de su negocio (locales, clientes, propietarios)
2. **RECUERDA** todo lo que pasa (emails, reuniones, llamadas)
3. **CONECTA** los puntos (este cliente rechazó esto, pero le encajaría aquello)
4. **ACTÚA** proactivamente (oye, no te han respondido)
5. **GENERA** lo que necesitan (fichas, propuestas, emails)

### Insight crítico: No quieren meter datos

> "Tienes una conversación con el propio chat GPT y le dices 'el propietario Luis Alarcón tiene cinco locales en tal sitio' y él lo registra" - Iñigo en la reunión

Quieren **hablar con el sistema y que aprenda**. No quieren abrir Salesprop y rellenar campos.

### Resumen técnico de necesidades:

| Necesidad | Solución |
|-----------|----------|
| Datos de locales/clientes | Import de Salesprop o reemplazo |
| Matching por criterios | Filtros + búsqueda semántica |
| Contexto de relaciones | **Knowledge Graph** |
| Se autoalimenta | Extracción de emails + conversaciones |
| Seguimiento proactivo | Tracking de emails + reglas |
| Genera documentos | Skills (ya lo tenemos) |

### Conclusión: Es un asistente con memoria persistente

No es un CRM. No es un chatbot. Es algo entre medias:
- La **memoria** de un CRM (datos estructurados)
- La **inteligencia** de un LLM (entiende lenguaje natural)
- La **proactividad** de un asistente (sugiere acciones)
- El **contexto** de un grafo (recuerda relaciones)

---

## Por Qué un Knowledge Graph (no solo CRM)

### El problema con Salesprop (CRM actual):

Un CRM guarda **datos planos**:
- Local: Serrano 226, 200m², 15k€/mes
- Cliente: PRIMOR, busca retail

### Lo que un Knowledge Graph captura - **RELACIONES**:

```
PRIMOR → rechazó → Serrano 180 (motivo: precio alto)
PRIMOR → negoció con → Juan García (propietario)
Juan García → también tiene → Goya 45, Velázquez 12
Goya 45 → encaja con perfil de → MANGO
MANGO → competidor de → PRIMOR (no poner juntos)
Serrano 180 → similar a → Serrano 226 (misma calle, mismo rango)
```

### Valor diferencial del grafo:

1. **Historial de relaciones** - quién habló con quién, qué se negoció
2. **Rechazos y motivos** - no proponer lo mismo dos veces
3. **Conexiones entre propietarios** - "este propietario tiene 3 locales más"
4. **Competencia entre marcas** - no poner ZARA al lado de MANGO
5. **Contexto de emails/reuniones integrado** - lo que se habló, no solo datos fríos

### Ejemplo de consulta con grafo:

**Sin grafo (matching simple):**
> "5 locales para PRIMOR" → Filtro por m², zona, precio

**Con grafo (matching inteligente):**
> "5 locales para PRIMOR considerando que:
> - Ya rechazaron Serrano 180 por precio
> - Tienen buena relación con propietario de Goya
> - No quieren estar cerca de MANGO
> - Prefieren esquinas con terraza"

---

## Arquitectura Propuesta

```
┌─────────────────────────────────────────────────────────────┐
│                    NIVEL 1: SISTEMA OPERATIVO                │
│                    (Propuesta enviada: 10k€)                 │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              CLAUDE + MCPs Microsoft 365             │    │
│  │  (Outlook, Calendar, OneDrive, Word, Teams)         │    │
│  └─────────────────────────────────────────────────────┘    │
│                            │                                 │
│                            ▼                                 │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                 SKILLS PERSONALIZADOS                │    │
│  │  - Generar fichas de local                          │    │
│  │  - Crear propuestas comerciales                     │    │
│  │  - Escribir presupuestos                            │    │
│  │  - Redactar emails en estilo Invero                 │    │
│  │  - Resumir reuniones                                │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                    NIVEL 2: KNOWLEDGE GRAPH                  │
│                    (Propuesta adicional: ¿?)                 │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              GRAFO DE CONOCIMIENTO                   │    │
│  │              (Graphiti + Neo4j)                      │    │
│  │                                                      │    │
│  │  Entidades:                                          │    │
│  │  - Locales (800+ del CRM + contexto emails)         │    │
│  │  - Clientes (marcas, inversores, propietarios)      │    │
│  │  - Personas (contactos, decision makers)            │    │
│  │  - Interacciones (emails, reuniones, llamadas)      │    │
│  │  - Documentos (propuestas, fichas enviadas)         │    │
│  │                                                      │    │
│  │  Relaciones:                                         │    │
│  │  - BUSCA, RECHAZÓ, NEGOCIÓ, CERRÓ                   │    │
│  │  - PROPIETARIO_DE, REPRESENTA_A                      │    │
│  │  - COMPETIDOR_DE, SIMILAR_A                          │    │
│  │  - ENVIÓ_PROPUESTA, VISITÓ                          │    │
│  └─────────────────────────────────────────────────────┘    │
│                            │                                 │
│                            ▼                                 │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                 MATCHING INTELIGENTE                 │    │
│  │  "5 inversores para Serrano 226 considerando        │    │
│  │   historial, rechazos previos, y relaciones"        │    │
│  └─────────────────────────────────────────────────────┘    │
│                            │                                 │
│                            ▼                                 │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              SEGUIMIENTO PROACTIVO                   │    │
│  │  "JD SPORTS no respondió hace 2 semanas"            │    │
│  │  "¿Quieres que prepare dossier del local de         │    │
│  │   Mariano García?"                                   │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                    FUENTES DE DATOS                          │
│                                                              │
│  - Salesprop (CRM): locales, clientes, datos base           │
│  - Outlook: emails, contexto relacional, seguimientos       │
│  - Calendar: reuniones, historial contacto                  │
│  - OneDrive: documentos enviados/recibidos                  │
│  - Teams: transcripciones reuniones                         │
└─────────────────────────────────────────────────────────────┘
```

---

## Preguntas Abiertas para Invero

1. **¿Salesprop tiene API?** - Crítico para sincronizar datos automáticamente
2. **¿Pueden exportar datos de Salesprop?** - CSV, Excel, formato estructurado
3. **¿Qué campos exactos tienen en Salesprop?** - Para diseñar esquema del grafo
4. **¿Con qué frecuencia actualizan datos?** - Para definir sincronización
5. **¿Dónde guardan historial de negociaciones?** - ¿Emails? ¿Notas en CRM? ¿Excel?
6. **¿Tienen documentación de procesos?** - Cómo hacen fichas, propuestas, etc.

---

## Pricing a Definir para Respuesta

| Concepto | Precio |
|----------|--------|
| **Nivel 1 (ya enviado)** | 10.000€ setup |
| **Nivel 2: Knowledge Graph** | ¿15-20k€? setup |
| **Nivel 2: Mantenimiento grafo** | ¿600-800€/mes? |
| **Seguimiento proactivo emails** | ¿Incluido en Nivel 2? |

### Restricciones del cliente:
- Success fee = NO (línea roja absoluta)
- Quieren pricing de "cliente", no de "partner"
- Edu compara con contratar administrativa (25k€/año)
- Mensual debe estar justificado (no inventado)

### Justificación del mensual en Nivel 2:
- Mantener grafo actualizado con nuevos datos
- Sincronización periódica con Salesprop
- Ajustes a los skills de matching
- Soporte técnico

---

## Dinámica Interna de Invero

### Aliados:
- **Iñigo**: 100% alineado con visión tech, nuestro champion interno
- **Borja**: Técnico, hace preguntas inteligentes, abierto

### Bloqueadores:
- **Edu**: Escéptico, "vieja escuela", piensa pequeño
  - Prefiere contratar administrativa
  - No entiende escalabilidad
  - Necesita ver demo para convencerse

### Contexto político:
- Socios capitalistas no quieren consolidar el negocio
- Prefieren mantenerlo pequeño vs escalar
- Tensión entre visión de crecimiento (Iñigo/Borja) vs status quo (Edu)

---

## Próximos Pasos

### Para responder a Borja:

1. [ ] **Definir precio Nivel 2** (Knowledge Graph + Matching)
2. [ ] **Clarificar seguimiento proactivo** - versión básica incluida vs automática
3. [ ] **Actualizar comparativa** con precio real Salesprop (1.440€/año)
4. [ ] **Explicar mantenimiento** post-semana 3
5. [ ] **Preparar demo** o ejemplo de sistema funcionando

### Demo a preparar:
- Mostrar nuestro propio sistema (Missio IA operando)
- O crear simulación con datos ficticios de Invero
- Objetivo: Ficha en 1 minuto, propuesta en 5 minutos

---

## Archivos Relacionados

- `clientes/Invero/invero_doc.txt` - Investigación técnica completa (40+ fuentes)
- `clientes/Invero/reuniones/TRANSCRIPCION_25NOV2025.txt` - Transcripción reunión clave
- `clientes/Invero/reuniones/ANALISIS_REUNION_25NOV2025.md` - Análisis de la reunión
- `clientes/Invero/Propuesta_Sistema_Operativo_Invero_Dic2025.yaml` - Propuesta enviada
- `clientes/Invero/Propuesta_Sistema_Operativo_Invero_Dic2025.html` - HTML de propuesta

---

*Documento generado por Missio IA - Diciembre 2025*
*Para uso como contexto en desarrollo de solución*
