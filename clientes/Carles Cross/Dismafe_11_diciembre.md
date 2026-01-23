# Charla DISMACE - 11 de diciembre

**Cliente**: Carles Cros Segura
**Empresa**: DISMACE (Distribuidora de Material de Cerrajería)
**Sector**: Distribución mayorista de cerrajería
**Fecha**: 11 de diciembre de 2025, 13:30h
**Ubicación**: Carrer de Caracas, 2 bis, 08030 Barcelona

---

## Información de la Empresa

**Web**: www.dismace.com
**Fundada**: 1993
**Teléfono**: 932 84 16 71
**Email**: info@dismace.com
**Rating**: 4.7/5 (81 reviews Google)
**Empleados**: ~10
**Facturación**: 3-6M€

### Modelo de Negocio
- **Mayorista B2B** de cerrajería para profesionales
- **NO tienen venta online actualmente** - catálogo es un PDF
- Clientes: cerrajeros, empresas de seguridad, instaladores
- Envíos en 24-48h vía UPS a toda España

### Productos principales
- Cilindros y cerraduras (M&C, GERDA)
- Control de accesos
- Cerraduras cortafuegos y antipánico
- Dispositivos smarthome (TEDEE)
- Mirillas y cámaras (EZVIZ/HIKVISION)
- Material de apertura, cajas fuertes, llaves especiales

### Situación Actual
- El dueño anterior (69 años) se jubiló - Carles acaba de entrar
- Tienen ERP pero **no portal B2B online**
- El catálogo online es un **PDF estático** que no dan tiempo a actualizar
- Proyecto de portal B2B estimado a 1-1.5 años
- No tienen códigos de barras ni almacén preparado para e-commerce

---

## Resumen Llamada con Carles (4 dic 2025)

### Asistentes a la Charla
1. **Empleados de DISMACE** - No saben nada de IA
2. **Carles** - Único que usa ChatGPT (mails, marketing)
3. **Pepe** - Socio, abogado (invitado)
4. **Alberto** - Socio, tiene empresa de croissants "Artesans del Monsén" (invitado)

### Contexto Clave
> "El único que sabe algo de IA en la empresa soy yo. Esto es ciencia ficción para ellos."

**Carles ya hace cosas con IA:**
- Black Friday: montó toda la campaña en 2-3h con ChatGPT (vendieron en 6 días lo de 1 mes)
- Mails a proveedores/CEO en inglés en 10 min (antes 1h)
- Los empleados no saben que él usa IA

### Estructura Acordada (1 hora)

```
PARTE 1 - LUIS/IGNACIO (~45 min)
├── Impacto IA en sociedad (en positivo)
├── Productividad PERSONAL
│   └── Ejemplos básicos: mails, informes, consultas
├── Productividad ORGANIZATIVA
│   └── Demo PrestaShop (futurista pero real)
│   └── Demo sistema operativo Missio (propuesta desde grabación)

PARTE 2 - CARLES (~10-15 min)
├── "Esto ya es realidad en DISMACE"
├── Ejemplo Black Friday con ChatGPT
├── Ejemplo mail a proveedor (1h → 10min)
└── Call to action: formación + empezar a usar ChatGPT
```

### Objetivo de Carles
1. Que pidan formación de IA
2. Que empiecen a usar ChatGPT
3. Abrir puertas: los 3 socios pueden llevar a otras empresas

### Mensaje Central
> "Liberar tareas repetitivas para que os centréis en cuidar al cliente"
> "No es echar a nadie, es hacer trabajos de mayor valor"

---

## Demo PrestaShop - Contexto Técnico

### Situación Actual de DISMACE
- **Tienen PrestaShop** instalado (Carles no lo sabía seguro)
- Pero **NO lo usan para ventas** - solo catálogo PDF
- No tienen portal B2B online
- Consultas de stock/precio = llamar al almacén

### Opciones de Demo

#### Opción A: Tienda Demo Local (Recomendada)
```bash
# Docker con PrestaShop demo
docker compose up -d
# Incluye productos de moda (hay que cambiar a cerrajería)
# Control total, no dependemos de ellos
```

**Tiempo setup**: 30-45 min
**Riesgo**: Bajo

#### Opción B: API Key Real de DISMACE
- Pedirles acceso solo lectura
- Demo con SUS productos reales
- Máximo impacto pero requiere su colaboración previa

#### Opción C: Híbrida
- Preparar tienda demo como backup
- Intentar con su tienda real si dan acceso

### Herramientas MCP PrestaShop

| Tool | Qué hace | Demo Impact |
|------|----------|-------------|
| `get_products` | Buscar productos | "Busca todos los M&C" |
| `get_orders` | Ver pedidos | "¿Qué vendisteis ayer?" |
| `get_customers` | Info clientes | "¿Clientes que no compran hace 3 meses?" |
| `update_product_stock` | Cambiar stock | "Pon stock de X a 50" |
| `update_product_price` | Cambiar precio | "Sube precio 5%" |
| `get_shop_info` | Estadísticas | "Resumen de la tienda" |

### Secuencia Demo (5-8 min)

1. **Conexión**: "Vamos a conectar con una tienda PrestaShop..."
2. **Consulta básica**: "¿Cuántos productos hay?"
3. **Búsqueda**: "Dame todos los cilindros M&C"
4. **Stock**: "¿Cuánto stock del producto X?"
5. **Pedidos**: "¿Pedidos de esta semana?"
6. **Acción**: "Actualiza el precio a 45€"
7. **Visión**: "Imaginad chatbot que identifica cerraduras por foto..."

### Caso Uso que les Explotará la Cabeza
> "Un cerrajero te manda foto de cerradura rota por WhatsApp. La IA identifica modelo, te dice stock, precio y productos compatibles. En segundos."

---

## Demo Sistema Operativo Missio

### Qué Mostrar
1. Generar propuesta desde grabación de reunión
2. Enviar mail con branding Missio
3. Todo en < 2 minutos
4. "Lo hace mejor que yo en 10 horas"

### Conexión con su Realidad
- Ellos hacen consultas de stock por teléfono
- Con IA: audio → respuesta inmediata de stock/precio
- "Este cliente qué pidió la última vez"
- "Cuántos clientes compraron ayer"

---

## Logística

- **Fecha**: 11 diciembre 2025
- **Hora**: 13:30h (llegar ~13:00)
- **Lugar**: Carrer de Caracas, 2 bis, 08030 Barcelona
- **Duración**: ~1 hora
- **Setup**: Sala con proyector disponible
- **Llegada**: Esperar con café mientras terminan reunión previa

---

## Próximos Pasos Pre-Charla

- [ ] Montar PrestaShop demo con Docker
- [ ] Añadir productos de cerrajería (cilindros M&C, TEDEE, etc.)
- [ ] Instalar MCP PrestaShop y configurar
- [ ] Preparar slides: Impacto IA → Productividad Personal → Organizativa
- [ ] Ensayar demos (sistema operativo + PrestaShop)
- [ ] Opcional: Pedir API key solo lectura a DISMACE

---

## Notas Adicionales

### Lo que NO tienen y necesitan
- Códigos de barras en almacén
- Portal B2B online
- Catálogo actualizado (el PDF está desactualizado)
- Formación IA para empleados

### Oportunidad de Negocio
Carles ve claro que necesitan:
1. Formación IA para el equipo (él puede hacerla)
2. Portal B2B (proyecto 1-1.5 años)
3. Sistema operativo inteligente (futuro)

Los 3 socios (Carles, Pepe, Alberto) pueden abrir puertas a otras empresas.
