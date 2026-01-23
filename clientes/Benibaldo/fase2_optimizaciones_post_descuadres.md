# FASE 2 - OPTIMIZACIONES POST-DESCUADRES
## El Verdadero Valor para Benibaldo

---

## 🎯 LA OPORTUNIDAD OCULTA

Una vez que solucionemos los descuadres, Benibaldo tendrá por PRIMERA VEZ:
- **Stock fiable** (no más negativos fantasma)
- **Datos limpios** (histórico sin ruido)
- **Confianza en el sistema** (crítico para adopción)

Esto desbloquea optimizaciones que pueden ahorrarles **100x más** que el proyecto de descuadres.

---

## 📊 ANÁLISIS DEL CONTEXTO ACTUAL

### Lo que sabemos de Benibaldo:

**Volumen Operativo:**
- 930 productos/día
- 4,000 lotes activos
- 5,000 líneas albarán/día
- ~100 empleados (estimado)

**Complejidad:**
- Productos peso fijo Y variable
- Congelados (-20°C), refrigerados, secos
- Proveedores: desde Nestlé hasta "el cabrero"
- Caducidades: desde 3 días (frescos) hasta 2 años (conservas)

**Dolor Actual (además de descuadres):**

Línea 433-437, David:
> "Si yo sé que vendo 10 a la semana y tengo 6000 y caduca en 20 días, pues se me va a caducar"

Línea 391, Miguel Ángel:
> "Una vez que no hay descuadre, ya no tienes que mirar el informe de Caducidades porque sale solo"

**Tecnología:**
- ERP: DISTRI 2000 (SQL Server)
- BI: Power BI (tienen pero no confían por descuadres)
- CRM: En implementación
- Almacén: Manual (no hay robots por el frío)

---

## 🚀 FASE 2A: QUICK WINS (Mes 1-3 post-descuadres)

### 1. SISTEMA DE ALERTAS DE CADUCIDAD INTELIGENTE
**Valor: 50,000€/año en mermas evitadas**

#### El problema actual:
```python
# Lo que tienen ahora (no funciona por descuadres)
SELECT * FROM productos
WHERE fecha_caducidad < DATEADD(day, 30, GETDATE())
# → Sale un libro de 500 páginas con falsos positivos
```

#### Nuestra solución:
```python
class AlertasCaducidadInteligente:
    """
    No solo "caduca pronto", sino "caduca Y no se va a vender"
    """

    def analizar_riesgo_caducidad(self, producto, lote):
        # 1. Días hasta caducidad
        dias_restantes = (lote.fecha_caducidad - hoy).days

        # 2. Velocidad de venta (últimos 30 días)
        venta_diaria_promedio = self.calcular_velocidad_venta(producto)

        # 3. Stock actual
        unidades_restantes = lote.unidades_actuales

        # 4. Predicción
        dias_para_vender_todo = unidades_restantes / max(venta_diaria_promedio, 0.1)

        if dias_para_vender_todo > dias_restantes:
            riesgo = 'CRITICO'
            accion = self.sugerir_accion(producto, lote, dias_restantes)
        elif dias_para_vender_todo > dias_restantes * 0.8:
            riesgo = 'ALTO'
            accion = 'Monitorizar diariamente'
        else:
            riesgo = 'BAJO'
            accion = None

        return {
            'producto': producto,
            'lote': lote,
            'riesgo': riesgo,
            'dias_hasta_caducidad': dias_restantes,
            'dias_estimados_venta': dias_para_vender_todo,
            'unidades_en_riesgo': unidades_restantes,
            'valor_en_riesgo': unidades_restantes * producto.precio_coste,
            'accion_sugerida': accion
        }

    def sugerir_accion(self, producto, lote, dias):
        if dias <= 3:
            return 'URGENTE: Promoción 50% descuento HOY'
        elif dias <= 7:
            return 'Promoción 30% o devolver a proveedor si acepta'
        elif dias <= 15:
            return 'Incluir en lote promocional o redistribuir a tienda con más rotación'
        else:
            return 'Contactar con proveedor para reducir próximo pedido'
```

**Output para David cada mañana:**
```
🚨 PRODUCTOS EN RIESGO DE CADUCIDAD - 19/11/2025

CRÍTICOS (acción hoy):
1. Yogures Danone - Lote Y2411:
   - Caduca en: 3 días
   - Stock: 500 unidades
   - Venta diaria: 50 unidades
   - NO SE VENDERÁ TODO ⚠️
   - Valor en riesgo: 350€
   - ACCIÓN: Promoción 2x1 inmediata

2. Salmón ahumado - Lote S1511:
   - Caduca en: 5 días
   - Stock: 80 paquetes
   - Venta semanal: 70 paquetes
   - Riesgo: 10 paquetes (125€)
   - ACCIÓN: Colocar en cabecera + cartel "Últimas unidades"

RESUMEN:
- Valor total en riesgo: 2,450€
- Con acciones sugeridas, salvable: 1,960€ (80%)
```

---

### 2. OPTIMIZACIÓN DE ROTACIÓN FEFO
**Valor: 30,000€/año en eficiencia + menos mermas**

#### Problema actual:
Los operarios deberían coger primero lo que caduca antes (FEFO: First Expired First Out), pero:
- No saben qué lote caduca primero
- Cogen el más accesible físicamente
- Resultado: productos nuevos salen mientras viejos caducan

#### Solución:
```python
class OptimizadorPicking:
    """
    Sistema que guía al operario al lote correcto
    """

    def generar_orden_picking(self, pedido):
        instrucciones = []

        for linea in pedido.lineas:
            producto = linea.producto
            cantidad = linea.cantidad

            # Obtener lotes ordenados por caducidad
            lotes = self.obtener_lotes_fefo(producto)

            picking_plan = []
            cantidad_restante = cantidad

            for lote in lotes:
                if cantidad_restante <= 0:
                    break

                cantidad_de_este_lote = min(cantidad_restante, lote.unidades)

                picking_plan.append({
                    'ubicacion': lote.ubicacion_almacen,
                    'lote': lote.codigo,
                    'cantidad': cantidad_de_este_lote,
                    'caduca_en': (lote.fecha_caducidad - hoy).days,
                    'alerta': '⚠️ PRIORITARIO' if (lote.fecha_caducidad - hoy).days < 7 else ''
                })

                cantidad_restante -= cantidad_de_este_lote

            instrucciones.append({
                'producto': producto,
                'plan': picking_plan
            })

        return self.optimizar_ruta(instrucciones)
```

**Interfaz para operario (tablet en carretilla):**
```
PEDIDO #5234 - Cliente: Supermercados López

✓ [1/5] YOGUR NATURAL DANONE x 50 unidades
   📍 Pasillo 3-A-2: Coger 30 ud - Lote Y2411 (cad: 3 días) ⚠️
   📍 Pasillo 3-A-4: Coger 20 ud - Lote Y2511 (cad: 13 días)

▶ [2/5] SALMÓN AHUMADO x 10 paquetes
   📍 Cámara 2-B: Coger TODO del Lote S1511 (cad: 5 días) ⚠️

   [Siguiente] [Marcar incidencia]
```

---

## 🚀 FASE 2B: OPTIMIZACIONES AVANZADAS (Mes 3-6)

### 3. PREDICCIÓN DE DEMANDA Y AUTO-PEDIDOS
**Valor: 70,000€/año (reducción stock + menos roturas)**

#### Contexto clave de la reunión:
Línea 451-454, Miguel Ángel:
> "El software tiene un módulo de previsión, propuestas de pedido de compra"

Pero línea 464-469, David:
> "El de compras sabe que tiene tanta cantidad, pero no sabe qué caducidades tiene ni si están rotando mal"

#### Nuestra solución - Capa de IA sobre su sistema:
```python
class PredictorDemandaInteligente:
    """
    Mejora las propuestas del ERP con IA
    """

    def __init__(self):
        self.modelo = self.entrenar_modelo_historico()

    def predecir_demanda_proxima_semana(self, producto):
        # Features para el modelo
        features = {
            # Temporales
            'dia_semana': datetime.now().weekday(),
            'semana_mes': datetime.now().day // 7,
            'mes': datetime.now().month,
            'es_quincena': datetime.now().day in [1, 15],
            'es_fin_mes': datetime.now().day > 25,

            # Estacionalidad
            'temperatura_prevista': self.api_tiempo.get_prevision(),
            'festivo_proximo': self.hay_festivo_en(dias=7),
            'evento_especial': self.detectar_evento(),  # Navidad, verano, etc

            # Histórico producto
            'venta_media_30d': producto.venta_promedio(30),
            'venta_media_7d': producto.venta_promedio(7),
            'tendencia': self.calcular_tendencia(producto),
            'desviacion_tipica': producto.desviacion_ventas(),

            # Stock actual
            'stock_actual': producto.stock_total,
            'dias_stock': producto.stock_total / producto.venta_promedio(7),
            'lotes_proximos_caducar': producto.lotes_caducan_en(dias=15),

            # Contexto
            'promocion_activa': producto.tiene_promocion(),
            'precio_competencia': self.scraper_competencia(producto),
            'producto_relacionado_rotura': self.hay_rotura_relacionados(producto)
        }

        # Predicción con intervalos de confianza
        prediccion = self.modelo.predict(features)
        intervalo_superior = prediccion * 1.2  # +20% seguridad
        intervalo_inferior = prediccion * 0.8

        return {
            'producto': producto,
            'prediccion_7d': prediccion,
            'intervalo': [intervalo_inferior, intervalo_superior],
            'confianza': self.modelo.predict_proba(features),
            'factores_principales': self.explicar_prediccion(features)
        }

    def generar_pedido_optimo(self, proveedor):
        """
        Genera pedido considerando:
        - Predicción demanda
        - Caducidades actuales
        - Mínimos de pedido
        - Capacidad almacén
        """

        pedido = []

        for producto in proveedor.productos:
            prediccion = self.predecir_demanda_proxima_semana(producto)

            # Cálculo inteligente de cantidad a pedir
            stock_actual = producto.stock_total
            stock_proximo_caducar = producto.stock_caduca_en(dias=30)

            # Demanda esperada hasta próximo pedido
            dias_hasta_proximo = proveedor.frecuencia_pedido
            demanda_esperada = prediccion['prediccion_7d'] * (dias_hasta_proximo / 7)

            # Stock objetivo (con buffer de seguridad)
            stock_objetivo = demanda_esperada * 1.3

            # Cantidad a pedir
            cantidad_base = max(0, stock_objetivo - stock_actual + stock_proximo_caducar)

            # Ajustar a múltiplos de caja/palet
            cantidad_ajustada = self.ajustar_a_multiplos(cantidad_base, producto)

            # Verificar límites
            if cantidad_ajustada < producto.pedido_minimo:
                if stock_actual < demanda_esperada * 0.5:  # Solo si realmente necesario
                    cantidad_ajustada = producto.pedido_minimo
                else:
                    cantidad_ajustada = 0  # Saltar este producto

            if cantidad_ajustada > 0:
                pedido.append({
                    'producto': producto,
                    'cantidad_sugerida': cantidad_ajustada,
                    'justificacion': self.generar_justificacion(producto, prediccion, cantidad_ajustada),
                    'ahorro_estimado': self.calcular_ahorro(producto, cantidad_ajustada)
                })

        return pedido
```

**Dashboard para comprador:**
```
PROPUESTA PEDIDO INTELIGENTE - Proveedor: Nestlé
Fecha entrega: 22/11/2025

RESUMEN OPTIMIZACIÓN:
✅ Reducción stock: -23% vs pedido estándar
✅ Ahorro estimado: 3,450€
✅ Riesgo rotura: <2%

PRODUCTOS SUGERIDOS:

1. [✓] Yogures Naturales
   Sistema ERP sugiere: 1,000 unidades
   IA sugiere: 600 unidades ⬇️
   Razón: Tienen 400 ud con caducidad 25/11. Demanda esperada: 550 ud
   Ahorro: 340€

2. [✓] Natillas Chocolate
   Sistema ERP sugiere: 500 unidades
   IA sugiere: 750 unidades ⬆️
   Razón: Promoción Black Friday + sin stock caducidad corta
   Riesgo rotura evitado: 95%

3. [✗] Flan de Huevo
   Sistema ERP sugiere: 300 unidades
   IA sugiere: 0 unidades ❌
   Razón: Stock actual 450 ud, venta semanal 40 ud, sobra para 11 semanas

[Aprobar todo] [Modificar] [Ver detalles]
```

---

### 4. OPTIMIZACIÓN DE ESPACIO EN ALMACÉN
**Valor: 40,000€/año en eficiencia operativa**

#### Problema actual:
- Productos ubicados aleatoriamente
- Mucho desplazamiento para pedidos comunes
- Congeladores mal aprovechados (espacio caro)

#### Solución:
```python
class OptimizadorLayoutAlmacen:
    """
    Calcula ubicación óptima basada en datos reales
    """

    def analizar_afinidad_productos(self):
        """
        Qué productos se piden juntos frecuentemente
        """
        # Análisis estilo "market basket"
        pedidos_ultimo_año = self.cargar_pedidos(meses=12)

        matriz_afinidad = {}
        for pedido in pedidos_ultimo_año:
            productos = pedido.productos
            for p1 in productos:
                for p2 in productos:
                    if p1 != p2:
                        key = tuple(sorted([p1.id, p2.id]))
                        matriz_afinidad[key] = matriz_afinidad.get(key, 0) + 1

        return matriz_afinidad

    def calcular_layout_optimo(self):
        """
        Algoritmo de optimización de ubicaciones
        """
        afinidad = self.analizar_afinidad_productos()

        # Zonas del almacén
        zonas = {
            'CALIENTE': {'slots': 50, 'acceso_rapido': True},    # Cerca de salida
            'TEMPLADA': {'slots': 200, 'acceso_rapido': False},
            'FRIA': {'slots': 100, 'acceso_rapido': False},      # Lejos
            'CONGELADOR_1': {'slots': 30, 'temp': -20, 'coste_m2': 50},
            'CONGELADOR_2': {'slots': 30, 'temp': -20, 'coste_m2': 50}
        }

        # Clasificar productos
        for producto in self.productos:
            producto.score_rotacion = (
                producto.unidades_vendidas_mes * 0.5 +
                producto.frecuencia_pedidos * 0.3 +
                producto.margen_unitario * 0.2
            )

        # Asignar a zonas
        asignaciones = {}

        # 1. Productos alta rotación → zona CALIENTE
        productos_alta = sorted(productos, key=lambda p: p.score_rotacion, reverse=True)[:50]
        for p in productos_alta:
            asignaciones[p] = 'CALIENTE'

        # 2. Congelados → optimizar espacio caro
        congelados = [p for p in productos if p.requiere_congelacion]
        congelados_sorted = sorted(congelados, key=lambda p: p.volumen/p.margen_unitario)

        for p in congelados_sorted:
            if len([x for x in asignaciones.values() if x == 'CONGELADOR_1']) < 30:
                asignaciones[p] = 'CONGELADOR_1'
            else:
                asignaciones[p] = 'CONGELADOR_2'

        # 3. Resto por afinidad
        for p in productos:
            if p not in asignaciones:
                # Buscar dónde están sus productos afines
                afines = self.obtener_productos_afines(p, afinidad)
                zona_afines = self.zona_mayoritaria(afines, asignaciones)
                asignaciones[p] = zona_afines or 'TEMPLADA'

        return asignaciones

    def generar_mapa_reubicacion(self, asignaciones_actuales, asignaciones_optimas):
        """
        Plan de movimientos para reorganizar
        """
        movimientos = []
        ahorro_estimado = 0

        for producto, zona_nueva in asignaciones_optimas.items():
            zona_actual = asignaciones_actuales.get(producto)

            if zona_actual != zona_nueva:
                metros_ahorrados = self.calcular_distancia_ahorrada(producto, zona_actual, zona_nueva)
                tiempo_ahorrado = metros_ahorrados * producto.picks_diarios * 0.5  # segundos

                movimientos.append({
                    'producto': producto,
                    'desde': zona_actual,
                    'hasta': zona_nueva,
                    'prioridad': producto.score_rotacion,
                    'ahorro_diario': tiempo_ahorrado,
                    'cuando': 'fin_de_semana' if producto.score_rotacion > 80 else 'cuando_posible'
                })

                ahorro_estimado += tiempo_ahorrado * 365 * 0.008  # €/segundo

        return {
            'total_movimientos': len(movimientos),
            'ahorro_anual_estimado': ahorro_estimado,
            'tiempo_reorganizacion': len(movimientos) * 5,  # minutos
            'plan': sorted(movimientos, key=lambda x: x['prioridad'], reverse=True)
        }
```

---

## 🚀 FASE 2C: GAME CHANGERS (Mes 6-12)

### 5. PRICING DINÁMICO POR CADUCIDAD
**Valor: 60,000€/año (margen + menos mermas)**

```python
class PricingDinamicoCaducidad:
    """
    Descuentos automáticos según proximidad caducidad
    Maximiza margen sin llegar a merma
    """

    def calcular_precio_optimo(self, producto, lote):
        dias_hasta_caducidad = (lote.fecha_caducidad - hoy).days
        stock_restante = lote.unidades
        velocidad_venta_normal = producto.venta_diaria_promedio

        # Modelo de elasticidad precio-demanda
        elasticidad = self.modelos_elasticidad[producto.categoria]

        if dias_hasta_caducidad <= 3:
            descuento = 50  # Salvar algo es mejor que merma
        elif dias_hasta_caducidad <= 7:
            # Calcular descuento óptimo
            dias_necesarios = stock_restante / velocidad_venta_normal
            if dias_necesarios > dias_hasta_caducidad:
                # Necesitamos acelerar venta
                aceleracion_necesaria = dias_necesarios / dias_hasta_caducidad
                descuento = min(40, aceleracion_necesaria * elasticidad * 10)
            else:
                descuento = 10  # Descuento ligero para mover stock
        else:
            descuento = 0

        return {
            'precio_original': producto.pvp,
            'descuento_sugerido': descuento,
            'precio_final': producto.pvp * (1 - descuento/100),
            'margen_resultante': self.calcular_margen(producto, descuento),
            'probabilidad_venta': self.modelo_probabilidad(descuento, dias_hasta_caducidad)
        }
```

### 6. SISTEMA ANTI-ROTURA DE STOCK INTELIGENTE
**Valor: 80,000€/año en ventas no perdidas**

```python
class PredictorRoturasStock:
    """
    Predice roturas ANTES de que ocurran
    """

    def detectar_riesgo_rotura(self):
        alertas = []

        for producto in self.productos_activos:
            # Señales de riesgo
            signals = {
                'stock_bajo': producto.stock < producto.stock_seguridad,
                'aceleracion_ventas': self.detectar_aceleracion(producto),
                'proveedor_retrasado': self.check_retrasos_proveedor(producto.proveedor),
                'producto_relacionado_agotado': self.check_relacionados(producto),
                'evento_proximo': self.detectar_evento_demanda(producto),
                'competidor_rotura': self.scraper_competencia_rotura(producto)
            }

            riesgo_score = sum([
                30 if signals['stock_bajo'] else 0,
                25 if signals['aceleracion_ventas'] else 0,
                20 if signals['proveedor_retrasado'] else 0,
                15 if signals['producto_relacionado_agotado'] else 0,
                10 if signals['evento_proximo'] else 0,
                20 if signals['competidor_rotura'] else 0  # Oportunidad!
            ])

            if riesgo_score > 40:
                alertas.append({
                    'producto': producto,
                    'riesgo': riesgo_score,
                    'dias_hasta_rotura': producto.stock / producto.venta_promedio,
                    'accion': self.sugerir_accion_preventiva(producto, signals),
                    'impacto_economico': producto.margen * producto.venta_promedio * 7
                })

        return sorted(alertas, key=lambda x: x['impacto_economico'], reverse=True)
```

---

## 💰 RESUMEN DE VALOR TOTAL FASE 2

| Sistema | Ahorro Anual | Implementación | ROI |
|---------|--------------|----------------|-----|
| Alertas Caducidad Inteligente | 50,000€ | 2 semanas | 3 meses |
| Optimización FEFO | 30,000€ | 3 semanas | 4 meses |
| Predicción Demanda | 70,000€ | 4 semanas | 3 meses |
| Layout Almacén | 40,000€ | 2 semanas | 2 meses |
| Pricing Dinámico | 60,000€ | 3 semanas | 2 meses |
| Anti-Rotura | 80,000€ | 4 semanas | 2 meses |
| **TOTAL** | **330,000€** | 3-6 meses | <6 meses |

---

## 🎯 ESTRATEGIA DE VENTA FASE 2

### El Pitch a David (post-éxito Fase 1):

> "David, ahora que tenemos el stock cuadrado, podemos hacer cosas que antes eran imposibles.
>
> Por ejemplo, ese caso que mencionaste de tener 6,000 unidades cuando vendes 10 a la semana... podemos predecir eso ANTES de comprar.
>
> O los productos que se os caducan... no solo avisarte, sino decirte exactamente qué hacer: promoción, devolver al proveedor, redistribuir...
>
> Es usar los mismos datos que ya tenéis, pero ahora que son fiables, podemos exprimir cada euro."

### Orden de implementación sugerido:

1. **Primero**: Alertas Caducidad (dolor visible, ROI claro)
2. **Segundo**: Predicción Demanda (David lo mencionó específicamente)
3. **Tercero**: FEFO (fácil de entender y implementar)
4. **Después**: El resto según su feedback

---

## 🚀 EL VERDADERO GAME CHANGER

### PLATAFORMA SAAS PARA DISTRI 2000

Si Fase 1 + Fase 2 funcionan bien:

```python
class PlataformaSaaSDistribuidores:
    """
    Benibaldo sería nuestro caso de éxito
    100 empresas en España con DISTRI 2000
    """

    pricing = {
        'starter': {  # Solo descuadres
            'precio': 500,  # €/mes
            'features': ['Detección descuadres', 'Informes diarios']
        },
        'professional': {  # + Optimizaciones básicas
            'precio': 1500,  # €/mes
            'features': ['Todo Starter', 'Alertas caducidad', 'Predicción demanda']
        },
        'enterprise': {  # Todo
            'precio': 3000,  # €/mes
            'features': ['Todo Pro', 'Pricing dinámico', 'Layout almacén', 'API']
        }
    }

    def proyeccion_negocio(self):
        # Si captamos 30% del mercado (30 de 100 empresas)
        clientes = {
            'starter': 10,
            'professional': 15,
            'enterprise': 5
        }

        mrr = (
            clientes['starter'] * self.pricing['starter']['precio'] +
            clientes['professional'] * self.pricing['professional']['precio'] +
            clientes['enterprise'] * self.pricing['enterprise']['precio']
        )

        return {
            'MRR': mrr,  # 42,500€/mes
            'ARR': mrr * 12,  # 510,000€/año
            'valoracion_3x': mrr * 12 * 3  # 1.5M€
        }
```

### La visión completa:

1. **Fase 1**: Solucionamos descuadres → Benibaldo feliz
2. **Fase 2**: Optimizaciones → Benibaldo SUPER feliz, caso de éxito
3. **Fase 3**: SaaS para todo el sector → Negocio recurrente
4. **Exit**: Venta a DISTRI 2000 o Private Equity

---

## 🤔 REFLEXIÓN FINAL

Benibaldo no es solo un cliente.

Es la puerta de entrada a un sector (distribución alimentaria) con:
- Márgenes bajos → necesitan optimización
- Caducidades → problema universal
- ERP común → solución replicable
- Sin soluciones actuales → océano azul

**Si hacemos bien Fase 1, Fase 2 se vende sola.**

**Si hacemos bien Fase 2, tenemos un negocio SaaS.**

¿Lo ves tan claro como yo?