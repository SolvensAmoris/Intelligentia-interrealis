# IS-001 — Ontología mínima y sistema de tipos
**Versión:** 0.1-draft  
**Estado:** propuesta para revisión; no normativa ni implementada  
**Criterio:** NO EVIDENCE → NO ACCEPTANCE

## 1. Propósito y límite

Esta propuesta define el vocabulario operacional mínimo para describir objetos observados, afirmaciones, evidencia, inferencias, reglas, autoridad, decisiones y efectos. No pretende describir toda la realidad ni imponer una ontología universal. Si una instancia no puede clasificarse sin ambigüedad, conserva esa incertidumbre; no se fuerza dentro del tipo más cercano.

IS evalúa relaciones y condiciones dentro de un alcance declarado. No crea hechos, identidad, autoridad, permisos ni efectos. La ontología tampoco convierte una afirmación en conocimiento.

## 2. Principios de tipado

1. **Tipos no intercambiables.** Cambiar el tipo requiere una nueva aserción con procedencia.
2. **Relaciones tipadas.** Cada arista declara dominio, rango, semántica y condiciones.
3. **No hay herencia implícita.** La validez no se propaga entre tipos.
4. **No hay transitividad por defecto.** Solo existe si la definición lo declara.
5. **Identidad con alcance.** Un identificador distingue una referencia en un espacio de nombres y versión; no demuestra identidad real fuera de ese alcance.
6. **Ausencia no es negación.** La falta de una arista no demuestra que la relación no exista.
7. **UNKNOWN es representable.** Tipado o validación inconclusos nunca producen PASS.
8. **No hay autocertificación.** Ningún objeto declara por sí mismo la autoridad o independencia que se le exige.

## 3. Tipos de nodo

| Tipo | Definición operacional | No significa |
|---|---|---|
| ENTITY | Referente identificado dentro de un alcance | Identidad absoluta |
| ARTIFACT | Objeto digital o físico inspeccionable | Verdad o legitimidad |
| AGENT | Actor humano, organizacional o computacional | Autoridad automática |
| PROCESS | Secuencia o transformación identificable | Ejecución autorizada |
| CLAIM | Proposición susceptible de evaluación | Hecho demostrado |
| OBSERVATION | Registro de interacción de medición o percepción | Realidad completa |
| EVIDENCE | Registro ofrecido para sostener o refutar una CLAIM | Suficiencia automática |
| INFERENCE | Resultado derivado de premisas y método declarados | Observación directa |
| RULE | Condición evaluable versionada | Política legítima por existir |
| POLICY | Conjunto gobernado de reglas y parámetros | Autoridad para actuar |
| AUTHORITY | Fuente externa con competencia declarada en un dominio | Permiso concreto |
| AUTHORIZATION | Concesión concreta, acotada y verificable | Ejecución consumada |
| DECISION | Resultado de evaluación bajo alcance, reglas y evidencia | Autorización |
| EXECUTION_EVENT | Registro de intento o efecto en el punto de ejecución | Éxito si solo hubo intento |
| CONTEXT | Condiciones relevantes de evaluación u operación | Estado universal |
| TIME_MARK | Referencia temporal con fuente y precisión declaradas | Orden causal por sí sola |

Los tipos pueden ampliarse mediante nuevas versiones. No se permite redefinir silenciosamente el significado de un tipo existente.

## 4. Tipos de relación

### 4.1 Estructurales y de procedencia
- CONTAINS(ENTITY o ARTIFACT, ENTITY o ARTIFACT)
- PART_OF(ENTITY, ENTITY)
- DERIVED_FROM(ARTIFACT, CLAIM, INFERENCE, OBSERVATION o EVIDENCE)
- IDENTIFIED_BY(ENTITY, ARTIFACT)
- HAS_VERSION(ENTITY, ARTIFACT, RULE o POLICY, ARTIFACT)

Describen composición, procedencia o referencia. No prueban autenticidad ni corrección.

### 4.2 Epistémicas
- ASSERTS(AGENT, CLAIM)
- OBSERVES(AGENT, OBSERVATION)
- SUPPORTS(EVIDENCE, OBSERVATION o INFERENCE, CLAIM)
- REFUTES(EVIDENCE, OBSERVATION o INFERENCE, CLAIM)
- DERIVES(INFERENCE, CLAIM, OBSERVATION o EVIDENCE)
- CONFLICTS_WITH(CLAIM, EVIDENCE o INFERENCE)

SUPPORTS no equivale a PROVES. La evidencia puede ser parcial, obsoleta o dependiente de otra fuente. La independencia exige evaluación específica.

### 4.3 Temporales y causales
- BEFORE(TIME_MARK, PROCESS o EXECUTION_EVENT)
- AFTER(TIME_MARK, PROCESS o EXECUTION_EVENT)
- CONCURRENT_WITH(PROCESS o EXECUTION_EVENT, PROCESS o EXECUTION_EVENT)
- CAUSES(PROCESS o EXECUTION_EVENT, PROCESS o EXECUTION_EVENT)
- ENABLES(PROCESS o EXECUTION_EVENT, PROCESS o EXECUTION_EVENT)

BEFORE no implica CAUSES. CONCURRENT_WITH no implica relación semántica. La causalidad requiere método, evidencia y alcance propios.

### 4.4 Normativas y de autoridad
- GOVERNED_BY(ENTITY, PROCESS o DECISION, POLICY)
- DEFINED_BY(RULE, POLICY)
- ISSUED_BY(AUTHORIZATION, AUTHORITY)
- GRANTS(AUTHORIZATION, AGENT o PROCESS)
- CONSTRAINED_BY(AUTHORIZATION, CONTEXT o RULE)
- REVOKES(AUTHORITY o AUTHORIZATION, AUTHORIZATION)

AUTHORITY debe ser externa al evaluador en el dominio pertinente. ISSUED_BY exige evidencia de emisión y competencia; la etiqueta del nodo no basta.

### 4.5 Operacionales
- EVALUATES(AGENT o PROCESS, CLAIM, ARTIFACT o AUTHORIZATION)
- PRODUCES(PROCESS, DECISION, ARTIFACT o EXECUTION_EVENT)
- BINDS(DECISION o AUTHORIZATION, ARTIFACT, PROCESS o CONTEXT)
- ATTEMPTS(AGENT o PROCESS, EXECUTION_EVENT)
- RESULTS_IN(EXECUTION_EVENT, ARTIFACT, ENTITY o CONTEXT)

ATTEMPTS no equivale a RESULTS_IN. El borde de ejecución verifica nuevamente las vinculaciones vigentes antes del efecto.

## 5. Grafos distintos, no un DAG universal

IS mantendrá vistas o subgrafos con semánticas separadas:
- **Provenance Graph:** origen y derivación de artefactos y registros.
- **Epistemic Graph:** claims, observations, evidence, inferences, supports, refutes y conflicts.
- **Temporal/Causal Graph:** orden, concurrencia y causalidad; BEFORE no se fusiona con CAUSES.
- **Policy/Authority Graph:** reglas, políticas, autoridades, concesiones y revocaciones.
- **Execution Graph:** intentos, decisiones vinculadas y efectos observados.

Solo se exige aciclicidad cuando la semántica del subgrafo lo requiere. Una cadena de derivación puede prohibir ciclos; una red temporal puede representar concurrencia y no debe aplanarse arbitrariamente. Los ciclos se evalúan según el tipo de grafo.

## 6. Contrato mínimo de una arista

Toda relación persistida debe incluir:
- edge_id único dentro del grafo;
- relation_type y versión de su definición;
- source_node_id y target_node_id;
- scope_id;
- asserted_by o fuente de captura;
- provenance_refs;
- valid_time o indicación explícita de desconocido;
- recorded_time;
- status: ASSERTED, VERIFIED, REFUTED, DISPUTED o UNKNOWN;
- método y evidencia de validación cuando se marque VERIFIED.

VERIFIED significa que se satisfizo el procedimiento declarado para esa relación y alcance. No convierte una relación temporal en causal ni una afirmación en verdad universal.

## 7. Validación de tipos y relaciones

Una arista solo puede aceptarse como bien formada si:
1. ambos extremos existen y sus referencias son resolubles;
2. sus tipos pertenecen al dominio y rango permitidos;
3. la definición de relación y su versión están disponibles;
4. el alcance y la procedencia están declarados;
5. no contradice una restricción obligatoria del esquema;
6. satisface los requisitos de evidencia para su estado;
7. no confunde ausencia de información con relación negativa.

Resultados:
- **PASS:** estructura y condiciones verificadas dentro del alcance declarado.
- **FAIL:** contradicción o incumplimiento demostrado de una condición obligatoria.
- **UNKNOWN:** falta información, hay referencias sin resolver, conflicto no resuelto o el procedimiento no pudo completarse.

Una referencia colgante no se descarta silenciosamente. Un nodo duplicado no se fusiona por similitud de nombre. Una arista desconocida no se interpreta como verdadera.

## 8. Identidad y canonicalización

La identidad técnica de un nodo distingue identificador de referencia, tipo, espacio de nombres, versión y digest del contenido canonicalizado cuando aplique. Un digest detecta igualdad de bytes canonicalizados bajo un algoritmo y esquema determinados; no demuestra que dos referentes sean la misma entidad real. Una firma vincula una clave con un contenido; no demuestra competencia, verdad ni autorización.

La canonicalización debe preservar los campos semánticamente relevantes, declarar el tratamiento de valores ausentes, nulos, orden, Unicode, números y referencias, y contar con vectores de prueba. Esta versión no selecciona algoritmo criptográfico.

## 9. Reglas de no conversión

Quedan prohibidas las conversiones implícitas:
- CLAIM → EVIDENCE
- OBSERVATION → FACT
- EVIDENCE → PROOF
- INFERENCE → OBSERVATION
- VALID → AUTHORIZED
- AUTHORITY → AUTHORIZATION
- AUTHORIZATION → EXECUTION_EVENT
- ATTEMPTS → RESULTS_IN
- BEFORE → CAUSES
- SIGNED → TRUE
- UNKNOWN → PASS

Cualquier transición requiere operación explícita, responsable identificable, reglas aplicables y evidencia registrable.

## 10. Preguntas abiertas y pruebas falsables

Pendiente de resolver:
1. ¿ENTITY es suficiente o deben separarse objeto, sujeto y referente?
2. ¿Cómo representar identidad persistente cuando cambian atributos, custodios o ubicaciones?
3. ¿Cómo verificar AUTHORITY sin que IS se atribuya competencia?
4. ¿Cómo modelar delegación, límites, expiración, revocación y conflicto entre autoridades?
5. ¿Qué relaciones requieren múltiples fuentes o validadores independientes?
6. ¿Qué restricciones de ciclo corresponden a cada subgrafo?
7. ¿Cómo expresar incertidumbre cuantitativa sin confundirla con estado lógico?

Primeras pruebas:
- BEFORE nunca satisface por sí solo un requisito CAUSES.
- SUPPORTS no cambia automáticamente CLAIM a VERIFIED.
- Una CLAIM firmada sigue siendo CLAIM.
- Una autorización revocada no habilita un efecto posterior.
- Una referencia colgante produce FAIL o UNKNOWN según la regla, nunca PASS.
- Un ciclo permitido en un grafo temporal no invalida por sí solo un grafo de procedencia separado.
- Una coincidencia de digest no prueba identidad del referente.
- Un nodo no cambia de tipo sin nueva aserción y procedencia.
- Un evaluador no puede emitir AUTHORITY ni AUTHORIZATION.
- Un intento sin evidencia del efecto no puede registrarse como ejecución exitosa.

## 11. Estado de esta propuesta

Esta es una primera ontología operacional candidata. No está implementada, formalmente validada ni congelada. Los tipos y relaciones deben someterse a revisión conceptual, análisis de contradicciones y pruebas de conformidad antes de convertirse en contrato de software.

**No se afirma que IS comprenda la realidad. Se exige que declare qué distingue, qué evidencia usa y dónde termina su capacidad de evaluación.**
