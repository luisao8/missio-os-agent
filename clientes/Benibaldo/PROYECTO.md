# Benibaldo - Detección Automática de Descuadres de Almacén

## Información del Cliente

**Empresa**: Benibaldo
**Contacto Principal**: David García Nadal (Director de Operaciones)
**Email**: d.garcia@benibaldo.com
**Teléfono**: 967 21 76 24
**Otros contactos**: Manuel Quintero (m.quintero@benibaldo.com)

**Colaborador**: Pablo Sada (Kapitalia Inversión) - pablosada@kapitaliainversion.es

## Contexto del Proyecto

### Cronología
- **22 octubre 2025**: Solicitamos informe de errores para estudiar y proponer solución
- **31 octubre 2025**: Recordatorio de Pablo Sada (Kapitalia)
- **11 noviembre 2025**: Segundo recordatorio de Pablo para re-valorar propuesta
- **13 noviembre 2025**: David García envía informe técnico "IA Descuadres almacén.pdf"

### Problema
Benibaldo necesita un sistema automatizado para detectar y clasificar descuadres en su gestión de almacén. Actualmente estos errores se detectan manualmente, generando:
- Pérdida de tiempo operativo
- Mermas no identificadas
- Desajustes de inventario
- Decisiones basadas en datos erróneos

### Sistema Actual
- **ERP español** con API disponible
- **Acceso SQL** posible a base de datos
- Gestión por lotes y productos
- Control de kg y unidades

---

## Lo Que Piden: 5 Tipos de Descuadres

### 1. Descuadre en Mismo Producto, Distinto Lote
**Descripción**: Lotes "parecidos" del mismo producto donde uno va a negativo y otro a positivo con cantidades similares.

**Características**:
- Mismo código de producto
- Lotes con pequeñas variaciones alfanuméricas (ej: "15111224" vs "16111224")
- Balance casi perfecto: |kg_negativo + kg_positivo| < 0.05kg
- Probable error humano de digitación

**Ejemplos del informe**:
- Producto 1086: Lote 15111224 (-4.22kg) vs 16111224 (+4.23kg)
- Producto 1086F: Diferencias por caracteres faltantes ("L-", "/21")

**Complejidad**: BAJA-MEDIA

---

### 2. Descuadre en Dos Productos Distintos
**Descripción**: Similar al Caso 1 pero entre productos diferentes con códigos parecidos.

**Características**:
- Productos con nomenclatura similar (ej: 787D vs 787BD)
- Mismo lote en ambos productos (red flag crítica)
- Kg similares en positivo/negativo

**Ejemplo del informe**:
- 787D: -10.85kg (lote 34050623)
- 787BD: +10.85kg (lote 34050623)

**Complejidad**: MEDIA

---

### 3. Descuadre Sin Motivo Aparente
**Descripción**: Stock negativo "falso" causado por inventario físico mal contado.

**Características**:
- Balance de compras - ventas debería ser positivo
- Stock aparece negativo
- Causa: regularización (inventario) con conteo erróneo

**Ejemplo del informe**:
- Producto 5365, Lote 87502
- Compras: 74 cajas (163.8kg)
- Ventas: 65.67 cajas (123.2kg)
- Debería tener stock positivo pero muestra negativo
- Causa: Regularización #201 del 23/09/2025 contó menos unidades

**Lo que debe hacer la IA**:
1. Calcular balance esperado
2. Detectar discrepancia
3. Buscar regularización sospechosa
4. Reportar número de inventario y fecha
5. Si no hay causa identificable → reportar como "sin causa conocida"

**Complejidad**: ALTA ⚠️

---

### 4. Descuadre de Kilos Cuando Se Acaba un Lote
**Descripción**: Lotes "zombie" con unidades = 0 pero kg > 0 (residuos pequeños).

**Características**:
- Unidades: 0
- Kg: pequeños valores positivos (ej: 0.02kg, 0.76kg)
- Se van acumulando sin regularizar

**Objetivo**: Generar lista de lotes para regularizar a 0 y limpiar sistema.

**Complejidad**: BAJA

---

### 5. Descuadres de Kg en Ventas
**Descripción**: Detectar ventas donde el kg/unidad se desvía significativamente del histórico.

**Características**:
- Calcular kg medio histórico por producto-lote
- Comparar cada venta con este kg medio
- Alertar si desviación > 20%

**Casos de uso**:
- Errores de pesaje
- Posible fraude
- Mermas no registradas
- Validación de procesos

**Complejidad**: MEDIA-ALTA

---

## Nuestra Propuesta de Solución

### Arquitectura Técnica

```
BENIBALDO ERP (API/SQL)
    ↓ Extracción nocturna (02:00 AM)
GOOGLE CLOUD PLATFORM
    - Cloud Functions/Run (Python)
    - Cloud Storage (histórico)
    - Gmail API (envío)
    ↓ Email diario (08:00 AM)
EQUIPO BENIBALDO
    - Informe HTML con descuadres
    - CSV para correcciones
```

### Flujo de Trabajo Nocturno

**02:00 AM - EXTRACCIÓN**
- Conectar a BD/API del ERP
- Extraer tablas: stocks, movimientos, ventas, compras, regularizaciones
- Guardar snapshot en Cloud Storage

**02:30 AM - ANÁLISIS**
Ejecutar 5 algoritmos en paralelo:

1. **Lotes similares mismo producto**:
   - Algoritmo de similitud de strings (Levenshtein)
   - Threshold: distancia ≤ 2-3 caracteres
   - Validación: |kg_neg + kg_pos| < 0.05

2. **Productos similares**:
   - Ampliar búsqueda a códigos de producto
   - Priorizar mismo lote en productos distintos

3. **Sin motivo aparente**:
   - Análisis de flujo: compras - ventas - regularizaciones
   - Detectar discrepancias
   - Identificar regularización culpable

4. **Lotes zombie**:
   - Query simple: `WHERE unidades = 0 AND kg > 0`
   - Ordenar por kg descendente

5. **Ventas anómalas**:
   - Calcular kg medio histórico por producto-lote
   - Detectar desviaciones > 20%

**03:00 AM - GENERACIÓN INFORME**
- Informe HTML estructurado por caso
- Priorización por severidad (ALTA/MEDIA/BAJA)
- Incluir: producto, lote, kg, documento origen, acción sugerida

**08:00 AM - ENVÍO**
- Email a lista de distribución
- Subject: "Descuadres de Almacén - [Fecha] - [N] casos detectados"
- Adjuntar CSV para importar correcciones

### Tecnologías

**Backend**:
- Python 3.12
- pandas, numpy (análisis de datos)
- sqlalchemy (conexión BD)
- Cloud Functions/Cloud Run (serverless)

**Algoritmos**:
- Levenshtein distance (similitud strings)
- Análisis de series temporales
- Detección de anomalías estadísticas

**Infraestructura**:
- Google Cloud Platform
- Cloud Storage (histórico)
- Cloud Scheduler (cron nocturno)
- Gmail API (envío informes)

**Coste estimado**: 50-100€/mes

---

## Análisis de Viabilidad

### ✅ Fortalezas

1. **Problema bien definido**: Documentación excelente con casos reales
2. **Datos disponibles**: ERP con API/SQL → acceso directo
3. **Solución escalable**: Algoritmos claros y reproducibles
4. **ROI alto**: Ahorro tiempo manual + reducción mermas
5. **Quick wins**: Casos 1, 4, 5 entregables rápido

### ⚠️ Retos Identificados

1. **Calidad de datos**: Necesitamos explorar BD para entender:
   - Limpieza de datos históricos
   - Campos nulos o inconsistencias
   - Registro de regularizaciones

2. **Caso 3 (más complejo)**:
   - Requiere análisis temporal
   - Reglas de negocio adicionales
   - ¿Cómo distinguir inventario erróneo de robo/merma real?

3. **Calibración de thresholds**:
   - ¿0.05kg es válido para todos los productos?
   - ¿20% de desviación varía por categoría?
   - Necesitamos período de calibración (1-2 semanas)

4. **Falsos positivos**:
   - Dashboard de validación antes de automatización completa
   - Período de prueba con revisión manual

---

## Preguntas para la Reunión

### Técnicas
1. ¿Prefieren acceso SQL directo o vía API del ERP?
2. ¿Qué ERP español utilizan exactamente?
3. ¿Existe documentación de la estructura de BD?
4. ¿Hay taxonomía de productos para mejorar detección Caso 2?
5. ¿Cómo se registran actualmente las regularizaciones?

### Operativas
1. ¿Qué personas deben recibir el informe diario?
2. ¿Hay descuadres "aceptables" que debamos ignorar?
3. ¿Prefieren dashboard visual o solo email + CSV?
4. ¿Existe proceso actual para corregir descuadres?
5. ¿Qué prioridad tiene cada tipo de descuadre?

### Negocio
1. ¿Cuál es el coste actual (horas/semana) de detección manual?
2. ¿Qué volumen de mermas no identificadas estiman?
3. ¿Hay KPIs específicos que medir?
4. ¿Presupuesto y timeline deseados?

---

## Plan de Implementación Propuesto

### FASE 1: Prueba de Concepto (2-3 semanas)
**Objetivo**: Validar viabilidad con casos simples

- Acceso a BD de prueba / API
- Implementar Casos 1, 4, 5 (más sencillos)
- Validar con histórico de 3 meses
- Ajustar thresholds con feedback Benibaldo
- **Entregable**: Informe de viabilidad + primeros resultados

### FASE 2: Desarrollo Completo (3-4 semanas)
**Objetivo**: Sistema funcional completo

- Implementar Casos 2 y 3 (más complejos)
- Dashboard de validación en Cloud
- Generador de informes HTML
- Período de prueba con revisión manual diaria
- **Entregable**: Sistema completo en entorno de prueba

### FASE 3: Producción (1 semana)
**Objetivo**: Automatización y monitorización

- Despliegue en producción
- Envío nocturno automático activado
- Monitorización y alertas
- Ajustes finales basados en feedback
- **Entregable**: Sistema en producción + documentación

**Timeline total**: 6-8 semanas

---

## Valor Añadido para Benibaldo

### Beneficios Cuantitativos
- **Ahorro de tiempo**: 5-10 horas/semana de revisión manual
- **Reducción de mermas**: Detección temprana de descuadres
- **Mejor toma de decisiones**: Inventario preciso en tiempo real
- **Trazabilidad**: Histórico de descuadres para análisis de patrones

### Beneficios Cualitativos
- **Proactividad**: Problemas detectados antes de que escalen
- **Automatización**: Sin intervención manual diaria
- **Escalabilidad**: Sistema crece con el negocio
- **Aprendizaje**: IA mejora con el tiempo (calibración continua)

### Diferenciadores
- **Sistema nocturno**: No interfiere con operativa diaria
- **Informe accionable**: CSV listo para importar correcciones
- **Priorización inteligente**: Foco en descuadres críticos
- **Bajo coste**: 50-100€/mes de infraestructura

---

## Próximos Pasos

1. **Reunión de validación** (semana próxima)
   - Presentar propuesta
   - Resolver dudas técnicas
   - Obtener acceso de prueba a BD/API
   - Definir KPIs de éxito

2. **Kick-off técnico**
   - Exploración de estructura de datos
   - Setup de entorno Cloud
   - Primera extracción de datos

3. **Iteración rápida**
   - Entregas semanales
   - Feedback continuo
   - Ajustes en base a casos reales

---

## Documentos Relacionados

- `IA Descuadres almacén.pdf` - Informe técnico recibido de Benibaldo (13/11/2025)
- Thread de email: "Revisión errores" (22/10/2025 - 13/11/2025)

---

**Fecha de documentación**: 14 noviembre 2025
**Responsable**: Luis Alarcón (Missio IA)
**Estado**: Pendiente reunión con cliente
