# GLOSARIO BENIBALDO - ENTENDIENDO SU LENGUAJE
## Basado en la reunión del 22 octubre 2025

---

## 📦 ¿QUÉ ES UN "PRODUCTO"?

### Definición Benibaldo:
Un **PRODUCTO** es un artículo único identificado por un código en su catálogo.

### Ejemplos concretos mencionados en la reunión:

1. **"Salmón ahumado"** - Código: 787D
2. **"Salmón ahumado con pimienta"** - Código: 787BD
3. **Croquetas con panco** (20 tipos diferentes por gramaje)
4. **Botellas de agua**
5. **Vino tinto crianza**
6. **Jamón 50% ibérico**
7. **Quesos artesanos** (del cabrero)
8. **"Salsa coreana de curry amarillo"** (producto exótico, 1 unidad)

### Características del PRODUCTO:
- Tiene un **código único** (ej: 787D, 787BD, 1086, 2631)
- Tiene una **descripción** (ej: "CORAZÓN DE CADERA VACA SUPERIOR NAVARRO")
- Tiene un **EAN** (código de barras simple para supermercados)
- Puede ser de **peso fijo** (conservas) o **peso variable** (jamón, queso)
- Algunos vienen **etiquetados del proveedor**, otros los **etiquetan ellos**

### Lo importante:
> **Línea 203-209**: David explica que productos con códigos parecidos (787D vs 787BD) pueden confundirse. Son productos DISTINTOS pero RELACIONADOS.

---

## 🏷️ ¿QUÉ ES UN "LOTE"?

### Definición según Miguel Ángel (línea 135-140):
> **"El lote es una matrícula asociada a un producto que con esa matrícula sabes qué caducidad tiene, cómo se hizo y qué día se hizo"**

### Ejemplos de códigos de LOTE mencionados:
- **"15111224"** (probablemente fecha: 15/11/2024)
- **"16111224"** (un dígito diferente del anterior)
- **"L-1/21"** (formato con prefijo)
- **"234"** vs **"235"** (números simples)
- **"34050623"** (posiblemente 23/06/2025, lote 340)
- **"87502"**

### Características del LOTE:

1. **ES LA TRAZABILIDAD** (línea 97-98):
   > David: "Al ser empresa alimentaria estamos obligados a llevar la gestión por lotes"

2. **IDENTIFICA**:
   - **Fecha de producción/entrada**
   - **Fecha de caducidad**
   - **Proveedor origen**
   - **Condiciones de fabricación**

3. **PROBLEMAS CON LOTES** (línea 115-118):
   - Productos que vienen **SIN etiqueta de lote del proveedor**
   - Tienen que **etiquetar manualmente**
   - Error humano: leen "234" pero escriben "235"

### El problema clave con lotes (línea 151-156):
> Miguel: "Si el de la cinta lee dos veces la misma botella de agua, en mi caso salen dos botellas de agua, cobro bien dos botellas de agua, pero se me ha jodido el stock de 2 lotes. Un lote se me ha ido a negativo porque tenía una botella de agua de un lote y han salido dos botellas de agua de ese lote"

---

## 🔄 RELACIÓN PRODUCTO-LOTE

### Cómo funciona:
```
1 PRODUCTO → MÚLTIPLES LOTES (simultáneamente en almacén)

Ejemplo:
PRODUCTO: "Salmón ahumado" (787D)
  ├── LOTE: 15111224 (caducidad 15/12/2024) - 50 unidades
  ├── LOTE: 16111224 (caducidad 16/12/2024) - 30 unidades
  └── LOTE: 20111224 (caducidad 20/12/2024) - 25 unidades
```

### Por qué múltiples lotes del mismo producto:
- Llegan en **diferentes fechas** del proveedor
- Tienen **diferentes caducidades**
- Se van **rotando** (FIFO - First In First Out)

---

## 📊 ESTRUCTURA EN BASE DE DATOS

### Según Miguel Ángel (línea 358-366):

```sql
-- TABLA 1: albaranes (cabeceras de documentos)
albaranes
  ├── id_albaran
  ├── fecha
  ├── tipo (ENTRADA/SALIDA)
  └── cliente/proveedor

-- TABLA 2: lineas_albaran (detalle de productos)
lineas_albaran
  ├── id_linea
  ├── id_albaran (FK)
  ├── codigo_producto
  ├── descripcion
  ├── precio
  └── "200 campos más"

-- TABLA 3: lineas_albaran_lote (el crítico - relaciona producto con lote)
lineas_albaran_lote
  ├── id_linea (FK)
  ├── codigo_lote    ← AQUÍ ESTÁ LA CLAVE
  ├── kg
  └── unidades
```

> **Miguel (línea 362)**: "Con esas 3 tablas enlazas todo"

---

## 🚨 TIPOS DE ERRORES CON LOTES

### ERROR TIPO 1: Mismo producto, lotes parecidos
**Ejemplo real de la reunión:**
```
PRODUCTO: Botella de agua
LOTE CORRECTO: 15111224
LOTE ERRÓNEO:  16111224 (teclearon mal un dígito)

Resultado:
- Lote 15111224: -1 unidad (negativo, pero no existe esa venta)
- Lote 16111224: Stock inflado (pero realmente salió la de 15111224)
```

### ERROR TIPO 2: Productos distintos, mismo lote (CRÍTICO)
**Ejemplo de David (línea 203-230):**
```
Situación:
1. Piden "Salmón ahumado" (787D) al proveedor
2. Proveedor envía "Salmón ahumado CON PIMIENTA" (787BD)
3. Empleado no se da cuenta, etiqueta como 787D

Resultado:
- Producto 787D, Lote X: Dice tener stock pero no existe
- Producto 787BD, Lote X: Existe pero sistema no lo sabe
- Cliente pide 787D → Lo sirven (es 787BD) → Stock negativo
```

### ERROR TIPO 3: El "lote zombie"
```
LOTE: 06281025
Unidades: 0 (se vendieron todas)
Kg: 0.76 (quedó residuo por redondeo/merma)
Estado: Zombie - técnicamente vacío pero ocupa espacio en sistema
```

---

## 🏭 CONTEXTO OPERATIVO CLAVE

### VOLÚMENES (línea 666-671):
- **930** productos distintos salen al día
- **~4,000** lotes diferentes pueden estar activos
- **~5,000** líneas de albarán de salida diarias

### PROCESO DE ETIQUETADO (línea 115-118):
1. **Productos CON etiqueta de proveedor**:
   - Llevan código EAN simple (para supermercados)
   - Benibaldo debe RE-ETIQUETAR con código que incluya LOTE

2. **Productos SIN etiqueta de proveedor**:
   - Deben etiquetar TODO manualmente
   - Mayor probabilidad de error

### CASOS ESPECIALES mencionados:

**"Salsa coreana de curry amarillo"** (línea 516):
> Miguel: "Te entra una unidad y se vende una unidad"
- Productos exóticos con rotación mínima
- Complejidad: mismo proceso para 1 unidad que para 1 palé

**"Quesos del cabrero"** (línea 536):
> David: "Explícaselo al cabrero que tiene cabras y hace un queso"
- Proveedores artesanales sin sistemas
- Imposible que vengan pre-etiquetados correctamente

**Congelados** (línea 487-491):
> David: "En congelado no hay almacenes inteligentes que soporten -20°"
- No pueden automatizar por temperatura
- Todo manual → más errores

---

## 📋 LENGUAJE ESPECÍFICO QUE USAN

### Términos técnicos:
- **"Se va a negativo"** = Stock < 0 (imposible físicamente, error seguro)
- **"Descuadre"** = Discrepancia entre sistema y realidad
- **"Regularización"** = Ajuste manual de inventario
- **"Trazabilidad"** = Seguimiento completo del producto desde origen
- **"Albarán"** = Documento de entrada/salida
- **"EAN"** = Código de barras estándar (solo identifica producto, no lote)
- **"Rotar"** = Vender primero lo más antiguo (FIFO)

### Frases reveladoras:

> **Miguel (línea 135)**: "El lote es una matrícula"
- Lo ven como identificación única, igual que matrícula de coche

> **David (línea 166-167)**: "Lo que creemos que ha pasado"
- Admiten que muchas veces es deducción, no certeza

> **Miguel (línea 193)**: "Se me ha jodido el stock"
- Lenguaje directo, frustración evidente

> **David (línea 287)**: "Un producto que se va a negativo, imagínate que es un producto por peso"
- Diferencia entre productos por unidad vs por peso

---

## ❓ PREGUNTAS CLAVE PARA HACERLES (en su lenguaje)

### Sobre LOTES:
1. "¿Cómo es exactamente el formato de vuestros códigos de lote? ¿Siempre llevan fecha?"
2. "¿Los lotes del proveedor los respetáis o creáis lotes propios?"
3. "Cuando un producto viene sin lote del proveedor, ¿qué criterio usáis para asignarle lote?"

### Sobre PRODUCTOS:
4. "¿Tenéis los productos agrupados por familias? (todos los salmones juntos, etc.)"
5. "¿Qué productos son por peso variable y cuáles por unidad fija?"
6. "Los productos con códigos parecidos (787D vs 787BD), ¿siempre son variantes del mismo?"

### Sobre OPERATIVA:
7. "¿Cuántos usuarios diferentes hacen etiquetado manual al día?"
8. "Las regularizaciones de inventario, ¿las hacéis por producto completo o por lote?"
9. "¿Cada cuánto hacéis inventario físico?"

### Sobre ERRORES:
10. "Cuando detectáis un descuadre hoy, ¿cómo investigáis si viene de días atrás?"
11. "¿Tenéis log de qué usuario etiquetó cada lote?"
12. "Los kilos sospechosos, ¿qué tolerancia consideráis aceptable?"

---

## 🎯 CÓMO HABLARLES (para generar confianza)

### ✅ USAR su terminología:
- "Cuando un lote se va a negativo..."
- "Si hay un descuadre entre productos parecidos..."
- "Para mantener la trazabilidad..."
- "Cuando rotáis el producto..."

### ❌ EVITAR tecnicismos innecesarios:
- ~~"Discrepancia de inventario"~~ → "Descuadre"
- ~~"SKU"~~ → "Producto" o "Referencia"
- ~~"Batch"~~ → "Lote"
- ~~"Serialización"~~ → "Etiquetado con lote"

### 📢 Frases que resuenan con ellos:
- "Sé que etiquetáis manualmente y eso es donde vienen los errores"
- "Entiendo que con 930 productos al día es imposible revisar todo"
- "El problema de los lotes parecidos, como 15111224 vs 16111224"
- "Cuando el de la cinta lee dos veces el mismo lote..."

---

## 🔍 INSIGHTS OCULTOS DE LA REUNIÓN

### 1. No confían 100% en su ERP (DISTRI 2000):
> **Miguel (línea 321-322)**: "El stock sí se guarda... por lote creo que no"
- No están seguros de qué guarda su propio ERP

### 2. Llevan AÑOS con el problema:
> **David (línea 385)**: "Ahora mismo tenemos muchos productos que los tenemos descuadrados"
- Problema acumulado, no puntual

### 3. El verdadero dolor:
> **Miguel (línea 391)**: "Una vez que no hay descuadre, ya no tienes que mirar el informe de Caducidades porque sale solo"
- El descuadre impide usar otras funcionalidades del ERP

### 4. Son pragmáticos, no buscan perfección:
> **David (línea 433)**: "Si yo sé que vendo 10 a la semana y tengo 6000 y caduca en 20 días, pues se me va a caducar, entonces puedo, dime"
- Quieren alertas ACCIONABLES, no informes exhaustivos

---

Este glosario te ayudará a hablar EXACTAMENTE su idioma. ¿Quieres que profundice en algún aspecto específico?