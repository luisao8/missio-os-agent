# AI Ranker - URL Normalization Debugging

**Fecha:** 14 de Noviembre de 2025
**Cliente:** LinkedIn AI Recruiter
**Problema:** Candidatos aparecen sin datos en el Excel final
**Severidad:** Alta (afecta ~3-18 candidatos de cada 189)

---

## 📋 Resumen Ejecutivo

### Problema Inicial
**18 de 189 candidatos (9.5%)** aparecían en el ranking pero **SIN DATOS DE PERFIL** (nombre, experiencia, etc.). Solo mostraban scores del tournament.

### Causa Raíz Identificada
URLs con **caracteres especiales** (á, é, í, ó, ú, ñ) se guardaban/procesaban de **formas diferentes** en distintas partes del sistema, causando que el matching entre ranking y perfiles fallara.

### Solución Implementada
**Normalización centralizada de URLs** en TODOS los puntos del pipeline.

### Resultado Actual
- **Antes:** 18 candidatos sin datos (9.5% error rate)
- **Después:** 3 candidatos sin datos (1.6% error rate)
- **Mejora:** 83% reducción en candidatos sin datos

### Problemas Pendientes
1. ✅ **Solucionado parcialmente:** 18 → 3 candidatos sin datos
2. ⚠️ **Problema persistente:** 3 URLs todavía fallan (Apify retorna URLs URL-encoded)
3. ❓ **Problema nuevo:** Job procesó 189 candidatos pero email reporta 117 (diferencia por investigar)

---

## 🔍 Análisis Detallado del Problema

### Escenario del Error

**Input (CSV):**
```
https://www.linkedin.com/in/mar%C3%ADa-jos%C3%A9-l%C3%B3pez
```

**En Firestore (después de scraping):**
```
Key: "mar%C3%ADa-jos%C3%A9-l%C3%B3pez"  (URL-encoded)
```

**En AI Ranking:**
```
URL enviada: "https://www.linkedin.com/in/mar%C3%ADa-jos%C3%A9-l%C3%B3pez"
```

**En Aggregator (normalización antigua):**
```
URL normalizada: "https://linkedin.com/in/maria-jose-lopez"  (sin acentos)
```

**Resultado:** ❌ **NO MATCH** → Candidato sin datos en Excel

---

## 🛠️ Intentos de Solución

### Intento 1: Normalización Solo en Aggregator (FALLIDO)

**Fecha:** Primera aproximación
**Enfoque:** Normalizar URLs solo al momento de hacer match en `candidate_results_aggregator.py`

**Código implementado:**
```python
def normalize_linkedin_url(url):
    # URL decode: %C3%A9 → é
    # Remove accents: é → e
    # Lowercase, remove www., etc.
```

**Resultado:** ❌ **FALLIDO**
**Razón:**
- Scraper guardaba: `mar%C3%ADa-jos%C3%A9` (URL-encoded)
- AI recibía: `mar%C3%ADa-jos%C3%A9` (URL-encoded)
- Aggregator normalizaba: `maria-jose` (sin acentos)
- **NO COINCIDÍAN** → Seguían 18 candidatos sin datos

---

### Intento 2: Normalización Centralizada (PARCIALMENTE EXITOSO)

**Fecha:** 14 Nov 2025
**Enfoque:** Crear un módulo centralizado y normalizar en TODOS los puntos del pipeline

#### 2.1 Módulo Centralizado Creado

**Archivo:** `url_utils.py`

```python
def normalize_linkedin_url(url: str) -> str:
    """
    Normaliza URL de LinkedIn a forma canónica

    Pasos:
    1. Parse URL
    2. Remove www. prefix
    3. URL decode (%C3%A9 → é)
    4. Remove trailing slash
    5. Normalize Unicode (NFD decomposition)
    6. Remove accents (á→a, é→e, ñ→n)
    7. Lowercase
    8. Reconstruct canonical URL
    """
```

**Ejemplos de normalización:**
```python
# Entrada → Salida
"https://www.linkedin.com/in/María-José/" → "https://linkedin.com/in/maria-jose"
"https://linkedin.com/in/mar%C3%ADa-jos%C3%A9" → "https://linkedin.com/in/maria-jose"
"HTTPS://WWW.LinkedIn.COM/in/John-Doe/" → "https://linkedin.com/in/john-doe"
```

#### 2.2 Cambios Implementados en el Pipeline

**Archivo: `ranking_processor.py`**
- ✅ Normaliza TODAS las URLs de entrada al inicio del pipeline
- ✅ Logs de debugging para ver transformaciones

```python
# CRITICAL: Normalize ALL input URLs at the start
normalized_urls = [normalize_linkedin_url(url) for url in profile_urls]
profile_urls = normalized_urls  # Replace with normalized
```

**Archivo: `linkedin_scraper.py`**
- ✅ Normaliza URL ANTES de buscar en cache
- ✅ Normaliza URL ANTES de guardar en Firestore
- ✅ Normaliza `linkedinUrl` de Apify en `extract_relevant_fields()`

```python
def scrape_single_profile_with_retry(self, url: str):
    # NORMALIZE URL FIRST
    normalized_url = normalize_linkedin_url(url)
    linkedin_id = extract_linkedin_id(normalized_url)

    # Check cache with normalized URL
    cached_profile = self.get_profile_from_database(linkedin_id)
```

**Archivo: `candidate_results_aggregator.py`**
- ✅ **ELIMINADA** toda lógica de normalización
- ✅ Hace matching directo (URLs ya normalizadas)

```python
# BEFORE: url_to_candidate = {normalize_linkedin_url(c['profile_url']): c}
# AFTER:  url_to_candidate = {c['profile_url']: c}  # Already normalized!
```

**Archivo: `candidate_league_ranker.py`**
- ✅ Documentado que URLs vienen pre-normalizadas
- ✅ No hace transformaciones (usa URLs del scraper)

#### 2.3 Resultado del Intento 2

**Despliegue:**
- ✅ Cloud Run Job actualizado
- ✅ Cloud Function actualizada

**Test:** 189 candidatos procesados

**Resultado:** ⚠️ **PARCIALMENTE EXITOSO**
- ✅ Mejora: 18 → 3 candidatos sin datos (83% reducción)
- ❌ Problema: Todavía 3 URLs fallan

---

## 🐛 Problema Persistente: 3 Candidatos Sin Datos

### URLs Problemáticas

**Execution ID:** `rank-candidates-worker-tdf79`
**Job ID:** `job_20251114_154153_189`
**Fecha:** 14 Nov 2025, 16:21

**Candidatos sin match:**

1. **`https://linkedin.com/in/mar%C3%ADa-isabel-robles`**
   - Rank: #104
   - Score: 2.00
   - Match: 40%
   - **Problema:** URL todavía tiene encoding `%C3%ADa`

2. **`https://linkedin.com/in/lavinia-alexa-stunciu-dumitru`**
   - Rank: #70
   - Score: 5.00
   - Match: 58%
   - **Problema:** URL no encontrada en perfiles scraped

3. **`https://linkedin.com/in/melinalatino`**
   - Rank: #13
   - Score: 9.00
   - Match: 88%
   - **Problema:** URL no encontrada en perfiles scraped

### Logs del Error

```
⚠️  [Aggregator] SUMMARY: 3 candidates had no matching profile data
   These candidates will appear with ranking scores but blank profile info in Excel
   ERROR: This should NOT happen with URL normalization at scraper stage!
   Please investigate url_utils.normalize_linkedin_url() logic

⚠️  [Aggregator] Rank #104 has no candidate data!
   URL: https://linkedin.com/in/mar%C3%ADa-isabel-robles
   Score: 2.00, Match: 40%
   This should NOT happen with normalized URLs!
```

### Análisis de la Causa

**Hipótesis Principal:**
El `linkedinUrl` que retorna **Apify** viene con **URL encoding** en algunos casos, y aunque normalizamos en `extract_relevant_fields()`, el **AI está recibiendo URLs URL-encoded** directamente de Apify.

**Flujo del problema:**
```
1. Input CSV → URL normalizada en ranking_processor.py ✅
2. Scraper busca en cache con URL normalizada ✅
3. Apify retorna profile con linkedinUrl = "mar%C3%ADa-isabel-robles" ❌
4. extract_relevant_fields() debería normalizar pero algo falla ❌
5. AI recibe URL: "mar%C3%ADa-isabel-robles" (URL-encoded) ❌
6. Aggregator busca match: NO ENCUENTRA ❌
```

**Código actual (linkedin_scraper.py línea 405-407):**
```python
# Normalize profile URL for consistent matching
raw_url = safe_str(profile.get('linkedinUrl'))
normalized_url = normalize_linkedin_url(raw_url) if raw_url else ''

return {
    'profile_url': normalized_url,  # NORMALIZED for consistent matching
    'original_url': raw_url,  # Keep original for debugging
    ...
}
```

**El código DEBERÍA funcionar, pero algo está fallando.**

---

## ❓ Problema Adicional: Discrepancia en Candidatos

### Observación

**Configurado en test:**
```python
NUM_CANDIDATES = 200
```

**URLs válidas leídas del CSV:**
```
✅ Loaded 189 profile URLs
```

**Job procesado:**
```
job_20251114_154153_189  (189 candidatos)
```

**Email recibido:**
```
117 candidatos en el Excel
```

### Análisis

**Posibles causas:**

1. **Scraping fallido:**
   - 189 URLs enviadas
   - Algunos perfiles fallaron al scraping (LinkedIn bloqueó)
   - Solo ~117 se scrapearon exitosamente

2. **Filtrado por tournament:**
   - 189 perfiles scraped
   - Solo 117 pasaron algún filtro de calidad
   - (Poco probable - no hay filtros implementados)

3. **Error en conteo:**
   - Job procesó 189
   - Excel generado con subset
   - Bug en excel_generator.py

**Logs a revisar:**
```bash
# Buscar en logs:
- "Successfully scraped: X profiles"
- "Total candidates ranked: X"
- "Excel generated with X candidates"
```

**Estado:** ⚠️ **POR INVESTIGAR**

---

## 📊 Métricas de Progreso

### Comparativa Antes/Después

| Métrica | Antes (sin normalización) | Después (con normalización) | Mejora |
|---------|---------------------------|------------------------------|--------|
| **Candidatos sin datos** | 18 / 189 (9.5%) | 3 / 189 (1.6%) | **83%** ✅ |
| **Match rate** | 90.5% | 98.4% | **+7.9%** ✅ |
| **Candidatos en Excel** | 189 esperados | 117 recibidos | **-38%** ❌ |

### Tests Ejecutados

#### Test 1: 189 Candidatos (14 Nov 2025)
```
Input: 200 candidatos configurados
URLs válidas: 189
Execution: rank-candidates-worker-62fxw
Resultado: 18 candidatos sin datos (9.5%)
```

#### Test 2: 189 Candidatos con Normalización (14 Nov 2025)
```
Input: 200 candidatos configurados
URLs válidas: 189
Execution: rank-candidates-worker-tdf79
Resultado: 3 candidatos sin datos (1.6%)
Discrepancia: Solo 117 en Excel (causa desconocida)
```

---

## 🔧 Próximos Pasos Sugeridos

### Fix 1: Investigar URLs URL-encoded de Apify

**Prioridad:** Alta
**Dificultad:** Media

**Acciones:**
1. ✅ Verificar que `extract_relevant_fields()` normaliza correctamente
2. ❌ Agregar logging para ver qué URL retorna Apify vs qué guardamos
3. ❌ Testear función `normalize_linkedin_url()` con casos específicos:
   - `mar%C3%ADa-isabel-robles`
   - `lavinia-alexa-stunciu-dumitru`
   - `melinalatino`

**Código de test sugerido:**
```python
from url_utils import normalize_linkedin_url

test_urls = [
    "https://linkedin.com/in/mar%C3%ADa-isabel-robles",
    "https://linkedin.com/in/maría-isabel-robles",
    "https://www.linkedin.com/in/María-Isabel-Robles/",
]

for url in test_urls:
    normalized = normalize_linkedin_url(url)
    print(f"Input:  {url}")
    print(f"Output: {normalized}")
    print()
```

### Fix 2: Investigar Discrepancia 189 → 117

**Prioridad:** Alta
**Dificultad:** Baja

**Acciones:**
1. ❌ Revisar logs completos del job `rank-candidates-worker-tdf79`
2. ❌ Buscar líneas con:
   - `Successfully scraped: X profiles`
   - `Total candidates ranked: X`
   - `Candidates in Excel: X`
3. ❌ Verificar si hay filtrado en `excel_generator.py`
4. ❌ Comparar `candidateCount` en Firestore vs Excel

**Comando para investigar:**
```bash
gcloud logging read \
  'resource.type="cloud_run_job" AND
   labels."run.googleapis.com/execution_name"="rank-candidates-worker-tdf79"' \
  --limit=1000 \
  --format="value(textPayload)" | \
  grep -E "scraped|ranked|candidates|Excel"
```

### Fix 3: Normalización Defensiva

**Prioridad:** Media
**Dificultad:** Baja

**Idea:** Normalizar URLs en **MÚLTIPLES puntos** (redundancia defensiva)

**Puntos de normalización adicionales:**
1. ✅ ranking_processor.py (input)
2. ✅ linkedin_scraper.py (antes de cache)
3. ✅ linkedin_scraper.py (extract_relevant_fields)
4. ❌ candidate_league_ranker.py (antes de AI) ← **AGREGAR**
5. ❌ candidate_results_aggregator.py (antes de match) ← **AGREGAR**

**Ventajas:**
- ✅ Protección contra bugs en pipeline
- ✅ Fácil de implementar

**Desventajas:**
- ❌ Más procesamiento (mínimo)
- ❌ No soluciona causa raíz

---

## 🎯 PARA SIGUIENTE ATAQUE

### Mejora del Contexto de IA: Fechas de Trabajos de Candidatos

**Prioridad:** Alta
**Objetivo:** Mejorar el contexto que recibe la IA con información temporal de las experiencias laborales de los candidatos.

**Problema actual:**
- La IA recibe las experiencias pero sin información estructurada de fechas
- Dificulta evaluar actualidad, progresión de carrera, y relevancia temporal de la experiencia

**Datos disponibles en `linkedin_scraper.py` (líneas 352-426):**
- ✅ `experiences` extraídas con `title`, `company`, `duration`, `location`, `description`
- ✅ Campo `duration` contiene información temporal (ej: "2020 - 2023", "3 años 6 meses")
- ❌ Fechas NO están parseadas ni estructuradas (formato libre de LinkedIn)

**Solución propuesta:**
1. Parsear campo `duration` para extraer:
   - Fecha inicio (año/mes)
   - Fecha fin (año/mes o "Actualidad")
   - Duración calculada
2. Agregar campos estructurados al contexto de IA:
   - `start_date`, `end_date`, `is_current`, `duration_months`
3. Permitir a la IA evaluar:
   - Experiencia reciente vs antigua
   - Progresión de carrera (ascensos, cambios)
   - Gaps laborales
   - Relevancia temporal según job description

**Archivos a modificar:**
- `linkedin_scraper.py` → `extract_relevant_fields()` (añadir parsing de fechas)
- `candidate_league_ranker.py` → Actualizar prompt de IA con nuevos campos
- Tests con diferentes formatos de fecha de LinkedIn

**Impacto esperado:**
- ✅ Rankings más precisos (experiencia reciente pesa más)
- ✅ Mejor evaluación de progresión de carrera
- ✅ Detección de experiencia relevante en timeframe específico

---

## 📁 Archivos Modificados

### Nuevos Archivos

1. **`url_utils.py`** (NUEVO)
   - Módulo centralizado de normalización
   - Funciones: `normalize_linkedin_url()`, `extract_linkedin_id()`

### Archivos Actualizados

2. **`ranking_processor.py`**
   - Líneas 27, 95-108
   - Normaliza URLs al inicio del pipeline

3. **`linkedin_scraper.py`**
   - Líneas 1-18 (imports)
   - Líneas 52 (removed extract_linkedin_id)
   - Líneas 86-109 (save_profile_to_database)
   - Líneas 111-139 (scrape_single_profile_with_retry)
   - Líneas 405-411 (extract_relevant_fields)

4. **`candidate_league_ranker.py`**
   - Líneas 1-16 (docstring update)
   - Documentación sobre URLs pre-normalizadas

5. **`candidate_results_aggregator.py`**
   - Líneas 1-14 (docstring update)
   - Líneas 34-36 (removed normalization function)
   - Líneas 118-145 (simplified matching)
   - Líneas 176-185 (simplified matching)
   - Líneas 202-209 (updated error messages)

### Archivos Sin Cambios

- ✅ `candidate_group_generator.py` (no requiere cambios)
- ✅ `excel_generator.py` (usa URLs ya normalizadas)
- ✅ `gmail_api_sender.py` (no maneja URLs)
- ✅ `main.py` (Cloud Function launcher, no toca URLs)
- ✅ `worker_main.py` (Cloud Run worker, no toca URLs)

---

## 🧪 Comandos de Testing

### Test Local con 5 Candidatos
```bash
cd /path/to/functions
python3.12 trigger_rank_candidates.py
# Configurar NUM_CANDIDATES = 5
```

### Ver Logs de Ejecución
```bash
# Últimos jobs
gcloud run jobs executions list \
  --job=rank-candidates-worker \
  --region=us-central1 \
  --limit=5

# Logs de ejecución específica
gcloud logging read \
  'resource.type="cloud_run_job" AND
   labels."run.googleapis.com/execution_name"="EXECUTION_NAME"' \
  --limit=500 \
  --format="value(textPayload)"
```

### Verificar Normalización
```bash
# Ver logs de normalización
gcloud logging read \
  'resource.type="cloud_run_job"' \
  --limit=500 | \
  grep -E "Normalizing|normalized|Original URL|Normalized URL"
```

### Check Aggregator Results
```bash
# Ver si hubo candidatos sin datos
gcloud logging read \
  'resource.type="cloud_run_job"' \
  --limit=500 | \
  grep -A 5 "Aggregator.*SUMMARY\|no candidate data"
```

---

## 📝 Conclusiones

### Lo que Funciona

✅ **Normalización centralizada** reduce errores en 83%
✅ **Módulo `url_utils.py`** proporciona una sola fuente de verdad
✅ **Pipeline simplificado** (aggregator ya no normaliza)
✅ **Logs de debugging** ayudan a identificar problemas

### Lo que Falta

❌ **3 URLs todavía fallan** (1.6% error rate)
❌ **Discrepancia 189 → 117** candidatos en Excel
❌ **Falta testing exhaustivo** de `normalize_linkedin_url()`
❌ **Falta manejo de edge cases** de Apify

### Impacto en Usuario

**Antes:**
- 18 candidatos sin datos
- Usuario ve rankings incompletos
- Confianza reducida en sistema

**Ahora:**
- 3 candidatos sin datos (83% mejora)
- Mayoría de rankings completos
- Sigue habiendo problema con 117 vs 189

**Ideal:**
- 0 candidatos sin datos
- 189/189 candidatos en Excel
- 100% match rate

---

## 🔗 Enlaces Útiles

**Firestore Jobs:**
- https://console.firebase.google.com/project/linkedin-api-interceptor/firestore/data/ranking_jobs

**Cloud Logging:**
- https://console.cloud.google.com/logs/query?project=linkedin-api-interceptor

**Cloud Run Jobs:**
- https://console.cloud.google.com/run/jobs?project=linkedin-api-interceptor

**Código:**
- `backend/functions/url_utils.py` (nuevo)
- `backend/functions/ranking_processor.py`
- `backend/functions/linkedin_scraper.py`
- `backend/functions/candidate_results_aggregator.py`

---

**Última actualización:** 14 Nov 2025, 16:30 UTC
**Estado:** EN DEBUGGING (83% solucionado, 17% pendiente)
