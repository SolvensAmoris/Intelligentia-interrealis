# IS-001 — Matriz de vacíos de capacidades

**Versión:** 0.1-draft
**Estado:** investigación documental y de inspección; no constituye especificación normativa de IS.
**Antecedente directo:** `IS-001-correspondence-matrix-v0.1.md` (§6: "cerrar la matriz antes de diseñar módulos").
**Fecha de la pasada de inspección:** 2026-12-17/18.
**Regla heredada:** recuperar especificaciones originales → matriz de correspondencia → **identificar vacíos demostrables** → diseñar únicamente lo que falte. Este documento es el tercer paso; no es el destino, es el filtro que impide que IS nazca reinventando StarkCore.

## 0. Vocabulario de estados y regla de lectura

Se adopta el vocabulario de cinco estados del README §8, que contiene a los cuatro acordados el 2026-12-01:

| Estado | Significado | Correspondencia con el acuerdo del 2026-12-01 |
|---|---|---|
| `IMPLEMENTED_AND_TESTED` | Código localizado y pruebas **ejecutadas** con resultado verificable | IMPLEMENTED_AND_TESTED |
| `IMPLEMENTED_UNVERIFIED` | Código localizado; pruebas inexistentes o no ejecutadas | (cae entre IMPLEMENTED y DESIGNED; se conserva del §8) |
| `DESIGNED_ONLY` | Diseño o protocolo sin implementación demostrada | DESIGNED_ONLY |
| `KNOWN_GAP` | Carencia identificada | KNOWN_GAP |
| `NOT_FOUND` | No localizado en el alcance de búsqueda documentado | — |

`DOCUMENTAL_ONLY` (del acuerdo del 2026-12-01) se registra como **subcaso de `DESIGNED_ONLY`**: evidencia exclusivamente documental. Se usa en la columna de evidencia, no como estado adicional.

**Regla de evidencia de esta pasada:** toda afirmación de "probado" que sigue fue producida ejecutando las suites localmente el 2026-12-17/18 con `pytest`/`vitest` sobre clones recientes, o verificando la ejecución registrada en CI/GitHub por API. Lo que no se ejecutó en esta pasada se marca explícitamente. No se reejecutó ninguna campaña congelada.

## 1. Matriz de capacidades por componente

Referencias: repo @ commit de la pasada. "Blob/SHA" del documento vivo en `main` al momento de la inspección.

| # | Capacidad | Fuente @ commit | Archivos inspeccionados | Evidencia de ejecución (2026-12-17/18) | Estado | Vacío residual para IS |
|---|---|---|---|---|---|---|
| C1 | Separación REP ≠ STATE ≠ AGENCY ≠ PERMISSION como contrato operacional | starkcore-hri @ `a22b9dd` (2026-11-07) | `WHITEPAPER.md`, `SCIENCE.md`, `REPORT_v0.4_LOCKED.md`, `SEAL_v0.4.sh`, `MANIFEST_v0.4.sha256(.ots)`, `test_starkcore_gie_001.py`, `test_starkcore_gie_002.py`, `test_system_chain.py` | **DEMOSTRADO:** `pytest test_starkcore_gie_001.py test_starkcore_gie_002.py test_system_chain.py` → **12 passed** (0.05s). Sellos Merkle/OTS presentes como artefactos; no se verificó su anclaje Bitcoin en esta pasada | `IMPLEMENTED_AND_TESTED` (motores GIE/cadena) + componente documental para la ontología misma | La ontología REP≠STATE está **documentada y probada en motores de simulación**, no como evaluador externo. IS necesita la dirección inversa: aplicar la separación a objetos ajenos, no a sí misma. Falta: objeto evaluado, borde de ejecución |
| C2 | Memoria de trayectoria + encadenamiento criptográfico + firma (MTE) | Starkcore-Timeless @ `008eab0` (2026-11-03) | `api/validate.py`, `tests/test_validate.py`, `examples/make_trajectory.py`, `requirements.txt` | **DEMOSTRADO:** `pytest -q` → **38 passed** (0.63s), coincide con el README | `IMPLEMENTED_AND_TESTED` | Firma opcional por configuración; `witness_db` no es anclaje independiente (ya registrado en correspondencia §4). Para IS: firma del sobre **completo** de decisión y frescura |
| C3 | Verificación semántica de transiciones con PASS/FAIL/UNKNOWN | syf @ `ba59463` (2026-11-26) | `src/sif/verifier.py`, `src/sif/reporting.py`, `tests/test_verifier.py`, `tests/test_reporting.py`, `tests/test_totality.py`, `docs/semantic-contract-v0.2.md`, `docs/decisions/0001-result-status-and-findings.md` | **DEMOSTRADO:** `pytest -q` → **30 passed, 3 xfailed** (0.12s). A1–A3 están formalizadas como `xfail` con razón documentada; B5 parcial registrada | `IMPLEMENTED_AND_TESTED` con `KNOWN_GAP` residual (A1–A3 xfail, B5) | Mapear estados SIF → estados IS sin colapsar UNKNOWN; cerrar acumulación de hallazgos (B5) antes de adopción. **Actualiza correspondencia §4:** las "brechas A1–A3" ya no son fallos crudos, son contratos xfail tipados |
| C4 | Canonicalización determinista + DAG computacional | solvens-core @ `2f5a64b` (2026-11-28) | `solvens/cosmos/canonicalizer.py`; `tests/unit/` (test_core, test_orchestrator, test_providers, test_registry, test_router) | **INSPECCIONADO, NO PROBADO:** ningún archivo bajo `tests/` referencia al canonicalizer (grep `canonicaliz` en `tests/` → 0 resultados). No se ejecutó su suite completa (fuera de alcance de esta pasada) | `IMPLEMENTED_UNVERIFIED` | **Discrepancia de referencia:** la matriz de correspondencia cita `cosmos/canonicalizer.py` (blob `6426b7e0`); la ruta real es `solvens/cosmos/canonicalizer.py`. Antes de adopción: pruebas de determinismo, aislamiento de `_visited`, cobertura de hijos/aristas. IS necesita además canonicalización **ontológica** (tipos, topología, semántica), no solo AST |
| C5 | Grafo de dependencias + resolución verificable (SAT, AttestedDAG) | starkcore-resolver-demo @ `f977c77` (2026-07-23) | `starkcore_resolve.py`, `dep_solver/core.py`, `dep_solver/dag.py`, `dep_solver/solver.py`, `dep_solver/run_demo.py`, `EVIDENCIA.log` | **INSPECCIONADO:** código localizado y ejecutable (demo). **No se localizaron pruebas** (`find *test*` → 0). `EVIDENCIA.log` es registro documental, no reejecutable aquí | `IMPLEMENTED_UNVERIFIED` | Pruebas del solver/DAG; no confundir hash de paquete con identidad ontológica; adopción ≠ autorización |
| C6 | Frontera de confianza E==H + detección de tag mutable (CA-002) | ca002-check @ `0bde923` (2026-07-24) | `ca002-check.sh` (17 líneas), `RFC-0007.md` (16 líneas), `README.md` | **INSPECCIONADO:** script de auditoría defensiva mínimo, sin pruebas ni CI propio; es demostración documental del patrón | `DESIGNED_ONLY` (`DOCUMENTAL_ONLY`) | Patrón utilizable como **caso adversarial** de INV07/INV08, no como componente. La regla de bloqueo por tipo Git debe su especificación a IS |
| C7 | Separación claim/observación/evidencia/verificación + grafo de inferencia | claim-boundary-lab @ `a8555c7` (2026-11-27) | `MANIFEST.md`, `PROTOCOL.md`, `CLAIM_SCHEMA.md`, `README.md` | **INSPECCIONADO:** solo documentos; el propio README declara que no hay implementación ni experimento autorizado | `DESIGNED_ONLY` (`DOCUMENTAL_ONLY`) | Charter congelado, resto borrador. IS hereda el **marco epistemológico**; las reglas de inferencia/contradicción para el DAG ontológico siguen siendo vacío |
| C8 | Comparación de trayectorias, censura y disciplina experimental | criptocromo @ `a37da3a` (2026-12-17) | `src/experiments/behavioral-term-interventions.ts`, `tests/` (6 archivos), `.github/workflows/` (13), release `ATANOR-AT004-001-v1.0.0` | **DEMOSTRADO (2026-12-17):** `vitest run` → **47 passed**; `tsc -b` sin errores; SHA-256 del ZIP del release AT-004 y del nuevo AT-001 verificados byte a byte contra lo registrado | `IMPLEMENTED_AND_TESTED` (primitivas y comparadores) + campañas congeladas con auditoría | Cuándo una diferencia observacional cambia la identidad/validez del objeto ontológico — sin resolver (correspondencia §2). No convertir equivalencia conductual en ontológica |
| C9 | Disciplina de evidencia, reproducibilidad y estados experimentales | error-mathematics @ `7e0253e` (2026-12-17) | `EXPERIMENTS/STATUS.md`, `EXPERIMENTS/MIOD-001-WATER/SYNTHETIC/REPLICATION-001/` (incluye `ARCHIVE-001/` de hoy), `.github/workflows/miod-001-replication.yml` | **DEMOSTRADO (2026-12-17):** CI del rerun 48825557587 → 51/51 checks; artifact exportado a `ARCHIVE-001/` con SHA256SUMS (PR #9, fusionado hoy); suite local 40/40 | `IMPLEMENTED_AND_TESTED` (reproducibilidad del artifact) | El modelo del error/discrepancia es **provisional** (preregistro físico ESPECIFICADO, sin datos físicos). IS puede heredar el **registry de estados y la distinción reproducible ≠ replicado**, no una teoría del error cerrada |
| C10 | Lenguaje de políticas, gramática y restricciones topológicas | -Cosmos- @ rama `main`, dir `rfc/` | `rfc/rfc-0004-ESPECIFICACION-FINAL.md` (+ gramática formal, modelo semántico, reglas de validación), `rfc/rfc-0008-mapa-gravedad.md` | **VERIFICADO POR API:** el directorio `rfc/` contiene **RFC-0004 (4 docs) y RFC-0008**. **RFC-0007 y RFC-0009 no existen como documentos** en `rfc/` | `DESIGNED_ONLY` (`DOCUMENTAL_ONLY`) | **Confirma la discrepancia §4 de la correspondencia:** las menciones de RFC-0007/0009 en README/estados G-001–G-007 apuntan a documentos no localizados. IS no debe heredar estados de auditoría declarativos sin artefacto normativo. Decidir: ¿Cosmos como lenguaje de políticas de IS o solo precedente? |
| C11 | Contratos de ancla de autoridad externa y borde de política (INV07/INV08) | Intelligentia-interrealis @ `b96f1c0` (2026-12-17) | `conformance/IS-001/INV07/*` (contrato, verificador, test), `conformance/IS-001/INV08/*`, `tools/validate_fixtures.py`, `tests/` (3 archivos), `conformance/IS-001/v0.1/fixtures.json` | **DEMOSTRADO:** `unittest discover tests` → **37 OK**; `validate_fixtures.py` → 15/15 fixtures `VALID` pero **`evaluation_status: NOT_RUN` en todos** | `DESIGNED_ONLY` con contratos probados estructuralmente (2 de 8 invariantes) | Oráculo semántico inexistente (§ del readiness review); INV01–INV06 sin contrato ni verificador; matriz de trazabilidad §10 sin completar |
| C12 | Prerregristro experimental independiente (línea DWS) | Intelligentia-interrealis @ `b96f1c0` (2026-12-17) | `research/delegation-without-surrender/OSF-PREREGISTRATION-PROTOCOL-v0.2.md`, `DESIGN-DECISIONS-v0.1.md` | **INSPECCIONADO:** protocolo v0.2 con H1–H3, 3 condiciones, correcciones de alcance; estado "pilot pending", "not frozen for OSF", sin ejecutor | `DESIGNED_ONLY` | Piloto no ejecutado. Primera oportunidad de evidencia **ejecutada** del dominio IS; no debe congelarse el protocolo sin piloto |

## 2. Hallazgos nuevos de esta pasada (actualizan la matriz de correspondencia)

1. **SIF/syf:** A1–A3 están formalizadas como `xfail` con razón documentada y la suite pasa (30 passed, 3 xfailed). La frase "brechas A1–A3" de la correspondencia §4 debe leerse como "contratos xfail tipados", no como fallos crudos. El vacío B5 (acumulación de hallazgos) sigue abierto.
2. **solvens-core:** la ruta real del canonicalizer es `solvens/cosmos/canonicalizer.py`, no `cosmos/canonicalizer.py` como cita la correspondencia (§2, fila 2). Y ningún test bajo `tests/` lo referencia: la advertencia de la correspondencia sobre determinismo/`_visited` no era hipotética, es vigente.
3. **Cosmos RFC-0007/RFC-0009:** confirmado por API que no existen como documentos en `rfc/`. Las menciones del README y de `ESTADOS_DE_AUDITORIA_G001_A_G007` quedan como discrepancias **abiertas**, no resueltas.
4. **starkcore-hri:** los 12 tests de GIE-001/GIE-002/system-chain pasan (0.05s). La ontología v0.4 LOCKED tiene pruebas ejecutables de sus motores; su sello `.ots` existe como artefacto pero no se verificó su anclaje.
5. **starkcore-resolver-demo:** sin pruebas localizadas; `EVIDENCIA.log` es documental. Desciende a `IMPLEMENTED_UNVERIFIED`.
6. **ca002-check:** es un script de 17 líneas; su valor para IS es como **caso adversarial** de INV07 (autoridad fabricada desde texto del emisor), no como componente reutilizable.

## 3. Vacíos demostrables que siguen siendo propios de IS

Después de esta pasada, los vacíos de la correspondencia §3.2 se actualizan así:

**Cerrados o con antecedente probado (no rediseñar):** separación de planos con tests (C1), memoria de trayectoria (C2), verificación semántica con UNKNOWN (C3), comparación de trayectorias con censura (C8), disciplina de reproducibilidad (C9).

**Sigue siendo vacío de diseño de IS (con la evidencia que lo demuestra):**
1. **Objeto ontológico evaluado** — ningún antecedente define qué se evalúa; MTE valida trayectorias propias, no objetos ajenos (C1, C2).
2. **DAG ontológico** — el DAG computacional existe (C4, C5) pero sin tipos ontológicos, proyecciones, ni política de ciclos; H12 tiene contrato (research local) sin evaluador (C11).
3. **Oráculo semántico / evaluador** — 15 fixtures `NOT_RUN`; los invariantes INV01–INV06 sin contrato (C11). **Este es el vacío técnico más grande medido en artefactos existentes sin ejecutar.**
4. **Estado canónico firmado del sobre completo** — MTE firma opcionalmente y por configuración; el sobre de decisión §5 del README sigue sin especificación (C2).
5. **Vínculo con autoridad externa no fabricable** — INV07 tiene contrato probado estructuralmente; CA-002 y l1Ha-style adapters son solo patrones (C6, C11).
6. **Verificación en el borde** — INV08 tiene contrato; ningún antecedente implementa revalidación atómica en ejecución (C11).
7. **Reglas versionadas con digest de política** — Cosmos aporta lenguaje documental sin artefactos normativos localizables para RFC-0007/0009 (C10); INV08 declara la necesidad sin implementarla.
8. **Revocabilidad efectiva de autoridad delegada** — DWS la aborda mediante intentos posteriores a revocación y latencia de recuperación; el protocolo v0.2 está especificado, pero el piloto no existe (C12). No equivale a demostrar frescura ni expiración.
9. **Frescura y expiración de decisiones** — no hay en las fuentes inspeccionadas un contrato operacional ni una evaluación experimental que establezca vigencia temporal, criterio de obsolescencia o expiración de una decisión. Se mantienen como vacíos no cubiertos; no se atribuyen a DWS.

## 4. Regla de aceptación y siguiente fase

**Regla (heredada de correspondencia §6):** no se construye un componente nuevo si una capacidad existente satisface el mismo contrato con evidencia suficiente; no se reutiliza por nombre o README. Esta matriz añade: **toda reclasificación de estado requiere cita ejecutable (comando, resultado, fecha, commit)**.

**Antes de diseñar módulos de IS:**
1. Resolver las dos discrepancias documentales confirmadas (RFC-0007/0009; ruta del canonicalizer) o marcarlas como límites permanentes de la herencia.
2. Convertir cada vacío de §3 en pregunta de diseño con criterio de cierre observable.
3. Mantener separados los tipos de evidencia que pueden producir los dos frentes prioritarios: el oráculo semántico (vacío 3) produce **evidencia de conformidad ejecutada** sobre reglas y fixtures; DWS (vacío 8) produce **evidencia experimental de comportamiento** sobre revocabilidad. No son intercambiables ni agotan todas las formas posibles de prueba.
4. Si se ejecuta un piloto DWS exploratorio, sus resultados sirven para depurar procedimiento y parámetros. Cualquier ajuste posterior a hipótesis, métricas, exclusiones o parámetros debe quedar registrado. Los datos del piloto no se presentarán como confirmación independiente de H1–H3. El experimento confirmatorio requiere versión y parámetros congelados antes de recoger su muestra confirmatoria.

**Contabilidad de las 12 capacidades (sin categorías omitidas):**
- **5 IMPLEMENTED_AND_TESTED:** C1, C2, C3, C8 y C9.
- **2 IMPLEMENTED_UNVERIFIED:** C4 y C5.
- **3 DESIGNED_ONLY con evidencia exclusivamente documental (DOCUMENTAL_ONLY):** C6, C7 y C10.
- **1 DESIGNED_ONLY con contratos sometidos a pruebas estructurales, pero sin evaluación semántica:** C11.
- **1 DESIGNED_ONLY (protocolo experimental sin ejecutor ni piloto):** C12.

La categoría de C11 no se suma a las cinco capacidades semánticamente implementadas y probadas: sus 37 pruebas acreditan los verificadores estructurales disponibles y la validación de fixtures, mientras que los 15 fixtures conservan `evaluation_status: NOT_RUN`.

---

**Conclusión provisional:** las 12 capacidades quedan contabilizadas explícitamente. Cinco tienen pruebas ejecutadas en esta pasada; dos contienen código sin pruebas localizadas o ejecutadas; tres son antecedentes documentales; C11 tiene contratos con pruebas estructurales pero carece de evaluación semántica; C12 tiene protocolo sin ejecutor ni piloto. Los vacíos propios de IS siguen siendo los identificados, ahora con la precisión de qué antecedente demuestra qué límite. IS sigue empezando donde termina la integración rigurosa — y esta matriz es el inventario de dónde exactamente termina.