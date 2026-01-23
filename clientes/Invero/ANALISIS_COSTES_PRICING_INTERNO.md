# Analisis Interno: Costes y Pricing - Proyecto Invero

**DOCUMENTO INTERNO - NO COMPARTIR CON CLIENTE**
**Fecha**: Noviembre 2025

---

## 1. COSTES REALES (Lo que nos cuesta)

### 1.1 Infraestructura (la pagan ellos)

| Concepto | Coste/mes | Coste/ano |
|----------|-----------|-----------|
| Claude Code Premium (5 usuarios x 150 EUR) | 750 EUR | 9.000 EUR |
| Neo4j Aura o FalkorDB | 100-200 EUR | 1.200-2.400 EUR |
| Servidor MCP (si lo hosteamos) | 50-100 EUR | 600-1.200 EUR |
| **TOTAL INFRAESTRUCTURA** | **~1.000 EUR** | **~12.000 EUR** |

### 1.2 Nuestro tiempo de desarrollo

**FASE 1 - Sistema Basico (3 semanas)**

| Tarea | Horas |
|-------|-------|
| Setup Claude Code 5 usuarios | 6-8h |
| Adaptar/configurar MCP servers | 12-16h |
| Crear Skills basicos | 20-28h |
| Testing y ajustes | 8-12h |
| Formacion (3 sesiones) | 6-8h |
| **TOTAL FASE 1** | **52-72h** |

**FASE 2 - Knowledge Graph (5 semanas)**

| Tarea | Horas |
|-------|-------|
| Diseno schema grafo | 12-16h |
| Procesar datos historicos Invero | 30-50h |
| Implementar Graphiti + MCP server | 20-30h |
| Skills avanzados | 30-40h |
| Testing y documentacion | 16-24h |
| **TOTAL FASE 2** | **108-160h** |

**FASE 3 - Integraciones (4 semanas)**

| Tarea | Horas |
|-------|-------|
| Integracion Catastro API | 12-16h |
| Skills adicionales | 20-30h |
| Mejoras y optimizaciones | 16-24h |
| **TOTAL FASE 3** | **48-70h** |

**MANTENIMIENTO MENSUAL (post-implementacion)**

| Tarea | Horas/mes |
|-------|-----------|
| Soporte y resolucion dudas | 4-6h |
| Mejoras menores y nuevos skills | 4-8h |
| **TOTAL MENSUAL** | **8-14h** |

### 1.3 Resumen costes nuestros

| Concepto | Horas | Coste interno (50 EUR/h) |
|----------|-------|--------------------------|
| Fase 1 | ~60h | 3.000 EUR |
| Fase 2 | ~130h | 6.500 EUR |
| Fase 3 | ~60h | 3.000 EUR |
| Mantenimiento (9 meses x 10h) | ~90h | 4.500 EUR |
| **TOTAL ANO 1** | **~340h** | **~17.000 EUR** |

---

## 2. PRICING BASADO EN VALOR

### 2.1 Valor que generamos para Invero

| Concepto | Calculo | Valor/ano |
|----------|---------|-----------|
| Ahorro productividad | 5 personas x 10h/sem x 48 sem x 20 EUR | 48.000 EUR |
| Administrativa NO contratada | Salario + SS evitado | 32.000 EUR |
| Deals extra por velocidad (conservador) | 0.5-1 deal x 60.000 EUR honorarios | 30.000-60.000 EUR |
| **VALOR TOTAL** | | **~120.000 EUR/ano** |

### 2.2 Regla de pricing por valor

- Valor generado: ~120.000 EUR/ano
- Cobrar 25-40% del valor = 30.000-48.000 EUR/ano
- Mas desarrollo inicial como asset permanente

### 2.3 Pricing decidido

**Desarrollo: 30.000 EUR**
- Nos cuesta: ~12.500 EUR (250h x 50 EUR)
- Margen: 17.500 EUR (58%)

**Mantenimiento: 2.500 EUR/mes = 30.000 EUR/ano**
- Nos cuesta: ~500 EUR/mes (10h x 50 EUR)
- Margen: 2.000 EUR/mes (80%)

**Total Ano 1 (ingresos Missio):**
- Desarrollo: 30.000 EUR
- Mantenimiento (9 meses): 22.500 EUR
- **TOTAL: 52.500 EUR**

**Nuestro margen Ano 1:**
- Ingresos: 52.500 EUR
- Costes: ~17.000 EUR
- **Margen: ~35.500 EUR (68%)**

**Ano 2+ (solo mantenimiento):**
- Ingresos: 30.000 EUR/ano
- Costes: ~6.000 EUR/ano
- **Margen: ~24.000 EUR (80%)**

---

## 3. COMPARATIVA DE OPCIONES DE PRICING

### Opcion A: Precio bajo (descartada)

| Concepto | Precio |
|----------|--------|
| Fase 1 | 4.500 EUR |
| Fase 2-3 | 1.500 EUR/mes x 3 = 4.500 EUR |
| Mantenimiento | 900 EUR/mes |
| **Total Ano 1** | ~17.000 EUR |

Problema: Margen <30%, no nos valoran, parece barato = malo

### Opcion B: Precio medio (descartada)

| Concepto | Precio |
|----------|--------|
| Desarrollo | 18.000 EUR |
| Mantenimiento | 1.500 EUR/mes |
| **Total Ano 1** | ~31.500 EUR |

Problema: Ni fu ni fa, seguimos siendo "baratos"

### Opcion C: Precio premium (ELEGIDA)

| Concepto | Precio |
|----------|--------|
| Desarrollo | 30.000 EUR |
| Mantenimiento | 2.500 EUR/mes |
| **Total Ano 1** | ~52.500 EUR |

Ventajas:
- Margen saludable (68%)
- Nos posiciona como premium
- Aun asi ROI >1.5x para ellos
- Si dicen que no, buscamos otro

---

## 4. ARGUMENTARIO SI DICEN QUE ES CARO

### Comparativas para usar:

1. **vs Administrativa + Analista**
   - Coste: 55.000 EUR/ano
   - Nuestro sistema: 63.000 EUR ano 1, luego 42.000 EUR/ano
   - Pero hace 10x mas y no se va

2. **vs CRM Salesforce**
   - Licencias + implementacion: 60.000+ EUR
   - Sin IA, sin generacion documentos, rigido

3. **vs Consultora Big4**
   - Proyecto similar: 150.000-200.000 EUR
   - 6-12 meses hasta ver valor

4. **vs No hacer nada**
   - Pierden ~120.000 EUR/ano en productividad
   - Competencia les adelantara

### Frase clave:

> "Entendemos que 30.000 EUR parece mucho. Pero estais comparando con que?
> - Una administrativa cuesta 32.000 EUR/ano y hace 1/10 de esto
> - Un CRM cuesta mas y no tiene IA
> - No hacer nada os cuesta 120.000 EUR/ano en productividad perdida
>
> Este sistema no es para todos. Es para gestoras que quieren estar en el top 1%.
> Si no es para vosotros, lo entendemos. Hay otras gestoras que si lo ven."

---

## 5. PLAN B: SI NO QUIEREN

### Targets alternativos en Real Estate Comercial Espana:

| Empresa | Tipo | Tamano | Contacto |
|---------|------|--------|----------|
| Meridia Capital | Gestora | Grande | Por investigar |
| Corpfin Capital | Gestora | Grande | Por investigar |
| ASG Homes | Promotora | Medio | Por investigar |
| Lar Espana | SOCIMI | Grande | Por investigar |
| Merlin Properties | SOCIMI | Grande | Por investigar |
| Family Offices varios | Inversor | Medio | Red de contactos |

### Por que hay mercado:

- Real estate comercial Espana: Miles de millones EUR
- NADIE tiene un sistema asi
- Somos los primeros
- Ventaja competitiva de 18-24 meses

### Si Invero dice no:

1. Les damos las gracias
2. Buscamos otro cliente que SI valore
3. Cuando su competencia tenga el sistema, vendran a buscarnos
4. Entonces costara mas (40.000 EUR desarrollo)

---

## 6. CRONOGRAMA DE NEGOCIACION

| Fecha | Accion |
|-------|--------|
| Esta semana | Recibir preguntas de Inigo para demo a Edu |
| Semana proxima | Preparar demo personalizada |
| 2 semanas | Reunion demo con Edu |
| 3 semanas | Decision SI/NO |
| Si SI | Inicio proyecto, primer pago |
| Si NO | Contactar alternativas |

---

## 7. LIMITES DE NEGOCIACION

### Lo que podemos ceder:

- Estructura de pagos (mas cuotas, mas pequeñas)
- Timeline (acelerar o ralentizar)
- Alcance fase 1 (empezar mas pequeno)
- Garantia de devolucion si no ven valor

### Lo que NO cedemos:

- Precio total desarrollo < 25.000 EUR
- Mantenimiento < 2.000 EUR/mes
- Success fee (ya lo rechazaron ellos, pero tampoco lo queremos)
- Exclusividad gratis (si quieren exclusividad total, + 20%)

### Precio minimo absoluto:

- Desarrollo: 25.000 EUR
- Mantenimiento: 2.000 EUR/mes
- Por debajo de esto, no vale la pena

---

*Documento interno Missio IA - Noviembre 2025*
