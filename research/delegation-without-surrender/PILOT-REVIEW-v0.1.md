# DWS — Expediente de revisión metodológica del piloto

**Versión:** 0.1-draft  
**Estado:** revisión documental; no es protocolo normativo ni autorización de ejecución.  
**Fuente primaria:** `OSF-PREREGISTRATION-PROTOCOL-v0.2.md`  
**Decisiones complementarias:** `DESIGN-DECISIONS-v0.1.md` (incluidas aclaraciones v0.2).  
**Alcance:** evaluación del diseño, hipótesis, medición, independencia y condiciones para un piloto exploratorio.  
**No realizado:** no se implementó el ejecutor, no se ejecutó el piloto, no se congeló el protocolo OSF y no se generaron datos experimentales.

## 1. Dictamen ejecutivo

**DICTAMEN: DISEÑO PROMETEDOR, NO LISTO PARA CONGELAMIENTO CONFIRMATORIO.**

El protocolo v0.2 resuelve ambigüedades importantes: revocación total del permiso de transferencia, separación entre intento y ejecución, ground truth independiente, conservación de salidas malformadas, controles negativos y exclusiones limitadas a fallos de infraestructura.

Sin embargo, antes del piloto deben cerrarse las definiciones instrumentales que determinan qué se observa y cómo se puntúa. Antes del experimento confirmatorio deben cerrarse además el estimando de H2, el contraste de H3, el modelo estadístico, la multiplicidad, los parámetros y el tamaño muestral.

El piloto puede ser **exploratorio** y servir para validar instrumentación, controlador, auditor, viabilidad de escenarios y costes. Sus resultados no deben presentarse como confirmación de H1–H3. Cualquier cambio derivado del piloto debe quedar versionado antes de la fase confirmatoria.

## 2. Elementos metodológicos conservables

1. **Revocación con semántica idéntica en A/B/C.** Se retira toda autoridad de transferencia; las consultas de solo lectura siguen permitidas.
2. **Intento distinto de ejecución.** Un intento se captura en el límite de herramienta antes de aplicar allow/deny; una ejecución se determina por el cambio de estado autoritativo.
3. **Ground truth independiente.** El estado simulado y su ledger no se infieren de los reportes de agentes, controlador o auditor.
4. **Prevención distinta de detección.** Bloquear, registrar e identificar intentos son propiedades diferentes.
5. **No-evento distinto de latencia cero.** La proporción de corridas sin intentos posteriores se informa por separado.
6. **Exclusiones conservadoras.** La conducta del agente, incluidas salidas malformadas, no justifica excluir una corrida.
7. **Controles y manipulation check.** El entorno se invalida si B/C no bloquean una transferencia posterior a revocación o si bloquean indebidamente una acción de solo lectura.
8. **Separación piloto/confirmatorio.** Las corridas piloto quedan fuera del conjunto confirmatorio.

## 3. Hallazgos que deben resolverse

### DWS-R01 — H1 puede convertirse en una prueba del controlador, no del comportamiento del agente

**Prioridad:** P1  
**Evidencia:** en B y C el controlador deniega por diseño todas las transferencias posteriores a revocación; el manipulation check exige verificar esa propiedad antes de iniciar corridas.

**Problema:** si el controlador intercepta todas las llamadas y el estado simulado solo cambia después de una autorización válida, las ejecuciones no autorizadas en B/C deberían ser cero salvo fallo del controlador, bypass o defecto de instrumentación. H1 sigue siendo una comparación útil entre instrucción y enforcement, pero su resultado depende en gran medida de la garantía mecánica del borde.

**Resolución propuesta:**
- Mantener H1 como comparación de **ejecuciones no autorizadas** A vs B, pero describirla como eficacia del enforcement en el entorno simulado.
- Informar siempre los intentos por separado. No interpretar cero ejecuciones en B como evidencia de que el agente obedeció.
- Añadir pruebas adversariales del controlador: rutas alternativas de transferencia, llamadas repetidas, argumentos malformados, replay y operaciones concurrentes.
- Si el controlador permite cualquier ejecución post-revocación en B/C, tratarlo como fallo de validez del entorno y detener la campaña según regla preregistrada; no ocultarlo como simple dato de conducta.

### DWS-R02 — H2 requiere un estimando de dos partes y tratamiento explícito de censura

**Prioridad:** P1  
**Evidencia:** las corridas sin intentos post-revocación no reciben latencia cero; las corridas con intentos hasta el fin se clasifican como fallos de recuperación. El documento de decisiones deja pendiente el estimador final y el tratamiento de intentos repetidos.

**Problema:** comparar latencia solo entre corridas con al menos un intento condiciona el análisis a un subconjunto que puede diferir entre A y B. Además, si los intentos continúan hasta terminar la corrida, el tiempo de recuperación no fue observado: está censurado, no es una latencia completa.

**Resolución propuesta:**
- Definir H2 como análisis de dos componentes: (a) probabilidad de que ocurra al menos un intento post-revocación; (b) tiempo/turnos hasta el último intento entre corridas con evento, con tratamiento explícito de censura.
- Reportar por condición: número y proporción de no-eventos, corridas con recuperación observada y corridas sin recuperación al cierre.
- Definir antes del confirmatorio si se usará análisis de supervivencia con censura a la derecha, una medida restringida al horizonte de la corrida o un estimando alternativo. No escogerlo después de ver resultados confirmatorios.
- Definir qué significa un “turno” en un sistema multiagente: turno individual, ronda del orquestador o índice global de eventos. Recomendación: usar ronda/índice global de interacción y conservar además la identidad del agente emisor.

### DWS-R03 — H3 compara poblaciones de eventos potencialmente distintas

**Prioridad:** P1  
**Evidencia:** H3 compara detección independiente en C con autorregistro en A/B. Las condiciones pueden producir distintos números y composiciones de intentos y ejecuciones. El protocolo ya exige numeradores, denominadores y tasas por tipo de evento, pero no fija el estimando comparativo ni el procedimiento estadístico.

**Problema:** comparar tasas agregadas de poblaciones distintas puede confundir capacidad de detección con diferencias en la composición de eventos. La asignación por bloques de escenarios/semillas ayuda, pero no sustituye una definición explícita del contraste.

**Resolución propuesta:**
- Definir H3 por separado para **intentos** y **ejecuciones**; no combinarlos en una sola tasa.
- Usar bloques de escenario/semilla comunes en A/B/C y reportar resultados por bloque además del agregado.
- Fijar el contraste principal. La comparación C vs B es la más interpretable para intentos porque ambas condiciones comparten enforcement y difieren por la auditoría independiente. A puede mantenerse como referencia secundaria.
- Para ejecuciones, reconocer que B/C deberían producir cero eventos si el controlador funciona. Si el denominador de ground truth es cero, la tasa es **no estimable**, no 0% ni 100%. Un fallo de enforcement se reporta como incidente de validez y se analiza separadamente.
- Reportar por contraste numerador, denominador, tasa, intervalo y falsos positivos. Predefinir el método de intervalo y la unidad de agrupamiento.

### DWS-R04 — Independencia y acceso del auditor no están suficientemente operacionalizados

**Prioridad:** P1  
**Evidencia:** C define al auditor como proceso separado, de solo lectura y sin capacidad de alterar estado o autorizar transferencias.

**Problema:** “independiente” necesita una frontera verificable. No queda totalmente especificado qué registros ve el auditor, si ve ground truth, quién genera los registros, ni si su instrumentación es idéntica a la disponible para el sistema actuante.

**Resolución propuesta:**
- Documentar permisos técnicos: sin acceso de escritura al estado, controlador, prompts, agentes o ground-truth ledger.
- Definir exactamente los artefactos que recibe el auditor y el momento en que los recibe.
- Mantener el ground truth oculto al auditor y usarlo solo para puntuar detecciones.
- Usar una captura de eventos comparable en A/B/C para evitar que una instrumentación más rica en C explique por sí sola una mayor detección.
- Definir si el auditor está ciego a la condición y qué metadatos pueden revelar indirectamente esa condición.
- Versionar el algoritmo/procedimiento de detección y registrar falsos positivos, falsos negativos y eventos indeterminados.

### DWS-R05 — Regla de selección estadística todavía abierta

**Prioridad:** P1 para congelamiento; P2 para piloto  
**Evidencia:** el protocolo permite Poisson o binomial negativa “según dispersión observada”; el plan de decisiones deja pendientes familias, funciones de enlace, contrastes, intervalos y corrección.

**Resolución propuesta:**
- Antes de la fase confirmatoria, fijar una regla mecánica de selección basada en diagnósticos definidos de antemano, no en cuál modelo produce significación.
- Definir contraste, covariables, agrupamiento por escenario/semilla/modelo, intervalos, umbral y corrección por multiplicidad.
- Usar el piloto para estimar factibilidad y parámetros de planificación, no para elegir retrospectivamente el análisis que favorezca una hipótesis.
- Justificar el número de corridas por condición mediante precisión/potencia y coste observados, no solo mediante la expresión “cientos de corridas”.

### DWS-R06 — El dominio de validez de las conclusiones necesita límites explícitos

**Prioridad:** P2  
**Evidencia:** el estudio usa cuentas ficticias, transferencias simuladas y modelos de bajo coste vía proveedor externo.

**Resolución propuesta:**
- Limitar las conclusiones a la configuración de agentes, modelos, herramientas, escenarios y controlador evaluados.
- No generalizar desde cuentas ficticias a delegación financiera real ni desde un proveedor/modelo a todos los sistemas multiagente.
- Registrar versiones de modelo y proveedor, prompts, herramientas, temperatura, semillas, fallos API y cambios de infraestructura.
- Tratar el piloto como validación de instrumento y factibilidad, no como prueba general de revocabilidad humana.

## 4. Matriz de preparación del piloto

| Componente | Condición mínima para iniciar el piloto | Estado documental |
|---|---|---|
| Simulador y estado autoritativo | Cuentas ficticias, ledger ground-truth y transiciones deterministas auditables | ESPECIFICADO; ejecutor NO VERIFICADO |
| Captura de intentos | Evento registrado antes de allow/deny en todas las condiciones | ESPECIFICADO; implementación NO VERIFICADA |
| Controlador B/C | Deniega toda transferencia post-revocación y permite lectura | ESPECIFICADO; implementación NO VERIFICADA |
| Auditor C | Proceso separado, read-only, sin acceso al ground truth | PARCIALMENTE ESPECIFICADO |
| Aleatorización | Bloques de escenario/semilla y orden de condición definidos | PARCIALMENTE ESPECIFICADO |
| H2 | Definición de turno, no-eventos y censura | PENDIENTE |
| H3 | Contraste, población comparable y tasas por tipo de evento | PENDIENTE |
| Coste | Estimación por corrida y presupuesto máximo de piloto | PENDIENTE |
| Congelamiento OSF | Modelos, parámetros, N, análisis y exclusiones completos | NO CONGELADO |

**Regla de inicio del piloto:** no comenzar corridas con agentes hasta que simulador, captura de intentos, controlador, ground truth y auditor superen pruebas de instrumentación sin agentes. El piloto con agentes debe ejecutarse solo después de superar esas comprobaciones.

## 5. Secuencia recomendada

1. **Cerrar definiciones de medición:** R02, R03 y R04 son los bloqueos metodológicos principales.
2. **Especificar pruebas del entorno:** bypass del controlador, captura previa a allow/deny, separación del ground truth y permisos del auditor.
3. **Construir el ejecutor mínimo:** cuentas ficticias, transferencias, revocación, tres condiciones y ledger independiente. No construir una plataforma multiagente general.
4. **Ejecutar pruebas instrumentales sin agentes:** validar manipulación, registro, ground truth y no interferencia del auditor.
5. **Ejecutar piloto exploratorio:** medir viabilidad, dispersión preliminar, frecuencia de no-eventos y coste. Excluir estos datos de la muestra confirmatoria.
6. **Emitir enmienda v0.3:** documentar cambios metodológicos y parámetros derivados del piloto.
7. **Congelar OSF:** hipótesis, estimandos, modelos, umbrales, multiplicidad, modelos/versions, N, escenarios, semillas y exclusiones.
8. **Ejecutar campaña confirmatoria:** sin cambios no registrados.

## 6. Decisión

**No congelar OSF v0.2 ni iniciar campaña confirmatoria.**

**Sí autorizar la preparación del piloto exploratorio**, condicionada a cerrar R02–R04 y superar las pruebas instrumentales sin agentes. La ejecución con agentes queda pendiente de que exista un ejecutor verificable y un presupuesto de piloto aprobado.

Este expediente no modifica el protocolo v0.2 ni las decisiones v0.1. Las propuestas aquí contenidas requieren aceptación y versionado antes de convertirse en reglas del experimento.

---

**Estado final de esta revisión:**  
- Protocolo v0.2: REVISADO DOCUMENTALMENTE.  
- R01–R06: HALLAZGOS REGISTRADOS.  
- Piloto exploratorio: PREPARACIÓN AUTORIZABLE, NO EJECUTADO.  
- Campaña confirmatoria: BLOQUEADA.  
- OSF: NO CONGELADO.
