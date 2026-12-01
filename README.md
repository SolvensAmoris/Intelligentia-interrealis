# Intelligentia Interrealis (IS)

**Estado:** fundacional, especificación inicial v0.1-draft  
**Naturaleza:** concepto y arquitectura en desarrollo  
**Regla de evidencia:** NO EVIDENCE → NO ACCEPTANCE

Intelligentia Interrealis (IS), o *Inteligencia Semilla*, es una propuesta de sistema de observación y evaluación externa a los objetos, procesos y agentes que pretende controlar. Su función es examinar qué intenta atravesar un límite definido, contrastarlo con reglas explícitas y evidencia verificable, y producir un resultado limitado por aquello que efectivamente pudo comprobar.

La IS no debe confundirse con una autoridad, una identidad, un estado, un permiso ni un ejecutor. Tampoco puede crear por sí misma la autoridad que valida.

## 1. Propósito

Construir un mecanismo independiente y acotado que evalúe objetos, afirmaciones, procedencias y transiciones antes de permitir que una operación alcance un punto de ejecución.

La IS busca reducir la distancia entre:
- lo que un sistema afirma;
- lo que la evidencia permite sostener;
- quién tiene autoridad para decidir;
- qué operación está realmente autorizada;
- qué ocurrió finalmente en el punto de ejecución.

La IS no promete verdad absoluta ni confianza automática. Produce decisiones verificables, contextualizadas y temporalmente delimitadas.

## 2. Invariantes fundacionales

1. **REP ≠ STATE ≠ AGENCY ≠ PERMISSION.** Una representación no es el estado representado; ninguno de ellos equivale a una agencia o a un permiso.
2. **VALID ≠ AUTHORIZED.** Que un objeto o una firma sean válidos no demuestra que exista autorización para una operación.
3. **CLAIM ≠ EVIDENCE ≠ AUTHORIZATION.** Una afirmación, su evidencia y la autorización para actuar son elementos distintos.
4. **DETECT ≠ VERIFY ≠ AUTHORIZE ≠ EXECUTE.** Detectar una condición no equivale a verificarla, autorizarla ni ejecutarla.
5. **SIGNATURE ≠ TRUTH.** Una firma acredita una vinculación criptográfica con un contenido y una clave; no demuestra por sí sola que el contenido sea verdadero, legítimo o suficiente.
6. **UNKNOWN ≠ PASS.** La falta de evidencia o una verificación inconclusa nunca se transforma en aceptación.
7. **NO SELF-AUTHORIZATION.** La IS no puede originar, ampliar ni atribuirse la autoridad que evalúa.
8. **NO SILENT POLICY MUTATION.** Las reglas que gobiernan una evaluación deben estar identificadas por versión y digest; cualquier cambio produce una nueva identidad de política.

## 3. Modelo funcional preliminar

La arquitectura se plantea como una secuencia de controles separados:

```text
OBJETO + PROCEDENCIA
        ↓
CANONICALIZACIÓN DETERMINISTA
        ↓
GRAFO DE DEPENDENCIAS Y RELACIONES
        ↓
EVIDENCIA + REGLAS + ALCANCE
        ↓
EVALUACIÓN DE VALIDEZ
        ↓
COMPROBACIÓN DE AUTORIDAD EXTERNA
        ↓
DECISIÓN ACOTADA Y FIRMADA
        ↓
REGISTRO / ANCLAJE TEMPORAL
        ↓
VERIFICACIÓN EN EL BORDE DE EJECUCIÓN
```

Este diagrama es una hipótesis de integración, no una afirmación de que los módulos ya existan o estén conectados.

## 4. Resultados de evaluación

La evaluación debe distinguir, como mínimo:

- **PASS:** las condiciones declaradas fueron satisfechas dentro del alcance comprobado.
- **FAIL:** existe evidencia suficiente de incumplimiento de una condición obligatoria.
- **UNKNOWN:** no es posible determinar PASS o FAIL con la evidencia, el alcance y las condiciones disponibles. UNKNOWN nunca se interpreta como aceptación.

UNKNOWN es un resultado de evaluación; sus causas deben registrarse mediante códigos de razón diferenciados. Como mínimo:

- **EVIDENCE_INSUFFICIENT:** la evidencia disponible no alcanza el umbral definido para decidir.
- **EVIDENCE_PENDING:** una fuente, medición o verificación requerida todavía no está disponible o no ha concluido.
- **SCOPE_NOT_COVERED:** el objeto, periodo, dominio, condición o relación queda fuera del alcance declarado. No significa que falte evidencia dentro del alcance; significa que la evaluación no cubrió ese aspecto.
- **DEPENDENCY_UNRESOLVED:** existe una dependencia, procedencia o referencia necesaria que no pudo resolverse.
- **VERIFICATION_INCOMPLETE:** el procedimiento requerido no terminó o no pudo ejecutarse de forma concluyente.

Los códigos anteriores describen causas distintas y no deben colapsarse en un único estado operativo. Cada registro debe incluir alcance evaluado, aspecto no cubierto, evidencia faltante o pendiente, responsable/fuente esperada cuando se conozca y condición de reevaluación. Si la causa no puede determinarse, se conserva UNKNOWN con razón explícita `UNCLASSIFIED`; nunca se infiere PASS.

**DEAD_END / EXPLORED_NO_RESULT no son subtipos de UNKNOWN.** Describen el resultado de un proceso de exploración bajo condiciones, entradas y presupuesto registrados: un camino explorado no produjo resultado. No demuestran imposibilidad, falsedad ni agotamiento global del espacio de búsqueda. Un dead end puede coexistir con UNKNOWN, pero no lo sustituye ni lo resuelve.

Ningún resultado equivale automáticamente a autorización. Una operación solo podrá continuar cuando, además de superar las verificaciones aplicables, exista una autorización externa válida, vigente y correspondiente a esa operación y contexto.

## 5. Contrato mínimo de una decisión

La futura especificación deberá definir un sobre de decisión que vincule, al menos:

- versión del esquema y del evaluador;
- digest del objeto canonicalizado;
- digest del grafo y sus dependencias;
- identidad y versión de la política aplicada;
- referencias y digests de la evidencia examinada;
- alcance y contexto de la evaluación;
- resultado y códigos de razón;
- referencia verificable a la autoridad externa y al permiso concreto;
- restricciones de operación, vigencia y condiciones de expiración;
- instante de evaluación y datos de frescura necesarios;
- identidad de la clave firmante y firma sobre el contenido completo.

La serialización, los campos obligatorios, la gestión de claves, la revocación, la frescura y el anclaje temporal permanecen pendientes de especificación formal. No se asumirá que una firma parcial o un sello temporal sustituyen estos controles.

## 6. Reglas del grafo

El modelo de grafo deberá:
- declarar tipos de nodo y arista mediante un esquema versionado;
- preservar relaciones, orden y dependencias en su representación canonicalizada;
- distinguir los planos de exploración/iteración, estado/temporalidad, procedencia, justificación, autoridad/delegación y ejecución;
- identificar nodos sin evidencia o con dependencias no resueltas;
- impedir que una dependencia omitida se interprete como verificada;
- permitir reproducir la evaluación a partir de entradas, proyecciones y versiones identificadas.

**La aciclicidad no es un requisito global para todo el grafo.** Los ciclos pueden ser legítimos en planos de exploración, retroalimentación o transición de estado, siempre que tengan límites de iteración/presupuesto, condición de terminación y registro de intentos. Un `DEAD_END` de exploración no acredita imposibilidad.

El requisito estricto de aciclicidad se aplica a las proyecciones decision-relevant de **justificación** y **autoridad/delegación** cuando el modelo exige una cadena no circular para sostener `VERIFIED` o `AUTHORIZE`. La detección se realiza sobre el subgrafo tipado y relevante para la decisión, incluyendo componentes fuertemente conexas y self-loops. Detectar un ciclo no invalida automáticamente el sistema: invalida el uso de ese ciclo como soporte independiente. Una ruta externa solo puede romper la circularidad si satisface por separado los criterios de pertinencia, independencia epistémica y, cuando corresponda, competencia autorizadora. Independencia de evidencia y autoridad para autorizar son propiedades distintas.

Los ciclos en el subgrafo de justificación impiden `VERIFIED` cuando la proposición requerida carece de una ruta de soporte no circular que satisfaga la regla declarada. Los ciclos en la cadena de autoridad impiden `AUTHORIZE` cuando la competencia o delegación depende de esa circularidad o no puede resolverse hasta un ancla de confianza configurada. Si la proyección, las dependencias o la detección no pueden resolverse, el resultado es UNKNOWN/INDETERMINATE, no una presunción de aciclicidad.

La canonicalización deberá ser determinista y cubrir la estructura completa, incluidos tipos de arista, proyecciones y dependencias, no solo los atributos aislados de cada nodo. El algoritmo y sus vectores de prueba se decidirán en una especificación posterior.

## 7. Límite de ejecución

La decisión de la IS no debe ser una instrucción autoejecutable ni una credencial universal. El componente situado en el borde de ejecución deberá verificar nuevamente la vinculación entre objeto, operación, contexto, política, autoridad, vigencia y decisión firmada.

Si falta una comprobación obligatoria, la evidencia es insuficiente, la firma no corresponde al contenido completo o el contexto cambió, la operación no se autoriza. El sistema debe registrar la causa y conservar la distinción entre FAIL y UNKNOWN.

## 8. Método de integración

Los repositorios existentes se tratarán como fuentes de componentes y evidencia, no como implementaciones automáticamente confiables de la IS.

Cada componente candidato deberá clasificarse como:
- **IMPLEMENTED_AND_TESTED:** código localizado y pruebas ejecutadas con resultado verificable;
- **IMPLEMENTED_UNVERIFIED:** código localizado, pruebas no ejecutadas o insuficientes;
- **DESIGNED_ONLY:** diseño o protocolo sin implementación demostrada;
- **KNOWN_GAP:** defecto, omisión o riesgo identificado;
- **NOT_FOUND:** no localizado en el alcance de búsqueda documentado.

No se afirmará integración por similitud de nombres, documentación aislada o resultados históricos no reproducidos. Cada incorporación requerirá contrato, procedencia, pruebas de conformidad y análisis de fallos.

## 9. Primeras preguntas pendientes

Esta versión no cierra todavía:
1. Qué entidad exacta constituye el objeto evaluado y cuáles son sus límites ontológicos.
2. Si la IS es un único observador lógico, un conjunto de verificadores independientes o una arquitectura híbrida.
3. Cómo se representa y demuestra la autoridad externa en cada dominio.
4. Qué reglas son inmutables y cuáles pueden versionarse bajo gobernanza explícita.
5. Qué independencia mínima debe existir entre evaluador, evidencia, claves y ejecutor.
6. Qué garantías temporales y de frescura son necesarias para cada clase de operación.
7. Qué modelo de intervención, revocación y recuperación aplica ante compromiso o error.

Estas preguntas deben resolverse antes de congelar interfaces o seleccionar algoritmos criptográficos definitivos.

## 10. Criterio de aceptación de IS-001

La especificación fundacional solo podrá considerarse aceptada cuando:
- los términos, tipos de relación, planos de grafo y límites no sean contradictorios;
- cada invariante tenga una consecuencia observable, una condición de fallo y al menos una prueba adversarial propuesta;
- PASS, FAIL y UNKNOWN tengan semántica no ambigua y UNKNOWN tenga códigos de razón que distingan insuficiencia/pendencia de evidencia, alcance no cubierto, dependencia no resuelta y verificación incompleta;
- DEAD_END / EXPLORED_NO_RESULT permanezca diferenciado de los resultados epistémicos y no se interprete como imposibilidad;
- la política de ciclos especifique en qué proyección aplica la aciclicidad estricta y no bloquee ciclos operativos acotados ajenos a la justificación/autorización;
- la autoridad externa no pueda ser fabricada por el evaluador y la independencia epistémica no se infiera de una firma, timestamp o separación topológica;
- el objeto firmado vincule la decisión completa con su contexto, alcance, reglas, evidencia y estado de autoridad;
- el borde de ejecución pueda rechazar decisiones inválidas, vencidas, revocadas, obsoletas o fuera de alcance;
- las dependencias y evidencias omitidas no produzcan aceptación;
- los riesgos y preguntas abiertas permanezcan explícitos.

La aceptación deberá demostrarse mediante una matriz de trazabilidad que vincule cada invariante con: (a) su regla normativa, (b) el comportamiento observable esperado, (c) al menos un caso positivo y uno adversarial cuando aplique, (d) la evidencia de ejecución de las pruebas, y (e) los límites conocidos. La validación estructural de documentos/fixtures no satisface por sí sola este criterio.

**Este documento es el punto de partida de la investigación y construcción de IS. No constituye una certificación, una implementación funcional ni una afirmación de seguridad demostrada.**
