# IS-001 — Revisión técnica de piezas históricas prioritarias

**Versión:** 0.1-draft  
**Alcance:** NEURIA/DAX v4.6, StarkCore Security v2, TICKO-SC-001 y MIOD-001.  
**Método:** inspección de archivos fuente, contratos, pruebas y manifiestos en los HEAD consultados. No se modificaron los repositorios de origen ni se reejecutaron sus pruebas en esta revisión.

## 1. NEURIA / DAX v4.6

**Repositorio:** https://github.com/SolvensAmoris/NEURIA  
**HEAD consultado:** `b6db42a9d9fb75e2426c66fa0b8bea5aea3ec624`  
**Fuentes principales:**
- `src/dax-v4.6/dax_v46.py` — blob `d5195cf2776bb333ea8c0a4b5b809c5271c1b4ff`
- `src/dax-v4.6/test_dax_v46.py` — blob `79618dc6423a9243c18e55d3adb159f81efbe8df`
- `docs/04-INTEGRACION.md` — blob `3e0b8a248d9da0920067d88c6108f4c697d6e02e`
- `docs/06-DISENO-STARKCORE-V2.md` — blob `b2cdfdefa9855c86e0ad8e3ff75a708d80e3f6e0`

### Capacidades reutilizables

1. **Separación epistemológica:** `OBS`, `INF`, `PRED` no son intercambiables.
2. **Temporalidad distribuida:** compara relojes vectoriales como `BEFORE`, `AFTER`, `EQUAL`, `CONCURRENT` y `UNKNOWN`. Relojes ausentes o malformados no se convierten en concurrencia.
3. **Relación candidata:** `REL_CANDIDATE` exige eventos OBS intencionales y concurrencia por pares; el propio código aclara que los relojes no demuestran una relación semántica/dialogal.
4. **Ciclos:** separa ciclos recurrentes, estructurales e inferidos; prueba desenrollado, condensación y ruptura de aristas PRED.
5. **Persistencia:** cuenta operaciones reales de clipping y clasifica como indeterminada la observación vacía; no confunde cercanía al límite con recorte real.
6. **Integración:** StarkCore v2 documenta adaptador entre DAX, SIF y firewall; no concede ejecución por una salida válida de DAX.

### Límites y defectos que IS no debe heredar

- `_cycle_type()` infiere recurrencia por la aparición textual de “agua” en el tipo del evento cuando no existe tipo explícito. Es heurística de dominio, no clasificación ontológica general.
- `desenrollar()` ordena los nodos por ID y construye una secuencia lineal de ocurrencias; no conserva explícitamente toda la topología interna original como relaciones tipadas. El registro de cierre no se mantiene como arista activa en la ventana finita.
- `kahn()` ignora dependencias cuyo ID no está presente en el mapa de nodos. Un grafo con referencias colgantes puede aparentar ser DAG. IS debe tratar dependencias irresueltas como error/UNKNOWN, nunca descartarlas silenciosamente.
- `StarkCore.add()` sobrescribe un nodo si se repite su ID; no rechaza colisión ni conserva procedencia del reemplazo.
- `Evento.conf` y los payloads no tienen una validación general de dominio, rango, finitud ni esquema en el constructor. El consumidor no debe interpretar la confianza como evidencia validada.
- `REL_CANDIDATE` sigue siendo una etiqueta candidata. No es prueba de causalidad, intención real ni autorización.
- El algoritmo de punto fijo transforma valores internos. Es una operación numérica específica, no un verificador de identidad o verdad.

### Dictamen para IS

**REUTILIZAR COMO REFERENCIA:** separación OBS/INF/PRED, semántica de relojes vectoriales, estados UNKNOWN, clasificación explícita de ciclos y principio de no inferir semántica desde concurrencia.

**ADAPTAR:** representación de recurrencia/ciclos, trazabilidad de transformaciones y límites de clipping.

**NO HEREDAR SIN REDISEÑO:** heurística “agua”, aplanado de ciclos, aceptación de referencias colgantes, sobrescritura de IDs y confianza sin esquema.

DAX aporta semántica temporal y epistemológica; no proporciona por sí solo una ontología universal ni un sistema de autoridad.

## 2. StarkCore Security v2 dentro de NEURIA

**HEAD consultado:** `b6db42a9d9fb75e2426c66fa0b8bea5aea3ec624`  
**Fuentes:**
- `src/starkcore-security/starkcore_v2.py` — blob `0aa6105498a2bd1e5b1d6641545f361664f09415`
- `src/starkcore-security/execution_gate.py` — blob `27e3b095a0e7a35af26ccf88313b5bff22468cb8`
- `tests/starkcore-security/test_starkcore_v2.py` — blob `59a8711dde2cf9ca0cd8680ec114fa99095b8f58`
- `src/starkcore-security/README.md` — blob `63d6bb9153315f56ddfd2edb9a060c994cf00700`
- Workflow `starkcore-v2-tests.yml` — blob `8089933f2bdf047acb1eb21e28d0f8f0e1664cf5`

### Hallazgo importante

La matriz inicial subestimó este antecedente: **ya existe un prototipo ejecutable StarkCore v2**, no solamente un diseño. El HEAD actual consultado añade:
- HMAC-SHA256 y formato SCV2 con serialización JSON ordenada.
- Claims de sujeto, jti, kid, iat, exp, nbf, aud e iss.
- Rotación de claves ACTIVE / VERIFY_ONLY / REVOKED.
- Anti-replay opt-in para tokens de un solo uso.
- Resolución de principal vigente, permisos y ACL por recurso.
- Denegaciones explícitas que prevalecen sobre concesiones.
- AuditLog append-only por interfaz con entradas inmutables.
- Gate separado para VOTE / QC / COMMIT y PENDING.
- 21 pruebas ADV-01..21 más pruebas adicionales de denegación, wildcard y rotación.

El workflow ejecuta unittest en Python 3.12. **No se ejecutó en esta revisión**; la existencia del workflow y de los tests no equivale a CI verde comprobado aquí.

### Límites declarados por el propio README

- ReplayCache local al proceso; producción requiere almacenamiento compartido y consumo atómico.
- AuditLog en memoria; producción requiere persistencia durable y protección contra truncamiento.
- Principales y ACL en memoria; producción requiere proveedor autoritativo y consistencia definida.
- Persisten riesgos de carrera entre verificación de credencial y lectura de estado.
- SCV2 es formato propio, no JWT.
- Secretos de pruebas son ficticios.

### Observaciones de código para futuras pruebas

- `authorize_token()` valida el token y luego consulta el principal; la lectura inicial del principal no está protegida por el mismo lock que la autorización. La ruta final vuelve a consultar estado en `authorize()`, pero la identidad/tipo del principal debe quedar cubierta por una operación atómica.
- `ReplayCache.consume_once()` es atómico solo dentro de un proceso. No sirve como garantía anti-replay entre réplicas.
- `ExecutionGate.may_commit()` cuenta actores distintos con voto YES, pero `qc_passed` y `commit_authorized` llegan como booleanos del llamador. El gate no verifica firmas, identidad de votantes, elegibilidad, evidencia QC ni autoridad del commit. Es un predicado local, no un protocolo de consenso.
- `evaluate_evidence(evidence_present, independently_verified)` devuelve VERIFIED/REFUTED a partir de booleanos; no realiza verificación independiente ni recibe un objeto de evidencia. Es un adaptador de clasificación, no un verificador de evidencia.
- El consumo one-time sucede durante la verificación del token, antes de que `authorize()` decida si la acción está permitida. Esto es fail-closed, pero puede consumir una autorización válida en una operación posteriormente denegada; debe fijarse la semántica de consumo y el punto de atomicidad con la ejecución.
- El audit log es inmutable por interfaz, pero no está encadenado criptográficamente ni anclado externamente; el README reconoce que es memoria local.

### Dictamen para IS

**REUTILIZAR COMO BASE PROTOTÍPICA:** separación credencial/autorización, estados de decisión, HMAC, rotación, ACL específica, denegación explícita, pruebas adversariales y contratos fail-closed.

**ADAPTAR:** sobre de decisión firmado, consumo anti-replay atómico, consulta autoritativa y auditabilidad externa.

**NO CONFUNDIR:** el prototipo StarkCore v2 no es IS. Resuelve una parte de la frontera de seguridad/ejecución; no modela la ontología completa, el propósito de la inteligencia semilla ni la independencia del observador.

## 3. TICKO-SC-001 — modelo formal de session keys

**Repositorio:** https://github.com/SolvensAmoris/ticko-sc-001  
**HEAD consultado:** `d0188b30f241be9c0c075e7d02a27809c1896459`  
**Fuentes:**
- `tla/Ticko_SC001_SessionKeys.tla` — blob `4456c5e6a33890f17f1c2ad111003f38e66646fa`
- `tla/Ticko_SC001_SessionKeys.cfg` — blob `6fa26e200461ce685ed927c80e8bdb6861279812`
- `evidence/tlc/tlc_run.log` — blob `3607549bbb91be1ec5dc8904267bebbe858af30c`
- `evidence/tlc/manifest.json` — blob `1842ecd73af65bd580d31bfc3cf22df042a58cd6`

### Qué modela y qué evidencia conserva

El modelo representa owner, permisos concedidos, nonces usados, nonces aceptados, expiración, operación, nonce, cuenta destino y veredicto. `Attempt` acepta solo si la sesión no expiró, el destino es el owner, el nonce no se ha usado y el permiso requerido existe. AUTH001..005 verifican permisos de ORDER/WITHDRAW, unicidad de nonces, destino y no aceptación tras expiración.

El log TLC 2.19 informa 10.964 estados generados, 593 distintos, profundidad 6 y cero errores. El manifiesto identifica el alcance como **Local finite-state model checking** y contiene SHA-256 de modelo, configuración y log.

### Límites del modelo

- Owner y permisos iniciales son constantes; no se modelan emisión, delegación, revocación ni cambios de política.
- `expired` es un booleano, no tiempo real ni expiración temporal cuantificada.
- No modela autenticación criptográfica, identidad del solicitante, emisor de permiso ni autoridad externa.
- No modela recursos/contextos más allá de la cuenta destino y la operación.
- El nonce evita repetición dentro del estado modelado; no prueba anti-replay distribuido, almacenamiento compartido ni atomicidad entre servicios.
- El resultado formal no es prueba de implementación, testnet ni estado real observado. El README lo advierte expresamente para SC-003 y separa modelo, implementación, estado observado y evidencia.

### Dictamen para IS

**REUTILIZAR COMO PATRÓN:** invariantes explícitos, exploración de estados, no-replay dentro del modelo, expiración y distinción entre modelo y realidad.

**NO HEREDAR COMO IMPLEMENTACIÓN:** el modelo no es un servicio de autorización ni representa autoridad externa. Debe ampliarse si IS requiere delegación, revocación, tiempo, concurrencia, rollback o varias autoridades.

## 4. MIOD-001 — error, selección y observador

**Repositorio:** https://github.com/SolvensAmoris/error-mathematics  
**Fuentes:**
- `MIOD-001-ANNEX-SPARSE-REWARD-SUBSYSTEM.md` — blob `2fbd1c98c45e3b3ef04120433c2aa80a211cd393`
- `protocol.md` — blob `7cd0984a02b16960a2889122c25c97022fa91b4f`
- `H003_OBSERVER_DEPENDENCE.md` — blob `d9c56f21ffaa3f5d1ac7e5e3c0d6abcdcd50cede`

### Aportes

- `SELECCIÓN_ESTADÍSTICA ≠ SELECCIÓN_FUNCIONAL`.
- Distingue información disponible, información seleccionada e información que modifica la conducta.
- Separa discrepancia entre estado esperado y observado del destino posterior de una modificación.
- H003 plantea que instrumento, calibración, muestreo y procesamiento pueden contribuir a la discrepancia medida, sin afirmar que la observación cree la realidad.
- El protocolo MIOD exige controles, incertidumbre, separación exploratorio/confirmatorio, datos originales inmutables y procedencia por ensayo.

### Estado y límites

MIOD-001 se declara borrador de protocolo; no hay datos físicos confirmatorios registrados en los documentos recuperados. H003 está en estado PROPUESTA, sin evidencia confirmatoria. El anexo sparse reward se declara HIPÓTESIS/PENDIENTE y mantiene separados resultados externos sobre LLM y resultados propios de MIOD.

### Dictamen para IS

**REUTILIZAR COMO REGLA EPISTÉMICA:** no elevar frecuencia, correlación, recompensa, discrepancia o selección a función/propósito sin intervención y evidencia; registrar condiciones del observador y del instrumento; preservar hipótesis y explicaciones rivales.

**NO USAR COMO HECHO DEMOSTRADO:** los resultados MIOD aún no acreditan una teoría general del error, conciencia, intención o causalidad.

## 5. Síntesis: qué piezas ya existen y qué sigue siendo propio de IS

| Necesidad | Antecedente | Estado conservador |
|---|---|---|
| Distinguir OBS/INF/PRED | DAX v4.6 | Implementado en prototipo; tests presentes; no reejecutados aquí |
| Comparar orden/concurrencia temporal | DAX vector clocks | Implementado y cubierto por tests; no es semántica causal completa |
| Tratar UNKNOWN como no aceptación | DAX / StarkCore v2 | Contrato y rutas de código existentes |
| Validar credencial sin confundirla con permiso | StarkCore v2 | Prototipo ejecutable |
| Resolver permiso con estado vigente y ACL | StarkCore v2 | Prototipo in-memory |
| Anti-replay de un solo uso | StarkCore v2 / TICKO | Prototipo local; falta garantía distribuida |
| Model checking de invariantes de autorización | TICKO-SC-001 | Evidencia TLC histórica reproducible en artefactos; no reejecutada aquí |
| Integridad y registro de decisión | StarkCore v2 / MTE / Criptocromo | Componentes parciales; falta anclaje/independencia |
| Ontología universal de objetos, eventos, relaciones y límites | Ninguno de estos por sí solo | GAP DE IS |
| Propósito acotado de la inteligencia semilla y gobierno de mutaciones | Ninguno verificado | GAP DE IS |
| Observador independiente y separación de roles/fuentes/autoridad/ejecutor | Diseño parcial, no garantía integral | GAP DE IS |
| Sobre de decisión completo, firmado y revalidado en ejecución | Diseño parcial | GAP DE IS |
| Semántica de autoridad externa, delegación y revocación | TICKO y StarkCore dan piezas parciales | GAP DE INTEGRACIÓN |

## 6. Conclusión de investigación

La revisión cambia la línea base: no debemos diseñar desde cero un motor de seguridad. **NEURIA ya contiene un prototipo StarkCore v2 con 21 pruebas adversariales, y DAX aporta semántica temporal/epistémica; TICKO aporta un modelo formal acotado de autorización.**

La aportación propia de IS debe concentrarse en la integración y en lo que aún no está resuelto: ontología explícita, inteligencia semilla con propósito y límites no autoampliables, independencia del observador, gobierno/versionado de reglas y un estado de evaluación completo que pueda firmarse y revalidarse en el borde de ejecución.

No se ha modificado ninguno de los repositorios fuente ni se han ejecutado pruebas durante esta revisión. La clasificación de implementado/probado se refiere a artefactos presentes y evidencia histórica declarada, no a una certificación actual.
