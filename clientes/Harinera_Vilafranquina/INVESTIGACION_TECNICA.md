# Harinera Vilafranquina - Investigación Técnica
**Proyecto**: Sistema IA para optimización de recetas de harinas
**Fecha**: Noviembre 2025
**Cliente**: Harinera Vilafranquina S.A.
**Partner**: Coderland

---

## 📊 Contexto del Cliente

### La Empresa
- **Líder del mercado español**: >30% cuota en harinas
- **Facturación**: 681M€ consolidados (2023)
- **Beneficio neto**: 61.8M€
- **Ubicación**: Vilafranca del Penedès, Barcelona
- **Sector**: Fabricación de harinas y sémolas de trigo
- **Escala**: 2,000 recetas/día, múltiples fábricas

### Datos Disponibles
- ✅ **20 años de datos de laboratorio** (recetas + tests + resultados)
- ✅ **Sistema centralizado**: SAP (stock, finanzas, producción)
- ✅ **~3.6M+ ejemplos históricos** (2,000 recetas/día × 5 años)
- ⚠️ Excels locales en laboratorio (luego integran en SAP)

---

## 🎯 El Problema

### Situación Actual
El **químico de laboratorio** (40 años experiencia) crea recetas usando:
- Excel para estimaciones "a números gordos"
- Experiencia acumulada
- Prueba semi-manual

**Funciona en 90% de casos**, pero:

### Pain Points Críticos

#### 1. **Predicción de Comportamiento** (dolor principal)
```
Cliente: "Queremos harina para galletas con proteína 20%, elasticidad 85"
Harinera: Crea receta → produce → envía
Cliente: "Las galletas EXPLOTAN cuando las horneo a 220°C"
```

**Quieren**: Predecir comportamiento ANTES de fallar con cliente

#### 2. **Anticipación Proactiva**
```
Problema: Humedad ambiente sube en verano
Actual: Cliente se queja → reaccionan
Deseado: Sistema detecta tendencia → ajusta ANTES de queja
```

#### 3. **Optimización Multiobjetivo**
Generar **2-3 recetas** optimizando simultáneamente:
- **Coste**: Mezcla más económica
- **Stock**: Usar ingredientes caducando pronto
- **Calidad**: Mejor resultado para cliente
- **Logística**: Minimizar almacenes diferentes

#### 4. **Justificación Trazable**
```
"Se escogió Opción B porque:
 - Stock Trigo Argentino caduca en 30 días
 - Coste 15% menor que Opción A
 - Cliente Oreo históricamente responde bien"
```

Cada decisión debe quedar **registrada con motivo**.

---

## 🧪 Características del Problema

### Complejidad Combinatoria
- **Ingredientes base**: V30, V35, V20 (harinas stock)
- **Ingredientes variables**: ~500 trigos + aditivos
- **Propiedades químicas**: Proteína, elasticidad, humedad, salinidad, etc.
- **Márgenes amplios**: Cliente pide "20% proteína" → tolerancia ±10% (buffer para optimizar)

### Workflow Deseado
```
1. Cliente solicita specs → Sistema
2. Sistema propone 2-3 recetas + justificación
3. Químico elige opción (motivo registrado)
4. SAP recibe receta automáticamente
5. Producción fabrica
6. Control calidad valida antes envío
```

**Casos especiales** (harinas base V30+): Requieren aprobación director general

### Naturaleza del Problema
- ✅ **90% predecible** con heurísticas (lo que hace Excel ahora)
- ⚠️ **10% complejo**: Interacciones no-lineales, casos nuevos, predicción comportamiento
- 🎯 **El 10% es donde duele** (quejas cliente, pérdidas)

---

## 💡 Soluciones Evaluadas

---

## 🥇 SOLUCIÓN 1: Graph Neural Networks (GNN)

### ¿Por Qué GNN?

El problema de Harinera **ES un grafo nativamente**:

```
      [Cliente: Oreo]
           |
        solicita
           |
      [Specs: proteína=20, elasticidad=85]
           |
        requiere
           |
      [Receta_candidata]
         /    |    \
   contiene contiene contiene
     /       |         \
[Trigo_A] [Trigo_B] [Aditivo_C]
   |         |          |
 tiene     tiene      tiene
   |         |          |
[Props]   [Props]    [Props]
   |         |          |
[Stock]   [Coste]   [Ubicación]
```

### Arquitectura: Heterogeneous Graph Attention Network

**Tipos de Nodos:**
- `Ingrediente` (500 nodos): features = [proteína%, coste, stock_kg, ubicación]
- `Receta` (3.6M nodos): features = [fecha, temporada, fábrica_id]
- `Cliente` (200 nodos): features = [industria, volumen, ubicación]
- `Test_Lab` (3.6M nodos): features = [proteína_medida, elasticidad_medida, éxito]
- `Producto_Final` (10 tipos): features = [temp_horneado, tiempo, humedad]

**Tipos de Relaciones:**
- `(Receta) --[CONTIENE {proporción}]--> (Ingrediente)`
- `(Receta) --[PARA]--> (Cliente)`
- `(Receta) --[RESULTADO]--> (Test_Lab)`
- `(Ingrediente) --[DISPONIBLE_EN {stock}]--> (Almacén)`

### Cómo Funciona: Message Passing

```python
# Iteración 1: Ingredientes envían info a Receta
Trigo_Canada → Receta_X: "Tengo 14% proteína, 2.5€/kg, 500kg en BCN"
Cliente_Oreo → Receta_X: "Históricamente prefiero elasticidad alta"

# Iteración 2: Receta agrega mensajes
Receta_X.embedding = Σ(attention_weight × mensaje_vecino)

# Iteración 3: Información fluye más lejos
Patrones globales emergen: "verano + cliente_tipo_Y → ajuste_Z"

# Output: Predicción
ingredientes_predichos, proporciones, propiedades, comportamiento
```

### Ventajas Únicas de GNN

#### 1. **Estructura Relacional Nativa**
- Aprende **SOBRE** el grafo (no convierte a tabla/secuencia)
- Preserva naturaleza de las relaciones

#### 2. **Inductive Learning**
```python
# Nuevo ingrediente: "SuperWheat-2025"
# Nunca usado antes, ¿cómo predecir?

GNN:
- Se conecta al grafo via similaridad química
- Vecinos: Trigo_Canada (similar)
- Embedding se infiere de vecinos
- ✅ Funciona sin reentrenar modelo completo

Transformer:
- ❌ Si no estaba en training → no sabe qué hacer
- Necesita reentrenamiento completo
```

#### 3. **Explicabilidad via Attention**
```python
attention_weights = {
    'Trigo_Canada': 0.45,      # 45% de la decisión
    'Cliente_Oreo': 0.25,      # 25% contexto cliente
    'Temporada_verano': 0.15,  # 15% factor temporal
    'Stock_BCN': 0.10,         # 10% disponibilidad
}

# Justificación automática generada
"Recomiendo Trigo Canadá (45%) porque cliente Oreo
responde bien históricamente (25%) y stock disponible
en Barcelona optimiza logística (10%)"
```

#### 4. **Optimización Multiobjetivo Natural**
```python
loss = (
    0.4 * accuracy_loss +      # Precisión predicción
    0.3 * cost_loss +          # Minimizar coste
    0.2 * stock_urgency_loss + # Priorizar caducidad
    0.1 * quality_loss         # Maximizar calidad
)
# GNN aprende a balancear automáticamente
```

#### 5. **Predicción de Comportamiento Complejo**
```python
# Extender grafo con path completo
(Receta) → (Harina) → (Condiciones_Horneado) → (Comportamiento)

# Predicción
comportamiento = model.predict_path(
    receta_nueva,
    condiciones={"temp": 220, "tiempo": 15, "humedad": 65}
)

Output: {
    'expansion': 'alta',
    'riesgo_explosion': 0.75,  # ⚠️ ALTO RIESGO
    'confianza': 0.82
}
```

### Implementación Técnica

**Stack:**
- **Framework**: PyTorch Geometric
- **Arquitectura**: HeteroGNN con Graph Attention (GAT)
- **Capas**: 3-4 message passing layers
- **GPU**: Necesario (A100 o 4×V100 para training)

**Código esquemático:**
```python
from torch_geometric.nn import HeteroConv, GATConv

class HarineraGNN(torch.nn.Module):
    def __init__(self):
        self.conv1 = HeteroConv({
            ('receta', 'contiene', 'ingrediente'):
                GATConv(-1, 128, heads=8),
            ('receta', 'para', 'cliente'):
                GATConv(-1, 128, heads=8),
        })
        self.conv2 = HeteroConv({...})
        self.conv3 = HeteroConv({...})

        # Prediction heads
        self.ingredient_predictor = Linear(128*8, 500)
        self.proportion_predictor = Linear(128*8, 500)
        self.property_predictor = Linear(128*8, 5)
        self.behavior_predictor = Linear(128*8, 3)
```

### Pros y Contras

**✅ Ventajas:**
- Solución técnicamente **ÓPTIMA** para este problema
- Combina estructura + aprendizaje (lo mejor de ambos mundos)
- Inductive learning → maneja casos nuevos sin reentrenar
- Explicabilidad vía attention weights
- State-of-the-art → diferenciador competitivo brutal

**❌ Desventajas:**
- Expertise muy especializado (Graph ML engineer)
- 6-9 meses desarrollo + iteración
- Infraestructura GPU costosa
- Debugging complejo (research-heavy)
- **Riesgo alto** sin expertise

**💰 Estimación:**
- **Timeline**: 6-9 meses
- **Budget**: 80-120K€
- **Equipo**: Graph ML expert + infraestructura
- **Riesgo**: Alto (pero máximo ROI si funciona)

---

## 🥈 SOLUCIÓN 2: Transformer (Seq2Seq)

### ¿Por Qué Transformer?

Problema como **sequence-to-sequence**:
- **Input**: Especificaciones cliente (proteína%, elasticidad, restricciones)
- **Output**: Receta (ingredientes + proporciones)

### Arquitectura: Encoder-Decoder

```
INPUT (tokenizada):
"cliente:Oreo | producto:galletas | proteina:20% |
 elasticidad:85 | stock_prioritario:Trigo_Argentino"
         ↓
    [ENCODER]
    Transformer layers + Multi-head attention
         ↓
    Embeddings contextuales
         ↓
    [DECODER]
    Auto-regressive generation
         ↓
OUTPUT:
"Trigo_Canada:0.60 | Trigo_Argentina:0.40 |
 coste:1.20 | calidad:0.92 | razon:stock_caducidad"
```

### Ventajas

#### 1. **Aprende Patrones Implícitos**
```
Automáticamente descubre:
"galletas + alta elasticidad → necesita trigo proteína media + E480"
(Sin modelar explícitamente)
```

#### 2. **Maneja Variables Continuas**
- Output continuo natural: `proteina_predicha: 19.87`
- No discretización forzada (como grafo)

#### 3. **Generalización**
```
Nunca vio cliente "Panadería Japonesa"
Pero SÍ vio casos similares
→ Interpola entre casos conocidos
→ Genera receta razonable
```

#### 4. **Múltiples Opciones via Beam Search**
```python
# Decoder genera top-K recetas
beam_search(k=3, decoder):
  Opción A: optimiza coste
  Opción B: optimiza stock
  Opción C: optimiza calidad
```

### Desventajas

#### 1. **Caja Negra**
```
Cliente: "¿Por qué 60% Trigo Canadá?"
Transformer: "Porque el modelo aprendió que funciona" 🤷
```
Menos explicable que grafo

#### 2. **Necesita MUCHOS Datos**
- Grafo: Funciona con 1,000 recetas
- Transformer: Necesita 10,000-100,000+
- **Harinera tiene 3.6M** → ✅ suficiente

#### 3. **Constraints Hard Difíciles**
```
"NUNCA usar Trigo X si cliente alérgico"
→ Transformer puede equivocarse (baja probabilidad, pero posible)
→ Necesita constrained decoding o post-procesamiento
```

#### 4. **Datos Tiempo Real**
- Stock actualizado requiere RAG o re-training continuo
- Menos ágil que grafo (actualización instantánea)

### Implementación

**Stack:**
- **Framework**: PyTorch / Transformers (HuggingFace)
- **Modelo base**: T5 / BART (encoder-decoder)
- **Custom head**: Proporciones + predicción propiedades

**Código esquemático:**
```python
from transformers import T5ForConditionalGeneration

# Input: specs tokenizadas
input_ids = tokenizer(
    "proteina:20 elasticidad:85 producto:galletas cliente:Oreo",
    return_tensors="pt"
)

# Output: receta generada
output = model.generate(
    input_ids,
    num_beams=3,  # 3 opciones
    max_length=100
)

# Decode
receta = tokenizer.decode(output)
# "trigo_canada:0.60 trigo_argentina:0.40 coste:1.23"
```

### Pros y Contras

**✅ Ventajas:**
- Excelente generalización a casos nuevos
- Aprende patrones complejos automáticamente
- Arquitectura bien conocida (mucha documentación)
- Maneja valores continuos nativamente

**❌ Desventajas:**
- Explicabilidad limitada (caja negra)
- Necesita expertise ML profundo
- Constraints hard difíciles de garantizar
- 9-12 meses desarrollo + iteración

**💰 Estimación:**
- **Timeline**: 9-12 meses
- **Budget**: 100-150K€
- **Equipo**: ML Engineer senior + infraestructura GPU
- **Riesgo**: Alto

---

## 🥉 SOLUCIÓN 3: Grafo + LLM (RAG Híbrido)

### ¿Por Qué Híbrido?

Combina:
- **Grafo**: Búsqueda histórica + constraints + explicabilidad
- **LLM**: Razonamiento + generación + manejo edge cases

### Arquitectura

```
┌────────────────────────────────┐
│  Solicitud Cliente             │
│  "Harina 20% proteína galletas"│
└──────────┬─────────────────────┘
           │
           v
┌──────────────────────────┐
│  GRAFO (Neo4j)           │
│  Busca K=20 casos        │  ← Retrieval
│  similares históricos    │
└──────────┬───────────────┘
           │
           v
┌──────────────────────────────────┐
│  LLM (GPT-4o / Claude Opus)      │
│  + RAG sobre casos               │
│  + Contexto SAP (stock actual)   │  ← Reasoning
│                                  │
│  Analiza:                        │
│  • Qué funcionó/falló antes      │
│  • Condiciones actuales          │
│  • Restricciones (alergias, etc) │
│                                  │
│  Genera:                         │
│  • 3 recetas candidatas          │
│  • Justificación de c/u          │
│  • Predicción comportamiento     │
│  • Nivel de confianza            │
└──────────┬───────────────────────┘
           │
           v
┌──────────────────────────┐
│  VALIDATOR (Reglas)      │
│  • Stock disponible?     │  ← Verification
│  • Dentro márgenes?      │
└──────────┬───────────────┘
           │
           v
┌──────────────────────────────────┐
│  OUTPUT: 3 opciones rankeadas    │
│                                  │
│  Opción A (Score: 92/100)        │
│  Receta: Trigo_Canada 60%...     │
│  Razón: Stock caducando + coste  │
│  Predicción: ✅ OK               │
│  Confianza: Alta (15 casos)      │
└──────────────────────────────────┘
```

### Cómo Funciona

#### 1. **Case-Based Reasoning (90% casos)**
```
LLM Prompt:
"Analiza estos 20 casos similares históricos.
Cliente pidió specs parecidas.
¿Qué recetas funcionaron mejor y por qué?"

LLM Output:
"De 20 casos similares:
- 12 usaron Trigo_Canada como base (éxito 100%)
- 5 usaron Trigo_Argentina (3 quejas por baja elasticidad)
- Patrón: Cliente Oreo prefiere alta elasticidad
→ RECOMENDACIÓN: Base Trigo_Canada 60%"
```

#### 2. **Razonamiento Edge Cases (10% complejos)**
```
Caso nunca visto: Elasticidad 95 + Proteína 14

LLM:
"No hay caso exacto, pero basándome en:
- Casos elasticidad 90 → usar mejorante E472e
- Casos proteína baja → usar trigo suave
→ SUGIERO: Trigo_suave 70% + E472e 15% + Gluten 15%"
```

#### 3. **Predicción Comportamiento via Análisis**
```
LLM:
"De 20 casos similares:
- 3 tuvieron problema 'explosión en horneado'
- Patrón común: humedad >70% + temp >200°C
- Condiciones actuales: humedad 65%, temp 180°C
→ PREDICCIÓN: Riesgo bajo (15%)
→ RECOMENDACIÓN: Añadir 1% estabilizante precaución"
```

#### 4. **Anticipación Proactiva**
```python
# Sistema monitorea
alerts = {
    'humedad_ambiente': API_meteorologica(),
    'stock': SAP.get_current_stock(),
    'quejas_historicas': grafo.query_complaints()
}

# LLM detecta patrón
LLM Prompt:
"Cliente Oreo + humedad subiendo (60%→68% en 2 semanas)
+ histórico muestra 4 quejas verano pasado
→ ¿Acción recomendada?"

LLM Output:
"ALERTA: Ajustar receta ANTES de próxima producción.
Aumentar aditivo E480 de 1.5% a 2% para compensar humedad."
```

### Ventajas Únicas

#### 1. **Alcanzable para Missio IA**
```
Stack conocido:
- Neo4j (grafo)
- LangChain / LlamaIndex (RAG)
- OpenAI API / Anthropic API (LLM)
- SAP API (integración)

✅ Dentro de zona de expertise
```

#### 2. **Explicabilidad Mantenida**
- Grafo: Casos concretos que fundamentan decisión
- LLM: Razonamiento explícito en lenguaje natural
- Cliente ve exactamente "por qué"

#### 3. **Desarrollo Rápido**
- No hay training loop (semanas/meses)
- Iteración rápida ajustando prompts + queries
- POC funcional en 2-3 meses

#### 4. **Bajo Riesgo**
```
Si falla:
- No es "modelo mal entrenado" (difícil debug)
- Es "query mal diseñado" o "prompt mejorable"
→ Fácil de iterar y corregir
```

### Limitaciones

#### 1. **Dependencia APIs Externas**
- Coste por query (GPT-4o: ~$0.01-0.05/receta)
- Latencia (200-500ms por llamada)
- ⚠️ Vendor lock-in (OpenAI/Anthropic)

#### 2. **No Aprende Automáticamente**
- No mejora solo con datos (necesita ajuste prompts)
- Menos "inteligente" que GNN entrenado

#### 3. **Edge Cases Limitados**
- Mejor que grafo puro
- Peor que Transformer/GNN para casos muy raros

### Pros y Contras

**✅ Ventajas:**
- **Alcanzable** técnicamente para Missio
- Explicabilidad excelente
- Desarrollo rápido (3-4 meses POC)
- Bajo riesgo técnico
- Resuelve 85-95% del problema

**❌ Desventajas:**
- Dependencia APIs (coste + latencia)
- No mejora automáticamente con datos
- Edge cases peor que GNN/Transformer

**💰 Estimación:**
- **Timeline**: 3-4 meses POC
- **Budget**: 40-60K€ inicial
- **Equipo**: 1 Graph Engineer + 1 LLM Engineer (Missio)
- **Riesgo**: Bajo

---

## 📊 Comparativa Final

| Criterio | GNN | Transformer | Grafo+LLM |
|----------|-----|-------------|-----------|
| **Match problema** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Estructura relacional** | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐ |
| **Aprendizaje patrones** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Predicción continua** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| **Explicabilidad** | ⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Generalización** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Inductive learning** | ⭐⭐⭐⭐⭐ | ❌ | ⭐⭐⭐ |
| **Optimización multiobj** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| **Alcanzable Missio** | ⚠️ Con partner | ❌ No | ✅ Sí |
| **Tiempo desarrollo** | 6-9 meses | 9-12 meses | 3-4 meses |
| **Budget estimado** | 80-120K€ | 100-150K€ | 40-60K€ |
| **Riesgo técnico** | Alto | Alto | Bajo |
| **SCORE FINAL** | **9/10** | **6.5/10** | **8.5/10** |

---

## 🎯 Recomendación Estratégica

### **RUTA INCREMENTAL (Minimiza Riesgo)**

```
FASE 1 (Meses 1-3): Grafo + LLM POC
├─ Objetivo: Demostrar valor rápido
├─ Alcance: 1 cliente piloto, 100 recetas test
├─ Budget: 40-60K€
├─ Equipo: Missio (expertise existente)
└─ Exit point: Si no funciona, bajo coste perdido

         ↓ ¿Funciona? (Validar con químico)

FASE 2 (Meses 4-9): Migrar a GNN
├─ Ya tienes:
│  ✅ Grafo construido
│  ✅ Datos limpios y estructurados
│  ✅ Validación del problema
│  ✅ Confianza del cliente
├─ Ahora:
│  • Contratar/partner Graph ML expert
│  • Migración progresiva Grafo+LLM → GNN
├─ Budget adicional: 80-100K€
└─ Outcome: Solución definitiva óptima

         ↓

PRODUCCIÓN: Sistema GNN Completo
├─ Precisión máxima
├─ Escalabilidad industrial
├─ Diferenciador competitivo
└─ Case study único
```

### Ventajas de Esta Ruta

✅ **Minimiza riesgo**: Si Fase 1 falla, inversión baja
✅ **Entrega valor rápido**: Cliente ve progreso en 3 meses
✅ **Aprendizaje iterativo**: Entiendes problema antes de solución compleja
✅ **Leverage**: Usa Fase 1 para convencer cliente de Fase 2
✅ **Flexible**: Puedes quedarte en Grafo+LLM si suficiente (85% problema resuelto)

---

## 💼 Próximos Pasos

### Para Decidir Go/No-Go

1. **Reunión descubrimiento** con Gerard Birlanga (antes 11/09)
2. **Auditoría técnica**:
   - Acceso SAP API (documentación, permisos)
   - Estructura datos 20 años laboratorio
   - Formatos Excels laboratorio
   - Disponibilidad químico para validación
3. **Validar partner Coderland**:
   - ¿Quién lidera técnicamente?
   - Reparto propiedad intelectual
   - División responsabilidades

### Si Go-Ahead

**Fase 1 - POC Grafo+LLM (3 meses):**
- [ ] Construcción grafo (Neo4j): 2 años datos inicial
- [ ] Modelar nodos/relaciones principales
- [ ] Integración SAP API (stock tiempo real)
- [ ] LLM query engine (GPT-4o / Claude)
- [ ] Validación: 20 casos test vs químico
- [ ] Objetivo: ≥70% accuracy vs experto humano

**Fase 2 - GNN (si Fase 1 exitosa):**
- [ ] Partner Graph ML expert (universidad / freelance)
- [ ] Convertir datos grafo → PyTorch Geometric
- [ ] Training GNN (GPU cloud)
- [ ] Validación exhaustiva
- [ ] Deployment producción
- [ ] Objetivo: ≥90% accuracy + predicción comportamiento

---

## 📚 Referencias Técnicas

### Graph Neural Networks
- **Paper**: "Graph Attention Networks" (Veličković et al., 2018)
- **Framework**: PyTorch Geometric - https://pytorch-geometric.readthedocs.io
- **Tutorial**: Stanford CS224W (Graph ML) - http://web.stanford.edu/class/cs224w

### Transformers
- **Paper**: "Attention Is All You Need" (Vaswani et al., 2017)
- **Framework**: HuggingFace Transformers - https://huggingface.co/transformers

### Grafo + LLM
- **Pattern**: Retrieval-Augmented Generation (RAG)
- **Framework**: LangChain - https://langchain.com
- **Database**: Neo4j - https://neo4j.com

---

## 👥 Contactos

**Cliente:**
- Gerard Birlanga - Ingeniero Oficina Técnica
- Harinera Vilafranquina S.A.

**Partner:**
- Jacobo Carbó - Director Business Development
- Coderland (jacobo.carbo@coderland.com)

**Missio IA:**
- Luis Alarcón de la Lastra
- Ignacio Satrústegui

---

**Última actualización**: Noviembre 2025
**Status**: Investigación completada - Pendiente decisión Go/No-Go
