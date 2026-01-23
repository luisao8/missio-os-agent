# Propuesta: Sistema Operativo Inteligente para Invero Capital

**Fecha**: Noviembre 2025
**Preparado por**: Missio IA
**Confidencial**

---

## 1. RESUMEN EJECUTIVO

Propuesta para implementar un Sistema Operativo Inteligente que transforme la operativa de Invero Capital mediante:

- **Knowledge Graph**: Base de conocimiento de propietarios, locales, inversores y relaciones
- **Claude Code**: Asistente IA conectado a todas las aplicaciones
- **Skills Personalizados**: Procesos automatizados (fichas, propuestas, matching)
- **Consultas en Lenguaje Natural**: Acceso instantaneo a toda la informacion

**Inversion**: 30.000 EUR desarrollo + 2.500 EUR/mes mantenimiento
**Valor Generado**: ~120.000 EUR/ano
**ROI**: 2-3x en el primer ano

---

## 2. VISION DEL SISTEMA

### Que es el Sistema Operativo Invero

Un asistente de IA integrado que:

1. **Conoce todo sobre Invero**: Propietarios, locales, inversores, historico de operaciones
2. **Conecta con todas las herramientas**: Gmail, Calendar, Drive, Docs
3. **Ejecuta procesos automaticamente**: Fichas, propuestas, matching, seguimiento
4. **Aprende y mejora**: Cada interaccion enriquece el sistema

### Flujo de Trabajo Real

```
Inigo: "Acabo de hablar con Luis Garcia. Tiene 3 locales en Serrano,
       uno de 200m2 que quiere vender por 2.5M"

Sistema:
1. Actualiza Knowledge Graph (nuevo propietario + locales + oportunidad)
2. Ejecuta matching automatico (4 inversores potenciales)
3. Responde: "Registrado. Tengo 4 inversores para este local:
   - Fondo Meridian (95% match)
   - Family Office Ruiz (87% match)
   Quieres que prepare ficha y email para Meridian?"

Inigo: "Si"

Sistema: [Genera ficha PDF + email personalizado en 60 segundos]
```

---

## 3. ARQUITECTURA TECNICA

### 3.1 Capa de Conocimiento: Knowledge Graph

**Tecnologia**: Graphiti + Neo4j/FalkorDB

**Entidades**:
- Propietarios (nombre, contacto, historico)
- Locales (direccion, m2, estado, ocupante, renta)
- Inversores (nombre, criterios, presupuesto, zonas)
- Marcas (ocupantes actuales/potenciales)
- Transacciones (historico de operaciones)
- Zonas (barrios, caracteristicas, datos demograficos)

**Relaciones**:
```
[Propietario] --posee--> [Local]
[Local] --ubicado_en--> [Zona]
[Local] --ocupado_por--> [Marca]
[Inversor] --busca--> [Tipo de Local]
[Inversor] --interesado_en--> [Zona]
[Transaccion] --involucra--> [Local, Comprador, Vendedor]
```

**Capacidades**:
- Temporal: Sabe cuando cambio cada dato
- Incremental: Anade info en tiempo real
- Consultas naturales: "Que locales tiene Luis Garcia?" -> respuesta instantanea

### 3.2 Capa de Conexiones: MCP Servers

| Aplicacion | Capacidades |
|------------|-------------|
| Gmail | Leer, enviar, buscar emails, responder en hilo |
| Calendar | Ver, crear, modificar eventos y reuniones |
| Drive | Leer, crear, organizar archivos |
| Docs | Crear, editar documentos |
| Meet | Crear reuniones, obtener transcripciones |
| Knowledge Graph | Consultar/actualizar base de datos Invero |

### 3.3 Capa de Procesos: Skills

#### Skill: ficha-local
```
Trigger: "genera ficha", "preparar presentacion de local"
Proceso:
1. Consultar Knowledge Graph para datos del local
2. Enriquecer con datos catastrales si faltan
3. Generar PDF con plantilla Invero
4. Subir a Drive en carpeta correcta
Tiempo: 60 segundos (vs 25 minutos manual)
```

#### Skill: matching-inversor
```
Trigger: "quien compraria", "buscar inversor", "matching"
Proceso:
1. Extraer caracteristicas del local (zona, precio, tipo, yield)
2. Consultar Knowledge Graph: inversores con criterios compatibles
3. Rankear por match score
4. Generar lista con contactos y razones del match
Tiempo: 5 segundos (vs 15 minutos + memoria)
```

#### Skill: propuesta-comercial
```
Trigger: "preparar propuesta", "presentacion para cliente"
Proceso:
1. Recopilar info del local y oportunidad
2. Consultar historico de comunicaciones con cliente
3. Generar documento con estilo Invero
4. Preparar email de envio
Tiempo: 3 minutos (vs 45 minutos manual)
```

#### Skills adicionales:
- `resumen-reunion`: Procesa transcripcion y actualiza Knowledge Graph
- `seguimiento-cliente`: Revisa pendientes y genera recordatorios
- `analisis-zona`: Compila datos demograficos/comerciales
- `due-diligence`: Checklist y recopilacion de documentos
- `informe-semanal`: Genera resumen de actividad

### 3.4 Diagrama de Arquitectura

```
+----------------------------------------------------------+
|                    USUARIOS INVERO                        |
|              (Inigo, Borja, Edu, Analistas)               |
|                Claude Code / Claude.ai                    |
+----------------------------------------------------------+
                            |
                            v
+----------------------------------------------------------+
|                      CLAUDE CODE                          |
|  +-------------+  +-------------+  +-------------+        |
|  |   Skills    |  |   Slash     |  |  CLAUDE.md  |        |
|  | (Procesos)  |  |  Commands   |  | (Contexto)  |        |
|  +-------------+  +-------------+  +-------------+        |
+----------------------------------------------------------+
                            |
                            v
+----------------------------------------------------------+
|                      MCP SERVERS                          |
|  +------+ +--------+ +-------+ +------+ +------+         |
|  |Gmail | |Calendar| | Drive | | Docs | | Meet |         |
|  +------+ +--------+ +-------+ +------+ +------+         |
|  +------------------------------------------------+      |
|  |           GRAPHITI (Knowledge Graph)           |      |
|  |  Propietarios <-> Locales <-> Inversores       |      |
|  |  Marcas <-> Zonas <-> Transacciones            |      |
|  +------------------------------------------------+      |
+----------------------------------------------------------+
                            |
                            v
+----------------------------------------------------------+
|                        DATOS                              |
|  +----------+  +-----------+  +----------+               |
|  | Neo4j /  |  |  Google   |  | Archivos |               |
|  | FalkorDB |  | Workspace |  |  Locales |               |
|  +----------+  +-----------+  +----------+               |
+----------------------------------------------------------+
```

---

## 4. VALOR GENERADO

### 4.1 Ahorro de Tiempo Directo

| Tarea | Tiempo Actual | Con Sistema | Ahorro |
|-------|---------------|-------------|--------|
| Ficha de local | 25-30 min | 1 min | 96% |
| Buscar inversor compatible | 15 min + memoria | 5 seg | 99% |
| Propuesta comercial | 45 min | 3 min | 93% |
| "Que locales tiene X?" | Buscar emails/excel | Instantaneo | 100% |
| Seguimiento pendientes | Manual | Automatico | 100% |
| Info reuniones pasadas | Perdida | Siempre disponible | - |

### 4.2 Cuantificacion del Valor

| Concepto | Calculo | Valor/Ano |
|----------|---------|-----------|
| Ahorro productividad | 5 personas x 10h/semana x 48 semanas x 20 EUR/h | 48.000 EUR |
| Administrativa NO contratada | Salario + SS | 32.000 EUR |
| 1 deal extra por velocidad | Honorarios promedio | 30.000-60.000 EUR |
| **TOTAL VALOR GENERADO** | | **~120.000 EUR/ano** |

### 4.3 Valor Intangible

- **Reputacion**: "La gestora tecnologica"
- **Escalabilidad**: Expandir a otras ciudades sin coste marginal
- **Ventaja competitiva**: 18-24 meses antes de que otros copien
- **Valoracion empresa**: Subida por ser tech-first

---

## 5. PRICING

### 5.1 Propuesta Economica

#### Desarrollo e Implementacion: 30.000 EUR

| Hito | Pago | Entregable |
|------|------|------------|
| Inicio proyecto | 10.000 EUR | Setup Claude Code, MCPs, Skills basicos |
| Mes 2 | 10.000 EUR | Knowledge Graph completo, datos procesados |
| Mes 3 | 10.000 EUR | Sistema completo, matching, integraciones |

#### Mantenimiento: 2.500 EUR/mes

Incluye:
- Soporte ilimitado
- Evolucion continua del sistema
- Nuevos skills segun necesidades
- Updates y mejoras
- Integraciones adicionales

### 5.2 Coste Total Ano 1

| Concepto | Coste |
|----------|-------|
| Desarrollo Missio | 30.000 EUR |
| Mantenimiento (9 meses) | 22.500 EUR |
| Licencias Claude Code (5 premium) | 9.000 EUR |
| Infraestructura Knowledge Graph | 1.500 EUR |
| **TOTAL** | **~63.000 EUR** |

### 5.3 ROI

- **Inversion Ano 1**: 63.000 EUR
- **Valor Generado Ano 1**: 120.000 EUR
- **ROI**: 1.9x (recuperan inversion en 7 meses)
- **Ahorro neto Ano 1**: 57.000 EUR

---

## 6. COMPARATIVA CON ALTERNATIVAS

| Alternativa | Coste Ano 1 | Tiempo hasta valor | Capacidades |
|-------------|-------------|-------------------|-------------|
| Administrativa + Analista | 55.000 EUR | Inmediato | Manual, limitado, se van |
| CRM Salesforce + implementacion | 60.000+ EUR | 3-6 meses | Sin IA, rigido |
| Desarrollo custom Big4 | 150.000+ EUR | 6-12 meses | Completo pero carisimo |
| No hacer nada | 0 EUR | - | Pierden ~120.000 EUR/ano |
| **Nuestra solucion** | **63.000 EUR** | **3 semanas** | IA nativa, flexible, evoluciona |

---

## 7. FASES DE IMPLEMENTACION

### FASE 1: Quick Win (Semanas 1-3)
- [ ] Instalar Claude Code (5 usuarios premium)
- [ ] Conectar MCP servers (Gmail, Calendar, Drive, Docs, Meet)
- [ ] Crear Skills basicos (ficha-local, propuesta, email)
- [ ] Formacion inicial (2 sesiones)
- **Resultado**: Ya operan 3x mas rapido en tareas basicas

### FASE 2: Knowledge Graph (Semanas 4-8)
- [ ] Disenar schema del grafo (entidades, relaciones)
- [ ] Procesar datos historicos de Invero
- [ ] Implementar Graphiti + MCP server
- [ ] Skills avanzados (matching, analisis)
- **Resultado**: Base de conocimiento consultable

### FASE 3: Sistema Completo (Semanas 9-12)
- [ ] Integracion Catastro API
- [ ] Skills adicionales segun uso real
- [ ] Refinamiento y optimizacion
- [ ] Documentacion y formacion avanzada
- **Resultado**: Sistema completo operativo

### FASE 4: Evolucion Continua (Mes 4+)
- [ ] Mantenimiento y soporte
- [ ] Nuevos skills segun necesidades
- [ ] Integraciones adicionales
- [ ] Mejoras basadas en feedback
- **Resultado**: Sistema que mejora continuamente

---

## 8. EQUIPO Y CONTACTO

**Missio IA**

- Luis Alarcon de la Lastra - luis.alarcon@missioia.com
- Ignacio Satrustegui - ignacio.satrustegui@missioia.com

**Invero Capital**

- Inigo Imedio - i.imedio@inverocapital.es - +34 629 950 554
- Borja Suarez - borjasuarez@inverocapital.es
- Edu (socio capitalista)

---

## 9. PROXIMOS PASOS

1. **Demo para Edu**: Mostrar sistema en accion (ficha en 1 min)
2. **Recibir preguntas**: Inigo pasa bateria de dudas de Edu
3. **Firma contrato**: Inicio del proyecto
4. **Kick-off**: Primera semana de implementacion

---

## 10. GARANTIA

Si en las primeras 4 semanas no ven valor demostrable en su operativa diaria, devolvemos el 50% del primer pago.

---

*Documento preparado por Missio IA - Noviembre 2025*
*Confidencial - No distribuir sin autorizacion*
