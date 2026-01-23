# PROYECTO PMS - DL HOMES

**Cliente**: Toni Torres (Antonio Torres)
**Empresa**: DL Homes (empresa familiar de Toni, su padre y Carlos)
**Fecha primera reunión**: 3 de septiembre de 2025
**Estado**: Fase de análisis

---

## RESUMEN EJECUTIVO

### Contexto del Negocio
- **Empresa familiar**: Negocio inmobiliario del padre de Toni y Carlos (socio, ~70 años)
- **Modelo actual**: Alquiler de **media estancia** (mínimo 31 días) en edificios residenciales
- **Portfolio actual**:
  - 14 pisos en Carabanchel → operativos en ~1 mes
  - 20 pisos en Vallecas → operativos en ~1 año
  - 1 edificio en México → operativo en ~1 mes
- **Ingresos actuales**: ~300.000€/año con los 14 pisos de Carabanchel
- **Ubicación estratégica**: Fuera de M30 (Carabanchel, Vallecas) - evitan nueva legislación de corta estancia en almendra central de Madrid

---

## PROBLEMA PRINCIPAL

### Socios Operativos Ineficientes

**1. Cuñado de Toni** (casado con su hermana, 3 hijos):
- Dueño de farmacia (no necesita trabajar)
- Está en la empresa por presión familiar (padre tiene miedo que deje a su hermana)
- No hace ninguna tarea operativa

**2. Juan** (amigo del cuñado):
- Chileno, ex-familia rica, "complejado"
- Trabaja en empresa grande del sector (LH)
- Solo pone precios manualmente y se queja
- No aporta valor real

**Resultado**: Toni hace TODO el trabajo operativo solo:
- Atención al cliente
- Gestión de precios
- Coordinación de limpieza
- Facturación
- Comunicación con huéspedes
- etc.

**Objetivo de Toni**: Automatizar todo para dedicarse a crecimiento del negocio (buscar solares, socios, expansión)

---

## SOLUCIÓN PROPUESTA: PMS CUSTOM CON IA

### 6 Módulos Operacionales

#### **1. COMUNICACIÓN CON HUÉSPEDES** ⭐ (Prioridad #1)

**Estado actual**:
- Toni usa ChatGPT con copy-paste manual de plantillas
- Carga planos del edificio y características en cada conversación
- Tiene que revisar y responder todo manualmente

**Objetivo**:
- Bot con IA que responda automáticamente usando:
  - Plantillas de respuestas
  - Planos del edificio
  - Características de cada piso
  - Políticas de la empresa
  - Contexto de cada reserva
- **Sistema de alertas inteligente**:
  - Avisar a Toni solo cuando detecte necesidad de presencia humana
  - Cliente "exquisito" o exigente
  - Problema que requiere intervención
  - Review < 5 estrellas (inadmisible)

**Tecnología**:
- GPT-5 / modelos avanzados
- Acceso a base de datos centralizada
- Respuestas en tiempo real
- Aprendizaje continuo

---

#### **2. GESTIÓN DE LIMPIEZA Y LAVANDERÍA**

**Diferencias operativas**:
- **Media estancia**: Limpieza semanal obligatoria (requisito IVA 21%)
- **Corta estancia** (futuro): Solo en checkout

**Proveedor identificado**: **Batería**
- Ya tienen API propia para integrarse
- Reunión realizada el martes pasado
- Sistema de input/output automatizado

**Objetivo**:
- Sistema envía automáticamente:
  - Calendario de limpiezas
  - Códigos de cerradura para acceso
  - Notificaciones de checkout/checkin
- Sin comunicación manual
- Subcontratación 100% automatizada

**Empleada actual**: Paraguaya contratada directamente → será despedida cuando esté automatizado

---

#### **3. GESTIÓN DE PRECIOS DINÁMICA**

**Estado actual**:
- Juan lo hace manualmente mirando competencia y hoteles
- Sin método sistemático
- No aprovecha eventos locales (conciertos, San Isidro, etc.)

**Herramienta identificada**: **House** (pricing provider con API)

**Objetivo**:
- Ajuste automático de precios basado en:
  - Precios de competencia (% de subida, no cantidad absoluta)
  - Ocupación hotelera de la zona
  - Eventos locales (San Isidro, conciertos, ferias)
  - Estacionalidad (agosto bajo, semana santa alto)
  - Demanda en tiempo real
- **Aprendizaje**: Sistema identifica patrones año tras año

**Impacto esperado**:
- +10% a +25% de ingresos
- Eliminación de Juan (solo hace esto)

---

#### **4. FINANZAS Y REPORTES**

**Estado actual**:
- Gestor externo hace facturas manualmente
- Toni le pasa CSV de Airbnb
- Gestor lo procesa en Excel
- Genera facturas con IVA manualmente
- "Da el coñazo" constantemente

**Objetivo**:
- **Facturación automática**:
  - Sistema recibe CSV de Airbnb/Booking automáticamente
  - Genera facturas con IVA sin intervención humana
  - Envía facturas a clientes y gestor
- **Dashboard para Carlos** (obsesionado con números):
  - KPIs en tiempo real
  - Rentabilidad por edificio/piso
  - Comparativas mensuales/anuales
  - Proyecciones
  - "Acceso cuando quiera para jugar con analíticas"

**Perfil de Carlos**:
- ~70 años
- "Judío naval" (palabras de Toni)
- Cabeza matemática
- Todo el día pensando en gastos/ganancias
- Le "pone cachondísimo" ver números y analíticas

---

#### **5. MANTENIMIENTO PREDICTIVO**

**Objetivo**:
- **Detección automática** en mensajes de clientes:
  - "Toallero roto"
  - "No puedo entrar"
  - "Calefacción no funciona"
- **Acciones automáticas**:
  - Alertar a Toni
  - O contactar directamente con:
    - Equipo de mantenimiento
    - Cerrajero
    - Técnico específico
- **Análisis de patrones**:
  - Identificar averías recurrentes
  - Mantenimiento preventivo
  - Optimización de costes

**Prioridad**: Última (después de los 4 primeros módulos)

---

#### **6. DASHBOARD INTELIGENTE + CAPA DE ANÁLISIS**

**Panel de control**:
- Vista centralizada de todos los edificios
- Estado en tiempo real de cada piso
- Eventos del día (check-ins, check-outs, limpiezas, reservas)

**Capa de vigilancia e inteligencia** (sistema de eventos):
- **Análisis nocturno**: Resumen diario de todo lo ocurrido
- **Detección de situaciones inusuales**:
  - Check-ins nocturnos (1 AM)
  - Huéspedes que vienen de muy lejos
  - Comportamientos extraños
  - Problemas recurrentes
- **Alertas prioritarias**:
  - WhatsApp en tiempo real para urgencias
  - Resumen matutino con todo lo importante
  - Código de colores (rojo = urgente)

**Aprendizaje continuo**:
- Con el tiempo, menos eventos requieren intervención de Toni
- Sistema aprende qué es importante alertar y qué no

---

## INFRAESTRUCTURA TÉCNICA

### Channel Manager
- **Plataformas actuales**: Airbnb (solo esta ahora)
- **Plataformas objetivo**: Airbnb, Booking, Expedia, etc.
- **Funcionalidad crítica**:
  - Sincronización automática de disponibilidad
  - Evitar double bookings
  - Actualización en tiempo real

### Cerraduras Inteligentes
- **Estado**: NO instaladas aún (quieren instalarlas)
- **Problema**: Socios tienen miedo de la inversión
- **Beneficio claro**:
  - Códigos automáticos para huéspedes
  - Códigos temporales para limpieza
  - Sin llaves físicas
  - Mejor experiencia cliente
  - Ya han tenido que cambiar 2 bombines por llaves perdidas

### Base Tecnológica
- **CMS**: API de Hosting/HFing para gestión de propiedades
- **Web de administración**: Solo para administradores (no pública)
- **Hosting**: Google Cloud (pagado por Luis, incluido en fee)

---

## MODELO DE NEGOCIO PROPUESTO

### Inversión Inicial
- **Desarrollo**: ~1.000€ (estimación de Toni, flexible)
- **Plazo**: Análisis en 1-2 semanas → Propuesta → Reunión con Carlos

### Mantenimiento Anual
- **Coste**: 3.000€ - 5.000€/año
- **Justificación**:
  - IA evoluciona constantemente
  - Nuevas mejoras y módulos
  - Actualizaciones de APIs
  - Soporte técnico

### Fee Mensual
- **Opciones propuestas**:
  1. **Fijo por apartamento**: Escalable con volumen
  2. **Fijo general**: Independiente del volumen
  3. **Porcentaje de ingresos**: Win-win, ingreso pasivo para Luis
  4. **Mixto**: Fijo base + variable por resultados

### Modelo de Valor Generado
- **No cobrar por horas-hombre** (concepto obsoleto con IA)
- **Cobrar por valor aportado**:
  - Ahorro de 15-20h/semana de trabajo manual
  - +10-25% de ingresos por pricing dinámico
  - Eliminación de socios inútiles
  - Escalabilidad sin contratar personal

### Negociación con Carlos
- Carlos es "judío" (palabras de Toni) y negocia muy bien
- Es quien paga (no el padre de Toni)
- Necesita entender el valor, no las horas
- Le gustan los números y las analíticas
- Se va a México el 14 (edificio allá)

---

## TIMELINE ACORDADO

1. **Semana 1-2**: Luis hace análisis profundo (~50-60 horas)
   - Investigación del sector
   - Diseño de arquitectura
   - Propuesta técnica detallada
   - Análisis financiero y opciones de pricing

2. **Semana 3**: Reunión de seguimiento Luis-Toni
   - Revisión de propuesta
   - Ajustes finales
   - Preparación para presentación a Carlos

3. **Semana 4** (aprox. 1 mes desde inicio): **Reunión con Carlos**
   - Presentación completa del proyecto
   - Negociación de modelo de cobro
   - Decisión de go/no-go
   - Primer pago si procede

---

## OPORTUNIDADES ADICIONALES

### Comercialización
- Si funciona bien, se puede vender como producto a otros operadores
- No existe competencia con capas de IA inteligentes en España
- Mercado potencial: Operadores de 10-500 apartamentos

### Escalabilidad
- Sistema diseñado para crecer de 14 a 200+ apartamentos sin cambios estructurales
- Arquitectura modular: nuevos módulos se añaden sin afectar existentes

### Expansión Geográfica
- Ya tienen 1 edificio en México (operativo en 1 mes)
- Sistema multi-país, multi-moneda
- Hijo de Carlos gestiona operaciones México

---

## FACTORES CRÍTICOS DE ÉXITO

### ✅ Colaboración Continua
- No es "entregar y olvidar"
- Mejora constante basada en feedback real
- Toni aporta conocimiento del negocio
- Luis aporta expertise tecnológica

### ✅ Flexibilidad
- Sistema adaptado a su negocio específico
- No herramienta genérica tipo SaaS
- Evolución según necesidades reales

### ✅ Alineación de Incentivos
- Modelo win-win
- Si el sistema genera valor, ambos ganan
- Si no funciona, Luis no cobra (o cobra menos)

### ✅ Prudencia Financiera
- Carlos y padre prefieren demostrar rentabilidad antes de buscar inversores
- Crecimiento orgánico, no especulativo
- Edificios operativos antes de proyecciones en Excel

### ✅ Confianza Personal
- Toni y Luis son amigos
- Relación de confianza más allá de negocio
- Comunicación directa y honesta

---

## CONTEXTO OPERATIVO

### Normativa Madrid
- Nueva legislación prohíbe corta estancia en "almendra central" (dentro M30)
- 90% de viviendas turísticas afectadas
- Requisitos absurdos: 2 escaleras de emergencia en edificios residenciales
- Asociación Inmobiliaria recurriendo medidas

### Ventaja de DL Homes
- Edificios fuera de M30 (Carabanchel, Vallecas)
- Bien comunicados, en revalorización
- Operan como media estancia (>31 días) por precaución legal
- Potencial futuro para corta estancia si cambia normativa

### Competencia
- Grandes operadores (30.000 pisos) son empresas tecnológicas, no hoteleras
- Software existente cobra 7% por apartamento
- Guesty, Hostaway, etc.: herramientas genéricas, caras, complejas

---

## PRÓXIMOS PASOS

1. **Análisis profundo** (Luis):
   - Arquitectura técnica detallada
   - Integración con APIs (House, Batería, Airbnb, Booking)
   - Diseño de módulos
   - Costes reales de desarrollo y mantenimiento
   - Opciones de modelo de negocio

2. **Reunión seguimiento** (Luis + Toni):
   - Validación de propuesta
   - Ajustes según feedback
   - Preparación de pitch para Carlos

3. **Reunión con Carlos** (Luis + Toni + Carlos):
   - Presentación ejecutiva
   - Demo/prototipo si procede
   - Énfasis en dashboard y analíticas (le pone "cachondísimo")
   - Negociación de modelo de cobro
   - Decisión final

4. **Kick-off desarrollo** (si procede):
   - Módulo por módulo
   - Testing con edificios reales
   - Iteración basada en feedback operativo

---

## NOTAS ADICIONALES

### Perfil de Toni
- Hijo del propietario
- Único que trabaja realmente en operativa
- Quiere automatizar para dedicarse a crecimiento
- Padre confía en él pero también escucha a Carlos (socio)
- Frustrado con socios operativos inútiles

### Perfil de Carlos
- Socio del padre de Toni (~70 años)
- Quien toma decisiones financieras
- Muy analítico, "obsesionado" con números
- Prudente con inversiones
- Negociador experto
- Se va a México el 14 (coordinar reunión antes)

### Filosofía del Proyecto
> "No es un software tradicional con roadmap fijo. Es un horizonte difuso donde sabes la dirección pero descubres el camino con IA generativa. Es colaboración continua, no un producto cerrado."

> "El valor no está en las horas que le eches, está en lo que has aprendido, lo que sabes y la palanca que puede hacer todo lo que toques."

---

**Última actualización**: 14 de noviembre de 2025
**Próxima acción**: Análisis profundo (Luis) - 1-2 semanas
