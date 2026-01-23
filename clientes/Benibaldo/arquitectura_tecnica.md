# ARQUITECTURA TÉCNICA - SISTEMA DE DETECCIÓN DE DESCUADRES
## Benibaldo - Diseño de Implementación

---

## 🎯 FILOSOFÍA DE DISEÑO: "FUNNEL DE DETECCIÓN"

```
[STAGE 1: SCAN]     [STAGE 2: FILTER]    [STAGE 3: ANALYZE]    [STAGE 4: REPORT]
    100%                 ~15%                  ~5%                   ~2%
 Todas líneas  →    Potencialmente   →    Altamente      →     Confirmados
   del día           sospechosas         sospechosas            con acción
```

---

## 📊 ARQUITECTURA PROPUESTA: PIPELINE DE 4 ETAPAS

### ETAPA 1: SCANNER RÁPIDO (02:00 AM)
**Objetivo**: Identificar candidatos sospechosos en <5 minutos

```python
# Pseudo-código del Scanner Principal
def scanner_rapido():
    """
    Query única masiva que trae TODO con flags de sospecha
    """
    query = """
    WITH movimientos_dia AS (
        -- Todas las líneas del día (entrada + salida)
        SELECT
            la.id_linea,
            la.fecha,
            la.tipo_movimiento,  -- 'ENTRADA' o 'SALIDA'
            la.codigo_producto,
            la.descripcion_producto,
            lal.codigo_lote,
            lal.kg,
            lal.unidades,
            -- FLAGS DE SOSPECHA (calculados en SQL directo)
            CASE
                WHEN lal.kg < 0 THEN 1 ELSE 0
            END as flag_negativo,
            CASE
                WHEN lal.unidades = 0 AND lal.kg > 0 THEN 1 ELSE 0
            END as flag_zombie,
            CASE
                WHEN ABS(lal.kg / NULLIF(lal.unidades, 0) -
                     AVG(lal.kg / NULLIF(lal.unidades, 0))
                     OVER (PARTITION BY la.codigo_producto, lal.codigo_lote))
                     > 0.2 * AVG(lal.kg / NULLIF(lal.unidades, 0))
                     OVER (PARTITION BY la.codigo_producto, lal.codigo_lote)
                THEN 1 ELSE 0
            END as flag_desviacion_peso
        FROM
            lineas_albaran la
            JOIN lineas_albaran_lote lal ON la.id_linea = lal.id_linea
        WHERE
            la.fecha >= DATEADD(day, -1, GETDATE())  -- Últimas 24h
    ),
    stock_actual AS (
        -- Estado actual del stock para comparar
        SELECT
            codigo_producto,
            codigo_lote,
            SUM(CASE WHEN tipo_movimiento = 'ENTRADA' THEN kg ELSE -kg END) as kg_actual,
            SUM(CASE WHEN tipo_movimiento = 'ENTRADA' THEN unidades ELSE -unidades END) as ud_actual
        FROM lineas_albaran la
        JOIN lineas_albaran_lote lal ON la.id_linea = lal.id_linea
        GROUP BY codigo_producto, codigo_lote
    )
    SELECT
        m.*,
        s.kg_actual,
        s.ud_actual,
        -- SCORE DE SOSPECHA (0-100)
        (flag_negativo * 40 +
         flag_zombie * 20 +
         flag_desviacion_peso * 30 +
         CASE WHEN s.kg_actual < 0 THEN 10 ELSE 0 END) as sospecha_score
    FROM
        movimientos_dia m
        LEFT JOIN stock_actual s ON m.codigo_producto = s.codigo_producto
                                  AND m.codigo_lote = s.codigo_lote
    WHERE
        flag_negativo + flag_zombie + flag_desviacion_peso > 0  -- Al menos 1 flag
        OR s.kg_actual < 0  -- O stock negativo
    ORDER BY
        sospecha_score DESC
    """

    return ejecutar_query(query)  # Returns ~15% de líneas totales
```

**Métricas esperadas**:
- Input: ~5,000 líneas/día
- Output: ~750 líneas sospechosas
- Tiempo: <5 segundos
- Memoria: Mínima (streaming)

---

### ETAPA 2: FILTROS ESPECÍFICOS (02:05 AM)
**Objetivo**: Clasificar por tipo de descuadre

```python
class FiltroManager:
    """
    Ejecuta 5 filtros en PARALELO sobre las líneas sospechosas
    """

    def __init__(self, lineas_sospechosas):
        self.candidatos = lineas_sospechosas
        self.resultados = {
            'tipo_1': [],  # Mismo producto, distinto lote
            'tipo_2': [],  # Productos distintos
            'tipo_3': [],  # Sin motivo aparente
            'tipo_4': [],  # Lotes zombie
            'tipo_5': []   # Desviación kg
        }

    async def ejecutar_filtros_paralelo(self):
        """
        Lanza 5 workers en paralelo, uno por tipo
        """
        tasks = [
            self.filtro_tipo_1(),  # Thread 1
            self.filtro_tipo_2(),  # Thread 2
            self.filtro_tipo_3(),  # Thread 3
            self.filtro_tipo_4(),  # Thread 4
            self.filtro_tipo_5()   # Thread 5
        ]

        await asyncio.gather(*tasks)
        return self.resultados

    async def filtro_tipo_1(self):
        """
        TIPO 1: Mismo producto, distinto lote
        Busca pares de lotes similares con balance opuesto
        """
        # Agrupar por producto
        por_producto = defaultdict(list)
        for linea in self.candidatos:
            if linea['flag_negativo']:
                por_producto[linea['codigo_producto']].append(linea)

        # Para cada producto con negativos
        for producto, lineas_negativas in por_producto.items():
            for linea_neg in lineas_negativas:
                # Query específica para buscar candidato positivo
                query = f"""
                SELECT
                    *,
                    dbo.fn_levenshtein('{linea_neg['codigo_lote']}', codigo_lote) as distancia,
                    ABS({linea_neg['kg']} + kg) as balance_diff
                FROM stock_actual
                WHERE
                    codigo_producto = '{producto}'
                    AND codigo_lote != '{linea_neg['codigo_lote']}'
                    AND kg > 0  -- Positivo
                    AND dbo.fn_levenshtein('{linea_neg['codigo_lote']}', codigo_lote) <= 3
                    AND ABS({linea_neg['kg']} + kg) < 0.05
                ORDER BY
                    balance_diff ASC,
                    distancia ASC
                LIMIT 1
                """

                candidato_positivo = await ejecutar_query_async(query)

                if candidato_positivo:
                    self.resultados['tipo_1'].append({
                        'negativo': linea_neg,
                        'positivo': candidato_positivo,
                        'confianza': calcular_confianza_tipo_1(linea_neg, candidato_positivo)
                    })

    async def filtro_tipo_2(self):
        """
        TIPO 2: Productos distintos, mismo lote
        El más sospechoso de todos
        """
        # Agrupar por lote
        por_lote = defaultdict(list)
        for linea in self.candidatos:
            if linea['flag_negativo']:
                por_lote[linea['codigo_lote']].append(linea)

        # Lotes que aparecen en múltiples productos
        for lote, lineas in por_lote.items():
            if len(lineas) > 1:  # Mismo lote, múltiples productos
                # Analizar todas las combinaciones
                for i, linea_a in enumerate(lineas):
                    for linea_b in lineas[i+1:]:
                        if self.productos_similares(linea_a, linea_b):
                            self.resultados['tipo_2'].append({
                                'producto_a': linea_a,
                                'producto_b': linea_b,
                                'lote_comun': lote,
                                'confianza': 95  # Muy alta, mismo lote es red flag
                            })

    def productos_similares(self, prod_a, prod_b):
        """
        Compara similitud entre productos (código y descripción)
        """
        # Similitud de código
        codigo_sim = 1 - (levenshtein(prod_a['codigo_producto'], prod_b['codigo_producto']) /
                          max(len(prod_a['codigo_producto']), len(prod_b['codigo_producto'])))

        # Similitud de descripción (TF-IDF o simple token overlap)
        desc_sim = self.similitud_descripcion(prod_a['descripcion'], prod_b['descripcion'])

        return (codigo_sim > 0.7 or desc_sim > 0.8)
```

---

### ETAPA 3: ANÁLISIS PROFUNDO (02:15 AM)
**Objetivo**: Validar y enriquecer cada caso sospechoso

```python
class AnalizadorProfundo:
    """
    Para cada caso filtrado, hace análisis completo con contexto histórico
    """

    def __init__(self, casos_filtrados):
        self.casos = casos_filtrados
        self.casos_confirmados = []

    async def analizar_todos(self):
        """
        Procesa en batch de 10 casos paralelos
        """
        batch_size = 10
        for i in range(0, len(self.casos), batch_size):
            batch = self.casos[i:i+batch_size]
            tasks = [self.analizar_caso(caso) for caso in batch]
            resultados = await asyncio.gather(*tasks)
            self.casos_confirmados.extend([r for r in resultados if r])

        return self.casos_confirmados

    async def analizar_caso(self, caso):
        """
        Análisis profundo con contexto histórico
        """
        tipo = caso['tipo']

        if tipo == 'tipo_1':
            return await self.analizar_tipo_1_profundo(caso)
        elif tipo == 'tipo_2':
            return await self.analizar_tipo_2_profundo(caso)
        elif tipo == 'tipo_3':
            return await self.analizar_tipo_3_profundo(caso)
        # etc...

    async def analizar_tipo_1_profundo(self, caso):
        """
        Valida que realmente sea error de lote y no casualidad
        """
        # 1. Verificar histórico: ¿Han tenido errores similares antes?
        query_historico = f"""
        SELECT COUNT(*) as errores_previos
        FROM log_descuadres_resueltos
        WHERE
            codigo_producto = '{caso['negativo']['codigo_producto']}'
            AND tipo_error = 'LOTE_SIMILAR'
            AND fecha > DATEADD(month, -3, GETDATE())
        """

        # 2. Verificar movimientos del día
        query_movimientos = f"""
        SELECT
            tipo_movimiento,
            hora,
            usuario,
            terminal
        FROM lineas_albaran la
        JOIN lineas_albaran_lote lal ON la.id = lal.id_linea
        WHERE
            codigo_producto = '{caso['negativo']['codigo_producto']}'
            AND codigo_lote IN ('{caso['negativo']['codigo_lote']}',
                               '{caso['positivo']['codigo_lote']}')
            AND fecha = CONVERT(date, GETDATE())
        ORDER BY hora
        """

        historico = await ejecutar_query_async(query_historico)
        movimientos = await ejecutar_query_async(query_movimientos)

        # 3. Calcular confianza final
        confianza = caso['confianza']

        # Bonus si hay historial de errores similares
        if historico['errores_previos'] > 0:
            confianza += 10

        # Bonus si los movimientos son del mismo usuario/terminal (error sistemático)
        usuarios = set([m['usuario'] for m in movimientos])
        if len(usuarios) == 1:
            confianza += 15

        # Penalización si hay mucho tiempo entre movimientos (menos probable error)
        if movimientos:
            tiempo_entre = (movimientos[-1]['hora'] - movimientos[0]['hora']).hours
            if tiempo_entre > 4:
                confianza -= 20

        caso['confianza_final'] = min(100, confianza)
        caso['contexto'] = {
            'historico': historico,
            'movimientos': movimientos,
            'analisis': 'Patrón consistente con error de digitación'
        }

        return caso if caso['confianza_final'] > 60 else None
```

---

### ETAPA 4: GENERACIÓN DE INFORMES (02:30 AM)
**Objetivo**: Crear outputs accionables

```python
class GeneradorInformes:
    """
    Genera HTML + CSV + Alertas prioritarias
    """

    def __init__(self, casos_confirmados):
        self.casos = casos_confirmados
        self.priorizar()

    def priorizar(self):
        """
        Ordena por impacto económico y confianza
        """
        for caso in self.casos:
            # Calcular impacto económico
            caso['impacto_euros'] = self.calcular_impacto(caso)

            # Score final = confianza * impacto
            caso['prioridad_score'] = (
                caso['confianza_final'] * 0.4 +
                min(100, caso['impacto_euros'] / 10) * 0.6
            )

        self.casos.sort(key=lambda x: x['prioridad_score'], reverse=True)

    def generar_html(self):
        """
        HTML con diseño responsivo y accionable
        """
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                .caso-critico { background: #ffebee; border-left: 4px solid #f44336; }
                .caso-alto { background: #fff3e0; border-left: 4px solid #ff9800; }
                .caso-medio { background: #fffde7; border-left: 4px solid #ffeb3b; }
                .accion-btn {
                    background: #4CAF50;
                    color: white;
                    padding: 8px 16px;
                    cursor: pointer;
                }
                .confianza-bar {
                    width: 100px;
                    height: 20px;
                    background: #e0e0e0;
                    position: relative;
                }
                .confianza-fill {
                    height: 100%;
                    background: linear-gradient(90deg, #f44336, #ff9800, #4caf50);
                }
            </style>
        </head>
        <body>
            <h1>🚨 Descuadres Detectados - {fecha}</h1>

            <div class="resumen">
                <h2>Resumen Ejecutivo</h2>
                <ul>
                    <li>Total casos detectados: {total_casos}</li>
                    <li>Impacto económico estimado: {impacto_total}€</li>
                    <li>Casos críticos (>90% confianza): {criticos}</li>
                    <li>Requieren acción inmediata: {inmediatos}</li>
                </ul>
            </div>

            <div class="casos">
        """

        for caso in self.casos[:20]:  # Top 20 más importantes
            html += self.generar_caso_html(caso)

        html += """
            </div>

            <div class="acciones-masivas">
                <h3>Acciones Recomendadas</h3>
                <button onclick="descargarCSV()">📥 Descargar CSV Correcciones</button>
                <button onclick="enviarAERP()">📤 Preparar Import ERP</button>
            </div>
        </body>
        </html>
        """

        return html

    def generar_csv_accionable(self):
        """
        CSV listo para importar al ERP
        """
        csv_lines = []
        csv_lines.append("tipo_ajuste,producto,lote,kg_ajuste,ud_ajuste,motivo,confianza")

        for caso in self.casos:
            if caso['tipo'] == 'tipo_1':
                # Generar 2 líneas: una para quitar del negativo, otra para añadir al positivo
                csv_lines.append(f"REGULARIZACION,{caso['negativo']['codigo_producto']},"
                               f"{caso['negativo']['codigo_lote']},"
                               f"{-caso['negativo']['kg']},{-caso['negativo']['unidades']},"
                               f"Corrección lote similar,{caso['confianza_final']}")

                csv_lines.append(f"REGULARIZACION,{caso['positivo']['codigo_producto']},"
                               f"{caso['positivo']['codigo_lote']},"
                               f"{caso['negativo']['kg']},{caso['negativo']['unidades']},"
                               f"Corrección lote similar,{caso['confianza_final']}")

        return "\n".join(csv_lines)
```

---

## 🔧 OPTIMIZACIONES CRÍTICAS

### 1. CACHÉ INTELIGENTE
```python
class CacheManager:
    """
    Cachea datos que no cambian durante el proceso
    """
    def __init__(self):
        self.cache = {
            'productos': {},      # Info de productos
            'kg_medios': {},      # Kg medios históricos
            'regularizaciones': {},  # Últimas regularizaciones
        }

    async def precalentar(self):
        """
        Carga en memoria datos frecuentemente consultados
        """
        # Todos los productos activos
        self.cache['productos'] = await self.cargar_productos()

        # Kg medios de los últimos 3 meses
        self.cache['kg_medios'] = await self.calcular_kg_medios()

        # Regularizaciones del último mes
        self.cache['regularizaciones'] = await self.cargar_regularizaciones()
```

### 2. CONEXIONES SQL POOL
```python
class SQLPool:
    """
    Pool de conexiones para evitar overhead
    """
    def __init__(self, config):
        self.pool = aiomysql.create_pool(
            host=config['host'],
            port=3306,
            user=config['user'],
            password=config['password'],
            db=config['database'],
            minsize=5,    # Mínimo 5 conexiones
            maxsize=50,   # Máximo 50 paralelas
            autocommit=True
        )
```

### 3. BATCHING DE QUERIES
```python
def crear_query_batch(items, batch_size=100):
    """
    Agrupa múltiples queries en una sola
    """
    for i in range(0, len(items), batch_size):
        batch = items[i:i+batch_size]

        # En vez de 100 queries individuales
        # Hacer 1 query con 100 IDs
        ids = ','.join([str(item['id']) for item in batch])
        query = f"""
        SELECT * FROM tabla
        WHERE id IN ({ids})
        """
        yield query
```

---

## 📊 MÉTRICAS DE RENDIMIENTO ESPERADAS

### Escenario Base (5,000 líneas/día)
```
ETAPA 1 (Scanner):      5 seg    → 750 candidatos
ETAPA 2 (Filtros):     20 seg    → 150 casos sospechosos
ETAPA 3 (Análisis):    60 seg    → 50 casos confirmados
ETAPA 4 (Informes):    10 seg    → HTML + CSV generado
----------------------------------------
TOTAL:                 95 seg (~1.5 minutos)
```

### Escenario Pico (15,000 líneas/día - Navidad)
```
ETAPA 1:               15 seg    → 2,250 candidatos
ETAPA 2:               60 seg    → 450 casos sospechosos
ETAPA 3:              180 seg    → 150 casos confirmados
ETAPA 4:               30 seg    → HTML + CSV generado
----------------------------------------
TOTAL:                285 seg (~5 minutos)
```

### Recursos Cloud Run
```yaml
service: descuadres-detector
runtime: python39
memory: 2Gi          # 2GB RAM suficiente
cpu: 2                # 2 vCPUs para paralelismo
timeout: 600s         # 10 min timeout
max_instances: 1      # Solo 1 instancia nocturna
```

---

## 🎭 ESCENARIOS DE ERROR Y RECUPERACIÓN

### ESCENARIO 1: SQL Server no responde
```python
@retry(max_attempts=3, backoff=exponential)
async def ejecutar_query_con_reintentos(query):
    try:
        return await ejecutar_query(query)
    except SQLServerTimeout:
        # Notificar pero no fallar
        await enviar_alerta_slack("SQL lento, reintentando...")
        raise
    except SQLServerDown:
        # Fallar gracefully
        await enviar_email_error("SQL Server caído, proceso abortado")
        return None
```

### ESCENARIO 2: Demasiados casos detectados
```python
if len(casos_confirmados) > 500:
    # Algo raro pasa, no es normal tantos errores
    await enviar_alerta_urgente(
        "ANOMALÍA: Detectados {len(casos_confirmados)} casos. "
        "Normal es 20-50. Revisar manualmente."
    )

    # Enviar solo top 100 más críticos
    casos_confirmados = casos_confirmados[:100]
```

### ESCENARIO 3: Proceso tarda demasiado
```python
class TimeoutManager:
    def __init__(self, max_time=300):  # 5 min max
        self.start = time.time()
        self.max_time = max_time

    def check(self, etapa):
        elapsed = time.time() - self.start
        if elapsed > self.max_time:
            # Enviar lo que tengamos hasta ahora
            return True, f"Timeout en {etapa}, enviando parcial"
        return False, None
```

---

## 🔮 EVOLUCIÓN FUTURA (FASE 2+)

### Machine Learning (6-12 meses de datos)
```python
class MLPredictor:
    """
    Después de meses de datos, entrenar modelo
    """
    def entrenar(self, historico_casos):
        # Features
        X = extraer_features(historico_casos)  # Similitud, kg, hora, usuario...
        # Labels
        y = [caso['confirmado_por_humano'] for caso in historico_casos]

        # Random Forest para clasificación
        self.model = RandomForestClassifier()
        self.model.fit(X, y)

    def predecir_confianza(self, caso_nuevo):
        features = extraer_features([caso_nuevo])
        probabilidad = self.model.predict_proba(features)[0][1]
        return probabilidad * 100  # Confianza 0-100
```

### Dashboard Real-Time
```javascript
// WebSocket para actualizaciones en vivo
const ws = new WebSocket('wss://api.benibaldo.com/descuadres');

ws.onmessage = (event) => {
    const caso = JSON.parse(event.data);

    // Actualizar dashboard
    agregarCasoATabla(caso);
    actualizarGraficos();

    // Notificación si es crítico
    if (caso.prioridad_score > 90) {
        mostrarAlertaCritica(caso);
    }
};
```

### Auto-Corrección (con supervisión)
```python
class AutoCorrector:
    """
    Para casos con >95% confianza, corregir automáticamente
    """
    def __init__(self):
        self.umbral_auto = 95
        self.whitelist_tipos = ['tipo_4']  # Solo lotes zombie al principio

    async def procesar(self, caso):
        if (caso['confianza_final'] >= self.umbral_auto and
            caso['tipo'] in self.whitelist_tipos):

            # Generar SQL de corrección
            sql = self.generar_sql_correccion(caso)

            # Ejecutar con transacción
            async with transaccion() as tx:
                await tx.execute(sql)
                await self.log_correccion(caso, sql)
                await tx.commit()

            return True
        return False
```

---

## 💡 INSIGHTS CLAVE

### Lo que hace este diseño EFICIENTE:

1. **FILTRADO EN CASCADA**: No procesamos todo, solo lo sospechoso
   - 100% → 15% → 5% → 2%

2. **PARALELISMO MASIVO**: 5 tipos de filtros simultáneos
   - No esperamos secuencialmente

3. **SQL INTELIGENTE**: Cálculos en la BD cuando es posible
   - Flags de sospecha directo en SQL
   - Menos datos transferidos

4. **CACHÉ ESTRATÉGICO**: Datos que no cambian, en memoria
   - Productos, kg medios, regularizaciones recientes

5. **FAIL-FAST**: Si algo huele mal, lo marcamos rápido
   - No perdemos tiempo en casos obviamente incorrectos

### Lo que lo hace MANTENIBLE:

1. **MODULAR**: Cada filtro es independiente
   - Fácil añadir nuevo tipo de descuadre

2. **CONFIGURABLE**: Thresholds en config, no hardcoded
   ```json
   {
     "tipo_1": {
       "max_distancia_levenshtein": 3,
       "max_diferencia_kg": 0.05
     }
   }
   ```

3. **OBSERVABLE**: Logs y métricas en cada etapa
   - Sabemos dónde se atasca si hay problemas

4. **RECUPERABLE**: Si falla, puede reintentar o enviar parcial
   - No es todo o nada

---

## 🚀 IMPLEMENTACIÓN - ORDEN DE DESARROLLO

### SPRINT 1 (Semana 1): Infraestructura
- [ ] Setup Cloud Run + Docker
- [ ] Conexión SQL Server con pool
- [ ] Sistema de logs/métricas
- [ ] Email sender básico

### SPRINT 2 (Semana 2): Scanner + Tipo 4
- [ ] Scanner rápido (Etapa 1)
- [ ] Filtro Tipo 4 (lotes zombie) - El más fácil
- [ ] Generador informe básico
- [ ] Testing con datos reales

### SPRINT 3 (Semana 3): Tipos 1 y 5
- [ ] Filtro Tipo 1 (lotes similares)
- [ ] Filtro Tipo 5 (desviación kg)
- [ ] Análisis profundo para ambos
- [ ] Mejoras al informe

### SPRINT 4 (Semana 4): Tipo 2 + Polish
- [ ] Filtro Tipo 2 (productos distintos)
- [ ] CSV accionable
- [ ] Optimizaciones de rendimiento
- [ ] Testing end-to-end

### SPRINT 5-6: Tipo 3 (OPCIONAL - El complejo)
- [ ] Análisis temporal
- [ ] Detección regularizaciones sospechosas
- [ ] Calibración intensiva

---

Este es el blueprint. ¿Qué parte quieres que profundice más?