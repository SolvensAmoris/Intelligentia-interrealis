# IS-001 — Prueba de estrés ontológica: Error Mathematics y chip-4-elementos

**Versión:** 0.1-draft  
**Estado:** análisis documental y contraste estático; no modifica repositorios fuente  
**Criterio:** NO EVIDENCE → NO ACCEPTANCE

## 1. Objetivo y alcance

Se contrasta la ontología candidata `research/IS-001-ontology-v0.1.md` con dos repositorios existentes:

- `SolvensAmoris/error-mathematics`, rama `main`, HEAD consultado `92e099b12c1ec3e6c266be82af21d54b25c006ae`.
- `SolvensAmoris/chip-4-elementos`, rama `main`, HEAD consultado `8d6a4d4bff242ff7a481426913f31b9b66fc1e70`.

El propósito no es adaptar los repositorios a IS. Se buscan objetos, relaciones, estados y condiciones reales del trabajo existente que la ontología no pueda representar con precisión, o que represente de forma ambigua.

**Método:** lectura de README, documentos fundacionales, protocolos, esquemas, validadores, operadores y pruebas seleccionadas. No se ejecutaron suites durante esta revisión. Los resultados CI históricos de chip-4-elementos se comprobaron directamente en GitHub y se delimitan abajo. No se afirma verificación física.

## 2. Resultado ejecutivo

**La ontología v0.1 no supera todavía la prueba de estrés.** Sus distinciones fundacionales son útiles, pero su vocabulario y sus relaciones son insuficientes para describir dos clases de trabajo ya presentes: investigación metrológica/experimental y argumentos matemáticos formales; además, su modelo de autorización y sus estados no alcanzan la precisión del contrato epistemológico de chip-4-elementos.

No es necesario desechar la ontología. Sí es necesario revisarla antes de congelar tipos o implementar un parser.

## 3. Hallazgos en Error Mathematics

### EM-01 — El error no es siempre una entidad aislada
**Severidad: CRÍTICA para el modelo conceptual.**

`ERROR_THEORY.md` define provisionalmente el error como `Compare(X, Y | C, M)`: una diferencia entre objetos comparados bajo condiciones y método de medición/interpretación. Por tanto, ERROR depende de dos referentes, condiciones de comparación y método. El tipo ENTITY o ARTIFACT no expresa esta estructura.

**Contraejemplo:** una discrepancia cambia si cambia la referencia, el sistema de coordenadas, la ventana temporal o el procedimiento de medición, aunque el objeto físico no cambie.

**Revisión necesaria:** modelar `COMPARISON` como relación reificada o entidad de evento con `left_operand`, `right_operand`, `reference`, `conditions`, `measurement_method` y resultado. ERROR/DISCREPANCY debe ser un resultado tipado de esa comparación, no una propiedad intrínseca por defecto.

### EM-02 — Faltan objetos metrológicos explícitos
**Severidad: ALTA.**

Los principios P2 y P5, H003 y `MEASUREMENT_UNCERTAINTY.md` requieren representar mensurando, referencia, instrumento, calibración, sensor, muestreo, canal, procesamiento, incertidumbre, covarianza, deriva y resolución. El nodo OBSERVATION actual es demasiado amplio; CONTEXT no puede sustituir las identidades ni la trazabilidad de estos objetos.

**Revisión necesaria:** añadir al menos `MEASURAND`, `REFERENCE`, `INSTRUMENT`, `CALIBRATION_RECORD`, `MEASUREMENT_PROCEDURE`, `MEASUREMENT`, `UNCERTAINTY_MODEL` y `DATASET`. Diferenciar observación primaria, lectura instrumental, dato derivado e interpretación.

### EM-03 — Observador e instrumento no son una sola causa
**Severidad: ALTA.**

H003 plantea que la discrepancia medida puede depender del observador, instrumento, calibración, muestreo o procesamiento, pero declara explícitamente que esto no significa que la observación cree la realidad. El grafo actual no distingue intervención física, efecto instrumental, sesgo de selección y transformación computacional.

**Revisión necesaria:** relaciones separadas para `MEASURES`, `CALIBRATED_BY`, `SAMPLES`, `PROCESSED_BY`, `PERTURBS` y `INFLUENCES_MEASUREMENT`. La causalidad de una perturbación sobre el sistema debe mantenerse separada de la influencia sobre la medición.

### EM-04 — Falta el ciclo formal de hipótesis y falsación
**Severidad: ALTA.**

Error Mathematics tiene hipótesis explícitas, predicciones, explicaciones en competencia, condiciones de rechazo, resultados negativos y separación exploratorio/confirmatorio. La ontología no contiene `HYPOTHESIS`, `PREDICTION`, `TEST`, `COUNTEREXAMPLE`, `ANALYSIS_PLAN` ni `RESULT`. CLAIM no cubre esas diferencias sin colapsarlas.

**Revisión necesaria:** introducir objetos epistémicos distintos y relaciones `PREDICTS`, `TESTS`, `CONTRADICTS`, `REPLICATES`, `REPRODUCES` y `LIMITS`. La ausencia de efecto detectable debe poder expresarse junto con sensibilidad e incertidumbre, sin transformarse en refutación absoluta.

### EM-05 — Da Vinci Bridge no es un DAG genérico
**Severidad: ALTA.**

`DA_VINCI_BRIDGE_METHOD.md` separa troncos matemáticos establecidos, construcciones, conectores, condiciones de compatibilidad, ensamblaje y objetivo. Cada tronco conserva dominio, hipótesis y demostración independientes. Una construcción no es un teorema; la eliminación de un tronco es diagnóstica, no prueba minimalidad.

**Revisión necesaria:** añadir `MATHEMATICAL_STATEMENT`, `THEOREM`, `PROOF`, `CONSTRUCTION`, `CONNECTOR`, `ASSEMBLY` y `TARGET_CLAIM`, con relaciones como `PROVES`, `USES_PREMISE`, `REQUIRES`, `COMPATIBLE_WITH` y `DERIVES`. Una dependencia de demostración no debe confundirse con causalidad, procedencia de datos o dependencia de ejecución.

## 4. Hallazgos en chip-4-elementos

### CHIP-01 — Los estados son ortogonales, no un único veredicto
**Severidad: CRÍTICA.**

`states.py` separa `ValidationStatus` (VALID, INVALID, INCOMPLETE, PENDING, REJECTED), `ExperimentalOutcome` (SUPPORTED, FAILED, INDETERMINATE, NOT_EVALUATED) y `AuthorizationStatus` (NOT_REQUESTED, AUTHORIZED, DENIED). La ontología IS propone PASS/FAIL/UNKNOWN para validar una arista, pero no especifica que estos resultados pertenecen a dimensiones distintas.

**Riesgo:** confundir `VALID` (registro estructuralmente conforme) con `SUPPORTED` (resultado experimental que respalda una hipótesis), o confundir `FAILED` experimental con `FAIL` de validación. También podría confundirse autorización para publicar un resultado con permiso para ejecutar una operación.

**Revisión necesaria:** separar como mínimo `SCHEMA_VALIDATION`, `EVIDENCE_ADEQUACY`, `HYPOTHESIS_OUTCOME`, `AUTHORIZATION_STATE` y `EXECUTION_STATE`. Cada eje necesita vocabulario, transición y responsable propios.

### CHIP-02 — El alcance es un objeto matemático de primera clase
**Severidad: CRÍTICA.**

`docs/EPISTEMIC_SCOPE.md` y `validator.py` implementan la regla `E ⊆ C` y `A ⊆ E`: puntos realmente ejecutados deben estar dentro del dominio declarado, y el alcance autorizado debe estar dentro de lo ejecutado. Se rechaza inferir productos cartesianos no ensayados; las dimensiones deben coincidir y los puntos son tuplas completas.

**Contraejemplo:** ejecutar (alpha=0.1, temperatura=18) y (alpha=0.3, temperatura=25) no demuestra la combinación (0.1, 25).

**Revisión necesaria:** añadir `SCOPE_DOMAIN`, `CONDITION_DIMENSION`, `EXECUTION_POINT` y `COVERAGE_SET`, junto con una relación formal de inclusión de conjuntos. CONTEXT genérico no basta para expresar dominios, puntos completos, cobertura y subconjuntos.

### CHIP-03 — Prerregistro y ejecución requieren identidad temporal verificable
**Severidad: ALTA.**

El contrato conserva versión de protocolo, instante de prerregistro, digest del payload, referencia del hash desde la ejecución, revisión de código, parámetros, registro de ejecución, desviaciones y tiempo de ejecución. Esto no está representado en el sobre ontológico mínimo salvo como atributos dispersos.

**Revisión necesaria:** incorporar `PROTOCOL_VERSION`, `PREREGISTRATION_EVENT`, `EXECUTION_RECORD`, `CODE_REVISION` y `PARAMETER_SET`; modelar `FROZEN_BEFORE`, `EXECUTED_UNDER` y `REFERENCES_PROTOCOL_DIGEST`. El digest prueba integridad del payload canonicalizado, no autoría, firma ni verdad.

### CHIP-04 — Autorización debe declarar su finalidad
**Severidad: CRÍTICA.**

En el contrato, `authorized_by` es una cadena no vacía y el criterio dice revisión posterior del registro. La máquina de estados permite publicar resultados negativos si el registro es válido y la autorización se concedió. Esto puede ser correcto para publicación, pero no demuestra que exista autoridad para ejecutar un experimento, modificar un sistema o producir un efecto físico.

**Revisión necesaria:** cada `AUTHORIZATION` debe incluir `purpose`, `operation`, `subject`, `resource`, `scope`, `issuer`, `authority_basis`, vigencia y revocación. Distinguir explícitamente `PUBLICATION_AUTHORIZATION`, `EXPERIMENT_AUTHORIZATION` y `EXECUTION_AUTHORIZATION`, o modelar propósito como tipo/atributo normativo obligatorio. Una cadena identificadora no acredita por sí sola autoridad externa.

### CHIP-05 — Simulación no es observación física
**Severidad: ALTA.**

README y protocolos declaran que EXP-003 a EXP-006 son simulaciones sintéticas; no constituyen evidencia de computación acústica, grafito, ultrasonido, cristales o sinterización. EXP-003 prueba no conmutatividad para una entrada y operadores discretos concretos. EXP-005 muestra sensibilidad a condiciones de frontera del modelo, no identifica la frontera del aparato físico.

**Revisión necesaria:** separar `MODEL`, `SIMULATION_RUN`, `PHYSICAL_SYSTEM`, `PHYSICAL_RUN` y `SENSOR_OBSERVATION`. Añadir `SIMULATES` y `OBSERVES` como relaciones distintas. Una salida sintética puede ser evidencia sobre el comportamiento del código/modelo, no observación del fenómeno físico que inspira el modelo.

### CHIP-06 — La evidencia puede ser un paquete compuesto
**Severidad: MEDIA-ALTA.**

El contrato de chip vincula datos, hashes, parámetros, revisión de código, registro de ejecución, condiciones ejecutadas, desviaciones, protocolo y resultado. El tipo EVIDENCE como nodo simple no explica cómo se compone el paquete ni qué parte acredita cada afirmación.

**Revisión necesaria:** permitir `EVIDENCE_BUNDLE` con componentes tipados y relaciones de procedencia. Diferenciar integridad del archivo, procedencia, validez del procedimiento y fuerza probatoria.

## 5. Defecto transversal de la ontología v0.1

### ONT-01 — Aridades y dominios de relaciones ambiguos
**Severidad: CRÍTICA; bloquea convertir el documento en esquema ejecutable.**

El documento llama a las relaciones aristas, pero algunas firmas parecen binarias y otras ternarias, por ejemplo SUPPORTS(EVIDENCE, OBSERVATION o INFERENCE, CLAIM), DERIVES(INFERENCE, CLAIM, OBSERVATION o EVIDENCE) y GOVERNED_BY(ENTITY, PROCESS o DECISION, POLICY). No se declara si son relaciones binarias con una clase de nodo compuesta, relaciones n-arias reificadas o abreviaturas. Tampoco todos los dominios y rangos están expresados con una gramática formal inequívoca.

**Corrección obligatoria:** cada relación debe definirse como binaria (`source_type`, `target_type`) y llevar calificadores como atributos de arista, o declararse explícitamente n-aria mediante un nodo de relación reificado. No implementar un parser sobre las firmas actuales.

### ONT-02 — `VERIFIED` necesita un acto de evaluación
**Severidad: ALTA.**

El status de arista mezcla estados de aserción (`ASSERTED`), evaluación (`VERIFIED`), refutación (`REFUTED`) y disputa (`DISPUTED`). Debe registrarse quién evaluó, con qué procedimiento, reglas, evidencia, alcance y tiempo. El estado no debe convertirse en propiedad autoatestiguada de la arista.

**Corrección:** modelar `VALIDATION_ASSESSMENT` o `RELATION_ASSESSMENT` como entidad/acto con sujeto evaluado, evaluador, procedimiento, resultado, alcance, evidencia y tiempo.

### ONT-03 — El tiempo necesita dos relojes y procedencia
**Severidad: MEDIA-ALTA.**

`valid_time` y `recorded_time` son un inicio, pero no bastan para medición física, sincronización de instrumentos, incertidumbre de reloj, tiempo de adquisición y tiempo de procesamiento. No inferir causalidad u orden estricto de marcas temporales no sincronizadas.

**Corrección:** incorporar fuente de reloj, resolución, zona/escala temporal, incertidumbre y distinción entre tiempo del fenómeno, tiempo de observación y tiempo de registro.

## 6. Matriz de correspondencia y huecos

| Necesidad observada | Error Mathematics | chip-4-elementos | Ontología v0.1 |
|---|---|---|---|
| Referencia y comparación explícitas | Central en ERROR_THEORY | Condiciones de claim | Parcial / falta COMPARISON |
| Instrumento, calibración e incertidumbre | H003 y MIOD | Preparación física futura | Insuficiente |
| Hipótesis, predicción y falsación | H001-H003 y protocolos | Claim/hypothesis/outcome | Insuficiente |
| Simulación vs medición física | Regla metodológica | Explícito en README y EXP-003..006 | Falta distinción tipada |
| Alcance como conjunto de puntos | Parcial en protocolo | E⊆C, A⊆E implementado | Ausente como tipo formal |
| Prerregistro y hash de protocolo | Propuesto por método | Implementado en contrato | Parcial |
| Resultado vs validación | Hipótesis y evidencia separadas | Tres ejes de estado | Riesgo de colapso |
| Autorización con finalidad | No central | Revisión/publicación | Incompleta |
| Teorema, prueba, construcción y conector | Da Vinci Bridge | No central | Ausente |
| Acto verificable de evaluación | Método de auditoría | validate_record y reporte | No formalizado |

## 7. Evidencia de implementación y límites

### Error Mathematics
- README y documentos fundacionales clasifican el proyecto como programa de investigación y las definiciones como provisionales.
- `EXPERIMENTS/MIOD-001-WATER/protocol.md` declara que el protocolo es borrador y que no se han recopilado ni analizado datos físicos.
- `H003_OBSERVER_DEPENDENCE.md` está en estado PROPUESTA y declara que no hay evidencia confirmatoria.
- `SYNTHETIC/miod_synthetic.py` y su test implementan evaluación de indicadores sobre datos sintéticos; el propio código y `pilot_summary.json` delimitan los resultados a indicadores sintéticos.
- No se ejecutaron las pruebas de Error Mathematics en esta revisión.

### chip-4-elementos
- El código del contrato, esquema, validador, estados y pruebas existe en `main`.
- Los workflows GitHub Actions 46363063766 (Epistemic Contract) y 46363063749 (EXP-003 tests) finalizaron `success` sobre el mismo commit `8aafd5aaccf6dce338cadf89db580eda7ef35985`, no sobre el HEAD posterior `8d6a4d4bff242ff7a481426913f31b9b66fc1e70`.
- La documentación baseline informa 44 pruebas en Epistemic Contract y 71 en EXP-003. La consulta directa de los runs confirma conclusión, SHA y fecha; no se descargaron logs ni se repitieron las suites.
- Estos workflows verifican software y simulaciones en ese commit; no validan la física del dispositivo ni generalización experimental.

## 8. Casos adversariales que la ontología debe superar

1. **Mismo sistema, distinta referencia:** la discrepancia cambia al cambiar X/Y o la métrica, sin afirmar que cambió el sistema.
2. **Misma señal, distinto instrumento:** separar cambio físico de cambio de calibración o muestreo.
3. **Simulación que parece observación:** impedir que una salida de modelo se clasifique como medición física.
4. **Prerregistro modificado:** detectar que el protocolo ejecutado no coincide con el digest preregistrado; no inferir autoría por el hash.
5. **Cobertura diagonal:** dos puntos ejecutados en extremos no autorizan combinaciones cruzadas no ejecutadas.
6. **Resultado negativo publicable:** permitir que un resultado FAILED se publique bajo autorización de publicación sin tratarlo como permiso para ejecutar.
7. **Autorización con emisor opaco:** una cadena `authorized_by` sin evidencia de autoridad debe quedar sin verificar.
8. **Observación no concluyente:** la ausencia de efecto detectable con instrumento insuficiente produce INDETERMINATE, no refutación.
9. **Prueba matemática y simulación:** un teorema demostrado y un resultado numérico de simulación no deben recibir el mismo tipo de respaldo.
10. **Conector inválido:** un ensamblaje Da Vinci Bridge falla si la salida de un tronco no satisface las hipótesis del siguiente, aunque las etiquetas parezcan compatibles.
11. **Dos estados de fallo:** distinguir registro estructural INVALID de hipótesis experimental FAILED.
12. **Tiempos no sincronizados:** dos instrumentos con relojes de incertidumbre solapada no justifican una relación BEFORE estricta.

## 9. Cambios recomendados para ontología v0.2

Prioridad P0 — antes de congelar el modelo:
1. Formalizar la gramática de relaciones: aridad, dominio, rango, calificadores y cardinalidad.
2. Separar los ejes de estado: validación estructural, suficiencia de evidencia, resultado de hipótesis, autorización y efecto de ejecución.
3. Añadir alcance formal: dominios, dimensiones, puntos completos y conjuntos de cobertura.
4. Reificar comparación y evaluación como actos/objetos con entradas, método, alcance, responsable y tiempo.
5. Hacer que toda autorización declare propósito, operación, sujeto, recurso, alcance, emisor y fundamento externo.

Prioridad P1 — para representar los repositorios sin pérdida:
6. Añadir metrología: mensurando, referencia, instrumento, calibración, procedimiento, medición, incertidumbre y dataset.
7. Añadir investigación: hipótesis, predicción, protocolo, prerregistro, modelo, simulación, ejecución física, resultado y contraejemplo.
8. Añadir matemáticas formales: enunciado, teorema, prueba, construcción, conector y ensamblaje.
9. Añadir paquete de evidencia y procedencia granular.
10. Ampliar semántica temporal con fuente de reloj, precisión e incertidumbre.

Prioridad P2 — antes de construir el motor:
11. Crear fixtures adversariales para los 12 casos anteriores.
12. Definir reglas de inferencia/transitividad por relación, no por intuición global.
13. Verificar que el modelo puede expresar estados indeterminados y resultados negativos sin perder procedencia.

## 10. Dictamen

**Resultado: ONTOLOGÍA v0.1 = INSUFICIENTE / REVISIÓN REQUERIDA.**

Lo que sí sobrevive: tipos no intercambiables, no herencia implícita, no transitividad por defecto, ausencia no equivale a negación, separación de grafos y límite de autoridad externa.

Lo que no sobrevive todavía: aridad ambigua de relaciones, falta de objetos metrológicos y matemáticos, ausencia de alcance como conjunto tipado, confusión potencial entre estados de validación/resultado/autorización y falta de finalidad explícita de la autorización.

No se modificó Error Mathematics ni chip-4-elementos. No se modificó el documento ontológico v0.1. Este informe recomienda una revisión v0.2 antes de implementar cualquier esquema o motor.

**NO EVIDENCE → NO ACCEPTANCE.**