# Litigios - Proyecto Cliente

## Contexto

Estamos desarrollando un sistema de asistente conversacional para Litigios que integra llamadas a funciones para proporcionar respuestas más precisas y contextuales.

## Próximos To-Dos

### 1. Arreglar URL callback de Roberto
- **Estado**: Pendiente
- **Descripción**: Revisar y corregir la configuración de la URL de callback para Roberto

### 2. Manejo de respuestas cuando el mensaje precede a la llamada a función
- **Estado**: Pendiente
- **Problema**: Cuando el bot envía su mensaje de texto antes de ejecutar una llamada a función, no se están enviando respuestas al usuario
- **Caso observado**: Hubo una situación donde el bot no respondió después de la llamada a función
- **Acción requerida**: Investigar y arreglar el flujo para garantizar que siempre se envíe respuesta al usuario, independientemente del orden mensaje/función

## Reunión de Refinamiento

**Fecha**: Lunes 17 de noviembre de 2025, 12:00h
**Asistentes**: Luis, Ignacio
**Tema principal**: Revisar ambos issues y definir plan de acción
