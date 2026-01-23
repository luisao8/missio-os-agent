# ARQUITECTURA V2 - SISTEMA SIN FILTROS DUROS
## "Capturarlo TODO, Priorizar Inteligentemente"

---

## 🎯 NUEVA FILOSOFÍA: "SCORING GRADUAL, NO FILTRADO BINARIO"

### ❌ PROBLEMA CON V1:
```sql
WHERE flag_negativo = 1  -- PELIGRO: ¿Y si el negativo es de ayer pero el error es hoy?
AND kg < 0               -- PELIGRO: ¿Y si está en -0.001 por redondeo?
```

### ✅ SOLUCIÓN V2:
```sql
-- TRAEMOS TODO, pero con SCORE DE SOSPECHA
SELECT *,
    (score_negativo * 0.4 +     -- No binario, sino gradual
     score_similitud * 0.3 +     -- Múltiples señales
     score_temporal * 0.3) as sospecha_total
FROM todo_el_dia
ORDER BY sospecha_total DESC    -- Los más sospechosos arriba
-- NO HAY WHERE! No filtramos nada
```

---

## 📊 ARQUITECTURA REVISADA: "FULL SCAN + SMART RANKING"

### ETAPA 1: CAPTURA COMPLETA (02:00 AM)
**Objetivo**: Traer TODO con metadata enriquecida

```python
def captura_total_enriquecida():
    """
    NO FILTRAMOS NADA. Traemos todo pero calculamos señales.
    """
    query = """
    WITH movimientos_dia AS (
        SELECT
            la.id_linea,
            la.fecha,
            la.hora,
            la.usuario,
            la.terminal,
            la.tipo_movimiento,
            la.codigo_producto,
            la.descripcion_producto,
            lal.codigo_lote,
            lal.kg,
            lal.unidades,

            -- SEÑALES DE SOSPECHA (no filtros, sino scores 0-100)
            -- Signal 1: Negatividad
            CASE
                WHEN lal.kg < -10 THEN 100        -- Muy negativo
                WHEN lal.kg < -1 THEN 80          -- Bastante negativo
                WHEN lal.kg < 0 THEN 50           -- Algo negativo
                WHEN lal.kg < 0.1 THEN 20         -- Casi cero
                ELSE 0
            END as signal_negatividad,

            -- Signal 2: Proporción kg/ud anómala
            CASE
                WHEN lal.unidades = 0 AND lal.kg > 0 THEN 100  -- Zombie seguro
                WHEN lal.unidades = 0 AND lal.kg = 0 THEN 0    -- Normal
                WHEN ABS(
                    (lal.kg / NULLIF(lal.unidades, 0)) -
                    AVG(lal.kg / NULLIF(lal.unidades, 0)) OVER (
                        PARTITION BY la.codigo_producto
                        ORDER BY la.fecha
                        ROWS BETWEEN 100 PRECEDING AND 1 PRECEDING
                    )
                ) > 0.5 THEN 90                   -- Desviación extrema
                WHEN ABS(...) > 0.3 THEN 60       -- Desviación notable
                WHEN ABS(...) > 0.2 THEN 30       -- Desviación leve
                ELSE 0
            END as signal_proporcion,

            -- Signal 3: Patrón temporal sospechoso
            CASE
                -- Movimiento a deshora
                WHEN DATEPART(hour, la.hora) NOT BETWEEN 6 AND 20 THEN 30
                -- Domingo
                WHEN DATEPART(weekday, la.fecha) = 1 THEN 20
                -- Usuario poco frecuente
                WHEN la.usuario IN (
                    SELECT usuario
                    FROM usuarios_baja_frecuencia
                ) THEN 25
                ELSE 0
            END as signal_temporal,

            -- Signal 4: Similitud con otros lotes (precalculado)
            (
                SELECT MAX(
                    100 - (dbo.fn_levenshtein(lal.codigo_lote, otros.codigo_lote) * 10)
                )
                FROM lineas_albaran_lote otros
                WHERE otros.codigo_producto = la.codigo_producto
                  AND otros.codigo_lote != lal.codigo_lote
                  AND otros.fecha = la.fecha
            ) as signal_lote_similar,

            -- Signal 5: Histórico de problemas
            (
                SELECT COUNT(*) * 10  -- 10 puntos por error previo
                FROM log_errores_resueltos log
                WHERE log.codigo_producto = la.codigo_producto
                  AND log.fecha > DATEADD(month, -1, GETDATE())
            ) as signal_historico

        FROM lineas_albaran la
        JOIN lineas_albaran_lote lal ON la.id_linea = lal.id_linea
        WHERE la.fecha >= DATEADD(day, -1, GETDATE())
    ),

    -- Segunda pasada: Señales que requieren el dataset completo
    movimientos_enriquecidos AS (
        SELECT *,
            -- Signal 6: Coincidencia de lote en múltiples productos
            (
                SELECT COUNT(DISTINCT codigo_producto) - 1
                FROM movimientos_dia md2
                WHERE md2.codigo_lote = movimientos_dia.codigo_lote
            ) * 50 as signal_lote_multiproducto,

            -- Signal 7: Balance del día
            SUM(CASE
                WHEN tipo_movimiento = 'ENTRADA' THEN kg
                ELSE -kg
            END) OVER (
                PARTITION BY codigo_producto, codigo_lote
            ) as balance_dia,

            -- Signal 8: Velocidad de rotación anómala
            CASE
                WHEN COUNT(*) OVER (
                    PARTITION BY codigo_producto, codigo_lote
                ) > 10 THEN 40  -- Demasiados movimientos del mismo lote
                ELSE 0
            END as signal_hiperactividad

        FROM movimientos_dia
    )

    -- NO FILTRAMOS, solo ordenamos por sospecha
    SELECT *,
        -- Score ponderado final (0-100)
        (signal_negatividad * 0.25 +
         signal_proporcion * 0.20 +
         signal_temporal * 0.05 +
         signal_lote_similar * 0.20 +
         signal_historico * 0.10 +
         signal_lote_multiproducto * 0.15 +
         CASE
            WHEN balance_dia < 0 THEN 20
            ELSE 0
         END * 0.05) as sospecha_score_total

    FROM movimientos_enriquecidos
    ORDER BY sospecha_score_total DESC
    """

    return ejecutar_query(query)  # Devuelve TODO (5,000 líneas)
```

**Ventaja clave**: NO perdemos nada. TODO está en el dataset.

---

### ETAPA 2: ANÁLISIS MULTIDIMENSIONAL (02:05 AM)
**En vez de filtrar, aplicamos MÚLTIPLES DETECTORES en paralelo**

```python
class AnalizadorMultidimensional:
    """
    NO descarta nada. Cada detector añade información.
    """

    def __init__(self, todas_las_lineas):
        self.lineas = todas_las_lineas  # Las 5,000
        self.resultados = []

    async def analizar_todo(self):
        """
        Cada detector ve TODAS las líneas, no un subset filtrado
        """
        detectores = [
            DetectorLotesSimilares(),
            DetectorProductosRelacionados(),
            DetectorPatronesTemporales(),
            DetectorDesviacionesEstadisticas(),
            DetectorAnomaliasCruzadas(),
            DetectorComportamientoUsuario(),
            DetectorConsistenciaStock()
        ]

        # Todos ven todo
        for linea in self.lineas:
            linea['detecciones'] = {}

            # Cada detector añade su análisis
            for detector in detectores:
                resultado = await detector.analizar(linea, self.lineas)
                linea['detecciones'][detector.nombre] = resultado

            # Score final es la combinación
            linea['score_final'] = self.calcular_score_combinado(linea)

        # Ordenar por score final
        self.lineas.sort(key=lambda x: x['score_final'], reverse=True)

        return self.lineas  # Devolvemos TODO, pero ordenado


class DetectorLotesSimilares:
    """
    Busca lotes parecidos que podrían ser errores de digitación
    """

    async def analizar(self, linea, todas_las_lineas):
        resultado = {
            'encontrado': False,
            'confianza': 0,
            'candidatos': []
        }

        # Si no tiene señales de problema, análisis rápido
        if linea['signal_negatividad'] < 20 and linea['balance_dia'] > 0:
            return resultado

        # Análisis profundo solo si hay señales
        mismo_producto = [l for l in todas_las_lineas
                          if l['codigo_producto'] == linea['codigo_producto']
                          and l['codigo_lote'] != linea['codigo_lote']]

        for otra in mismo_producto:
            similitud = self.calcular_similitud(linea['codigo_lote'],
                                               otra['codigo_lote'])

            if similitud > 0.8:  # 80% similar
                # Verificar si el balance se complementa
                if abs(linea['kg'] + otra['kg']) < 0.05:
                    resultado['encontrado'] = True
                    resultado['confianza'] = min(100, similitud * 100)
                    resultado['candidatos'].append({
                        'lote': otra['codigo_lote'],
                        'kg': otra['kg'],
                        'balance_match': abs(linea['kg'] + otra['kg'])
                    })

        return resultado


class DetectorAnomaliasCruzadas:
    """
    Detecta patrones que solo son visibles viendo múltiples líneas
    """

    async def analizar(self, linea, todas_las_lineas):
        anomalias = []

        # Anomalía 1: Mismo lote, múltiples productos
        if linea['signal_lote_multiproducto'] > 0:
            productos_con_lote = [
                l['codigo_producto'] for l in todas_las_lineas
                if l['codigo_lote'] == linea['codigo_lote']
            ]

            if len(set(productos_con_lote)) > 1:
                anomalias.append({
                    'tipo': 'lote_multiproducto',
                    'severidad': min(100, len(set(productos_con_lote)) * 30),
                    'productos': list(set(productos_con_lote))
                })

        # Anomalía 2: Patrón de errores del mismo usuario
        lineas_usuario = [l for l in todas_las_lineas
                          if l['usuario'] == linea['usuario']]

        errores_usuario = sum(1 for l in lineas_usuario
                              if l['sospecha_score_total'] > 50)

        if errores_usuario > 3:
            anomalias.append({
                'tipo': 'usuario_problematico',
                'severidad': min(100, errores_usuario * 15),
                'usuario': linea['usuario'],
                'errores_hoy': errores_usuario
            })

        # Anomalía 3: Descuadre en cascada
        # (un error arrastra otros)
        if linea['balance_dia'] < 0:
            # Ver si hay movimientos posteriores del mismo producto/lote
            posteriores = [
                l for l in todas_las_lineas
                if l['codigo_producto'] == linea['codigo_producto']
                and l['codigo_lote'] == linea['codigo_lote']
                and l['hora'] > linea['hora']
            ]

            if posteriores and any(p['signal_negatividad'] > 0 for p in posteriores):
                anomalias.append({
                    'tipo': 'error_en_cascada',
                    'severidad': 80,
                    'movimientos_afectados': len(posteriores)
                })

        return {
            'anomalias_detectadas': len(anomalias),
            'severidad_maxima': max([a['severidad'] for a in anomalias], default=0),
            'detalles': anomalias
        }
```

---

### ETAPA 3: RANKING INTELIGENTE (02:10 AM)
**Combinar todas las señales en un score final**

```python
class RankingEngine:
    """
    Combina todas las detecciones en un score final accionable
    """

    def __init__(self, lineas_analizadas):
        self.lineas = lineas_analizadas

    def calcular_ranking_final(self):
        for linea in self.lineas:
            # Score base de las señales SQL
            score = linea['sospecha_score_total']

            # Bonus por detecciones específicas
            if linea['detecciones']['lotes_similares']['encontrado']:
                score += 30 * (linea['detecciones']['lotes_similares']['confianza'] / 100)

            if linea['detecciones']['anomalias_cruzadas']['anomalias_detectadas'] > 0:
                score += linea['detecciones']['anomalias_cruzadas']['severidad_maxima'] * 0.2

            # Factor de impacto económico
            impacto_euros = abs(linea['kg'] * self.precio_medio_kg(linea['codigo_producto']))
            if impacto_euros > 100:
                score *= 1.5  # Boost si el impacto es alto
            elif impacto_euros < 10:
                score *= 0.7  # Reducir si el impacto es bajo

            # Factor de certeza
            # Si múltiples detectores coinciden, más certeza
            detecciones_positivas = sum(
                1 for d in linea['detecciones'].values()
                if d.get('encontrado') or d.get('anomalias_detectadas', 0) > 0
            )

            if detecciones_positivas >= 3:
                score *= 1.3  # Múltiple confirmación
            elif detecciones_positivas == 0:
                score *= 0.5  # Solo señales básicas, sin confirmación

            linea['score_final'] = min(100, score)
            linea['categoria'] = self.categorizar(score)

        # Ordenar por score final
        self.lineas.sort(key=lambda x: x['score_final'], reverse=True)

        return self.lineas

    def categorizar(self, score):
        if score >= 90:
            return 'CRITICO'
        elif score >= 70:
            return 'ALTO'
        elif score >= 50:
            return 'MEDIO'
        elif score >= 30:
            return 'BAJO'
        else:
            return 'RUIDO'
```

---

### ETAPA 4: PRESENTACIÓN INTELIGENTE (02:15 AM)
**Mostrar TODO pero con foco en lo importante**

```python
class PresentadorInteligente:
    """
    Genera informe que muestra todo pero prioriza lo importante
    """

    def generar_informe(self, todas_las_lineas):
        # Separar por categorías
        criticos = [l for l in todas_las_lineas if l['categoria'] == 'CRITICO']
        altos = [l for l in todas_las_lineas if l['categoria'] == 'ALTO']
        medios = [l for l in todas_las_lineas if l['categoria'] == 'MEDIO']
        bajos = [l for l in todas_las_lineas if l['categoria'] == 'BAJO']
        ruido = [l for l in todas_las_lineas if l['categoria'] == 'RUIDO']

        html = """
        <html>
        <head>
            <style>
                .critico { background: #ffcdd2; border: 2px solid #f44336; }
                .alto { background: #ffe0b2; border: 1px solid #ff9800; }
                .medio { background: #fff9c4; }
                .bajo { background: #f5f5f5; }
                .ruido { opacity: 0.5; font-size: 0.9em; }

                .expandible { cursor: pointer; }
                .oculto { display: none; }

                .badge-detector {
                    display: inline-block;
                    padding: 2px 8px;
                    margin: 2px;
                    border-radius: 12px;
                    font-size: 0.8em;
                }

                .confianza-bar {
                    width: 200px;
                    height: 10px;
                    background: #e0e0e0;
                }

                .confianza-fill {
                    height: 100%;
                    transition: width 0.3s;
                }
            </style>
        </head>
        <body>
            <h1>Análisis de Descuadres - {fecha}</h1>

            <div class="resumen">
                <h2>Resumen Ejecutivo</h2>
                <table>
                    <tr>
                        <td>📍 Total movimientos analizados:</td>
                        <td>{len(todas_las_lineas)}</td>
                    </tr>
                    <tr style="color: #f44336; font-weight: bold;">
                        <td>🚨 CRÍTICOS (>90% certeza):</td>
                        <td>{len(criticos)}</td>
                    </tr>
                    <tr style="color: #ff9800;">
                        <td>⚠️ ALTOS (70-90%):</td>
                        <td>{len(altos)}</td>
                    </tr>
                    <tr>
                        <td>🔍 MEDIOS (50-70%):</td>
                        <td>{len(medios)}</td>
                    </tr>
                    <tr style="color: #9e9e9e;">
                        <td>📊 BAJOS (30-50%):</td>
                        <td>{len(bajos)}</td>
                    </tr>
                    <tr style="color: #bdbdbd;">
                        <td>🔇 RUIDO (<30%):</td>
                        <td>{len(ruido)}</td>
                    </tr>
                </table>
            </div>

            <!-- CASOS CRÍTICOS - Expandidos por defecto -->
            <div class="seccion-criticos">
                <h2>🚨 CASOS CRÍTICOS - Acción Inmediata</h2>
                {self.renderizar_casos(criticos, expandido=True)}
            </div>

            <!-- CASOS ALTOS - Colapsados pero visibles -->
            <div class="seccion-altos">
                <h2 class="expandible" onclick="toggle('altos')">
                    ⚠️ CASOS ALTOS - Revisar Hoy
                    <span style="font-size: 0.8em;">({len(altos)} casos)</span>
                </h2>
                <div id="altos" class="oculto">
                    {self.renderizar_casos(altos, expandido=False)}
                </div>
            </div>

            <!-- RESTO - Super colapsado -->
            <div class="seccion-resto">
                <h3 class="expandible" onclick="toggle('resto')">
                    📊 Ver todos los demás ({len(medios) + len(bajos) + len(ruido)} casos)
                </h3>
                <div id="resto" class="oculto">
                    <h4>Medios ({len(medios)})</h4>
                    {self.renderizar_tabla_compacta(medios)}

                    <h4>Bajos ({len(bajos)})</h4>
                    {self.renderizar_tabla_compacta(bajos)}

                    <h4>Ruido ({len(ruido)})</h4>
                    {self.renderizar_tabla_compacta(ruido)}
                </div>
            </div>

            <!-- ANÁLISIS AGREGADO -->
            <div class="analisis-agregado">
                <h2>📈 Patrones Detectados</h2>
                {self.generar_analisis_agregado(todas_las_lineas)}
            </div>
        """

        return html

    def renderizar_casos(self, casos, expandido=True):
        """
        Renderiza casos con todo el detalle de detecciones
        """
        html = ""
        for caso in casos[:20]:  # Max 20 para no saturar
            html += f"""
            <div class="caso {caso['categoria'].lower()}">
                <div class="cabecera">
                    <span class="score">{caso['score_final']:.1f}%</span>
                    <span class="producto">{caso['codigo_producto']}</span>
                    <span class="lote">{caso['codigo_lote']}</span>
                    <span class="kg">{caso['kg']:.2f} kg</span>
                </div>

                <div class="detecciones">
                    {self.renderizar_detecciones(caso['detecciones'])}
                </div>

                <div class="accion">
                    {self.sugerir_accion(caso)}
                </div>
            </div>
            """
        return html

    def generar_analisis_agregado(self, todas):
        """
        Busca patrones globales
        """
        # Usuarios con más errores
        usuarios_problema = {}
        for linea in todas:
            if linea['score_final'] > 50:
                usuario = linea['usuario']
                usuarios_problema[usuario] = usuarios_problema.get(usuario, 0) + 1

        # Productos con más problemas
        productos_problema = {}
        for linea in todas:
            if linea['score_final'] > 50:
                producto = linea['codigo_producto']
                productos_problema[producto] = productos_problema.get(producto, 0) + 1

        # Horarios problemáticos
        horas_problema = {}
        for linea in todas:
            if linea['score_final'] > 50:
                hora = linea['hora'].hour
                horas_problema[hora] = horas_problema.get(hora, 0) + 1

        return f"""
        <div class="patrones">
            <div class="patron-usuarios">
                <h3>Usuarios con más incidencias</h3>
                {self.renderizar_top(usuarios_problema, 5)}
            </div>

            <div class="patron-productos">
                <h3>Productos problemáticos</h3>
                {self.renderizar_top(productos_problema, 5)}
            </div>

            <div class="patron-temporal">
                <h3>Distribución horaria de errores</h3>
                {self.renderizar_distribucion_horaria(horas_problema)}
            </div>
        </div>
        """
```

---

## 🎯 VENTAJAS DE ESTE ENFOQUE "SIN FILTROS DUROS"

### 1. **NO PERDEMOS NADA**
- El error del lunes puede manifestarse el martes
- Un descuadre de 0.01kg puede ser síntoma de algo mayor
- Patrones solo visibles en conjunto

### 2. **DETECCIÓN DE PATRONES COMPLEJOS**
```python
# Ejemplo: Error en cascada
# Usuario A etiqueta mal → Usuario B lo ve negativo → Usuario B "corrige" mal
# Sin ver TODO, no detectaríamos esta cadena
```

### 3. **APRENDIZAJE CONTINUO**
```python
# Después de 1 mes podemos analizar:
falsos_positivos = [
    caso for caso in historico
    if caso['score_final'] > 70
    and not caso['confirmado_por_humano']
]

# Ajustar pesos de señales basado en feedback real
nuevo_peso_negatividad = calcular_peso_optimo(falsos_positivos, 'signal_negatividad')
```

### 4. **TRANSPARENCIA TOTAL**
```python
# El usuario puede ver TODO si quiere
# No ocultamos nada, solo priorizamos
if usuario_quiere_ver_todo:
    mostrar_tabla_completa(todas_las_5000_lineas)
else:
    mostrar_solo_top_50()
```

---

## 📊 COMPARATIVA: FILTRO DURO vs SCORING GRADUAL

| Aspecto | Filtro Duro (V1) | Scoring Gradual (V2) |
|---------|------------------|---------------------|
| **Líneas procesadas** | ~750 (15%) | 5,000 (100%) |
| **Falsos negativos** | Alto riesgo | Casi cero |
| **Tiempo proceso** | 1.5 min | 3-4 min |
| **Complejidad** | Baja | Media |
| **Memoria requerida** | 100 MB | 500 MB |
| **Adaptabilidad** | Requiere cambiar SQL | Solo ajustar pesos |
| **Transparencia** | "¿Por qué no detectó X?" | Todo está, solo bajo score |

---

## 🚀 IMPLEMENTACIÓN PROGRESIVA

### FASE 1: Híbrido Inteligente
```python
# Empezar con approach híbrido
if total_lineas < 10000:
    usar_v2_completa()  # Analizar todo
else:
    usar_v1_con_threshold_bajo()  # Filtrar solo obvios ruidos
    # WHERE sospecha_score > 10  (muy permisivo)
```

### FASE 2: Calibración con Feedback
```python
# Tras 2 semanas de uso
feedback = recopilar_feedback_usuarios()
ajustar_pesos_señales(feedback)
ajustar_thresholds_categorias(feedback)
```

### FASE 3: Machine Learning
```python
# Tras 3 meses de datos
features = extraer_todas_las_señales(historico)
labels = confirmaciones_humanas(historico)

modelo = GradientBoostingClassifier()
modelo.fit(features, labels)

# Reemplazar scoring manual por ML
score_final = modelo.predict_proba(señales_linea)[0][1] * 100
```

---

## 💡 CONCLUSIÓN

**Tu intuición es correcta**: Los filtros duros son peligrosos.

**Mejor approach**:
- Analizar TODO
- Scoring gradual multi-señal
- Priorización inteligente
- Usuario ve lo importante pero puede acceder a todo

**Trade-off aceptable**:
- 2-3 minutos más de proceso
- 5x más memoria
- A cambio de: No perderse ningún error real

¿Qué te parece esta versión sin filtros duros?