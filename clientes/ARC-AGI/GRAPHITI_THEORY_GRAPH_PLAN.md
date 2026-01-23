# ARC-AGI Theory Graph: Plan & Analysis

## Executive Summary

Propuesta para usar **Graphiti** (Knowledge Graph temporal de Zep AI) como sistema de memoria y razonamiento para un agente que resuelve puzzles ARC-AGI. El KG mantendría teorías sobre transformaciones, su evolución, y permitiría transferencia de conocimiento entre puzzles.

---

## 1. El Problema

### ARC-AGI en Contexto
- **400-1000 puzzles** de razonamiento abstracto
- Cada puzzle: 2-10 ejemplos train (input/output) + 1-3 test
- Objetivo: inferir la regla de transformación y aplicarla
- **Humanos**: 77-98% accuracy | **SOTA AI**: <5% (ARC-2)

### Por Qué los Enfoques Actuales Fallan
1. **LLMs puros**: No pueden "aprender" en inference time
2. **DSL brute-force**: Explosión combinatoria, no escala
3. **Fine-tuning**: Cada puzzle es novel, no hay qué memorizar
4. **RAG tradicional**: Estático, no captura evolución de hipótesis

### Lo Que Falta
Un sistema que:
- Formule hipótesis y las refine iterativamente
- Recuerde qué funcionó en puzzles anteriores
- Rastree la evolución del razonamiento (qué teorías se probaron, cuáles fallaron)
- Permita transferencia de conocimiento sin reentrenamiento

---

## 2. La Propuesta: Theory Graph con Graphiti

### Insight Central

Resolver un puzzle ARC es **razonamiento científico**:

```
Observar → Hipótesis → Testear → Refutar/Confirmar → Refinar → Aplicar
```

El modelo **bi-temporal de Graphiti** mapea perfectamente:
- `t_valid` = cuándo se formuló una teoría (después de ver ejemplo 1)
- `t_invalid` = cuándo fue refutada (al ver ejemplo 2 que la contradice)

### Arquitectura de Dos Niveles

```
┌─────────────────────────────────────────────────────────────────┐
│                     ARC THEORY GRAPH                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  NIVEL 1: PUZZLE-LOCAL (In-Memory)                              │
│  ├─ Objetos detectados en ESTE puzzle                           │
│  ├─ Teorías candidatas activas                                  │
│  ├─ Evidencia local (ejemplos train)                            │
│  └─ Refinamiento iterativo en tiempo real                       │
│                                                                   │
│  Implementación: NetworkX o grafo Python nativo                 │
│  Latencia: <1ms por operación                                   │
│                                                                   │
│                         ↓ ↑ (sync on solve/fail)                │
│                                                                   │
│  NIVEL 2: CROSS-PUZZLE (Graphiti + Neo4j)                       │
│  ├─ Patrones de transformación EXITOSOS                         │
│  ├─ DSL primitivas descubiertas                                 │
│  ├─ Heurísticas aprendidas                                      │
│  ├─ Meta-conocimiento sobre tipos de puzzles                    │
│  └─ Evolución temporal de capacidades del agente                │
│                                                                   │
│  Valor: Transferencia de conocimiento entre puzzles             │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
```

---

## 3. Ontología del Knowledge Graph

### Entidades (Nodos)

```python
# Primitivas de transformación (vocabulario DSL)
Primitive:
  - name: str           # "rotate_90", "reflect_y", "fill_color"
  - category: str       # "geometric", "color", "topological"
  - arity: int          # 1 (unaria), 2 (binaria)
  - invertible: bool
  - description: str

# Patrones compuestos (secuencias exitosas)
Pattern:
  - name: str           # "extract_then_tile"
  - primitives: list    # ["extract_objects", "filter_by_color", "tile_3x3"]
  - success_rate: float # 0.73
  - puzzle_count: int   # puzzles donde funcionó
  - avg_confidence: float

# Tipos de objetos reconocidos
ObjectType:
  - name: str           # "connected_component", "rectangle", "line"
  - properties: list    # ["color", "bounding_box", "pixel_count"]
  - detection_method: str

# Teorías (hipótesis sobre un puzzle específico)
Theory:
  - id: uuid
  - puzzle_id: str      # "00576224"
  - description: str    # "El input 2x2 se tile 3x con reflexión alternada"
  - primitives: list    # primitivas que componen la teoría
  - confidence: float   # 0.0 - 1.0
  - t_valid: datetime   # cuándo se formuló
  - t_invalid: datetime # cuándo se refutó (None si aún válida)
  - evidence_for: list  # ejemplos que la validan
  - evidence_against: list

# Puzzles
Puzzle:
  - id: str
  - solved: bool
  - winning_theory: uuid
  - theories_tried: int
  - difficulty_estimate: float
  - object_types: list  # tipos de objetos detectados
```

### Relaciones (Edges)

```python
# Teoría ↔ Evidencia
Theory --validated_by--> Episode     # con timestamp
Theory --refuted_by--> Episode       # con timestamp de invalidación

# Teoría ↔ Primitivas
Theory --uses--> Primitive
Theory --composed_of--> Pattern

# Patrón ↔ Composición
Pattern --includes--> Primitive      # ordered
Pattern --effective_on--> ObjectType

# Transfer learning
Pattern --similar_to--> Pattern      # semantic similarity
Puzzle --solved_by--> Pattern
Puzzle --contains--> ObjectType

# Meta-aprendizaje
Primitive --often_combined_with--> Primitive
ObjectType --typically_transformed_by--> Primitive
```

---

## 4. Flujo de Resolución

### Fase 1: Priming (Consultar Conocimiento Previo)

```python
# Describir características del puzzle
puzzle_description = describe_puzzle_features(puzzle)
# ej: "2x2 input, 6x6 output, colors [4,6,8], symmetric output"

# Buscar patrones similares en KG persistente
similar_patterns = await graphiti.search(
    query=f"successful patterns for: {puzzle_description}",
    limit=10
)

# Extraer primitivas prometedoras para priorizar
candidate_primitives = extract_primitives_from_patterns(similar_patterns)
```

### Fase 2: Perception (Construir Grafo Local)

```python
for example in puzzle.train:
    # Detectar objetos en input/output
    input_objects = detect_objects(example.input)
    output_objects = detect_objects(example.output)

    # Agregar al grafo local con propiedades
    for obj in input_objects + output_objects:
        local_graph.add_node(obj.id, **obj.properties)

    # Computar relaciones espaciales
    for obj_a, obj_b in pairs(input_objects):
        relation = compute_spatial_relation(obj_a, obj_b)
        local_graph.add_edge(obj_a.id, obj_b.id, relation=relation)
```

### Fase 3: Theory Generation

```python
theories = []

# Generar desde primitivas candidatas (priorizadas por KG)
for combo in generate_combinations(candidate_primitives, max_depth=3):
    theory = Theory(
        primitives=combo,
        description=describe_transformation(combo),
        confidence=prior_from_kg(combo),  # informado por éxitos previos
        t_valid=datetime.now()
    )
    theories.append(theory)
```

### Fase 4: Theory Testing (Ciclo Científico)

```python
for i, example in enumerate(puzzle.train):
    surviving = []

    for theory in theories:
        predicted = apply_theory(theory, example.input)

        if predicted == example.output:
            # Validar
            theory.confidence *= 1.5
            await graphiti.add_episode(
                name=f"validated-{theory.id[:8]}",
                episode_body={"event": "validated", "example": i, ...}
            )
            surviving.append(theory)
        else:
            # Refutar (temporal awareness)
            theory.t_invalid = datetime.now()
            await graphiti.add_episode(
                name=f"refuted-{theory.id[:8]}",
                episode_body={"event": "refuted", "example": i, ...}
            )

    theories = surviving

    if not theories:
        # Generar nuevas teorías refinadas
        theories = generate_refined_theories(...)
```

### Fase 5: Solution & Learning

```python
if theories:
    best = max(theories, key=lambda t: t.confidence)
    solution = apply_theory(best, puzzle.test.input)

    # Persistir patrón exitoso para futuros puzzles
    await graphiti.add_episode(
        name=f"solved-{puzzle.id}",
        episode_body={
            "puzzle_id": puzzle.id,
            "winning_pattern": best.primitives,
            "confidence": best.confidence
        }
    )

    return solution
```

---

## 5. Por Qué Graphiti Encaja

| Característica | Valor para ARC |
|----------------|----------------|
| **Bi-temporal model** | Rastrear cuándo teorías fueron válidas vs refutadas |
| **Incremental updates** | Agregar evidencia sin recomputar todo |
| **Semantic search** | "¿Qué patrones funcionaron en puzzles similares?" |
| **Episode linkage** | Cada teoría trazable a su evidencia |
| **Entity resolution** | "rotate_90_cw" = "rotate_270_ccw" |
| **Hybrid retrieval** | Semántico + keyword + graph traversal |

---

## 6. Desafíos y Mitigaciones

| Desafío | Mitigación |
|---------|------------|
| **Latencia** (Neo4j + LLM) | Nivel 1 in-memory, Nivel 2 async |
| **Entity extraction de grillas** | DSL determinista para objetos, LLM solo para descripción |
| **Explosión combinatoria** | Priming reduce espacio de búsqueda |
| **Granularidad** | Objetos como unidad atómica (no pixels) |
| **Cold start** | Pre-poblar con primitivas del DSL conocido |

---

## 7. Valor Diferencial

### No es resolver UN puzzle más rápido

Es que el **puzzle 500 sea más fácil que el puzzle 1**:

```
Puzzle 1:   Descubre "tiling" funciona con inputs pequeños
    ↓
Puzzle 47:  Encuentra similar → prueba "tiling" primero → resuelve rápido
    ↓
Puzzle 203: Refina "tiling + reflection"
    ↓
Puzzle 500: Vocabulario rico de patrones probados + heurísticas
```

### Explicabilidad

Cada solución es trazable:
```
Solución → Teoría ganadora → Primitivas usadas → Evidencia (ejemplos) → Teorías refutadas
```

### Aprendizaje sin Reentrenamiento

El conocimiento está en el **grafo**, no en los pesos del modelo.

---

## 8. Implementación Propuesta

### Stack Técnico

```
Python 3.10+
├── graphiti-core          # KG temporal
├── neo4j                   # Base de datos de grafos
├── networkx               # Grafos in-memory (nivel 1)
├── numpy                  # Manipulación de grillas
└── openai/anthropic       # LLM para descripción semántica
```

### Estructura de Código

```
arc-theory-agent/
├── agent/
│   ├── __init__.py
│   ├── theory_agent.py    # Clase principal
│   ├── perception.py      # Detección de objetos
│   ├── theory_gen.py      # Generación de hipótesis
│   └── dsl/
│       ├── primitives.py  # 165 primitivas (Hodel DSL)
│       └── composer.py    # Composición de primitivas
├── graph/
│   ├── local_graph.py     # NetworkX wrapper (nivel 1)
│   ├── persistent_graph.py # Graphiti wrapper (nivel 2)
│   └── ontology.py        # Definición de entidades/relaciones
├── evaluation/
│   ├── runner.py          # Ejecutar sobre dataset ARC
│   └── metrics.py         # Accuracy, teorías probadas, etc.
└── config/
    └── settings.py        # Neo4j, LLM, etc.
```

### MVP (Minimum Viable Product)

1. **Fase 1**: Implementar detección de objetos + DSL básico
2. **Fase 2**: Grafo local (NetworkX) con teorías
3. **Fase 3**: Integrar Graphiti para memoria cross-puzzle
4. **Fase 4**: Evaluar en ARC-AGI-1 public set
5. **Fase 5**: Iterar sobre ontología y heurísticas

---

## 9. Métricas de Éxito

| Métrica | Objetivo |
|---------|----------|
| **Accuracy ARC-1 public** | >30% (baseline: ~5% LLM puro) |
| **Teorías probadas / puzzle** | Decreasing over time (aprendizaje) |
| **Tiempo por puzzle** | <60s promedio |
| **Transferencia** | Puzzle N+100 más rápido que puzzle N |
| **Explicabilidad** | 100% de soluciones trazables |

---

## 10. Conclusión

### Casos de Uso

| Objetivo | Recomendación |
|----------|---------------|
| **Maximizar score rápido** | DSL brute-force (Icecuber style) |
| **Investigar razonamiento** | Theory Graph (esta propuesta) |
| **Agente que mejora** | Theory Graph + evaluación continua |
| **Explicabilidad** | Theory Graph (trazabilidad completa) |

### El Valor Real

Graphiti no hace que UN puzzle sea más fácil. Hace que el **agente aprenda** — que cada puzzle resuelto mejore la capacidad de resolver el siguiente.

Esto es más cercano a cómo los humanos abordan ARC: construimos intuiciones, reconocemos patrones familiares, y transferimos conocimiento.

---

## Referencias

- [ARC-AGI Official](https://arcprize.org)
- [Graphiti by Zep AI](https://github.com/getzep/graphiti)
- [On the Measure of Intelligence (Chollet, 2019)](https://arxiv.org/abs/1911.01547)
- [ARC-DSL (Hodel)](https://github.com/michaelhodel/arc-dsl)
- [Zep Research Paper](https://arxiv.org/abs/2501.13956)

---

*Documento creado: 2024-12-11*
*Autor: Luis Alarcón + Claude*
