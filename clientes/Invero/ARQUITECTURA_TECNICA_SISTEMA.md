# Arquitectura Tecnica: Sistema Operativo Invero

**Documento Tecnico Interno**
**Fecha**: Noviembre 2025

---

## 1. VISION GENERAL

### Que construimos

Un "Sistema Operativo Inteligente" que combina:

1. **Claude Code**: Interface de IA con capacidad de ejecutar acciones
2. **MCP Servers**: Conexiones a aplicaciones externas (Gmail, Calendar, Drive, etc.)
3. **Knowledge Graph**: Base de datos relacional de todo el conocimiento de Invero
4. **Skills**: Procesos automatizados que Claude ejecuta

### Stack Tecnologico

```
+-------------------+
|   Claude Code     |  <- Interface usuario (CLI o Web)
+-------------------+
         |
+-------------------+
|   Skills (.md)    |  <- Procesos en SKILL.md
+-------------------+
         |
+-------------------+
|   MCP Servers     |  <- Conexiones a apps
+-------------------+
    |    |    |
+------+------+------+
|Gmail |Drive |Graph |  <- Servicios
+------+------+------+
```

---

## 2. CLAUDE CODE - CONFIGURACION

### 2.1 Instalacion para equipo

Cada usuario de Invero tendra:
- Cuenta Claude con plan Team Premium (150 EUR/mes)
- Claude Code instalado en su maquina
- Acceso a Skills y MCP servers compartidos

### 2.2 Estructura de archivos

```
invero-workspace/
├── .claude/
│   ├── CLAUDE.md              # Contexto general de Invero
│   ├── settings.json          # Configuracion
│   ├── commands/              # Slash commands personalizados
│   │   ├── ficha.md
│   │   ├── matching.md
│   │   └── propuesta.md
│   └── skills/                # Skills del proyecto
│       ├── ficha-local/
│       │   └── SKILL.md
│       ├── matching-inversor/
│       │   └── SKILL.md
│       ├── propuesta-comercial/
│       │   └── SKILL.md
│       └── resumen-reunion/
│           └── SKILL.md
├── .mcp.json                  # Configuracion MCP servers
└── datos/                     # Datos locales si necesario
```

### 2.3 CLAUDE.md para Invero

```markdown
# Invero Capital - Sistema Operativo

## Identidad
Eres el asistente de Invero Capital, gestora inmobiliaria especializada
en retail comercial (high street) en Espana.

## Equipo
- Inigo Imedio: Investment High Street
- Borja Suarez: Socio
- Edu: Socio capitalista

## Que hace Invero
- Intermediacion compra/venta locales comerciales
- Asesoramiento a inversores
- Gestion de carteras retail
- Zonas principales: Madrid (Salamanca, Chamberi, Centro), expansion a otras

## Tu rol
1. Responder preguntas sobre propietarios, locales, inversores
2. Generar fichas de locales
3. Hacer matching inversor-oportunidad
4. Preparar propuestas y documentos
5. Gestionar seguimiento de operaciones

## Estilo comunicacion
- Directo y profesional
- En espanol
- Usa datos concretos siempre que puedas
- Pregunta si falta informacion critica
```

---

## 3. MCP SERVERS

### 3.1 Configuracion .mcp.json

```json
{
  "mcpServers": {
    "gmail": {
      "command": "python",
      "args": ["/path/to/gmail-mcp/server.py"],
      "env": {
        "GOOGLE_CREDENTIALS": "/path/to/credentials.json"
      }
    },
    "calendar": {
      "command": "python",
      "args": ["/path/to/calendar-mcp/server.py"],
      "env": {
        "GOOGLE_CREDENTIALS": "/path/to/credentials.json"
      }
    },
    "drive": {
      "command": "python",
      "args": ["/path/to/drive-mcp/server.py"],
      "env": {
        "GOOGLE_CREDENTIALS": "/path/to/credentials.json"
      }
    },
    "docs": {
      "command": "python",
      "args": ["/path/to/docs-mcp/server.py"],
      "env": {
        "GOOGLE_CREDENTIALS": "/path/to/credentials.json"
      }
    },
    "graphiti": {
      "command": "python",
      "args": ["/path/to/graphiti-mcp/server.py"],
      "env": {
        "NEO4J_URI": "bolt://localhost:7687",
        "NEO4J_USER": "neo4j",
        "NEO4J_PASSWORD": "xxxxx",
        "OPENAI_API_KEY": "xxxxx"
      }
    }
  }
}
```

### 3.2 MCP Servers necesarios

| Server | Fuente | Estado |
|--------|--------|--------|
| gmail-mcp | Ya tenemos | Listo |
| calendar-mcp | Ya tenemos | Listo |
| drive-mcp | Ya tenemos | Listo |
| docs-mcp | Ya tenemos | Listo |
| meet-mcp | Ya tenemos | Listo |
| graphiti-mcp | Graphiti oficial | Implementar |

### 3.3 Graphiti MCP Server

Graphiti ya tiene MCP server oficial:
https://github.com/getzep/graphiti

Capacidades:
- `add_episode`: Anadir nuevo conocimiento
- `search`: Buscar en el grafo
- `get_entity`: Obtener entidad especifica
- `get_relationships`: Obtener relaciones

---

## 4. KNOWLEDGE GRAPH CON GRAPHITI

### 4.1 Por que Graphiti

- **Temporal**: Sabe CUANDO cambio cada dato
- **Incremental**: Anade info sin reprocesar todo
- **LLM-native**: Disenado para trabajar con IA
- **MCP ready**: Tiene server MCP oficial
- **Open source**: Sin costes de licencia

### 4.2 Schema del Grafo

#### Entidades (Nodes)

```python
# Propietario
{
    "type": "Propietario",
    "name": "Luis Garcia",
    "telefono": "666123456",
    "email": "luis@gmail.com",
    "notas": "Prefiere contacto por telefono"
}

# Local
{
    "type": "Local",
    "direccion": "Serrano 32",
    "metros": 200,
    "zona": "Salamanca",
    "estado": "ocupado",  # ocupado, vacio, en_venta, en_alquiler
    "renta_actual": 12000,
    "precio_venta": 2500000,
    "ano_construccion": 1985
}

# Inversor
{
    "type": "Inversor",
    "name": "Fondo Meridian",
    "tipo": "fondo",  # fondo, family_office, particular
    "contacto": "Juan Perez",
    "telefono": "666789012",
    "presupuesto_min": 1000000,
    "presupuesto_max": 5000000,
    "yield_minimo": 4.5,
    "zonas_interes": ["Salamanca", "Chamberi"],
    "tipos_interes": ["retail", "oficinas"]
}

# Marca
{
    "type": "Marca",
    "name": "Zara",
    "sector": "moda",
    "rating": "AAA"
}

# Zona
{
    "type": "Zona",
    "name": "Salamanca",
    "ciudad": "Madrid",
    "yield_medio": 4.2,
    "precio_m2_medio": 12000
}

# Transaccion
{
    "type": "Transaccion",
    "fecha": "2024-06-15",
    "tipo": "venta",  # venta, alquiler
    "precio": 2000000,
    "honorarios": 60000
}
```

#### Relaciones (Edges)

```python
# Propietario -> Local
("Luis Garcia", "POSEE", "Serrano 32")

# Local -> Zona
("Serrano 32", "UBICADO_EN", "Salamanca")

# Local -> Marca (ocupante)
("Serrano 32", "OCUPADO_POR", "Zara", {
    "desde": "2019-01-01",
    "renta": 12000,
    "contrato_hasta": "2025-12-31"
})

# Inversor -> Zona (interes)
("Fondo Meridian", "INTERESADO_EN", "Salamanca", {
    "prioridad": "alta"
})

# Transaccion -> Local, Comprador, Vendedor
("TX-2024-001", "SOBRE", "Serrano 32")
("TX-2024-001", "COMPRADOR", "Fondo Meridian")
("TX-2024-001", "VENDEDOR", "Luis Garcia")
```

### 4.3 Ejemplo de consultas

```python
# Que locales tiene Luis Garcia?
query = """
MATCH (p:Propietario {name: 'Luis Garcia'})-[:POSEE]->(l:Local)
RETURN l
"""

# Que inversores encajan con este local?
query = """
MATCH (l:Local {direccion: 'Serrano 32'})-[:UBICADO_EN]->(z:Zona)
MATCH (i:Inversor)-[:INTERESADO_EN]->(z)
WHERE l.precio_venta >= i.presupuesto_min
  AND l.precio_venta <= i.presupuesto_max
RETURN i,
       (1 - abs(l.yield - i.yield_minimo)/i.yield_minimo) as match_score
ORDER BY match_score DESC
"""

# Historico de un local
query = """
MATCH (l:Local {direccion: 'Serrano 32'})<-[:SOBRE]-(t:Transaccion)
RETURN t
ORDER BY t.fecha DESC
"""
```

### 4.4 Integracion con Claude

Claude usara el MCP server de Graphiti para:

1. **Anadir conocimiento**:
   ```
   Usuario: "Acabo de hablar con Luis Garcia, tiene 3 locales en Serrano"
   Claude: [Usa graphiti.add_episode() para guardar esta info]
   ```

2. **Consultar**:
   ```
   Usuario: "Que locales tiene Luis Garcia?"
   Claude: [Usa graphiti.search() y devuelve resultados]
   ```

3. **Matching**:
   ```
   Usuario: "Quien compraria el local de Serrano 32?"
   Claude: [Consulta grafo, calcula scores, devuelve ranking]
   ```

---

## 5. SKILLS

### 5.1 Skill: ficha-local

```markdown
---
name: ficha-local
description: Genera ficha comercial de un local para presentar a inversores.
  Usar cuando pidan ficha, presentacion de local, o dossier.
allowed-tools: Read, Write, mcp__drive__*, mcp__graphiti__*, mcp__docs__*
---

# Generador de Fichas de Local

## Cuando usar
- Usuario pide "ficha de [local]"
- Usuario pide "presentacion de [local]"
- Usuario pide "dossier para inversor"

## Proceso

1. **Obtener datos del local**
   - Consultar Knowledge Graph: direccion, m2, estado, renta, precio
   - Si faltan datos, preguntar al usuario

2. **Obtener datos de zona**
   - Consultar Knowledge Graph: yield medio, precio m2, caracteristicas

3. **Obtener datos de ocupante** (si aplica)
   - Marca, sector, rating, contrato

4. **Generar documento**
   - Usar plantilla Invero
   - Incluir fotos si disponibles
   - Calcular yields y ratios

5. **Guardar en Drive**
   - Carpeta: Fichas/[Zona]/[Direccion]
   - Nombre: Ficha_[Direccion]_[Fecha].pdf

## Plantilla Ficha

### [DIRECCION]
**Zona**: [zona]
**Superficie**: [m2] m2

#### Datos del Inmueble
- Precio: [precio] EUR
- Renta actual: [renta] EUR/mes
- Yield bruto: [yield]%
- Precio/m2: [precio_m2] EUR

#### Ocupante Actual
- Marca: [marca]
- Sector: [sector]
- Rating: [rating]
- Contrato hasta: [fecha]

#### Zona
- Yield medio zona: [yield_zona]%
- Precio m2 medio: [precio_m2_zona] EUR

#### Contacto
Invero Capital
[datos contacto]
```

### 5.2 Skill: matching-inversor

```markdown
---
name: matching-inversor
description: Encuentra inversores ideales para una oportunidad inmobiliaria.
  Usar cuando haya nuevo local, pregunten quien compraria, o pidan matching.
allowed-tools: mcp__graphiti__*
---

# Matching Inversor-Oportunidad

## Cuando usar
- "Quien compraria [local]?"
- "Buscar inversores para [local]"
- "Matching para [local]"
- Nueva oportunidad entra al sistema

## Proceso

1. **Extraer caracteristicas del local**
   - Precio
   - Zona
   - Tipo (retail, oficinas)
   - Yield estimado
   - M2

2. **Consultar Knowledge Graph**
   - Inversores con presupuesto compatible
   - Inversores interesados en la zona
   - Inversores interesados en el tipo

3. **Calcular Match Score**
   ```
   score = (
     peso_presupuesto * match_presupuesto +
     peso_zona * match_zona +
     peso_yield * match_yield +
     peso_tipo * match_tipo
   )
   ```

4. **Rankear y presentar**
   - Top 5 inversores
   - Por cada uno: nombre, contacto, razon del match, score

## Output

### Matching para [Local]

| Rank | Inversor | Score | Razon |
|------|----------|-------|-------|
| 1 | Fondo Meridian | 95% | Presupuesto exacto, zona prioritaria |
| 2 | Family Office Ruiz | 87% | Zona correcta, presupuesto algo menor |
| 3 | ... | ... | ... |

Quieres que prepare ficha y contacte a alguno?
```

### 5.3 Skill: propuesta-comercial

```markdown
---
name: propuesta-comercial
description: Genera propuesta o presentacion comercial para cliente/inversor.
  Usar cuando pidan propuesta, presentacion, o documento para enviar.
allowed-tools: Read, Write, mcp__graphiti__*, mcp__docs__*, mcp__gmail__*, mcp__drive__*
---

# Generador de Propuestas

## Cuando usar
- "Prepara propuesta para [cliente]"
- "Presentacion para [inversor]"
- "Documento para enviar a [nombre]"

## Proceso

1. **Obtener contexto del cliente**
   - Consultar Knowledge Graph: quien es, historico, preferencias
   - Consultar emails anteriores: tono, temas tratados

2. **Obtener datos de la oportunidad**
   - Local, precio, caracteristicas
   - Por que encaja con este cliente

3. **Generar documento**
   - Estilo profesional Invero
   - Personalizado para el cliente
   - Datos concretos y relevantes

4. **Preparar email**
   - Asunto apropiado
   - Cuerpo personalizado
   - Adjuntar documento

5. **Revisar antes de enviar**
   - Mostrar preview al usuario
   - Confirmar antes de enviar

## Plantilla Propuesta

# Oportunidad de Inversion
## [Direccion]

Estimado [nombre],

[Parrafo personalizado segun historico]

### La Oportunidad
[Descripcion del local]

### Por que encaja
[Razones especificas para este inversor]

### Datos clave
[Tabla con metricas]

### Proximos pasos
[Call to action]

Quedamos a su disposicion.

Invero Capital
```

### 5.4 Skill: resumen-reunion

```markdown
---
name: resumen-reunion
description: Procesa transcripcion de reunion y actualiza Knowledge Graph.
  Usar despues de reuniones para capturar informacion.
allowed-tools: Read, mcp__graphiti__*, mcp__meet__*
---

# Procesador de Reuniones

## Cuando usar
- "Procesa la reunion de hoy"
- "Actualiza con lo que hablamos con [nombre]"
- Despues de cualquier reunion con cliente/propietario/inversor

## Proceso

1. **Obtener transcripcion**
   - Si hay Meet: obtener de meet-mcp
   - Si no: pedir al usuario que resuma

2. **Extraer informacion clave**
   - Nuevos propietarios/locales/inversores
   - Actualizaciones de datos existentes
   - Compromisos y seguimientos
   - Fechas importantes

3. **Actualizar Knowledge Graph**
   - Crear nuevas entidades si necesario
   - Actualizar existentes
   - Crear relaciones

4. **Crear tareas de seguimiento**
   - Anadir a calendario si hay fechas
   - Crear recordatorios

5. **Confirmar con usuario**
   - Mostrar resumen de cambios
   - Pedir confirmacion
```

---

## 6. SLASH COMMANDS

### 6.1 /ficha

```markdown
---
description: Genera ficha de local
argument-hint: [direccion]
---

Genera una ficha comercial completa del local en $ARGUMENTS.

Incluye:
- Datos del inmueble
- Datos de zona
- Ocupante actual
- Yields y ratios

Guarda en Drive y dame el link.
```

### 6.2 /matching

```markdown
---
description: Busca inversores para un local
argument-hint: [direccion] [precio]
---

Busca los mejores inversores para el local en $1 con precio $2.

Dame top 5 con:
- Nombre y contacto
- Match score
- Razon del match

Preguntame si quiero contactar a alguno.
```

### 6.3 /propuesta

```markdown
---
description: Genera propuesta para cliente
argument-hint: [cliente] [local]
---

Prepara propuesta comercial para $1 sobre el local $2.

1. Busca contexto del cliente en el Knowledge Graph
2. Revisa emails anteriores para entender el tono
3. Genera documento profesional
4. Prepara email para enviar

Muestramelo antes de enviar.
```

---

## 7. PROCESAMIENTO DE DATOS HISTORICOS

### 7.1 Fuentes de datos de Invero

| Fuente | Formato | Que contiene |
|--------|---------|--------------|
| Excel principal | .xlsx | Locales, propietarios, inversores |
| Emails | Gmail | Comunicaciones, historico |
| Documentos | Drive | Fichas, propuestas, contratos |
| CRM (si tienen) | Variable | Contactos, seguimiento |

### 7.2 Proceso de migracion

1. **Exportar datos**
   - Excel -> CSV
   - Estructurar en formato compatible

2. **Limpiar datos**
   - Normalizar nombres
   - Unificar formatos
   - Eliminar duplicados

3. **Cargar en Graphiti**
   ```python
   for row in data:
       graphiti.add_episode(
           content=f"Propietario {row['nombre']} tiene local en {row['direccion']}",
           source="migracion_excel"
       )
   ```

4. **Validar**
   - Consultas de prueba
   - Verificar relaciones
   - Corregir errores

### 7.3 Estimacion de esfuerzo

| Tarea | Horas |
|-------|-------|
| Analisis de fuentes | 4-8h |
| Diseno de migracion | 8-12h |
| Scripts de limpieza | 12-16h |
| Carga inicial | 8-12h |
| Validacion y correccion | 8-16h |
| **TOTAL** | **40-64h** |

---

## 8. DEPLOYMENT

### 8.1 Opcion A: Local en cada maquina

Cada usuario tiene:
- Claude Code instalado
- MCP servers corriendo localmente
- Conexion a Neo4j cloud compartido

Pros: Simple, sin servidor
Cons: Configuracion por maquina

### 8.2 Opcion B: Servidor centralizado

Un servidor con:
- MCP servers corriendo
- Neo4j
- API para Claude Code

Usuarios conectan via HTTP MCP.

Pros: Configuracion centralizada
Cons: Coste servidor, mas complejo

### 8.3 Recomendacion

**Fase 1**: Local en cada maquina (simple, rapido)
**Fase 2**: Si escalan, migrar a servidor centralizado

---

## 9. SEGURIDAD

### 9.1 Datos sensibles

- Datos de propietarios/inversores
- Precios y condiciones
- Comunicaciones

### 9.2 Medidas

1. **Credenciales**: Nunca en codigo, usar env vars
2. **Neo4j**: En cloud con autenticacion
3. **Google Workspace**: OAuth2, no passwords
4. **Acceso**: Solo equipo Invero autorizado

---

## 10. MANTENIMIENTO

### 10.1 Tareas periodicas

| Tarea | Frecuencia |
|-------|------------|
| Backup Knowledge Graph | Diario |
| Actualizar MCP servers | Mensual |
| Revisar Skills | Quincenal |
| Anadir nuevos Skills | Segun necesidad |
| Optimizar consultas | Trimestral |

### 10.2 Soporte

- Canal Slack/WhatsApp con Invero
- Respuesta < 24h dias laborables
- Sesiones de formacion segun necesidad

---

*Documento tecnico interno - Noviembre 2025*
