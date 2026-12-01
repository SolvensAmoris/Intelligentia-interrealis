# IS-001 — Matriz de correspondencia con trabajos previos

**Versión:** 0.1-draft  
**Estado:** investigación documental preliminar; no constituye especificación normativa de IS.  
**Rama:** `research/IS-001-correspondence-matrix-v0.1`  
**Criterio:** reutilizar capacidades demostrables, preservar sus límites y reservar para IS únicamente los vacíos que permanezcan después de la integración.

## 1. Propósito y regla de lectura

IS no se busca como implementación preexistente. IS es la contribución que se está construyendo. Los repositorios anteriores son fuentes de principios, contratos, componentes, experimentos y evidencia.

Esta matriz separa cuatro cosas que no deben confundirse:

1. **Especificado:** existe un documento que define una regla o arquitectura.
2. **Implementado:** existe código localizado.
3. **Probado:** existen pruebas o registros identificables; no implica que se hayan vuelto a ejecutar durante esta recuperación.
4. **Integrado en IS:** todavía no se afirma para ningún componente.

Los estados de implementación se usan de manera conservadora. Una afirmación de README o un badge no sustituye la inspección de código, pruebas y alcance.

## 2. Correspondencia preliminar

| Fuente | Especificación / artefacto primario | Capacidad reutilizable | Evidencia y estado observado | Correspondencia con IS | Vacío residual para IS |
|---|---|---|---|---|---|
| **Beyond the Sandbox / MTE** | Paper de Structural Trajectory Memory; validador MTE v1.2 en [Starkcore-Timeless README](https://github.com/SolvensAmoris/Starkcore-Timeless/blob/feat/mte-validator-v1.2/README.md) (blob `e1785794ad41f09f6f3aa829c6f9e298dfdd7c5e`) | Identidad operacional como trayectoria; cadena de hashes; firma Ed25519; invariantes; testigos; ACCEPT / REJECT / BLOCK; fail-closed | README documenta 38 pruebas y límites explícitos. No se reejecutaron aquí. Firmas opcionales por configuración; testigos no son anclaje independiente; el servicio no ejecuta contención. | **Fundamento directo.** IS debe reutilizar separación, memoria de trayectoria y evaluación por evidencia, no duplicar MTE. | Definir el objeto ontológico que se evalúa y la relación entre grafo canónico, estado de evaluación, firma y decisión. Asegurar que la firma cubra el sobre completo y que la autoridad externa no se derive de la firma del evaluador. |
| **solvens-core / Cosmos computacional** | [Arquitectura](https://github.com/SolvensAmoris/solvens-core/blob/main/docs/ARCHITECTURE.md) (blob `cc2e2c9b02d2c1b93c3760fdd2640bd6f1f82cc1`); [canonicalizer.py](https://github.com/SolvensAmoris/solvens-core/blob/main/cosmos/canonicalizer.py) (blob `6426b7e03b1872412b358eccb4bef3bf4fcb4399`) | AST, parser, normalización, orden determinista, deduplicación, hashing, DAG y flujo parser → AST → canonicalizer → DAG → planner → executor | Código localizado. La arquitectura declara `cosmos/` como fuente de verdad. No se hizo ejecución de pruebas en esta recuperación. | **Infraestructura computacional candidata.** Aporta técnicas para representar y ordenar dependencias; no define por sí sola ontología, verdad o autoridad. | Canonicalización ontológica con tipos de nodo/arista, topología completa, semántica, versión de algoritmo y vectores adversariales. Revisar estado persistente de `_visited`, cobertura de hijos/aristas y longitud/alcance de hashes antes de reutilizar. |
| **Cosmos DSL / RFC** | [RFC-0004-F](https://github.com/SolvensAmoris/-Cosmos-/blob/main/rfc/rfc-0004-ESPECIFICACION-FINAL.md) (blob `fb51501782c01a8e8d814ff2b6ba6c4ce4e62d76`); [RFC-0008](https://github.com/SolvensAmoris/-Cosmos-/blob/main/rfc/rfc-0008-mapa-gravedad.md); [estado G-001–G-007](https://github.com/SolvensAmoris/-Cosmos-/blob/main/docs/ESTADOS_DE_AUDITORIA_G001_A_G007.md) (blob `345be876c518223e04ba44fd9d5f864195da6721`) | Gramática, jerarquía, identificadores, reglas de acceso, dependencias acíclicas, restricciones topológicas y temporales | Especificación RFC-0004-F final, reescrita el 2026-11-25 para resolver contradicciones internas. El estado de auditoría declara G-001–G-007 cerrados; es una declaración de verificación interna, no auditoría externa. | **Aporta lenguaje y restricciones formales.** No se debe asumir que su modelo geométrico de privilegios equivale al modelo ontológico de IS. | Definir si IS reutiliza una parte de Cosmos como lenguaje de políticas o solo como precedente. Resolver correspondencia de identidad, alcance, tipos y semántica sin heredar supuestos incompatibles. |
| **SIF / syf** | [Contrato semántico v0.2](https://github.com/SolvensAmoris/syf/blob/main/docs/semantic-contract-v0.2.md); [ADR 0001](https://github.com/SolvensAmoris/syf/blob/main/docs/decisions/0001-result-status-and-findings.md); [audit log](https://github.com/SolvensAmoris/syf/blob/main/docs/audit-log.md) (blob audit `a1e28fb879d2bae0a2ae87f9693c86ac4ab0a9b9`) | Verificación de transición STATE / INTENT / TRANSFORMATION / CONSEQUENCE; PASS / FAIL / UNKNOWN; hallazgos tipados; contención de estructuras malformadas; frescura mediante revisión/CAS | README reporta B4 y B8 cerrados en el incremento actual; A1–A3 abiertos; B5 parcial; no autorización ni correspondencia con estado real demostradas. Audit log registra 9/9 pruebas iniciales, limitadas a `append-unique`, y digest no verificado. | **Verificador semántico reutilizable por interfaz**, no autoridad ni ejecutor. | Integrar solo después de cerrar correspondencias A1–A3, acumulación de hallazgos B5, digest y pruebas de totalidad. Mapear sus estados a los estados de IS sin colapsar UNKNOWN. |
| **Claim Boundary Lab (CBL)** | [MANIFEST v0.1](https://github.com/SolvensAmoris/claim-boundary-lab/blob/main/MANIFEST.md) (blob `0bf8bfee333cebaa58ad5be5907fb0a14ddb5626`); [PROTOCOL](https://github.com/SolvensAmoris/claim-boundary-lab/blob/main/PROTOCOL.md); [CLAIM_SCHEMA](https://github.com/SolvensAmoris/claim-boundary-lab/blob/main/CLAIM_SCHEMA.md) | Separación claim / observación / evidencia / verificación / generalización; grafo de inferencia; procedencia, independencia, alcance y censura | Charter congelado; protocolo y esquema en borrador; README declara que no hay implementación ni experimento autorizado. | **Fundamento epistemológico y modelo de evidencia.** | Traducir claims y evidencia a nodos/aristas ontológicos sin asumir que soporte se propaga automáticamente. Definir reglas de inferencia, contradicción, dependencia y evidencia insuficiente. |
| **Criptocromo / ATANOR Ω** | [README](https://github.com/SolvensAmoris/criptocromo/blob/main/README.md); [Contrato conductual v0.3](https://github.com/SolvensAmoris/criptocromo/blob/main/docs/BEHAVIORAL-EQUIVALENCE-CONTRACT-v0.3.md) (blob `b95a2bb33f054b33bdefa20a9eab61dd07f60a8b`) | Comparación de trayectorias, observables Yₜ vs diagnósticos Zₜ, tolerancias por tarea, censura, resultados no retroactivos y manifiestos reproducibles | Contrato v0.3 marcado DRAFT_NOT_FROZEN; no es un motor de autorización ni prueba de verdad. Campañas y resultados tienen alcances condicionados. | **Método para comparar estados y trayectorias.** Útil para evaluar discrepancias entre estados canónicos o comportamiento esperado/observado. | Definir cuándo una diferencia cambia la identidad o validez de un objeto ontológico y cuándo solo es variación observacional. No convertir equivalencia conductual en equivalencia ontológica. |
| **Error Mathematics / MIOD** | [FOUNDATIONS](https://github.com/SolvensAmoris/error-mathematics/blob/main/FOUNDATIONS.md) (blob `aed362262dd4c783bb2ef3b401e08b6b048f6f17`); [PRINCIPLES](https://github.com/SolvensAmoris/error-mathematics/blob/main/PRINCIPLES.md) (blob `c50c5ef1841890ae717d7253883fd0d9a0f48a16`) | Error, fallo, discrepancia, invariancia, transformación, observador e instrumento; simetría de evaluación; resultados negativos; límites de generalización | Programa de investigación fundacional; hipótesis y definiciones provisionales. No es un motor de decisión. | **Método para no sobreinterpretar la observación.** Debe informar cómo IS representa discrepancia, incertidumbre y límites del observador. | Definir ontológicamente la discrepancia sin elevarla automáticamente a anomalía, fallo o falsedad. Mantener separadas propiedades del objeto y condiciones de observación. |
| **StarkCore HRI / CA-002** | [README CA-002](https://github.com/SolvensAmoris/starkcore-hri/blob/main/README.md) (blob `82f0514e91fe12ac234edd41e924271ff0569a60`); [ca002-check](https://github.com/SolvensAmoris/ca002-check/blob/main/README.md) | Firewall semántico para detectar frontera de confianza E==H y diferenciar tag mutable de tag anotado/inmutable | README reporta dos ejecuciones CI contrastantes y una regla de bloqueo basada en tipo Git; requiere inspección de workflow/código para confirmar cobertura y amenaza real. | **Patrón de enforcement semántico.** Ilustra que la forma superficial de una etiqueta no basta; importa el objeto subyacente y quién controla el verificador. | Definir independencia del evaluador y del mecanismo de enforcement; proteger contra control simultáneo de evidencia, política, firma y ejecutor. |
| **StarkCore Resolver Demo** | [README](https://github.com/SolvensAmoris/starkcore-resolver-demo/blob/main/README.md) | Resolución de dependencias, SAT, AttestedDAG y verificación de hashes de paquetes | README apunta a `EVIDENCIA.log`; falta inspección de código y reproducción independiente en esta fase. | **Precedente de grafo de dependencias y procedencia.** | No confundir hash de paquete/versión con identidad ontológica completa ni aceptación de dependencias con autorización de operación. |
| **StarkCore CLI Runtime** | [README](https://github.com/SolvensAmoris/starkcore-cli-runtime/blob/main/README.md) | Canonicalizer, nodos canónicos y detección de cambios ADD / REMOVE / MUTATE | README reporta stress tests pasados; falta verificar artefactos, tests y alcance exacto antes de reutilizar. | **Componente candidato de comparación incremental.** | Comprobar determinismo, cobertura de relaciones, aislamiento de estado y robustez ante mutaciones adversariales. |
| **StarkCore V-DEF / Lite y evidencia pública** | [V-DEF Lite](https://github.com/SolvensAmoris/starkcore-v-def-lite); [evidencia pública](https://github.com/SolvensAmoris/starkcore-evidencia-publica) | Detección de alteración, restauración, logs encadenados, manifiestos y evidencia reproducible | Los READMEs reportan PoC/resultados; no se ha inspeccionado aquí la totalidad de código, pruebas ni independencia del almacén. | **Experiencia en integridad y respuesta**, útil como antecedente de registro y control. | La restauración o integridad de bytes no demuestra semántica, autoridad ni legitimidad. Mantener esas capas separadas. |

## 3. Hallazgos transversales

### 3.1 Ya existe y no debe reconstruirse desde cero

- Separación de identidad, representación, estado, agencia, permiso y ejecución.
- Memoria de trayectoria y encadenamiento criptográfico.
- Canonicalización computacional y DAG de dependencias.
- Validación semántica de transiciones con estados de incertidumbre.
- Límites entre afirmaciones, observaciones, evidencia e inferencia.
- Restricciones de acceso, contratos y reglas topológicas.
- Comparación de trayectorias y tratamiento explícito de censura.
- Detección de conflictos de frontera de confianza y patrones fail-closed.

Esto no significa que todas esas capacidades estén completas, verificadas o integradas. Significa que hay antecedentes concretos que deben evaluarse antes de diseñar equivalentes nuevos.

### 3.2 Vacíos que parecen propios de IS

Estos son vacíos de diseño identificados al comparar las fuentes, no afirmaciones de que ningún repositorio contenga alguna idea relacionada:

1. **Ontología del objeto:** definir qué cuenta como entidad, atributo, relación, evento, estado, contexto, procedencia y límite del objeto evaluado.
2. **DAG ontológico:** definir tipos de nodo y arista, semántica, dependencias, ciclos, referencias externas, nodos no resueltos y reglas de cierre.
3. **Inteligencia semilla:** precisar qué significa que la IS tenga propósito y reglas acotadas; distinguir propósito, política, heurística, aprendizaje y mutación permitida.
4. **Reglas delimitadas:** especificar quién define reglas, cómo se versionan, quién puede modificarlas, cómo se revocan y cómo se detecta una modificación no autorizada.
5. **Estado canónico de evaluación:** fijar exactamente qué se firma: objeto, grafo, reglas, evidencia, contexto, resultado, razones, autoridad referenciada, instante y versión del evaluador.
6. **Firma temporal no absolutista:** definir la firma como compromiso verificable de lo evaluado en un instante, no como verdad permanente; precisar expiración, revocación, re-evaluación y cambios de contexto.
7. **Observador e independencia:** especificar separación entre IS, fuente de evidencia, autoridad, claves, almacenamiento y ejecutor; modelar compromiso o colusión.
8. **Semántica de atravesamiento:** definir qué significa “intentar atravesar”, cuál es el límite, qué operación se solicita y qué ocurre ante PASS, FAIL, UNKNOWN o conflicto.
9. **Vínculo con autoridad externa:** consumir una autorización concreta sin que IS pueda fabricarla, ampliarla o convertir una validez local en permiso.
10. **Verificación en el borde:** definir un contrato mínimo que el ejecutor pueda comprobar atómicamente contra el objeto, operación, contexto, política, autoridad y vigencia.
11. **Pruebas de conformidad:** crear vectores adversariales para omisión de nodos/aristas, ambigüedad, cambio de política, replay, rollback, firma parcial, evidencia contradictoria, stale state y compromiso del observador.

## 4. Discrepancias documentales que requieren resolución

- **Cosmos RFC-0007:** el README enumera RFC-0007 como Generador CIR validado, pero RFC-0004-F indica que el documento RFC-0007 no existe todavía y que los códigos están definidos en la implementación Rust. El documento de estados G-001–G-007 también enumera RFC-0007 como certificado. No se debe declarar resuelta esta contradicción hasta localizar el documento normativo y verificar su versión.
- **Cosmos RFC-0009:** el README lo presenta como runtime v1.1, mientras el estado de auditoría consultado lo marca pendiente. Debe verificarse si el estado cambió y localizar la especificación y evidencia actuales.
- **MTE:** la documentación permite `require_signatures: false` salvo configuración explícita, y reconoce que `witness_db` no es un anclaje independiente. Por tanto, ACCEPT debe interpretarse según configuración y evidencia efectiva, no como garantía general.
- **SIF:** el contrato, ADR y audit log tienen una tensión histórica sobre estructura inválida y acumulación de hallazgos. El ADR aceptado resuelve estructura malformada como UNKNOWN/STRUCTURAL_ERROR, pero el motor todavía conserva brechas A1–A3 y B5 parcial.
- **solvens-core:** existen rutas de canonicalizer duplicadas/legacy y un atributo mutable `_visited`. Antes de adopción, se requiere prueba de determinismo, aislamiento entre llamadas y cobertura completa del AST/DAG.
- **Beyond the Sandbox:** la referencia al paper se conserva como antecedente conceptual; en esta pasada no se recuperó su archivo fuente desde el repositorio `starkcore-rh-preprint` (README devolvió 404). El validador MTE v1.2 sí fue recuperado. El paper debe añadirse como fuente primaria verificable cuando se localice su artefacto exacto.

## 5. Arquitectura de integración que emerge

No es todavía una arquitectura cerrada. Es una hipótesis de composición que evita duplicar motores:

```text
OBJETO + PROCEDENCIA
        ↓
MODELO ONTOLÓGICO / DAG
        ↓
CANONICALIZACIÓN VERSIONADA
        ↓
EVIDENCIA + CLAIMS + DEPENDENCIAS
        ↓
VERIFICACIÓN SEMÁNTICA (SIF / contratos)
        ↓
EVALUACIÓN DE REGLAS Y LÍMITES
        ↓
REFERENCIA A AUTORIDAD EXTERNA
        ↓
SOBRE DE DECISIÓN COMPLETO
        ↓
FIRMA DEL ESTADO EVALUADO
        ↓
REGISTRO / ANCLAJE TEMPORAL
        ↓
REVALIDACIÓN EN EL BORDE DE EJECUCIÓN
```

MTE aporta memoria de trayectoria y verificación criptográfica; Cosmos aporta precedentes de lenguaje, estructura y contratos; SIF aporta evaluación de transición; CBL y Error Mathematics limitan la inferencia; Criptocromo aporta comparación conductual y disciplina experimental; CA-002 aporta un patrón de frontera de confianza. Ninguno, por separado, es IS.

## 6. Siguiente fase: cerrar la matriz antes de diseñar módulos

La matriz todavía es **preliminar**. Para cerrarla se debe:

1. Recuperar el texto primario de Beyond the Sandbox y la especificación completa de MTE.
2. Localizar y revisar RFC-0005, RFC-0006, RFC-0007 y RFC-0009, incluidas sus pruebas y estado actual.
3. Inspeccionar código y pruebas de canonicalizer/DAG, AttestedDAG, CA-002 y los módulos de evidencia.
4. Registrar commit, blob SHA, versión y resultado de pruebas por cada componente que se proponga reutilizar.
5. Convertir cada vacío de §3.2 en una pregunta de diseño, no en código inmediato.
6. Actualizar la matriz cuando una fuente demuestre que un vacío ya está resuelto.

**Regla de aceptación:** no se construye un componente nuevo si una capacidad existente puede satisfacer el mismo contrato con evidencia suficiente. No se reutiliza un componente solo porque su nombre o README parezcan coincidir con la necesidad de IS.

---
**Conclusión provisional:** IS comienza donde termina la integración rigurosa de los trabajos previos. Su novedad no se presume por reunirlos; debe quedar identificada en los contratos y problemas que permanezcan sin resolver.
