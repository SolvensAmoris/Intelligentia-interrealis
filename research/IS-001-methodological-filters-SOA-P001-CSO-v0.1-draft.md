# IS-001 · Filtros Metodológicos Previos a la Consolidación Ontológica (SOA-P001 y CSO)

**Estado:** `DESIGNED_ONLY` · propuesta metodológica; no constituye implementación ni modificación de una especificación normativa cerrada.  
**Procedencia conceptual:** adaptación propuesta de SOA-P001 y CSO, conservando su identidad y alcance originales.  
**Principio rector:** SOA-P001 y CSO operan como filtros previos a la consolidación ontológica. No son módulos operativos de IS-001 ni sustituyen la verificación de autoridad o autorización.

## 1. Propósito y separación de planos

Este documento propone controles metodológicos para evitar que IS-001 convierta intuiciones, etiquetas, señales o estructuras de representación en conceptos y afirmaciones ontológicas sin criterios explícitos de identificación y refutación.

Se distinguen tres problemas:

1. **Admisión conceptual (SOA-P001):** ¿el término tiene una necesidad operativa, un criterio identificador y una condición capaz de refutar su clasificación?
2. **Robustez epistémica (CSO):** ¿la afirmación resiste contrastes pertinentes ante cambios de observador, instrumento, representación, partición, resolución o régimen?
3. **Legitimidad operativa (IS-001):** ¿existe autoridad externa, competente, vigente y aplicable para la acción concreta?

Superar uno de estos filtros no implica superar los demás.

### 1.1 Límites de inferencia

- **Canonicalización, hash o Merkle root ≠ invariancia epistémica.** Pueden proteger integridad y consistencia del contenido registrado; no prueban que una afirmación sobreviva a cambios de observador, instrumento, escala o representación.
- **Representar ≠ transformar; registrar ≠ demostrar.** Una representación, firma o registro acredita únicamente aquello que su mecanismo permite comprobar.
- **Señal ≠ propiedad ontológica; efecto ≠ causa propuesta.** Significancia estadística, medición o reproducción de una señal no demuestran por sí solas que sea una propiedad intrínseca ni que la explicación causal propuesta sea correcta.
- **Complejidad representacional ≠ grados de libertad reales.** Añadir variables, dimensiones o relaciones puede mejorar un modelo sin demostrar que el fenómeno tenga esa estructura adicional.
- **Ausencia de refutación observada ≠ confirmación.** Cuando no hay contraste suficiente, se conserva indeterminación; no se promueve la afirmación por defecto.

## 2. SOA-P001: filtro de admisión conceptual

Ningún término se incorpora al vocabulario operacional de IS-001 sin documentar los tres criterios siguientes:

| Criterio | Pregunta obligatoria | Contenido mínimo |
|---|---|---|
| **Puerta** | ¿Qué operación necesita el término y dónde interviene? | Operación, transición, decisión o relación que lo utiliza; alcance y consecuencias de usarlo. |
| **Llave** | ¿Qué evidencia permite reconocer, medir o reconstruir el término? | Indicador observable, método, procedencia, condiciones y límites de identificación. |
| **Llave falsa** | ¿Qué observación demuestra que la clasificación falla? | Contraejemplo o prueba adversarial capaz de refutar la clasificación, no solo una condición sospechosa o una correlación. |

Si un término no satisface los tres criterios, permanece clasificado como hipótesis, metáfora, intuición o concepto pendiente. No se usa como predicado operacional ni como fundamento de una decisión.

### 2.1 Regla reforzada para la llave falsa

Una llave falsa debe conectar la observación adversarial con el fallo de la clasificación evaluada. La mera presencia de una fuente, premisa, instrumento o control compartido no demuestra automáticamente que esa dependencia explique una coincidencia.

Para sostener la refutación debe documentarse, según corresponda:

1. qué dependencia compartida se identificó;
2. qué mecanismo permite que esa dependencia afecte el resultado;
3. qué parte de la coincidencia o conclusión puede explicar;
4. qué contraste, intervención o evidencia permite atribuirle ese efecto;
5. qué alcance de la clasificación queda refutado.

Si solo se detecta una posible dependencia, pero no puede establecerse su efecto ni descartarse explicaciones alternativas, el resultado es insuficiente para clasificar como independiente: se registra como `NOT_DEMONSTRATED`, no como `DEPENDENT` por sospecha.

## 3. CSO: filtro de robustez epistémica

CSO se utiliza aquí como filtro de falsación y corroboración de candidatos, no como prueba definitiva de verdad absoluta, motor de autorización ni sustituto de la evaluación de evidencia específica del dominio.

Sus tres separaciones rectoras son:

1. **La estadística no hace ontología:** rechazar una hipótesis nula no demuestra que la señal no sea un artefacto de discretización, sesgo del pipeline, selección, medición o pérdida de invertibilidad.
2. **Complejidad de representación ≠ estructura ontológica:** aumentar dimensiones o variables no prueba que existan grados de libertad equivalentes en el fenómeno.
3. **Efecto real ≠ causa propuesta correcta:** observar o reproducir un efecto no valida automáticamente la explicación causal u ontológica postulada.

### 3.1 Ocho pruebas de invariancia

La secuencia propuesta para un candidato comprende:

1. **Independencia:** comprobar que el candidato no sea reducible a una dependencia no controlada del marco o del procedimiento.
2. **Necesidad estructural:** comprobar que la estructura propuesta sea necesaria para explicar el comportamiento dentro del alcance declarado.
3. **Invariancia de partición:** variar particiones o recortes pertinentes y comprobar si la conclusión se conserva.
4. **Invariancia de resolución:** variar resolución, granularidad o escala de observación.
5. **Invariancia de observador:** contrastar observadores, instrumentos o cadenas de inferencia pertinentes.
6. **Persistencia entre sistemas:** comprobar persistencia en sistemas o conjuntos de condiciones suficientemente distintos.
7. **Capacidad causal predictiva:** evaluar si la hipótesis produce predicciones diferenciales bajo intervención o cambio de condiciones, cuando sea posible.
8. **Estabilidad de recalibración:** comprobar si la conclusión persiste ante recalibración, deriva o cambios razonables del procedimiento.

**Regla de parada:** la secuencia se detiene ante el primer fallo de una condición necesaria. El candidato no avanza como estructura ontológica consolidada bajo ese protocolo. Se conserva el resultado, la prueba fallida, el alcance y las limitaciones. La parada no demuestra falsedad universal ni imposibilidad fuera del dominio examinado.

Si una prueba no puede ejecutarse por falta de datos, variación, instrumento o condiciones de contraste, se registra como no evaluada o indeterminada; no se marca como superada.

### 3.2 Límites del filtro

CSO puede fallar si las observaciones disponibles están contaminadas por dependencias comunes, si los instrumentos no permiten distinguir hipótesis rivales o si no existe posibilidad de variar representación, observador o condiciones. En esos casos debe preservarse la incertidumbre. El filtro no produce verdad absoluta ni elimina la necesidad de revisar supuestos y procedencia.

## 4. Marco de referencia y acoplamiento

Cuando el significado de una magnitud o término dependa de un marco de referencia, la evaluación debe declarar:

[
V = \langle T, R, O \rangle
]

donde:

- (T): teoría o marco teórico declarado;
- (R): esquema de regularización, renormalización o representación;
- (O): observador, instrumento o contexto observacional.

También debe declararse la regla de acoplamiento (A): cómo se vinculan el objeto, la magnitud, el marco y el procedimiento de observación o inferencia.

Cada componente relevante debe clasificarse como **VERIFIED**, **INFERRED** o **ASSUMED**, con evidencia y procedencia. Estas etiquetas describen el estatus epistémico del componente, no un veredicto de autorización.

Dos magnitudes solo se comparan directamente cuando el marco (V), las unidades y el alcance son compatibles. Si los marcos difieren, debe declararse y justificarse una transformación explícita entre ellos. Sin esa transformación, la equivalencia comparativa queda sin demostrar.

## 5. Independencia del observador ((I_O))

La independencia del observador es una propiedad contextual y evaluable, no un atributo binario ni permanente de una entidad. Se descompone en tres dimensiones que no se infieren unas de otras:

[
I_O = (E_p, I_n, S_t)
]

- (E_p): independencia epistémica.
- (I_n): independencia institucional.
- (S_t): separación técnica.

Cada dimensión admite exclusivamente: `INDEPENDENT`, `DEPENDENT` o `NOT_DEMONSTRATED`.

| Dimensión | `INDEPENDENT` | `DEPENDENT` | `NOT_DEMONSTRATED` |
|---|---|---|---|
| **Epistémica ((E_p))** | Sobrevive a contrastes pertinentes de observador, instrumento, marco y representación; se controlaron dependencias capaces de explicar la coincidencia. | Se demuestra que una premisa, fuente, muestra, instrumento, pipeline o sesgo compartido afecta materialmente la conclusión evaluada. | No hay contrastes suficientes o la posible dependencia no puede confirmarse ni descartarse. |
| **Institucional ((I_n))** | Existe autonomía verificable de gobernanza, incentivos y decisión respecto del actor evaluado. | Se demuestra subordinación, control, conflicto de interés o dependencia institucional relevante para el juicio. | La relación institucional no está suficientemente documentada o contrastada. |
| **Técnica ((S_t))** | Existen fronteras verificables de control, credenciales, procesos y ejecución, con pruebas pertinentes de aislamiento. | Se demuestra que controles, credenciales, procesos o dependencias compartidos permiten interferencia relevante. | El aislamiento solo se declara o la evidencia técnica no permite comprobarlo. |

### 5.1 Regla de clasificación

**La ausencia de dependencia detectada no demuestra independencia. Ante insuficiencia de contrastes, el resultado es `NOT_DEMONSTRATED`, nunca `INDEPENDENT` por defecto.**

Una dependencia compartida solo justifica `DEPENDENT` cuando se acredita un mecanismo relevante y su efecto sobre la conclusión evaluada. La mera coincidencia de fuente, institución, instrumento o canal es una señal para investigar, no una refutación automática.

La clasificación `INDEPENDENT` exige evidencia positiva de contraste adecuado dentro del alcance declarado. No significa independencia absoluta ni se extiende a otras dimensiones o contextos.

### 5.2 Campos mínimos de la evaluación (I_O)

Cada evaluación registra:

1. objeto, afirmación y alcance evaluados;
2. identidades y roles de observadores, instituciones e instrumentos pertinentes;
3. dependencias identificadas y mecanismos de influencia posibles;
4. método, condiciones, variaciones y umbrales de contraste;
5. evidencia, procedencia y distinción entre verificado, inferido y asumido;
6. llave falsa y criterio de refutación aplicado;
7. resultado por dimensión, con justificación;
8. fecha, vigencia y eventos que obligan a reevaluar.

## 6. Correspondencia metodológica con IS-001

| Elemento IS-001 | SOA-P001 | CSO | Frontera de control |
|---|---|---|---|
| **Independencia del observador** | Puerta: operación que exige corroboración independiente. Llave: contraste reproducible. Llave falsa: evidencia de que una dependencia compartida explica materialmente la coincidencia o conclusión. | Invariancia de observador, instrumento y representación. | Evaluar (I_O) por dimensión. La ausencia de dependencia detectada produce `NOT_DEMONSTRATED` si faltan contrastes. Firma no acredita independencia. |
| **Evidencia** | Puerta: afirmación o transición que reclama respaldo. Llave: criterio identificador pertinente. Llave falsa: evidencia fuera de alcance, no pertinente o incapaz de sostener la propiedad afirmada. | Robustez de medición, alcance y brecha entre nivel declarado y demostrado. | Registrar no es demostrar. La integridad del registro no acredita pertinencia ni suficiencia. |
| **Contexto / alcance** | Puerta: operación cuyo significado depende de dominio o marco. Llave: (V=\langle T,R,O\rangle), unidades, (A) y scope declarados. Llave falsa: comparación entre marcos incompatibles sin transformación justificada. | Invariancia de partición, resolución, ventana y representación. | No equiparar magnitudes bajo marcos distintos sin transformación explícita. |
| **Autoridad externa** | Puerta: acción que requiere mandato o permiso. Llave: ancla, competencia, delegación y vigencia verificables. Llave falsa: autoautorización o cadena circular; integridad técnica usada como sustituto de mandato. | Fuera de competencia del CSO. | La robustez epistémica no establece competencia ni permiso. INV-07 conserva la comprobación de autoridad externa. |
| **Frescura** | Puerta: estado, medición o autorización sensible al tiempo. Llave: vigencia, fuente temporal y condiciones de reevaluación. Llave falsa: evidencia vencida o estado provisional tratado como vigente. | Estabilidad ante recalibración, deriva, cambio de ventana o régimen. | La estabilidad ante recalibración no sustituye vigencia temporal ni revocación de autoridad. |

## 7. Separación de capas y vocabulario de veredictos

Los estados de (I_O) y los veredictos del núcleo de verificación pertenecen a capas distintas. No son sinónimos ni conversiones automáticas.

| Capa | Vocabulario | Significado |
|---|---|---|
| Evaluación de independencia (I_O) | `INDEPENDENT` | Independencia sustentada en esa dimensión y alcance mediante contraste suficiente. |
| Evaluación de independencia (I_O) | `DEPENDENT` | Dependencia relevante demostrada para esa dimensión y alcance. |
| Evaluación de independencia (I_O) | `NOT_DEMONSTRATED` | Evidencia o contraste insuficiente para sostener independencia o dependencia. |
| Núcleo de verificación | `ACCEPT` | Se satisfacen las condiciones verificables aplicables dentro del alcance declarado. No concede por sí solo autoridad ni permiso de ejecución. |
| Núcleo de verificación | `BLOCK` | La evaluación no puede continuar o concluir por insuficiencia, incertidumbre, evidencia pendiente o dependencia no resuelta. |
| Núcleo de verificación | `REJECT_invariant` | Se demuestra una violación de un invariante estructural o de consistencia exigido. |
| Núcleo de verificación | `REJECT_alethic` | Se demuestra incompatibilidad con una condición factual/modal declarada como necesaria para la afirmación evaluada. |
| Núcleo de verificación | `REJECT_deontic` | Se demuestra incompatibilidad con una regla normativa, obligación, prohibición o límite de autoridad aplicable. |

Reglas de no conversión:

1. `INDEPENDENT` no produce automáticamente `ACCEPT`.
2. `NOT_DEMONSTRATED` no equivale necesariamente a `DEPENDENT` ni a un rechazo sustantivo; si impide completar una comprobación obligatoria, corresponde `BLOCK`.
3. `DEPENDENT` no determina por sí solo qué veredicto corresponde al núcleo; debe evaluarse si la independencia era un requisito aplicable y qué consecuencia normativa tiene su incumplimiento.
4. Ningún veredicto metodológico ni de verificación crea autoridad o autorización. La autorización específica sigue dependiendo de la autoridad externa competente y de su comprobación en el borde de ejecución.
5. Los vocabularios existentes `PASS/FAIL/UNKNOWN` en README, fixtures y contratos INV-07/INV-08 no se reinterpretan silenciosamente como alias de esta taxonomía. Cualquier armonización futura requiere cambio explícito, trazabilidad y pruebas de compatibilidad.

**Nota de madurez:** las definiciones `ACCEPT/BLOCK/REJECT_invariant/REJECT_alethic/REJECT_deontic` se registran aquí como propuesta de separación semántica. No se declara que ya sean el vocabulario normativo global ni que los contratos actuales INV-07 e INV-08 las implementen.

## 8. Compatibilidad y límites respecto de INV-06, INV-07 e INV-08

Esta sección establece fronteras de compatibilidad conceptual; no modifica los contratos existentes.

- **INV-06 - UNKNOWN ≠ PASS:** la regla de (I_O) refuerza la prohibición de convertir falta de contraste en aceptación. La formulación y el artefacto de INV-06 deben verificarse por separado; este documento no afirma que exista un archivo INV-06 incorporado en `main`.
- **INV-07 - NO SELF-AUTHORIZATION:** la independencia institucional y la procedencia de un ancla externa pueden aportar evidencia para examinar la gobernanza del ancla. Sin embargo, (I_O) no verifica firmas, cadenas de confianza, competencia, delegación, alcance, revocación ni vigencia de autoridad. El resultado de independencia no sustituye `AUTHORITY_PASS`, y `AUTHORITY_PASS` no equivale a autorización de una operación.
- **INV-08 - NO SILENT POLICY MUTATION:** canonicalización y digest ayudan a identificar contenido y cambios de política. No demuestran invariancia epistémica, independencia del observador ni validez de la política. `POLICY_PASS` sigue significando consistencia de política dentro de INV-08; no equivale a `ACCEPT` global, autoridad, autorización o ejecución.

La relación entre estas capas debe mantenerse explícita en cualquier integración futura. Ningún filtro metodológico puede saltarse las verificaciones propias de los invariantes operativos.

## 9. Criterios de revisión y aceptación de este documento

Antes de elevar esta propuesta a especificación normativa:

- cada término operacional debe tener Puerta, Llave y Llave falsa;
- las llaves falsas deben demostrar el fallo de la clasificación y no limitarse a señalar correlaciones o sospechas;
- cada prueba CSO debe declarar condiciones, alcance, criterio de éxito, criterio de fallo y causas de no evaluación;
- los cambios de marco (V), regla de acoplamiento (A), unidades y transformaciones deben quedar trazables;
- cada dimensión de (I_O) debe poder evaluarse por separado y conservar `NOT_DEMONSTRATED`;
- los veredictos de (I_O) no deben convertirse automáticamente en veredictos del núcleo;
- no debe existir conversión implícita entre este vocabulario y `PASS/FAIL/UNKNOWN` de los contratos vigentes;
- la matriz de compatibilidad con INV-06/07/08 debe conservar las fronteras de competencia indicadas;
- las pruebas adversariales deben incluir falsos positivos de independencia, dependencias compartidas sin efecto demostrado, ausencia de contraste, evidencia fuera de scope, cambio de marco sin transformación y confusión entre integridad y autorización.

## 10. Estado y no-claims

Este documento es una propuesta metodológica de diseño. No afirma que SOA-P001 o CSO fueran originalmente componentes de IS-001, ni atribuye retrospectivamente a IS-001 conceptos o implementaciones de otros proyectos. Su posible adopción, adaptación o rechazo corresponde a una revisión explícita de IS-001.

No implementa un evaluador, un protocolo de invariancia, un motor de autorización, un verificador criptográfico ni una integración con el borde de ejecución. Tampoco demuestra independencia, verdad ontológica, seguridad o legitimidad operativa.

**Estado final: `DESIGNED_ONLY`.**
