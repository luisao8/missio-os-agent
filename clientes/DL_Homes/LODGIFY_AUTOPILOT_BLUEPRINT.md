# LODGIFY API: BLUEPRINT COMPLETO PARA PILOTO AUTOMÁTICO
## DL Homes | Deep Dive & Arquitectura de Automatización Total

**Fecha**: 14 de noviembre de 2025
**Investigador**: Luis Alarcón
**Objetivo**: Diseñar sistema de automatización completa donde DL Homes opere en piloto automático

---

## ÍNDICE

1. [API de Lodgify: Anatomía Completa](#1-api-de-lodgify-anatomía-completa)
2. [Webhooks: Sistema Nervioso del Autopilot](#2-webhooks-sistema-nervioso-del-autopilot)
3. [Ecosistema de Integraciones Nativas](#3-ecosistema-de-integraciones-nativas)
4. [Arquitectura de Autopilot: Flows Completos](#4-arquitectura-de-autopilot-flows-completos)
5. [Gaps de la API y Workarounds](#5-gaps-de-la-api-y-workarounds)
6. [Blueprint Técnico: Implementación](#6-blueprint-técnico-implementación)
7. [ROI y Modelo de Negocio Refinado](#7-roi-y-modelo-de-negocio-refinado)

---

## 1. API DE LODGIFY: ANATOMÍA COMPLETA

### 1.1 Estructura Base

**URL base**: `https://api.lodgify.com`
**Versiones**: v1 y v2 (coexisten, v2 más moderno)
**Formato**: JSON exclusivamente
**Autenticación**: Header `X-ApiKey: {tu_api_key}`

### 1.2 Endpoints Completos por Categoría

#### 🏠 **PROPERTIES** (Propiedades)

| Endpoint | Método | Función | Uso para DL Homes |
|----------|--------|---------|-------------------|
| `/v1/properties` | GET | Lista todas las propiedades (paginado) | Dashboard central: vista de todos los pisos |
| `/v2/properties/{id}` | GET | Detalles de propiedad específica | Info contextual para IA (características, amenities) |
| `/v1/properties/{id}/rooms` | GET | Lista habitaciones por propiedad | Gestión de espacios internos (si aplica) |
| `/v1/properties/{id}/payments` | GET | Métodos de pago disponibles | Configuración de checkout |
| `/v1/properties/deleted` | GET | Propiedades eliminadas | Auditoría y limpieza de datos |

**Campos clave en respuesta**:
```json
{
  "id": 10000,
  "name": "Piso 3B Carabanchel",
  "description": "Apartamento luminoso 2 habitaciones...",
  "address": {
    "street": "Calle General Ricardos 142",
    "city": "Madrid",
    "zipcode": "28019"
  },
  "property_image_url": "https://...",
  "amenities": ["WiFi", "Calefacción", "Cocina equipada"],
  "max_guests": 4,
  "bedrooms": 2,
  "bathrooms": 1,
  "size_unit": "m²",
  "size": 65
}
```

#### 📅 **BOOKINGS / RESERVATIONS** (Reservas)

| Endpoint | Método | Función | Uso para DL Homes |
|----------|--------|---------|-------------------|
| `/v1/reservation/booking` | GET | Lista reservas (filtros: fecha, estado) | Dashboard de ocupación |
| `/v1/reservation/booking/{id}` | GET | Detalles completos de reserva | Contexto para IA al responder mensajes |
| `/v1/reservation/booking` | POST | Crear reserva programáticamente | Reservas manuales o desde web propia |
| `/v1/reservation/booking/{id}` | DELETE | Cancelar reserva | Gestión de cancelaciones |
| `/v2/reservations/bookings/{id}/quote/paymentLink` | GET | Link de pago de reserva | Envío automático a huéspedes |

**Campos clave en respuesta**:
```json
{
  "id": 123456,
  "property_id": 10000,
  "property_name": "Piso 3B Carabanchel",
  "date_arrival": "2025-11-20T15:00:00",
  "date_departure": "2025-12-15T11:00:00",
  "nights": 25,
  "status": "Booked", // Opciones: Open, Booked, Tentative, Declined
  "source": "AirbnbIntegration", // O: BookingIntegration, WebsiteDirect
  "guest": {
    "name": "María González",
    "email": "[email protected]",
    "phone_number": "+34666777888",
    "country": "ES"
  },
  "current_order": {
    "id": 12343,
    "total": 1250.00,
    "currency_code": "EUR",
    "payment_status": "Pending" // O: Paid, PartiallyPaid
  },
  "room_types": [{
    "id": 999999,
    "people": 2,
    "name": "Apartamento completo"
  }],
  "notes": "Llego tarde, sobre las 22h",
  "language": "es"
}
```

**Estados de reserva**:
- `Open`: Consulta, sin confirmar
- `Booked`: Confirmada y pagada
- `Tentative`: Pendiente de confirmación
- `Declined`: Rechazada

#### 💰 **RATES** (Tarifas)

| Endpoint | Método | Función | Uso para DL Homes |
|----------|--------|---------|-------------------|
| `/v2/rates/calendar` | GET | Calendario de tarifas diarias | Consultar precios actuales |
| `/v2/rates/settings` | GET | Configuración de tarifas | Reglas de pricing |
| `/v1/rates` | POST | Crear/actualizar tarifas | **Automatización pricing dinámico** |
| `/v1/reservation/quote` | POST | Generar cotización | Presupuestos automáticos |

**Payload para actualizar tarifas**:
```json
{
  "property_id": 10000,
  "room_type_id": 12345,
  "rates": [
    {
      "date": "2025-12-24",
      "price": 95.00,
      "min_stay": 3
    },
    {
      "date": "2025-12-25",
      "price": 120.00,
      "min_stay": 3
    }
  ]
}
```

**Uso para DL Homes**: Sistema de pricing dinámico actualiza precios automáticamente basándose en:
- Eventos Madrid (San Isidro, WiZink Center)
- Ocupación hotelera zona
- Competencia (scraping)
- Estacionalidad

#### 🔔 **WEBHOOKS** (Eventos en tiempo real)

| Endpoint | Método | Función |
|----------|--------|---------|
| `/v1/webhooks/subscribe` | POST | Suscribirse a evento |
| `/v1/webhooks/list` | GET | Listar suscripciones activas |
| `/v1/webhooks/unsubscribe` | DELETE | Eliminar suscripción |

**Eventos disponibles** (críticos para autopilot):

| Evento | Trigger | Uso para DL Homes |
|--------|---------|-------------------|
| `booking_new` | Nueva reserva | Alertas WhatsApp, preparar piso, enviar bienvenida |
| `booking_new_status_booked` | Nueva reserva confirmada | Generar factura automática, actualizar dashboard |
| `booking_status_booked` | Cambio a estado "Booked" | Confirmar limpieza, enviar código cerradura |
| `booking_status_open` | Cambio a "Open" (consulta) | Bot IA responde con info y presupuesto |
| `booking_status_declined` | Reserva rechazada | Liberar disponibilidad, notificar Toni |
| `booking_status_tentative` | Pendiente confirmación | Seguimiento automático después de 24h |
| `booking_change` | Reserva actualizada | Actualizar limpieza, códigos, factura |
| `availability_change` | Disponibilidad modificada | Sincronizar canales, actualizar dashboard |
| **`guest_message_received`** ⭐ | **Mensaje de huésped** | **TRIGGER BOT IA** - respuesta automática |

#### 📊 **ANALYTICS & REPORTS** (No directamente vía API pública)

**Limitación**: Lodgify NO expone endpoints públicos para analytics históricos.

**Workaround**:
1. **Polling periódico de reservas**: GET `/v1/reservation/booking` con filtros de fecha
2. **Almacenar en base de datos propia** (PostgreSQL)
3. **Calcular KPIs custom**:
   - Ocupación %
   - RevPAR (Revenue Per Available Room)
   - ADR (Average Daily Rate)
   - Ingresos por piso/edificio
4. **Dashboard custom con Metabase/Streamlit**

#### 🚫 **LO QUE NO TIENE LA API** (Gaps importantes)

| Funcionalidad | Estado | Workaround |
|---------------|--------|------------|
| **Enviar mensajes a huéspedes** | ❌ No hay endpoint público `POST /messages` | Usar integraciones de Lodgify con canales (Airbnb/Booking API directa) o Zapier |
| **Tareas de mantenimiento** | ❌ No gestionable vía API | Integración con Turno/Breezeway vía sus APIs |
| **Owner statements (facturación propietarios)** | ❌ Solo UI | Generar con datos de reservas propios |
| **Precios basados en duración de estancia** | ❌ Solo v1, limitado | Actualización manual o v2 cuando esté disponible |
| **Acceso a threads completos de mensajes** | ❌ Solo webhook cuando llega mensaje nuevo | Almacenar mensajes entrantes en DB propia, responder vía Airbnb/Booking API |

---

## 2. WEBHOOKS: SISTEMA NERVIOSO DEL AUTOPILOT

### 2.1 Configuración de Webhooks

**Suscripción a evento**:
```bash
POST https://api.lodgify.com/v1/webhooks/subscribe
Headers:
  X-ApiKey: {tu_api_key}
  Content-Type: application/json

Body:
{
  "event": "guest_message_received",
  "target_url": "https://dlhomes-ai.tuservidor.com/webhook/lodgify/messages"
}
```

**Respuesta**:
```json
{
  "id": "webhook_abc123",
  "event": "guest_message_received",
  "target_url": "https://dlhomes-ai.tuservidor.com/webhook/lodgify/messages",
  "created_at": "2025-11-14T10:30:00Z",
  "is_active": true
}
```

### 2.2 Estructura de Payloads

#### **Payload: `booking_new` / `booking_change`**

```json
{
  "action": "booking_change",
  "booking": {
    "type": "Booking",
    "id": 123456,
    "date_arrival": "2025-11-20T15:00:00",
    "date_departure": "2025-12-15T11:00:00",
    "date_created": "2025-11-14T19:48:14+00:00",
    "property_id": 10000,
    "property_name": "Piso 3B Carabanchel",
    "property_image_url": "https://...",
    "status": "Booked",
    "room_types": [{ "id": 999999, "people": 2 }],
    "currency_code": "EUR",
    "source": "AirbnbIntegration",
    "nights": 25,
    "notes": "Llego tarde, 22h aprox"
  },
  "guest": {
    "uid": "AJgBFoLdfe533443JrDha0E2kGg",
    "name": "María González",
    "email": "[email protected]",
    "phone_number": "+34666777888",
    "country": "ES"
  },
  "current_order": {
    "id": 12343,
    "property_id": 10000,
    "currency_code": "EUR",
    "total": 1250.00
  }
}
```

#### **Payload: `guest_message_received`** ⭐

```json
{
  "action": "guest_message_received",
  "thread_id": "thread_xyz789",
  "booking_id": 123456, // Puede ser null si es enquiry
  "property_id": 10000,
  "guest": {
    "name": "María González",
    "email": "[email protected]"
  },
  "message": {
    "id": "msg_abc123",
    "text": "Hola, ¿el piso tiene calefacción? Llego con un bebé y me preocupa el frío.",
    "timestamp": "2025-11-14T20:15:00Z",
    "language": "es"
  },
  "source": "AirbnbIntegration"
}
```

### 2.3 Handling de Webhooks

**Servidor receptor (Node.js/Express)**:
```javascript
app.post('/webhook/lodgify/messages', async (req, res) => {
  const payload = req.body;

  // 1. RESPONDER 200 OK inmediatamente (Lodgify espera respuesta rápida)
  res.status(200).send('OK');

  // 2. PROCESAR de forma asíncrona
  processMessageWebhook(payload);
});

async function processMessageWebhook(payload) {
  const { booking_id, property_id, guest, message } = payload;

  // 3. OBTENER CONTEXTO de reserva
  const booking = await lodgifyAPI.getBooking(booking_id);
  const property = await lodgifyAPI.getProperty(property_id);

  // 4. PREPARAR CONTEXTO PARA IA
  const context = {
    guest_name: guest.name,
    guest_language: message.language,
    property_name: property.name,
    property_amenities: property.amenities,
    booking_dates: `${booking.date_arrival} - ${booking.date_departure}`,
    booking_nights: booking.nights,
    message_text: message.text
  };

  // 5. LLAMAR IA (GPT-5 + RAG)
  const aiResponse = await generateAIResponse(context);

  // 6. ANALIZAR SI REQUIERE INTERVENCIÓN HUMANA
  const needsHumanReview = await analyzeUrgency(message.text, aiResponse);

  if (needsHumanReview) {
    // 7a. ALERTAR A TONI por WhatsApp
    await sendWhatsAppAlert(toniPhone, {
      property: property.name,
      guest: guest.name,
      message: message.text,
      reason: "Cliente exigente detectado / Problema urgente"
    });
  } else {
    // 7b. ENVIAR RESPUESTA AUTOMÁTICA (vía Airbnb API)
    await sendGuestMessage(booking_id, aiResponse.text);

    // 8. REGISTRAR EN BASE DE DATOS
    await db.messages.insert({
      booking_id,
      guest_message: message.text,
      ai_response: aiResponse.text,
      timestamp: new Date(),
      auto_sent: true
    });
  }
}
```

### 2.4 Rate Limiting & Retry Logic

**Problema**: Lodgify espera respuesta rápida (< 5 segundos). Si tu servidor tarda más, Lodgify reintentará.

**Solución**:
1. **Responder 200 OK inmediatamente**
2. **Queue asíncrona** (Redis/Bull) para procesar
3. **Idempotencia**: Verificar `message.id` para evitar duplicados

```javascript
const processedMessages = new Set();

app.post('/webhook/lodgify/messages', async (req, res) => {
  const messageId = req.body.message.id;

  if (processedMessages.has(messageId)) {
    return res.status(200).send('Already processed');
  }

  processedMessages.add(messageId);
  res.status(200).send('OK');

  // Agregar a queue
  await messageQueue.add('process', req.body);
});
```

---

## 3. ECOSISTEMA DE INTEGRACIONES NATIVAS

### 3.1 Integraciones Críticas para DL Homes

#### 🔐 **SMART LOCKS** (Cerraduras Inteligentes)

**Proveedores compatibles con Lodgify**:
- Nuki ⭐ (recomendado)
- igloohome
- August
- Yale
- Schlage
- TTLock
- RemoteLock

**Cómo funciona**:
1. Conectar cuenta Nuki con Lodgify (API automática)
2. Lodgify genera códigos temporales automáticamente por reserva
3. Código enviado a huésped vía placeholder `{DOORINSTRUCTIONS}` en mensajes automáticos
4. Código válido solo durante fechas de reserva

**Setup para DL Homes**:
```
1. Instalar cerraduras Nuki en 14 pisos Carabanchel
2. Crear cuenta Nuki Pro (€15/mes/propiedad, incluye API)
3. Conectar con Lodgify: Settings → Integrations → Smart Locks
4. Configurar mensajes automáticos:
   - 24h antes check-in: Enviar código + instrucciones acceso
   - Día check-out: Recordar check-out y agradecer
```

**Coste**:
- Cerradura Nuki: ~€250/unidad × 14 pisos = €3,500 (one-time)
- Suscripción Nuki Pro: €15/mes × 14 = €210/mes

**ROI**:
- Elimina gestión manual de llaves
- No más cambios de bombín (ya 2 incidentes)
- Acceso limpieza automatizado
- Mejor experiencia huésped

#### 🧹 **CLEANING MANAGEMENT** (Gestión de Limpieza)

**Proveedor recomendado**: **Turno** (antes TurnoverBnB)

**Cómo funciona**:
1. Lodgify envía reservas a Turno automáticamente (API bidireccional)
2. Turno crea tareas de limpieza:
   - **Media estancia** (>31 días): Limpieza semanal obligatoria
   - **Corta estancia** (futuro): Solo post-checkout
3. Turno asigna limpieza a proveedor (Batería en caso DL Homes)
4. Proveedor recibe:
   - Dirección exacta
   - Código de cerradura (vía integración Nuki)
   - Checklist de tareas
5. Proveedor confirma finalización con fotos
6. Lodgify marca piso como "Listo para check-in"

**Setup para DL Homes**:
```
1. Crear cuenta Turno (gratis para usuarios Lodgify Ultimate)
2. Conectar Lodgify: Settings → Integrations → Turno
3. Configurar reglas automáticas:
   - Reserva >31 días → Limpieza cada 7 días
   - Reserva <31 días → Solo post-checkout
4. Añadir Batería como proveedor en Turno
5. Batería recibe tareas vía app Turno
```

**Coste**:
- Turno Premium: **Gratis** con plan Lodgify Ultimate
- Batería cobra por servicio (precio actual + comisión)

**ROI**:
- Elimina coordinación manual
- Despedir empleada paraguaya actual
- Escalable a 200 pisos sin contratar coordinador

#### 💸 **PRICING DINÁMICO**

**Opciones**:

| Herramienta | Precio | Pros | Contras |
|-------------|--------|------|---------|
| **Lodgify Dynamic Pricing** (in-house) | 0.8% por reserva | Integrado, fácil, 40+ atributos | No eventos locales custom |
| **PriceLabs** | $9.99/mes por piso | Sofisticado, ML avanzado | Caro con 14+ pisos ($140/mes) |
| **Beyond Pricing** | Similar a PriceLabs | Buena reputación | Caro |
| **House** (mencionado por Toni) | No encontrado públicamente | API custom (según Toni) | Desconocido |
| **Sistema custom** | Desarrollo propio | Total control, eventos Madrid | Requiere desarrollo |

**Recomendación para DL Homes**:

**Fase 1** (inmediata): Usar **Lodgify Dynamic Pricing**
- 0.8% sobre €300k/año = €2,400/año
- Sin setup, automático
- Esperado +20% ingresos = +€60k/año
- **ROI**: €60k - €2.4k = €57.6k/año adicionales

**Fase 2** (mes 3-6): Construir **sistema custom** con eventos Madrid
- Scraping de eventos: WiZink Center, IFEMA, San Isidro
- Ajuste de precios 7-30 días antes del evento
- API de House (si existe) o competencia directa
- Esperado +10% adicional sobre base ya mejorada = +€36k/año más
- **ROI total**: +€90k/año vs €300k base = **+30% ingresos**

**Implementación pricing custom**:
```python
# Pseudocódigo sistema pricing custom
import lodgify_api
import events_scraper
import competitor_scraper

def update_dynamic_pricing():
    # 1. Obtener eventos próximos Madrid
    events = events_scraper.get_upcoming_events(
        venues=["WiZink Center", "IFEMA", "Santiago Bernabéu"],
        days_ahead=60
    )

    # 2. Para cada piso de DL Homes
    for property in lodgify_api.get_properties():
        # 3. Calcular distancia al evento
        distance_km = calculate_distance(property.address, event.venue)

        # 4. Ajustar precio según proximidad
        if distance_km < 5:
            multiplier = 1.35  # +35%
        elif distance_km < 10:
            multiplier = 1.20  # +20%
        else:
            multiplier = 1.10  # +10%

        # 5. Competencia: obtener precios similares
        competitor_avg = competitor_scraper.get_avg_price(
            location=property.address,
            dates=event.date,
            capacity=property.max_guests
        )

        # 6. Calcular precio final
        base_price = lodgify_api.get_current_rate(property.id, event.date)
        suggested_price = min(
            base_price * multiplier,
            competitor_avg * 0.95  # 5% por debajo de competencia
        )

        # 7. Actualizar en Lodgify
        lodgify_api.update_rate(
            property_id=property.id,
            date=event.date,
            price=suggested_price,
            min_stay=2 if event.is_weekend else 1
        )
```

#### 💼 **ACCOUNTING** (Contabilidad)

**Integración**: Lodgify → Zapier → Xero/QuickBooks

**Flujo automático**:
```
[Nueva reserva Booked en Lodgify]
        ↓ (Zapier trigger)
[Extrae datos: huésped, importe, fechas, IVA]
        ↓ (Zapier action)
[Crea factura en Xero con IVA 21%]
        ↓
[Envía factura PDF por email a huésped]
        ↓
[Copia factura a Google Drive → carpeta "Facturas 2025"]
        ↓
[Notifica gestor por email]
```

**Setup**:
1. Conectar Lodgify con Zapier (API key)
2. Crear Zap:
   - **Trigger**: Lodgify → "New Booking" con status "Booked"
   - **Action 1**: Xero → "Create Invoice"
     - Customer: `{{guest_name}}`
     - Amount: `{{order_total}}`
     - Tax Rate: 21% (IVA media estancia)
     - Description: "Alquiler temporal {{property_name}} del {{date_arrival}} al {{date_departure}}"
   - **Action 2**: Email by Zapier → Send email con PDF adjunto
   - **Action 3**: Google Drive → Upload file
3. Activar Zap

**Coste**:
- Zapier Professional: $20/mes (750 tareas/mes, suficiente)
- Xero: ~€30/mes

**ROI**:
- Elimina 5h/semana del gestor actual = 260h/año
- Gestor puede reducir fee mensual
- No más "dar el coñazo"

#### 📊 **NOISE MONITORING** (Monitoreo de Ruido)

**Proveedor recomendado**: **Minut**

**Cómo funciona**:
1. Instalar sensor Minut en cada piso (sala principal)
2. Conectar Minut con Lodgify (API automática)
3. Minut importa reservas automáticamente
4. Si ruido excede umbral (configurable):
   - **Acción 1**: Sensor parpadea y suena (alerta in-situ)
   - **Acción 2**: SMS automático al huésped: "Por favor, reduzcan el ruido para no molestar a los vecinos"
   - **Acción 3**: Si persiste, alerta a Toni por WhatsApp
5. Dashboard con histórico de incidentes

**Setup**:
```
1. Comprar sensores Minut: €149/unidad × 14 = €2,086
2. Suscripción Pro: €15/mes × 14 = €210/mes
3. Conectar con Lodgify: Settings → Integrations → Minut
4. Configurar umbrales por piso (depende de ubicación)
5. Configurar mensajes automáticos en español/inglés
```

**ROI**:
- Evita quejas de vecinos (crítico en Carabanchel/Vallecas)
- Previene multas por ruido nocturno
- Reduce intervenciones de Toni (automatiza primera alerta)
- Mejor reputación = más reservas

---

## 4. ARQUITECTURA DE AUTOPILOT: FLOWS COMPLETOS

### 4.1 FLOW 1: Nueva Reserva Confirmada → Full Automation

```
╔════════════════════════════════════════════════════════════╗
║         EVENTO: booking_new_status_booked                  ║
║  (Nueva reserva confirmada en Airbnb/Booking/Website)      ║
╚════════════════════════════════════════════════════════════╝
                        ↓
┌────────────────────────────────────────────────────────────┐
│ WEBHOOK recibido en servidor Luis                          │
│ Payload: booking_id, property_id, guest, dates, amount     │
└────────────────────────────────────────────────────────────┘
                        ↓
            ┌───────────┴───────────┐
            ↓                       ↓
┌─────────────────────┐   ┌─────────────────────┐
│ PARALELO BRANCH 1   │   │ PARALELO BRANCH 2   │
│ Facturación         │   │ Operaciones         │
└─────────────────────┘   └─────────────────────┘
            ↓                       ↓
    [Zapier → Xero]         [API Turno]
    - Crear factura         - Crear tarea limpieza
    - IVA 21%               - Fecha: check-out + 2h
    - Enviar a huésped      - Asignar: Batería
    - Copiar Drive          - Código cerradura incluido
            ↓                       ↓
    [Factura enviada]       [API Nuki/Smart Lock]
                            - Generar código temporal
                            - Válido: check-in → check-out+1h
                                    ↓
                            [API Lodgify → Send Message]
                            - Template: Bienvenida
                            - Incluye: {DOORINSTRUCTIONS}
                            - Incluye: Plano del edificio (PDF)
                            - Incluye: Instrucciones calefacción
                                    ↓
┌────────────────────────────────────────────────────────────┐
│ PARALELO BRANCH 3: Dashboard & Alertas                     │
└────────────────────────────────────────────────────────────┘
            ↓
    [Actualizar PostgreSQL]
    - Tabla: bookings
    - Recalcular: ocupación %, ingresos proyectados
            ↓
    [Dashboard Metabase se actualiza automáticamente]
    - KPI Carlos: ocupación subió 78% → 82%
            ↓
    [¿Reserva tiene características inusuales?]
            ↓
        ¿Check-in después de 23h?
        ¿Huésped país muy lejano sin historial?
        ¿Duración muy corta (<3 días)?
                ↓ SÍ
    [WhatsApp Alert a Toni]
    🟡 Nueva reserva con alerta:
    - Piso: 3B Carabanchel
    - Huésped: John Smith (USA)
    - Check-in: 01:30 AM (tarde!)
    - Notas: "Arriving late flight"
                ↓ NO
            [Todo OK, sin alertas]
```

### 4.2 FLOW 2: Mensaje de Huésped → IA + Detección Inteligente

```
╔════════════════════════════════════════════════════════════╗
║         EVENTO: guest_message_received                     ║
║  "Hola, el toallero del baño está roto y gotea agua"       ║
╚════════════════════════════════════════════════════════════╝
                        ↓
┌────────────────────────────────────────────────────────────┐
│ WEBHOOK → Servidor Luis                                    │
│ Payload: booking_id, message.text, guest, property         │
└────────────────────────────────────────────────────────────┘
                        ↓
┌────────────────────────────────────────────────────────────┐
│ 1. ENRIQUECER CONTEXTO                                     │
│    API Lodgify: GET booking details + property details     │
└────────────────────────────────────────────────────────────┘
                        ↓
┌────────────────────────────────────────────────────────────┐
│ 2. ANÁLISIS NLP (spaCy + GPT-4)                            │
│    Detectar:                                               │
│    - Tipo: "mantenimiento"                                 │
│    - Entidad: "toallero baño"                              │
│    - Urgencia: ALTA (gotea = puede causar daño)           │
│    - Sentimiento: neutral (no enfadado, solo reporta)      │
└────────────────────────────────────────────────────────────┘
                        ↓
            ┌───────────┴───────────┐
            ↓                       ↓
┌─────────────────────┐   ┌─────────────────────┐
│ URGENCIA = ALTA     │   │ URGENCIA = BAJA/MEDIA│
│ (Requiere acción)   │   │ (Solo respuesta IA)  │
└─────────────────────┘   └─────────────────────┘
            ↓                       ↓
    [PARALELO BRANCHES]     [GPT-5 + RAG]
            ↓               - Context: booking, property, planos
    [Branch 1: Avisar]      - Respuesta: "Sí tenemos calefacción..."
    WhatsApp a Toni         - Tono: Luis profesional pero cálido
    🔴 URGENTE:                     ↓
    Piso 3B - Toallero roto  [Enviar respuesta vía Airbnb API]
    Huésped: María              ↓
    Acción: Contactar técnico  [Registrar en DB: auto_sent=true]
            ↓
    [Branch 2: Técnico]
    Email automático a técnico:
    "Reparación urgente en [dirección]"
    - Problema: toallero roto + goteo
    - Código acceso: 5678#
    - Contacto huésped: +34666...
    - SLA: máximo 4 horas
            ↓
    [Branch 3: Base de datos]
    Registrar incidente:
    - property_id: 10000
    - issue_type: "plumbing"
    - reported_date: now()
    - resolved_date: null
    - cost: null (pendiente)
            ↓
    [Branch 4: Respuesta huésped]
    IA genera respuesta empática:
    "Hola María, gracias por avisar.
    Hemos contactado al técnico y
    estará allí en máximo 4 horas.
    Código de acceso enviado al
    técnico. Te avisamos cuando
    esté resuelto. Disculpa las
    molestias."
            ↓
    [Enviar vía Airbnb API]
```

### 4.3 FLOW 3: Pricing Dinámico con Eventos

```
╔════════════════════════════════════════════════════════════╗
║  CRON JOB DIARIO: 03:00 AM                                 ║
║  Actualizar precios basados en eventos próximos            ║
╚════════════════════════════════════════════════════════════╝
                        ↓
┌────────────────────────────────────────────────────────────┐
│ 1. SCRAPER DE EVENTOS                                      │
│    - WiZink Center API/scraping                            │
│    - IFEMA calendario público                              │
│    - Bernabéu (partidos importantes)                       │
│    - San Isidro (15 mayo, fijo)                            │
│    Range: próximos 90 días                                 │
└────────────────────────────────────────────────────────────┘
                        ↓
        [Eventos encontrados: 12]
        Ejemplo: Concierto Coldplay 20 dic
                        ↓
┌────────────────────────────────────────────────────────────┐
│ 2. PARA CADA PISO DE DL HOMES                              │
└────────────────────────────────────────────────────────────┘
            ↓
    [GET property details from Lodgify]
    - Dirección: Carabanchel
    - Capacidad: 4 personas
            ↓
    [Calcular distancia al evento]
    - Distancia WiZink → Carabanchel: 8 km
    - Multiplier: 1.20 (+20%)
            ↓
┌────────────────────────────────────────────────────────────┐
│ 3. SCRAPING COMPETENCIA                                    │
│    Airbnb: pisos similares en Carabanchel                  │
│    Filtros: 4 personas, fecha evento, <10km al WiZink      │
│    Precio promedio competencia: €85/noche                  │
└────────────────────────────────────────────────────────────┘
                        ↓
┌────────────────────────────────────────────────────────────┐
│ 4. CALCULAR PRECIO ÓPTIMO                                  │
│    Base actual: €70/noche                                  │
│    Con evento: €70 × 1.20 = €84                            │
│    Competencia: €85                                        │
│    Estrategia: €84 (justo por debajo)                      │
│    Min stay: 2 noches (weekend)                            │
└────────────────────────────────────────────────────────────┘
                        ↓
    [API Lodgify: POST /v1/rates]
    {
      "property_id": 10000,
      "rates": [
        {"date": "2025-12-19", "price": 84, "min_stay": 2},
        {"date": "2025-12-20", "price": 84, "min_stay": 2},
        {"date": "2025-12-21", "price": 84, "min_stay": 2}
      ]
    }
                        ↓
    [Lodgify actualiza precios en todos los canales]
    - Airbnb: €84/noche
    - Booking: €84/noche
    - Website: €84/noche
                        ↓
┌────────────────────────────────────────────────────────────┐
│ 5. LOG & NOTIFICATION                                      │
│    - Guardar cambio en DB: "Evento Coldplay, +20%"         │
│    - Email semanal a Toni: resumen de ajustes              │
│    - Dashboard Carlos: "Ingresos proyectados +15%"         │
└────────────────────────────────────────────────────────────┘
```

### 4.4 FLOW 4: Dashboard Nocturno Carlos

```
╔════════════════════════════════════════════════════════════╗
║  CRON JOB DIARIO: 23:00 PM                                 ║
║  Análisis inteligente del día + resumen para mañana        ║
╚════════════════════════════════════════════════════════════╝
                        ↓
┌────────────────────────────────────────────────────────────┐
│ 1. RECOLECTAR DATOS DEL DÍA                                │
│    Fuente: PostgreSQL (synced de Lodgify)                  │
└────────────────────────────────────────────────────────────┘
                        ↓
    [Query 1: Eventos del día]
    - Check-ins: 2 (pisos 3B, 7A)
    - Check-outs: 1 (piso 5C)
    - Mensajes recibidos: 8
    - Mensajes auto-respondidos: 7 (87.5%)
    - Mensajes que requirieron Toni: 1
    - Incidencias: 1 (toallero roto 3B, resuelto)
    - Limpiezas completadas: 3
            ↓
    [Query 2: KPIs del día]
    - Ocupación hoy: 78% (11/14 pisos)
    - Ingresos hoy: €420 (2 check-ins pagados)
    - Ingresos mes hasta ahora: €12,340
    - Proyección mes completo: €25,800
            ↓
    [Query 3: Situaciones inusuales]
    - Check-in 7A a las 01:15 AM (tarde)
    - Huésped 5C dejó review 4★ (< 5, revisar)
    - Limpieza 9B retrasada 2h (pero completada)
            ↓
┌────────────────────────────────────────────────────────────┐
│ 2. ANÁLISIS INTELIGENTE (GPT-4)                            │
│    Prompt: "Analiza estos eventos y detecta patterns,      │
│    problemas recurrentes, oportunidades"                   │
└────────────────────────────────────────────────────────────┘
                        ↓
    [IA detecta]:
    - Piso 3B: 2 incidencias en 30 días (toallero + wifi)
      Sugerencia: Revisión preventiva completa
    - Limpieza 9B siempre retrasa (3 de últimas 5)
      Sugerencia: Cambiar proveedor o ajustar horario
    - Review 4★: huésped menciona "ruido de vecinos"
      Sugerencia: Instalar Minut sensor (si no existe)
            ↓
┌────────────────────────────────────────────────────────────┐
│ 3. GENERAR RESUMEN PERSONALIZADO                           │
│    - Para Toni: WhatsApp 08:00 AM                          │
│    - Para Carlos: Dashboard + Email                        │
└────────────────────────────────────────────────────────────┘
                        ↓
            ┌───────────┴───────────┐
            ↓                       ↓
┌─────────────────────┐   ┌─────────────────────┐
│ RESUMEN TONI        │   │ RESUMEN CARLOS      │
│ (WhatsApp 8 AM)     │   │ (Email + Dashboard) │
└─────────────────────┘   └─────────────────────┘
            ↓                       ↓
🏢 DL HOMES - 14 Nov         📊 DL HOMES ANALYTICS
                             ═══════════════════════
✅ TODO OK (12 pisos)         KPIs del día:
                             • Ocupación: 78% ↑2%
🟡 ATENCIÓN (1)               • Ingresos: €420
• Limpieza 9B retrasó 2h      • RevPAR: €32.50 ↑€1.20
  (completada ok)
                             Mes en curso:
🔴 ACCIÓN REQUERIDA (2)       • Ingresos: €12,340
• Review 4★ piso 5C           • Proyección: €25,800
  Motivo: "ruido vecinos"     • vs Mes anterior: +12%
  → Revisar con huésped
                             Alertas:
• Piso 3B: 2 incidencias      🟡 Piso 3B: múltiples
  en 30 días                     incidencias
  → Mantenimiento               🟢 Pricing optimizado
     preventivo                    automáticamente
                                🟢 87.5% mensajes
Hoy:                               auto-gestionados
• 2 check-ins (3B, 7A)
• 1 check-out (5C)           📈 Proyección 2026:
• Ocupación: 78%              Con 34 pisos (Vallecas):
                              Ingresos anuales: €680k
Mañana:                       ROI: +127% vs 2025
• 1 check-in (2A, 15:00)
• 0 check-outs               [Ver dashboard completo]
• Limpiezas: 2 programadas    https://dashboard.dlhomes.ai
```

---

## 5. GAPS DE LA API Y WORKAROUNDS

### 5.1 Gap #1: Enviar Mensajes Directamente a Huéspedes

**Problema**: Lodgify NO tiene endpoint `POST /messages` público.

**Impacto**: Bot IA puede recibir mensajes (webhook) pero no puede responder directamente vía Lodgify API.

**Workarounds**:

#### **Opción A: APIs de Airbnb/Booking.com directas**

```python
# Responder vía Airbnb API directamente
import airbnb_api

webhook_data = lodgify_webhook.parse()
if webhook_data.source == "AirbnbIntegration":
    airbnb_thread_id = webhook_data.external_thread_id
    ai_response = generate_ai_response(webhook_data.message)

    airbnb_api.send_message(
        thread_id=airbnb_thread_id,
        message=ai_response
    )
```

**Ventaja**: Control total, respuestas instantáneas
**Desventaja**: Requiere integración con cada canal (Airbnb, Booking, Expedia)

#### **Opción B: Usar Zapier como proxy**

```
[Servidor Luis recibe webhook]
        ↓
[IA genera respuesta]
        ↓
[POST a Zapier webhook personalizado]
        ↓
[Zapier action: Lodgify → Send Message]
```

**Ventaja**: Sin APIs externas
**Desventaja**: Latencia adicional (~2-5 segundos)

#### **Opción C: Botel AI como backend**

```
[Lodgify webhook]
        ↓
[Botel AI procesa]
        ↓
[Tu servidor recibe copia vía Botel webhook]
        ↓
[IA custom complementa análisis]
        ↓
[Botel envía respuesta por ti]
```

**Ventaja**: Infraestructura de mensajería ya resuelta
**Desventaja**: Dependencia de Botel AI

**Recomendación para DL Homes**: **Opción A** (Airbnb/Booking APIs directas)
- Mayor control
- Latencia mínima
- Escalable a múltiples canales

### 5.2 Gap #2: No Hay Endpoint de Analytics/Reports

**Problema**: No puedes hacer `GET /reports/revenue` o similar.

**Impacto**: Dashboard de Carlos requiere construir analítica propia.

**Workaround** (arquitectura completa):

```
┌─────────────────────────────────────────────────────────┐
│ LODGIFY API (source of truth)                           │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│ CRON JOB: Sync diario 04:00 AM                          │
│ Script: sync_bookings_to_postgres.py                    │
└─────────────────────────────────────────────────────────┘
                        ↓
    [GET /v1/reservation/booking]
    Filtros:
    - date_created >= yesterday
    - status = all
                        ↓
    [Parse JSON response]
                        ↓
┌─────────────────────────────────────────────────────────┐
│ POSTGRESQL (data warehouse)                             │
│                                                          │
│ Table: bookings                                          │
│ - id (PK)                                                │
│ - property_id → FK to properties                         │
│ - guest_name                                             │
│ - date_arrival                                           │
│ - date_departure                                         │
│ - nights                                                 │
│ - status                                                 │
│ - total_amount                                           │
│ - currency                                               │
│ - source (Airbnb/Booking/Direct)                         │
│ - created_at                                             │
│ - updated_at                                             │
│                                                          │
│ Table: properties                                        │
│ - id (PK)                                                │
│ - name                                                   │
│ - address                                                │
│ - building (Carabanchel/Vallecas/México)                 │
│ - max_guests                                             │
│                                                          │
│ Table: daily_occupancy (calculada)                       │
│ - date                                                   │
│ - property_id                                            │
│ - is_occupied (boolean)                                  │
│ - booking_id (FK nullable)                               │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│ METABASE (BI tool open-source)                          │
│ Conectado a PostgreSQL                                   │
│                                                          │
│ Dashboards:                                              │
│ 1. "Dashboard Carlos" (vista ejecutiva)                  │
│    - Ocupación % hoy/mes/año                             │
│    - Ingresos hoy/mes/año                                │
│    - RevPAR, ADR                                         │
│    - Comparativa mes anterior                            │
│    - Gráfico: ingresos últimos 12 meses                  │
│    - Desglose por edificio                               │
│                                                          │
│ 2. "Dashboard Toni" (operativo)                          │
│    - Check-ins/check-outs hoy                            │
│    - Limpiezas pendientes                                │
│    - Mensajes sin responder                              │
│    - Alertas activas                                     │
│                                                          │
│ 3. "Dashboard Pricing" (analítica avanzada)              │
│    - Precio promedio por noche (histórico)               │
│    - Ocupación vs precio (scatter plot)                  │
│    - Impacto de eventos en ingresos                      │
└─────────────────────────────────────────────────────────┘
                        ↓
        [Acceso web: https://dashboard.dlhomes.ai]
        [Login Carlos: usuario + contraseña]
        [Responsive: móvil OK]
```

**SQL Queries ejemplo para KPIs**:

```sql
-- Ocupación % hoy
SELECT
  COUNT(CASE WHEN is_occupied THEN 1 END)::float /
  COUNT(*)::float * 100 as occupancy_percent
FROM daily_occupancy
WHERE date = CURRENT_DATE;

-- Ingresos mes actual
SELECT
  SUM(total_amount) as monthly_revenue,
  COUNT(*) as total_bookings,
  AVG(total_amount) as avg_booking_value
FROM bookings
WHERE date_arrival >= DATE_TRUNC('month', CURRENT_DATE)
  AND status = 'Booked';

-- RevPAR (Revenue Per Available Room)
SELECT
  SUM(b.total_amount) / COUNT(DISTINCT p.id) as revpar
FROM properties p
LEFT JOIN bookings b ON b.property_id = p.id
  AND b.date_arrival >= DATE_TRUNC('month', CURRENT_DATE)
  AND b.status = 'Booked';

-- Top 5 pisos más rentables
SELECT
  p.name,
  p.building,
  COUNT(b.id) as num_bookings,
  SUM(b.total_amount) as total_revenue,
  AVG(b.total_amount) as avg_revenue_per_booking
FROM properties p
JOIN bookings b ON b.property_id = p.id
WHERE b.date_arrival >= CURRENT_DATE - INTERVAL '90 days'
  AND b.status = 'Booked'
GROUP BY p.id, p.name, p.building
ORDER BY total_revenue DESC
LIMIT 5;
```

### 5.3 Gap #3: No Gestión de Tareas de Mantenimiento

**Problema**: No hay endpoints para crear/gestionar tareas tipo "Revisar calefacción piso 3B".

**Impacto**: Sistema de mantenimiento predictivo necesita infraestructura propia.

**Workaround**:

```
┌─────────────────────────────────────────────────────────┐
│ TABLA POSTGRESQL: maintenance_tasks                      │
│                                                          │
│ - id (PK)                                                │
│ - property_id (FK)                                       │
│ - task_type (cleaning, repair, inspection)               │
│ - description                                            │
│ - priority (low, medium, high, urgent)                   │
│ - status (pending, in_progress, completed)               │
│ - reported_by (guest_message, system, manual)            │
│ - reported_at                                            │
│ - assigned_to (nombre proveedor)                         │
│ - due_date                                               │
│ - completed_at                                           │
│ - cost                                                   │
│ - notes                                                  │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│ INTERFAZ WEB SIMPLE (React/Next.js)                      │
│                                                          │
│ Vista para Toni:                                         │
│ ┌─────────────────────────────────────────────────┐     │
│ │ 🔴 URGENTE (1)                                   │     │
│ │ Piso 3B - Toallero roto + goteo                  │     │
│ │ Reportado: 14 nov, 20:15 (por huésped María)    │     │
│ │ Asignado: Técnico Juan                           │     │
│ │ [Marcar completado] [Ver detalles] [Contactar]  │     │
│ └─────────────────────────────────────────────────┘     │
│                                                          │
│ │ 🟡 PENDIENTE (3)                                │     │
│ │ Piso 7A - Inspección anual calefacción          │     │
│ │ Vence: 20 nov                                    │     │
│ └─────────────────────────────────────────────────┘     │
│                                                          │
│ │ ✅ COMPLETADAS HOY (2)                           │     │
│ │ Piso 5C - Limpieza post-checkout                │     │
│ │ Piso 9B - Cambio bombillas                      │     │
│ └─────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────┘
```

**Integración con IA de mensajes**:
```python
# Cuando IA detecta problema en mensaje huésped
if nlp_result.issue_detected:
    create_maintenance_task(
        property_id=message.property_id,
        task_type="repair",
        description=nlp_result.issue_description,
        priority="high" if nlp_result.urgency == "alta" else "medium",
        reported_by="guest_message",
        reported_at=datetime.now(),
        assigned_to=find_provider(nlp_result.issue_type)
    )

    # Email automático al proveedor
    send_email(
        to=provider.email,
        subject=f"Tarea urgente: {nlp_result.issue_description}",
        body=f"""
        Propiedad: {property.name}
        Dirección: {property.address}
        Problema: {nlp_result.issue_description}
        Código acceso: {get_access_code(property.id)}
        SLA: {nlp_result.sla}
        Contacto huésped: {guest.phone}
        """
    )
```

---

## 6. BLUEPRINT TÉCNICO: IMPLEMENTACIÓN

### 6.1 Stack Tecnológico Recomendado

```
┌─────────────────────────────────────────────────────────┐
│ FRONTEND (Dashboard Carlos & Toni)                      │
│ - Next.js 14 (App Router)                               │
│ - React 18                                               │
│ - Tailwind CSS                                           │
│ - shadcn/ui (componentes)                                │
│ - Recharts (gráficos)                                    │
│ - Deploy: Vercel (€0 en hobby plan)                      │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│ BACKEND (API + Webhooks + Workers)                      │
│ - Node.js 20 + Express (API REST)                       │
│ - Python 3.12 (scripts IA, NLP, scraping)                │
│ - Bull (queue para procesamiento asíncrono)              │
│ - node-cron (jobs programados)                           │
│ - Deploy: Google Cloud Run (serverless, autoscaling)     │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│ BASE DE DATOS                                            │
│ - PostgreSQL 16 (relacional, analytics)                  │
│ - Redis 7 (cache, queue)                                 │
│ - Pinecone (vectorial para RAG)                          │
│ - Deploy: Supabase (Postgres) + Upstash (Redis)          │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│ IA & NLP                                                 │
│ - OpenAI API (GPT-4o para respuestas, GPT-4 para NLP)   │
│ - LangChain (orchestration RAG)                          │
│ - spaCy (NLP avanzado en español)                        │
│ - Embeddings: text-embedding-3-large                     │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│ INTEGRACIONES EXTERNAS                                   │
│ - Lodgify API (core)                                     │
│ - Airbnb API (messaging)                                 │
│ - Booking.com API (messaging)                            │
│ - Nuki API (smart locks)                                 │
│ - Turno API (cleaning)                                   │
│ - Minut API (noise monitoring)                           │
│ - Zapier (accounting → Xero)                             │
│ - Twilio (WhatsApp alertas)                              │
└─────────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────────┐
│ MONITORING & LOGS                                        │
│ - Sentry (error tracking)                                │
│ - LogTail (logs centralizados)                           │
│ - UptimeRobot (health checks)                            │
└─────────────────────────────────────────────────────────┘
```

### 6.2 Arquitectura de Servidor

```
┌─────────────────────────────────────────────────────────┐
│ GOOGLE CLOUD RUN                                         │
│                                                          │
│ Servicio 1: api-server (Node.js)                         │
│ - Puerto 8080                                            │
│ - Endpoints:                                             │
│   GET  /health                                           │
│   POST /webhook/lodgify/bookings                         │
│   POST /webhook/lodgify/messages                         │
│   POST /webhook/lodgify/availability                     │
│   GET  /api/dashboard/kpis                               │
│   GET  /api/properties                                   │
│   GET  /api/bookings                                     │
│   GET  /api/maintenance/tasks                            │
│   POST /api/maintenance/tasks                            │
│                                                          │
│ Servicio 2: ai-worker (Python)                           │
│ - Procesa mensajes de queue Redis                        │
│ - Genera respuestas IA                                   │
│ - Análisis NLP                                           │
│ - No expone HTTP (internal only)                         │
│                                                          │
│ Servicio 3: cron-jobs (Node.js)                          │
│ - Ejecuta jobs programados:                              │
│   - 03:00 AM: pricing dinámico                           │
│   - 04:00 AM: sync reservas → PostgreSQL                 │
│   - 08:00 AM: enviar resumen WhatsApp Toni               │
│   - 23:00 PM: análisis nocturno                          │
│ - Triggered vía Cloud Scheduler                          │
└─────────────────────────────────────────────────────────┘
```

### 6.3 Estructura de Código

```
dlhomes-autopilot/
│
├── services/
│   ├── api-server/                # Express API + Webhooks
│   │   ├── src/
│   │   │   ├── routes/
│   │   │   │   ├── webhooks.js    # Lodgify webhooks
│   │   │   │   ├── dashboard.js   # Dashboard endpoints
│   │   │   │   └── maintenance.js
│   │   │   ├── controllers/
│   │   │   ├── middleware/
│   │   │   └── utils/
│   │   │       ├── lodgify-api.js
│   │   │       ├── airbnb-api.js
│   │   │       └── twilio-whatsapp.js
│   │   ├── Dockerfile
│   │   └── package.json
│   │
│   ├── ai-worker/                 # Python worker
│   │   ├── src/
│   │   │   ├── message_processor.py
│   │   │   ├── nlp_analyzer.py
│   │   │   ├── ai_responder.py
│   │   │   └── rag_engine.py
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   │
│   └── cron-jobs/                 # Scheduled tasks
│       ├── src/
│       │   ├── pricing-updater.js
│       │   ├── sync-bookings.js
│       │   ├── daily-summary.js
│       │   └── event-scraper.js
│       └── package.json
│
├── frontend/                      # Next.js dashboard
│   ├── app/
│   │   ├── dashboard/
│   │   │   ├── carlos/            # Vista ejecutiva
│   │   │   └── toni/              # Vista operativa
│   │   ├── maintenance/
│   │   └── api/                   # API routes Next.js
│   ├── components/
│   └── package.json
│
├── database/
│   ├── migrations/                # SQL migrations
│   ├── seeds/                     # Data inicial
│   └── schema.sql
│
├── scripts/
│   ├── setup/
│   │   ├── create-webhooks.js     # Configurar webhooks Lodgify
│   │   └── seed-properties.js     # Importar pisos iniciales
│   └── maintenance/
│
├── docs/
│   ├── API.md
│   ├── DEPLOYMENT.md
│   └── TROUBLESHOOTING.md
│
├── .github/
│   └── workflows/
│       ├── deploy-api.yml         # CI/CD
│       └── deploy-frontend.yml
│
└── README.md
```

### 6.4 Ejemplo: Webhook Handler Completo

```javascript
// services/api-server/src/routes/webhooks.js

const express = require('express');
const router = express.Router();
const { addToQueue } = require('../utils/queue');
const { logWebhook } = require('../utils/logger');

// Middleware: verificar firma Lodgify (si existe)
router.use('/lodgify/*', (req, res, next) => {
  // TODO: Verificar X-Lodgify-Signature si Lodgify lo implementa
  next();
});

// WEBHOOK: guest_message_received
router.post('/lodgify/messages', async (req, res) => {
  const payload = req.body;

  // 1. Log para auditoría
  await logWebhook('guest_message', payload);

  // 2. Responder inmediatamente 200 OK
  res.status(200).json({ received: true });

  // 3. Agregar a queue para procesamiento asíncrono
  await addToQueue('process-message', {
    ...payload,
    received_at: new Date().toISOString()
  });
});

// WEBHOOK: booking_new_status_booked
router.post('/lodgify/bookings', async (req, res) => {
  const payload = req.body;
  const { action, booking, guest } = payload;

  await logWebhook('booking', payload);
  res.status(200).json({ received: true });

  // Determinar qué procesos activar según action
  switch(action) {
    case 'booking_new_status_booked':
      // Nueva reserva confirmada
      await addToQueue('new-booking-confirmed', payload);
      // Triggers:
      // - Crear factura (Zapier)
      // - Programar limpieza (Turno)
      // - Generar código cerradura (Nuki)
      // - Enviar bienvenida
      break;

    case 'booking_change':
      // Reserva modificada
      await addToQueue('booking-updated', payload);
      // Triggers:
      // - Actualizar limpieza
      // - Actualizar código cerradura si fechas cambiaron
      break;

    case 'booking_status_declined':
      // Reserva cancelada
      await addToQueue('booking-cancelled', payload);
      // Triggers:
      // - Cancelar limpieza
      // - Liberar disponibilidad
      // - Notificar a Toni
      break;
  }
});

// WEBHOOK: availability_change
router.post('/lodgify/availability', async (req, res) => {
  const payload = req.body;

  await logWebhook('availability', payload);
  res.status(200).json({ received: true });

  // Actualizar cache de disponibilidad
  await addToQueue('sync-availability', payload);
});

module.exports = router;
```

### 6.5 Ejemplo: AI Worker (Python)

```python
# services/ai-worker/src/message_processor.py

import os
import redis
import json
from openai import OpenAI
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Pinecone
from twilio.rest import Client as TwilioClient
import lodgify_api
import airbnb_api
import nlp_analyzer

# Configuración
openai = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
redis_client = redis.from_url(os.getenv('REDIS_URL'))
twilio = TwilioClient(os.getenv('TWILIO_SID'), os.getenv('TWILIO_TOKEN'))

# Vector store para RAG (planos, políticas, FAQs)
vectorstore = Pinecone.from_existing_index(
    index_name='dlhomes-knowledge',
    embedding=OpenAIEmbeddings(model='text-embedding-3-large')
)

def process_message_from_queue():
    """Worker principal: escucha queue Redis"""
    print("AI Worker listening for messages...")

    while True:
        # Bloquear hasta recibir mensaje (BLPOP)
        _, message_json = redis_client.blpop('queue:process-message')
        message_data = json.loads(message_json)

        try:
            handle_guest_message(message_data)
        except Exception as e:
            print(f"Error processing message: {e}")
            # TODO: retry logic, dead letter queue

def handle_guest_message(data):
    """Procesar mensaje de huésped"""
    booking_id = data.get('booking_id')
    property_id = data['property_id']
    guest = data['guest']
    message = data['message']

    print(f"Processing message from {guest['name']} for property {property_id}")

    # 1. Enriquecer contexto
    booking = lodgify_api.get_booking(booking_id) if booking_id else None
    property_info = lodgify_api.get_property(property_id)

    # 2. Análisis NLP: detectar intención, urgencia, sentimiento
    nlp_result = nlp_analyzer.analyze(
        text=message['text'],
        language=message.get('language', 'es')
    )

    print(f"NLP Analysis: {nlp_result}")

    # 3. Generar respuesta con RAG
    ai_response = generate_ai_response(
        guest_message=message['text'],
        guest_name=guest['name'],
        property_info=property_info,
        booking_info=booking,
        nlp_context=nlp_result
    )

    # 4. Decidir: ¿enviar automáticamente o alertar a Toni?
    needs_human_review = should_alert_human(nlp_result, ai_response)

    if needs_human_review:
        # Alertar a Toni por WhatsApp
        alert_toni(
            property_name=property_info['name'],
            guest_name=guest['name'],
            message=message['text'],
            reason=nlp_result.get('urgency_reason'),
            ai_suggested_response=ai_response
        )
    else:
        # Enviar respuesta automáticamente
        send_guest_response(
            booking_id=booking_id,
            source=data['source'],
            message=ai_response
        )

        # Log en base de datos
        log_interaction(
            booking_id=booking_id,
            guest_message=message['text'],
            ai_response=ai_response,
            auto_sent=True
        )

def generate_ai_response(guest_message, guest_name, property_info, booking_info, nlp_context):
    """Generar respuesta con GPT-4 + RAG"""

    # Buscar info relevante en knowledge base
    relevant_docs = vectorstore.similarity_search(
        query=guest_message,
        k=3,
        filter={'property_id': property_info['id']}
    )

    # Construir contexto
    context = f"""
Eres Luis, el gestor de DL Homes. Estás respondiendo a {guest_name}.

PROPIEDAD: {property_info['name']}
- Dirección: {property_info['address']}
- Amenities: {', '.join(property_info.get('amenities', []))}
- Capacidad: {property_info['max_guests']} personas

RESERVA:
- Check-in: {booking_info['date_arrival'] if booking_info else 'Consulta sin reserva'}
- Check-out: {booking_info['date_departure'] if booking_info else 'N/A'}
- Noches: {booking_info['nights'] if booking_info else 'N/A'}

INFORMACIÓN RELEVANTE:
{chr(10).join([doc.page_content for doc in relevant_docs])}

ANÁLISIS DEL MENSAJE:
- Intención: {nlp_context.get('intent')}
- Urgencia: {nlp_context.get('urgency')}
- Sentimiento: {nlp_context.get('sentiment')}

MENSAJE DEL HUÉSPED:
"{guest_message}"

INSTRUCCIONES:
- Responde de forma profesional pero cálida, como Luis
- Usa el idioma del huésped (detectado: {nlp_context.get('language')})
- Sé conciso pero completo
- Si no sabes algo, dilo honestamente
- Si detectas un problema, muestra empatía y menciona que se resolverá rápido
"""

    response = openai.chat.completions.create(
        model='gpt-4o',
        messages=[
            {'role': 'system', 'content': 'Eres Luis, gestor profesional de apartamentos turísticos en Madrid. Tu tono es profesional pero cercano, eficiente y empático.'},
            {'role': 'user', 'content': context}
        ],
        temperature=0.7,
        max_tokens=500
    )

    return response.choices[0].message.content

def should_alert_human(nlp_result, ai_response):
    """Decidir si requiere intervención humana"""

    # Criterios para alertar a Toni:
    if nlp_result.get('urgency') == 'urgent':
        return True

    if nlp_result.get('sentiment') == 'very_negative':
        return True

    if nlp_result.get('intent') in ['complaint', 'emergency', 'refund_request']:
        return True

    if 'exigente' in nlp_result.get('guest_profile', ''):
        return True

    # Si IA no está confiada en su respuesta
    if 'no estoy seguro' in ai_response.lower():
        return True

    return False

def alert_toni(property_name, guest_name, message, reason, ai_suggested_response):
    """Enviar alerta WhatsApp a Toni"""

    whatsapp_message = f"""
🔴 ALERTA DL HOMES

Propiedad: {property_name}
Huésped: {guest_name}
Razón: {reason}

Mensaje:
"{message}"

Respuesta sugerida IA:
"{ai_suggested_response}"

[Responder aquí o desde dashboard]
"""

    twilio.messages.create(
        from_='whatsapp:+14155238886',  # Twilio WhatsApp sandbox
        to=f"whatsapp:{os.getenv('TONI_PHONE')}",
        body=whatsapp_message
    )

    print(f"WhatsApp alert sent to Toni for {property_name}")

def send_guest_response(booking_id, source, message):
    """Enviar respuesta al huésped"""

    if source == 'AirbnbIntegration':
        airbnb_api.send_message(booking_id, message)
    elif source == 'BookingIntegration':
        # TODO: Booking.com API
        pass
    else:
        # Fallback: usar Zapier webhook
        pass

if __name__ == '__main__':
    process_message_from_queue()
```

---

## 7. ROI Y MODELO DE NEGOCIO REFINADO

### 7.1 Costes Completos de Implementación

#### **Inversión Inicial** (One-time)

| Concepto | Coste | Justificación |
|----------|-------|---------------|
| **Desarrollo sistema custom** | €10,000 | 200h × €50/h (valor, no horas facturadas) |
| **Cerraduras Nuki** (14 unidades) | €3,500 | €250/unidad × 14 pisos Carabanchel |
| **Sensores Minut** (14 unidades) | €2,086 | €149/unidad × 14 pisos |
| **Setup integraciones** | €500 | Configuración Zapier, Turno, APIs |
| **TOTAL INICIAL** | **€16,086** | |

#### **Costes Mensuales Recurrentes**

| Concepto | Coste mensual | Proveedor |
|----------|---------------|-----------|
| **Lodgify Ultimate** | €165 | Lodgify (hasta 40 propiedades) |
| **Nuki Pro** (14 pisos) | €210 | Nuki (€15/piso/mes) |
| **Minut Pro** (14 pisos) | €210 | Minut (€15/piso/mes) |
| **Hosting Google Cloud Run** | €50 | Google Cloud (API + workers) |
| **OpenAI API** (GPT-4/GPT-5) | €100 | OpenAI (estimado ~300 mensajes/día) |
| **Pinecone** (vector DB) | €20 | Pinecone (starter plan) |
| **Supabase** (PostgreSQL) | €25 | Supabase (Pro plan) |
| **Upstash** (Redis) | €10 | Upstash (pay-as-you-go) |
| **Zapier Professional** | €20 | Zapier (750 tareas/mes) |
| **Xero** (contabilidad) | €30 | Xero |
| **Twilio** (WhatsApp) | €15 | Twilio (alertas) |
| **Monitoring** (Sentry, etc.) | €20 | Varios |
| **Fee Luis** (mantenimiento) | €350 | Luis Alarcón |
| **TOTAL MENSUAL** | **€1,225** | |
| **TOTAL ANUAL** | **€14,700** | |

### 7.2 Comparativa con Alternativas

#### **Opción A: Status Quo (sin automatización)**

| Concepto | Coste anual | Notas |
|----------|-------------|-------|
| Tiempo Toni (15h/semana) | €36,000 | 780h/año × €46/h (oportunidad) |
| Juan (solo pricing manual) | €12,000 | Socio inútil, parte de su "aporte" |
| Gestor externo (facturas) | €3,600 | €300/mes × 12 |
| Empleada limpieza (coord) | €18,000 | Salario bruto anual |
| Cambios bombín (llaves perdidas) | €400 | 2 incidentes/año × €200 |
| **TOTAL ANUAL** | **€70,000** | |

#### **Opción B: Software tradicional (Guesty/Hostaway)**

| Concepto | Coste anual | Notas |
|----------|-------------|-------|
| Guesty (7% ingresos) | €21,000 | 7% × €300k ingresos |
| Cerraduras inteligentes | €3,500 | One-time, amortizado 5 años = €700/año |
| Nuki suscripción | €2,520 | €210/mes × 12 |
| Turno (limpieza) | €0 | Incluido con Guesty |
| Tiempo Toni (reducido a 5h/sem) | €12,000 | Aún requiere supervisión |
| **TOTAL ANUAL** | **€36,020** | |

#### **Opción C: Solución Luis (Lodgify + IA Custom)**

| Concepto | Coste anual | Notas |
|----------|-------------|-------|
| Inversión inicial (amortizado 3 años) | €5,362 | €16,086 / 3 años |
| Costes recurrentes | €14,700 | Ver tabla anterior |
| Tiempo Toni (reducido a 2h/sem) | €4,784 | Solo alertas críticas |
| **TOTAL ANUAL** | **€24,846** | |

### 7.3 ROI Detallado

#### **Ahorro Directo** (vs Status Quo)

| Concepto | Ahorro anual |
|----------|--------------|
| Tiempo Toni liberado | €31,216 |
| Eliminación Juan | €12,000 |
| Gestor automatizado | €3,600 |
| Empleada limpieza | €18,000 |
| Cambios bombín | €400 |
| **TOTAL AHORRO** | **€65,216** |

**Coste solución Luis**: €24,846/año

**AHORRO NETO**: €65,216 - €24,846 = **€40,370/año**

**ROI**: (€40,370 / €24,846) × 100 = **162% anual**

#### **Ingresos Adicionales** (Pricing Dinámico)

| Escenario | Incremento | Ingresos adicionales |
|-----------|------------|----------------------|
| Conservador | +10% | +€30,000/año |
| Realista | +15% | +€45,000/año |
| Optimista | +20% | +€60,000/año |

**Usando escenario realista (+15%)**:

**BENEFICIO TOTAL**: €40,370 (ahorro) + €45,000 (ingresos) = **€85,370/año**

**ROI TOTAL**: (€85,370 / €24,846) × 100 = **344% anual**

**Payback period**: €16,086 (inversión inicial) / €7,114 (beneficio mensual) = **2.3 meses**

### 7.4 Proyección 3 Años (con escalado)

| Año | Pisos | Ingresos base | Incremento pricing | Ahorro operativo | Coste sistema | **BENEFICIO NETO** |
|-----|-------|---------------|-------------------|------------------|---------------|-------------------|
| **2026** | 14 | €300k | +€45k | €65k | -€25k | **+€85k** |
| **2027** | 34 | €680k | +€102k | €145k | -€35k | **+€212k** |
| **2028** | 50 | €1.0M | +€150k | €210k | -€45k | **+€315k** |
| **TOTAL 3 AÑOS** | | | | | | **+€612k** |

**Inversión total 3 años**: €16k (inicial) + €75k (recurrente) = **€91k**

**Retorno total 3 años**: **€612k**

**ROI 3 años**: (€612k / €91k) × 100 = **672%**

### 7.5 Modelo de Cobro Propuesto para Carlos

#### **Opción A: Fee Fijo Mensual** (recomendada fase 1)

- **Inversión inicial**: €10,000 (desarrollo)
- **Mensual**: €350 (mantenimiento + mejoras continuas)
- **Hardware**: €5,586 (cerraduras + sensores, pago único)

**Ventaja para Carlos**: Costes predecibles, no crece con ingresos
**Ventaja para Luis**: Cash flow estable, no depende de ocupación

#### **Opción B: Performance-based** (alternativa atractiva)

- **Inversión inicial**: €5,000 (50% descuento)
- **Mensual fijo**: €200 (infraestructura)
- **Variable**: 1.5% de ingresos incrementales por pricing dinámico

**Ejemplo cálculo**:
- Ingresos sin sistema: €300k/año
- Ingresos con sistema: €345k/año (+15%)
- Incremento: €45k
- Fee variable: €45k × 1.5% = €675/año = €56/mes
- **Total mensual**: €200 + €56 = **€256/mes promedio**

**Ventaja para Carlos**: Paga más solo si gana más, alineación total
**Ventaja para Luis**: Upside ilimitado si optimiza bien

#### **Opción C: Mixta con Equity** (para scaling futuro)

- **Inversión inicial**: €0 (financiado por Luis)
- **Mensual**: €200 (costes infraestructura)
- **Equity**: 2-3% de DL Homes (si se constituye sociedad)

**Ventaja**: Luis se convierte en socio tecnológico, incentivo a largo plazo
**Desventaja**: Complejo, requiere constitución formal

### 7.6 Pitch a Carlos (Estructura 15 min)

#### **Slide 1: El Problema** (2 min)
```
❌ SITUACIÓN ACTUAL

• Toni trabaja 15h/semana en tareas manuales
• Juan solo pone precios a mano (sin método)
• Gestor "da el coñazo" constantemente con facturas
• Empleada coordina limpiezas manualmente
• 2 cambios de bombín por llaves perdidas

COSTE: €70,000/año en tiempo + operaciones
RESULTADO: No escalable, Toni no puede crecer negocio
```

#### **Slide 2: La Solución** (3 min)
```
✅ LODGIFY + IA CUSTOM = PILOTO AUTOMÁTICO

FASE 1: Lodgify (mes 1)
→ Channel manager funcional (Airbnb, Booking, Expedia)
→ Sincronización automática, no más double bookings

FASE 2: Capa Inteligencia (mes 2-6)
→ Bot IA responde 85% mensajes automáticamente
→ Pricing dinámico: eventos Madrid, competencia, IA
→ Facturación automática: reserva → factura → email
→ Limpieza automatizada: Turno + Batería
→ Cerraduras inteligentes: códigos temporales automáticos
→ Dashboard Carlos: KPIs en tiempo real desde móvil
```

#### **Slide 3: Demo Visual** (4 min)
```
[MOCKUP DASHBOARD CARLOS]

┌─────────────────────────────────────────────┐
│ 📊 DL HOMES - Dashboard Ejecutivo          │
│                                              │
│ HOY: 14 Nov 2025                             │
│ ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━    │
│ Ocupación:    78% ↑ 2%                       │
│ Ingresos hoy: €420                           │
│ RevPAR:       €32.50 ↑ €1.20                 │
│                                              │
│ NOVIEMBRE 2025                               │
│ ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━    │
│ Ingresos:     €25,800 (proyección)           │
│ vs Oct 2025:  +12% 📈                        │
│ Ocupación:    82%                            │
│                                              │
│ [Gráfico: Ingresos últimos 12 meses]         │
│                                              │
│ POR EDIFICIO                                 │
│ ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━    │
│ 🏢 Carabanchel (14):  €18,200  83% ocupación │
│ 🏢 México (1):        €1,800   95% ocupación │
│                                              │
└─────────────────────────────────────────────┘

[Acceso desde móvil, actualización en tiempo real]
```

#### **Slide 4: Números** (3 min)
```
💰 INVERSIÓN vs RETORNO

INVERSIÓN:
• Inicial: €16,086 (desarrollo + hardware)
• Mensual: €1,225 (todo incluido)
• Anual:   €14,700

RETORNO AÑO 1:
• Ahorro operativo:      €65,216/año
• Ingresos adicionales:  €45,000/año
• TOTAL BENEFICIO:       €110,216/año

ROI: 344% anual
Payback: 2.3 meses

vs GUESTY (competencia):
• Guesty: €21,000/año
• Luis:   €14,700/año
• Ahorro: 30% + más funcionalidades
```

#### **Slide 5: Escalabilidad** (2 min)
```
🚀 PREPARADO PARA CRECER

VALLECAS (20 pisos, 2026):
• Sistema escala sin cambios arquitecturales
• Solo añadir cerraduras + sensores
• Coste por piso adicional: ~€30/mes
• Ingresos adicionales: €400k/año

MÉXICO + FUTUROS (2027):
• Multi-país, multi-moneda ready
• IA aprende de cada interacción
• Dashboard consolidado todos los edificios

CON 50 PISOS (2028):
• Ingresos: €1M/año
• Sistema gestiona solo: 90% operaciones
• Toni dedica tiempo a: expansión, socios, estrategia
```

#### **Slide 6: Decisión** (1 min)
```
🤝 SIGUIENTE PASO

PROPUESTA:
• Inversión inicial: €10,000 (desarrollo)
• Fee mensual:       €350 (mantenimiento)
• Hardware:          €5,586 (one-time)

TIMELINE:
• Mes 1: Operativos con Lodgify
• Mes 3: Bot IA funcionando
• Mes 4: Dashboard Carlos listo
• Mes 6: Sistema completo, piloto automático

¿EMPEZAMOS?
```

---

## CONCLUSIÓN FINAL

### ✅ Lodgify API: Completa y Robusta

- **Webhooks en tiempo real** para todos los eventos críticos
- **Endpoints REST** para operaciones CRUD completas
- **Integraciones nativas** con todo el ecosistema necesario
- **Rate limits razonables** (750/min, suficiente para DL Homes)

### ✅ Ecosistema Maduro

- Smart locks (Nuki)
- Cleaning (Turno)
- Noise monitoring (Minut)
- Accounting (Xero vía Zapier)
- Pricing (Lodgify Dynamic o custom)

### ✅ Autopilot es 100% Viable

Con la arquitectura propuesta, DL Homes puede operar en **modo piloto automático**:

1. **85-90% mensajes auto-gestionados** por IA
2. **100% facturación automática** sin intervención
3. **100% limpieza automatizada** (Turno + Batería)
4. **100% códigos cerradura automáticos** (Nuki)
5. **Pricing dinámico 24/7** basado en eventos + competencia
6. **Dashboard tiempo real** para Carlos
7. **Alertas inteligentes** solo cuando realmente necesario

**Toni pasa de 15h/semana → 2h/semana** (solo alertas críticas)

**Carlos tiene visibilidad total** desde móvil, sin pedir nada

**Sistema aprende continuamente**, cada mes es más inteligente

---

**ROI**: 344% anual primer año, 672% a 3 años

**Payback**: 2.3 meses

**Escalable**: 14 → 200 pisos sin cambios estructurales

**Diferenciador**: No existe competencia con esta capa de IA en España

---

**Próxima acción**: Validación técnica (obtener API key Lodgify, probar webhooks) + Reunión con Carlos antes del 14 nov.

**Última actualización**: 14 de noviembre de 2025
**Documento por**: Luis Alarcón
**Para**: DL Homes (Toni Torres, Carlos, y equipo)

---

**FIN DEL BLUEPRINT**
