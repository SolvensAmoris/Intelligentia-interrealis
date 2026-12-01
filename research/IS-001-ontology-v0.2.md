# IS-001 — Ontología operacional y sistema de tipos

**Versión:** 0.2-draft  
**Estado:** propuesta revisada; no normativa, no implementada y no congelada  
**Base:** IS-001 v0.1 + prueba de estrés con Error Mathematics y chip-4-elementos  
**Criterio:** NO EVIDENCE → NO ACCEPTANCE

## 1. Propósito, alcance y límite

Esta ontología define un vocabulario operacional versionado para describir referentes, artefactos, afirmaciones, mediciones, modelos, pruebas, inferencias, reglas, autoridad, decisiones y efectos. No pretende describir toda la realidad ni imponer una ontología universal. Si una instancia no puede clasificarse con la información disponible, el sistema conserva UNKNOWN y solicita resolución; no la fuerza dentro del tipo más cercano.

IS evalúa objetos y relaciones dentro de un propósito, dominio y alcance declarados. No crea hechos, identidad real, autoridad, permisos ni efectos. La clasificación ontológica no demuestra verdad; la integridad criptográfica no demuestra autoría ni competencia; una evaluación no se convierte en autorización.

## 2. Principios invariantes

1. **Tipos no intercambiables:** cambiar de tipo requiere un acto explícito, nueva aserción y procedencia.
2. **Relaciones tipadas:** cada relación tiene aridad, dominio, rango, semántica y versión inequívocos.
3. **No herencia ni transitividad implícitas.**
4. **Ausencia no es negación:** no encontrar una relación no demuestra que no exista.
5. **UNKNOWN es un resultado legítimo:** no equivale a PASS, FAIL ni ausencia de fenómeno.
6. **Evidencia con procedencia:** cada evidencia declara qué afirmación pretende sostener o refutar y mediante qué método.
7. **Alcance explícito:** toda evaluación, prueba, autorización y resultado se limita a un dominio identificable.
8. **No autocertificación:** el evaluador no crea ni amplía su autoridad, propósito o reglas.
9. **Separación de estados:** conformidad estructural, suficiencia probatoria, resultado experimental, autorización y efecto son dimensiones independientes.
10. **No conversión semántica silenciosa:** firma, digest, validez, evidencia y autorización no son equivalentes.

## 3. Sistema de tipos

Los tipos siguientes son clases operacionales. Un repositorio puede definir subtipos versionados, pero no cambiar la semántica de un tipo existente sin una nueva versión del esquema.

### 3.1 Referentes, agentes y artefactos

| Tipo | Definición operacional | Restricción |
|---|---|---|
| ENTITY | Referente dentro de un dominio de identificación | No implica identidad absoluta |
| OBJECT | Cosa física, digital o conceptual que puede ser referida | No implica que haya sido observada |
| AGENT | Actor humano, organizacional o computacional | No implica autoridad |
| INSTRUMENT | Instrumento o sensor usado para medir/observar | Requiere identidad y configuración |
| ARTIFACT | Objeto digital/físico inspeccionable o preservado | No implica autenticidad ni verdad |
| DATASET | Colección de datos con esquema y procedencia | No implica representatividad |
| CONTEXT | Condiciones relevantes para una operación o evaluación | Debe tener alcance definido |
| TIME_REFERENCE | Referencia temporal con escala, fuente y precisión | No implica causalidad |
| CODE_REVISION | Identificador inmutable de una revisión de código | No demuestra que el código se ejecutó |

### 3.2 Epistémicos y científicos

| Tipo | Definición operacional | Restricción |
|---|---|---|
| CLAIM | Proposición susceptible de evaluación | No es evidencia |
| HYPOTHESIS | CLAIM provisional con condiciones de contraste | Debe declarar alcance y criterios |
| PREDICTION | Resultado esperado derivado de una hipótesis/modelo | No es observación |
| OBSERVATION | Registro de observación o interacción de medición | No es la realidad completa |
| MEASUREMENT | Resultado de un procedimiento de medición aplicado a un mensurando | Requiere método, unidad y trazabilidad |
| EVIDENCE | Artefacto, dato o registro ofrecido para evaluar una CLAIM | Su fuerza probatoria se evalúa aparte |
| EVIDENCE_BUNDLE | Conjunto estructurado de evidencias y sus vínculos | Cada componente conserva procedencia |
| INFERENCE | Resultado derivado de premisas y método declarados | No es observación directa |
| RESULT | Salida de un test, análisis o procedimiento | Debe indicar el procedimiento y alcance |
| COUNTEREXAMPLE | Caso que contradice una proposición universal bajo sus condiciones | No refuta más allá de su dominio lógico |
| UNCERTAINTY_MODEL | Modelo de incertidumbre y sus componentes | No se reduce a un único score |

### 3.3 Modelos, experimentos y metrología

| Tipo | Definición operacional | Restricción |
|---|---|---|
| MODEL | Representación formal o computacional de un sistema | No es el sistema modelado |
| SIMULATION_RUN | Ejecución de un modelo con código y parámetros identificados | Evidencia sobre esa simulación, no sobre el sistema físico por sí sola |
| PHYSICAL_SYSTEM | Sistema físico objeto de estudio | No equivale a su modelo |
| EXPERIMENTAL_PROTOCOL | Procedimiento versionado con condiciones y criterios | Puede estar diseñado sin haberse ejecutado |
| PREREGISTRATION_EVENT | Registro previo e identificable de protocolo/plan | Digest no demuestra autoría ni cumplimiento |
| PHYSICAL_RUN | Ejecución experimental sobre un sistema físico | Requiere registro de condiciones reales |
| MEASURAND | Magnitud o propiedad que se pretende medir | Debe definirse operacionalmente |
| REFERENCE | Referente, patrón o valor de comparación | No implica exactitud absoluta |
| CALIBRATION_RECORD | Registro de calibración de un instrumento | Alcance, fecha e incertidumbre obligatorios |
| MEASUREMENT_PROCEDURE | Método de adquisición y procesamiento | Debe identificar versión y parámetros |
| PARAMETER_SET | Parámetros concretos usados por un modelo/proceso | No confundir con dominio completo |

### 3.4 Matemáticas y construcción formal

| Tipo | Definición operacional | Restricción |
|---|---|---|
| MATHEMATICAL_STATEMENT | Enunciado formal con lenguaje y supuestos | No implica demostrabilidad |
| THEOREM | Enunciado aceptado como teorema bajo un sistema formal declarado | Requiere prueba válida en ese sistema |
| PROOF | Derivación formal o argumento identificado como prueba | Validez depende del sistema y verificador |
| CONSTRUCTION | Objeto o procedimiento matemático construido | No es teorema por existir |
| CONNECTOR | Construcción que relaciona dominios/estructuras | Requiere condiciones de compatibilidad |
| ASSEMBLY | Composición explícita de componentes formales | No hereda validez si falla una premisa |

### 3.5 Normativos, evaluación y ejecución

| Tipo | Definición operacional | Restricción |
|---|---|---|
| RULE | Condición evaluable, versionada e identificable | No es legítima por existir |
| POLICY | Conjunto gobernado de RULES, parámetros y vigencia | No es autoridad |
| AUTHORITY | Fuente externa con competencia en un dominio | La competencia requiere evidencia independiente |
| AUTHORIZATION | Concesión concreta emitida por una AUTHORITY | Propósito y alcance obligatorios |
| COMPARISON | Acto que compara dos o más referentes bajo condiciones y método | No atribuye diferencia intrínseca al objeto |
| ASSESSMENT | Acto de evaluación de una relación, evidencia, claim o registro | Identifica evaluador, método, reglas y alcance |
| DECISION | Resultado de una evaluación bajo reglas y evidencia | No es autorización |
| EXECUTION_ATTEMPT | Intento de realizar una operación | No prueba que hubo efecto |
| EXECUTION_EFFECT | Efecto constatado en un sistema/recurso | Requiere evidencia del efecto |
| EXECUTION_RECORD | Registro del intento, resultado, parámetros y efectos | No prueba por sí solo veracidad de sus campos |

## 4. Gramática normativa de relaciones

### 4.1 Aristas binarias

En esta versión, toda arista ordinaria es **estrictamente binaria**. Su firma tiene exactamente dos extremos: `source_type` y `target_type`. Los calificadores (método, tiempo, alcance, confianza, unidades, procedencia, rol, etc.) son atributos tipados de la arista, nunca extremos ocultos.

Forma abstracta:

```text
Edge = {
  edge_id, relation_type, relation_version,
  source_node_id, target_node_id,
  scope_id, asserted_by, provenance_refs,
  qualifiers, recorded_at, valid_time,
  assertion_status
}
```

Cada definición de relación debe declarar `source_type`, `target_type`, cardinalidad, si admite autorrelación, restricciones de ciclo, reglas de transitividad (por defecto: ninguna) y requisitos de evidencia para cada evaluación.

### 4.2 Relaciones n-arias

Una relación que necesite tres o más participantes se representa mediante un nodo de evento/acto reificado y aristas binarias hacia sus participantes. No se permiten firmas abreviadas como `SUPPORTS(EVIDENCE, OBSERVATION, CLAIM)`.

Ejemplo: una comparación entre X e Y bajo método M se representa con un nodo COMPARISON y aristas `HAS_LEFT_OPERAND`, `HAS_RIGHT_OPERAND`, `USES_REFERENCE`, `USES_METHOD`, `OCCURS_UNDER` y `YIELDS_RESULT`. Una medición se representa con MEASUREMENT vinculada al mensurando, instrumento, procedimiento, dataset y tiempo.

### 4.3 Catálogo inicial de relaciones binarias

| Relación | Origen → destino | Semántica |
|---|---|---|
| ASSERTS | AGENT → CLAIM | El agente afirma la proposición |
| OBSERVES | AGENT → OBSERVATION | El agente registra una observación |
| MEASURES | INSTRUMENT → MEASURAND | El instrumento se usa para medir el mensurando |
| USES_INSTRUMENT | MEASUREMENT → INSTRUMENT | Identifica instrumento usado |
| USES_PROCEDURE | MEASUREMENT → MEASUREMENT_PROCEDURE | Identifica procedimiento |
| CALIBRATED_BY | INSTRUMENT → CALIBRATION_RECORD | Vincula calibración declarada |
| SUPPORTS | EVIDENCE → CLAIM | Evidencia apoya una claim en alcance declarado |
| REFUTES | EVIDENCE → CLAIM | Evidencia contradice una claim en alcance declarado |
| DERIVED_FROM | ARTIFACT/INFERENCE/RESULT → ARTIFACT/OBSERVATION/CLAIM | Procedencia derivativa explícita |
| CONFLICTS_WITH | CLAIM/EVIDENCE/INFERENCE → CLAIM/EVIDENCE/INFERENCE | Incompatibilidad declarada, no resuelta automáticamente |
| SIMULATES | MODEL → PHYSICAL_SYSTEM | El modelo representa el sistema físico |
| EXECUTES_MODEL | SIMULATION_RUN → MODEL | La ejecución usa el modelo |
| TESTS | RESULT → HYPOTHESIS | El resultado procede de un test de la hipótesis |
| PREDICTS | HYPOTHESIS/MODEL → PREDICTION | Deriva una predicción |
| PROVES | PROOF → MATHEMATICAL_STATEMENT | La prueba pretende demostrar el enunciado en un sistema formal |
| USES_PREMISE | PROOF → MATHEMATICAL_STATEMENT | Premisa usada en la prueba |
| REQUIRES | CONNECTOR/ASSEMBLY → MATHEMATICAL_STATEMENT/CONSTRUCTION | Condición requerida |
| COMPATIBLE_WITH | CONSTRUCTION/CONNECTOR → CONSTRUCTION/CONNECTOR | Compatibilidad bajo condiciones declaradas |
| GOVERNED_BY | PROCESS/DECISION → POLICY | Política aplicable |
| DEFINED_BY | RULE → POLICY | La regla pertenece a una política |
| ISSUED_BY | AUTHORIZATION → AUTHORITY | Fuente emisora declarada |
| GRANTS_TO | AUTHORIZATION → AGENT/PROCESS | Beneficiario o proceso autorizado |
| BINDS_TO | DECISION/AUTHORIZATION → ARTIFACT/PROCESS/CONTEXT | Vinculación de alcance |
| REVOKES | AUTHORITY/AUTHORIZATION → AUTHORIZATION | Revocación de concesión |
| ATTEMPTS | AGENT/PROCESS → EXECUTION_ATTEMPT | Actor intenta operación |
| RESULTS_IN | EXECUTION_ATTEMPT → EXECUTION_EFFECT | Efecto atribuido al intento |

Esta tabla es un catálogo inicial, no una lista exhaustiva. Las alternativas de tipos separadas por `/` indican un conjunto explícito de tipos permitidos para ese extremo, no una aridad adicional.

## 5. Actos reificados obligatorios

### 5.1 COMPARISON

Una COMPARISON debe vincular al menos dos operandos, una referencia o regla de comparación cuando aplique, condiciones, método, unidad/representación, responsable, tiempo y resultado. El resultado puede ser DIFFERENCE, ERROR_ESTIMATE, MATCH, NON_COMPARABLE o UNKNOWN. `ERROR` no se modela por defecto como propiedad intrínseca de un objeto aislado: es resultado de comparar referentes bajo condiciones y método declarados.

### 5.2 MEASUREMENT

Una MEASUREMENT debe vincular MEASURAND, INSTRUMENT, CALIBRATION_RECORD cuando aplique, MEASUREMENT_PROCEDURE, unidad, valor/dataset, tiempo de adquisición, tiempo de registro y UNCERTAINTY_MODEL. Debe distinguirse el efecto del instrumento sobre el sistema físico del efecto del instrumento/proceso sobre el dato medido.

### 5.3 ASSESSMENT

Un ASSESSMENT debe incluir sujeto evaluado, evaluador, independencia declarada, método/procedimiento, versión de reglas, evidencia consultada, alcance, resultado por dimensión, razones y tiempo. `VERIFIED` no es una propiedad que un nodo o arista se autoasigne; es la conclusión de un ASSESSMENT identificable y reproducible dentro de su alcance.

## 6. Alcance formal y cobertura

Un alcance no es una etiqueta libre ni un CONTEXT genérico. Se modela como dominio estructurado:

- `C` = dominio declarado por protocolo o especificación;
- `E` = conjunto de puntos completos efectivamente ejecutados;
- `A` = subconjunto de puntos/resultados que se pretende aceptar o reportar como respaldados.

Para el contrato de cobertura experimental de chip-4-elementos, deben cumplirse `E ⊆ C` y `A ⊆ E`. Cada punto es una tupla completa sobre dimensiones declaradas. No se infieren combinaciones por producto cartesiano de valores marginales.

Ejemplo: si se ejecutaron `(alpha=0.1, temp=18)` y `(alpha=0.3, temp=25)`, no se considera ejecutado `(alpha=0.1, temp=25)`.

**Importante:** `A` aquí significa alcance aceptado/reportable, no permiso legal u operativo. El alcance de una autorización de ejecución se representa por separado como `X`; debe satisfacer `X ⊆ C` antes del intento, y el borde de ejecución debe comprobar que la operación concreta pertenece a `X`. No se exige `X ⊆ E` antes de ejecutar, pues eso sería circular. Después de la ejecución, la evidencia resultante determina qué subconjunto puede formar parte de `A`.

Los dominios deben declarar dimensiones, tipos de valores, unidades, restricciones, versión, enumeración o regla de pertenencia, y método de comparación. Un conjunto incompleto o con dimensiones incompatibles produce UNKNOWN o FAIL según la regla explícita; nunca se amplía por inferencia silenciosa.

## 7. Estados ortogonales

Un solo campo `status` no puede representar todas las dimensiones. Cada objeto/acto puede tener un vector de estados independientes:

| Eje | Valores iniciales | Pregunta que responde |
|---|---|---|
| SCHEMA_VALIDATION | VALID, INVALID, INCOMPLETE, PENDING, REJECTED | ¿La estructura cumple el esquema? |
| EVIDENCE_ADEQUACY | ADEQUATE, INADEQUATE, CONFLICTED, UNKNOWN, NOT_ASSESSED | ¿La evidencia basta para la pregunta concreta? |
| HYPOTHESIS_OUTCOME | SUPPORTED, FAILED, INDETERMINATE, NOT_EVALUATED | ¿Qué resultado obtuvo la hipótesis bajo el test? |
| AUTHORIZATION_STATE | AUTHORIZED, DENIED, EXPIRED, REVOKED, NOT_REQUESTED, UNKNOWN | ¿Existe concesión vigente para esta operación? |
| EXECUTION_STATE | NOT_ATTEMPTED, ATTEMPTED, EFFECT_CONFIRMED, NO_EFFECT_CONFIRMED, UNKNOWN_EFFECT | ¿Qué se sabe del efecto? |
| RELATION_ASSESSMENT | VERIFIED, REFUTED, DISPUTED, UNKNOWN, NOT_ASSESSED | ¿Qué concluyó la evaluación de esta relación? |

Los valores no se convierten entre ejes. `INVALID` no significa que una hipótesis haya fallado; `FAILED` no significa que el registro sea inválido; `AUTHORIZED` no significa que se ejecutó; `ATTEMPTED` no significa que el efecto ocurrió. `UNKNOWN_EFFECT` se usa cuando no puede determinarse si el efecto ocurrió, especialmente tras timeout o pérdida de conexión.

PASS/FAIL/UNKNOWN puede utilizarse como resultado local de una regla concreta, pero no como estado universal del objeto o del sistema.

## 8. Autorización con finalidad y autoridad externa

Una AUTHORIZATION debe vincular explícitamente:

- `purpose` y `operation`;
- `subject` y `resource`;
- `scope` y restricciones;
- `issuer` y evidencia de competencia de AUTHORITY;
- fundamento normativo/contractual aplicable;
- fecha de emisión, inicio, expiración y revocación;
- identificador, versión y mecanismo de verificación;
- condiciones de delegación, si existe.

Una cadena `authorized_by`, firma o digest no acredita por sí solo competencia del emisor. La autorización de publicación, de experimentación y de ejecución son propósitos diferentes. Una autorización para publicar un resultado no autoriza a ejecutar el experimento; una autorización experimental no concede automáticamente facultad para modificar recursos externos.

IS puede verificar consistencia y evidencia de una autorización, pero no puede crear AUTHORITY ni emitir AUTHORIZATION. El verificador de borde debe comprobar vigencia, revocación, operación, recurso, sujeto, propósito, alcance y vinculación con la decisión inmediatamente antes del efecto.

## 9. Grafos separados por semántica

Se mantienen subgrafos/vistas distintos:

1. **Provenance Graph:** origen, custodia y derivación de artefactos/datos.
2. **Epistemic Graph:** claims, hipótesis, observaciones, evidencia, inferencias y resultados.
3. **Measurement Graph:** mensurandos, instrumentos, calibración, procedimientos, mediciones e incertidumbre.
4. **Formal Proof Graph:** enunciados, supuestos, teoremas, pruebas, construcciones y conectores.
5. **Scope/Coverage Graph:** dominios, dimensiones, puntos ejecutados y alcances aceptados.
6. **Temporal/Causal Graph:** tiempos, concurrencia, procesos y causalidad.
7. **Policy/Authority Graph:** reglas, políticas, autoridades, concesiones y revocaciones.
8. **Execution Graph:** intentos, decisiones vinculadas, efectos y registros.

No existe un DAG universal. La aciclicidad se exige solo donde la semántica lo requiera. `BEFORE` no implica `CAUSES`; `DERIVED_FROM` no implica `CAUSES`; `REQUIRES` no implica `PROVES`. Ciclos temporales, de dependencia, de identidad o de derivación se evalúan bajo reglas diferentes.

## 10. Tiempo y medición temporal

Cada marca temporal debe declarar fuente de reloj, escala/zona, resolución, incertidumbre y tipo de tiempo: tiempo del fenómeno, adquisición, procesamiento, registro o evaluación. Dos intervalos temporales cuya incertidumbre se solapa no justifican `BEFORE` estricto. El orden de registros no demuestra orden de fenómenos ni causalidad.

## 11. Identidad, digest y firma

La identidad técnica de un registro distingue identificador, tipo, espacio de nombres, versión y digest del contenido canonicalizado cuando aplique. Un digest demuestra igualdad de bytes canonicalizados bajo un esquema/algoritmo dados, no identidad real del referente. Una firma vincula una clave con un contenido, pero no prueba que el firmante tenga competencia, que el contenido sea verdadero o que la operación esté autorizada.

La canonicalización debe definir campos obligatorios, ausentes/nulos, orden, Unicode, números, unidades, referencias y extensiones. Debe tener vectores de prueba. Esta versión no elige algoritmo criptográfico.

## 12. Reglas de no conversión

Se prohíben las conversiones implícitas:

- CLAIM → EVIDENCE;
- OBSERVATION → FACT;
- SIMULATION_RUN → PHYSICAL_RUN;
- MEASUREMENT → TRUTH;
- EVIDENCE → PROOF;
- INFERENCE → OBSERVATION;
- DIGEST_MATCH → ENTITY_IDENTITY;
- SIGNED → TRUE;
- VALID → AUTHORIZED;
- AUTHORITY → AUTHORIZATION;
- AUTHORIZATION → EXECUTION_EFFECT;
- ATTEMPTED → EFFECT_CONFIRMED;
- BEFORE → CAUSES;
- UNKNOWN → PASS;
- FAILED → INVALID.

Cualquier transición exige operación explícita, responsable, regla aplicable, alcance y evidencia registrable.

## 13. Casos de aceptación adversarial

La v0.2 no se considera apta para implementar hasta que un futuro conjunto de conformidad pruebe, como mínimo:

1. Cambiar referencia o método puede cambiar ERROR_ESTIMATE sin cambiar el objeto comparado.
2. Cambiar calibración/instrumento se distingue de un cambio físico del sistema.
3. Una salida de SIMULATION_RUN no se acepta como OBSERVATION de PHYSICAL_SYSTEM.
4. Un digest de protocolo alterado no satisface el prerregistro original.
5. Dos puntos diagonales ejecutados no autorizan combinaciones cruzadas no ejecutadas.
6. Un resultado experimental FAILED puede ser estructuralmente VALID y publicable bajo autorización de publicación.
7. Una autorización con emisor opaco no se considera verificada.
8. Sensibilidad instrumental insuficiente produce INDETERMINATE, no refutación absoluta.
9. Una prueba formal y una simulación numérica tienen respaldos tipados diferentes.
10. Un conector falla si no se cumplen sus supuestos, aunque los nombres de los tipos coincidan.
11. INVALID estructural y FAILED experimental permanecen en ejes separados.
12. Relojes no sincronizados con incertidumbre solapada no generan BEFORE estricto.
13. Una evaluación VERIFIED identifica evaluador, procedimiento, reglas, evidencia y alcance.
14. El evaluador no puede modificar propósito/reglas ni emitir autoridad o permiso.
15. Tras timeout con resultado del efecto desconocido, el estado es UNKNOWN_EFFECT, no NO_EFFECT_CONFIRMED.

## 14. Estado y decisiones pendientes

Esta versión incorpora las distinciones encontradas en Error Mathematics y chip-4-elementos, pero sigue siendo propuesta. Antes de congelarla deben resolverse:

1. ¿Qué subtipos de OBJECT/ENTITY requieren identidad persistente y cuáles solo referencia local?
2. ¿Qué formalismo se usará para dominios y conjuntos de cobertura: esquema declarativo, tipos algebraicos o ambos?
3. ¿Qué nivel de independencia debe tener un ASSESSMENT respecto del objeto, agente, evidencia e infraestructura evaluados?
4. ¿Cómo se verifica la competencia de AUTHORITY en distintos dominios jurídicos/técnicos sin que IS la autoemita?
5. ¿Cómo se modelan incertidumbre, dependencia y correlación entre evidencias sin reducirlas a scores arbitrarios?
6. ¿Qué sistema formal y verificador definen la validez de PROOF?
7. ¿Qué ciclos se permiten en cada subgrafo y cómo se reportan ciclos no resolubles?

**Dictamen:** v0.2 corrige los defectos P0 de la propuesta anterior y amplía el vocabulario para representar los dos repositorios de estrés. No demuestra que la ontología sea completa ni correcta. El siguiente paso es convertir los 15 casos de aceptación en fixtures de conformidad independientes del motor y comprobar que el esquema los expresa sin ambigüedad.

**NO EVIDENCE → NO ACCEPTANCE.**