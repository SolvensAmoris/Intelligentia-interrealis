# IS-001 — Anexo de arqueología de memoria histórica

**Versión:** 0.1-draft  
**Estado:** hallazgos recuperados de memoria conversacional; requieren contraste con fuentes primarias.

## 1. Alcance

Esta revisión recupera antecedentes de conversaciones previas, no equivale a una búsqueda exhaustiva de cada mensaje histórico ni a inspección actual de todos los repositorios. Cuando no se dispone del documento o código fuente en esta pasada, el hallazgo es una pista documental, no una capacidad verificada. Las pruebas locales solo acreditan el alcance efectivamente modelado.

## 2. Trabajos históricos que faltaban en la matriz

| Trabajo | Antecedente recuperado y estado conocido | Relevancia para IS | Fuente primaria pendiente |
|---|---|---|---|
| **NEURIA / EMANTERGIA / ENTRELUMBRE / DAX v4.6** — [NEURIA](https://github.com/SolvensAmoris/NEURIA), [EMANTERGIA](https://github.com/SolvensAmoris/emantergia) | Especificación referida en conversaciones: REP ≠ STATE ≠ PERMISO; leer no autoriza; OBS/INF/PRED separados; persistencia ≠ identidad. DAX v4.6 incluye concurrencia, causalidad, relojes vectoriales, REL_CANDIDATE, desenrollado/condensación de ciclos y auditoría anti-clipping. Reporte histórico: 21/21 pruebas CI Python 3.12; simulación TypeScript original no reproducida. `_cycle_type()` se identificó como heurística textual (“agua”), no validación ontológica/física. | **Antecedente de alto valor.** Ontología temporal, distinción observación/inferencia/predicción, causalidad vs concurrencia, persistencia vs identidad y tratamiento de ciclos. | README, especificación DAX v4.6, commits referidos `b1fbaa3` / `72e07a0`, tests, criterios anti-clipping y comparación con DAX v4.5 congelada. |
| **TICKO-SC-001 / AUTH-001..005** — [ticko-sc-001](https://github.com/SolvensAmoris/ticko-sc-001) | Modelo TLA+/Python para autorización de session keys: identidad, permisos, nonce único, replay, expiración y evidencia SHA-256. Conversación 31-10-2026: 14 pruebas Python PASS; TLC exploró 593 estados sin errores según reporte. Modelo local, no validó Ticko Testnet ni seguridad distribuida. | **Alto valor para autoridad/tiempo.** Precondiciones explícitas, no-replay, unicidad, expiración y exploración formal de estados. | TLA+, CFG, invariantes AUTH-001..005, reporte TLC, tests y definición de emisor/consumidor del permiso. |
| **TICKO-SC-003 / SC-003.1 Hedge Netting** | Modelos formales de liquidación/neteo. Conversación 01-11-2026: SC-003 reportó 2.692 estados PASS; SC-003.1 reportó 418.304 generados / 287.232 distintos, cero violaciones. Faltaban PnL, fees, precios, aislamiento real y fórmula bankruptcy. | Patrón de verificación de reglas bajo concurrencia y estados límite; no es ontología de IS. | Modelos TLA+, cfg, invariantes, trazas y supuestos excluidos. |
| **Dyck TGG / Ligatti soundness-transparency / Schneider safety** | Líneas teóricas discutidas en trabajos de StarkCore; no se recuperó en memoria un artefacto exacto ni estado implementado verificable. | Potencial para gramática/estructura de reglas, garantías de enforcement y políticas de seguridad sobre trazas/prefijos. | Conversaciones originales, formalizaciones, ejemplos y repositorios asociados. No atribuir resultados formales hasta recuperar los documentos. |
| **StarkCore skeleton / MIOD / SIF** | Diseño histórico con authorization.py, integrity.py, evidence.py y firewall.py previsto; SIF VALIDO/AMBIGUO/INCOMPATIBLE; MIOD compara predicción con y sin trayectoria y preservación de identidad/tipo/significado. Conversación 27-11: esqueleto incompleto; firewall.py ausente; faltaban controles de recurso/alcance/identidad, estado indeterminado y pruebas adversariales; dos clases SIF/loggers. | Relaciona integridad, evidencia, autorización y enforcement; MIOD aporta comparación de estados con y sin memoria histórica. | Diseño original de módulos, contratos y relación evolutiva con MTE, HRI y syf. |
| **MIOD-001 — Sparse Reward Subsystem** — [error-mathematics](https://github.com/SolvensAmoris/error-mathematics) | Anexo `EXPERIMENTS/MIOD-001-WATER/ANNEXES/MIOD-001-ANNEX-SPARSE-REWARD-SUBSYSTEM.md`; distingue STATISTICAL_SELECTION ≠ FUNCTIONAL_SELECTION; preguntas Q1 selección, Q2 discrepancia, Q3 destino de modificaciones. Conversación 25-11: commit referido `a0a167c...`, estado HYPOTHESIS/PENDING; protocolo v0.1 intacto. | Evita convertir frecuencia, correlación o recompensa estadística en función, finalidad o regla ontológica. | Anexo completo, protocolo preregistrado, datos y criterios de falsación. |
| **SCSF-001 / portal ciudadano** | Diseño de ruta ciudadana para acoso digital: sin cuenta, sin carga de evidencia ni datos identificables; filtro de peligro, rutas escuela/plataforma y borrador de reporte. Matriz distingue TECHNICAL_RESULT y LEGAL_STATUS; NO_EVIDENCE → INDETERMINATE. | Caso útil para comprobar separación entre resultado técnico, interpretación jurídica y autoridad institucional; privacidad y minimización de datos. | Matriz, contrato ciudadano e invariantes de privacidad. No incorporar el portal al núcleo de IS. |

## 3. Principios históricos que deben sobrevivir a la integración

1. REPRESENTACIÓN ≠ ESTADO ≠ PERMISO.
2. LEER ≠ AUTORIZAR.
3. PERSISTENCIA ≠ IDENTIDAD.
4. OBSERVACIÓN ≠ INFERENCIA ≠ PREDICCIÓN.
5. CONCURRENCIA ≠ CAUSALIDAD.
6. ESTADÍSTICA ≠ FUNCIÓN.
7. VALIDEZ LOCAL ≠ SEGURIDAD DISTRIBUIDA.
8. POLÍTICA DECLARADA ≠ ENFORCEMENT EFECTIVO.
9. MEMORIA DE TRAYECTORIA ≠ VERDAD.

## 4. Nuevas preguntas de diseño para IS

- ¿Cómo representa el DAG relaciones causales, temporales, concurrentes y candidatas sin elevarlas a hechos por defecto?
- ¿Cómo distingue IS observación, inferencia y predicción?
- ¿Cómo impide que una inteligencia semilla amplíe sus reglas, autoridad o propósito por sí misma?
- ¿Cómo firma un estado canónico completo y temporal, sin convertir la firma en verdad absoluta?
- ¿Cómo separa el observador, la fuente de evidencia, la autoridad, el almacenamiento y el ejecutor?
- ¿Cómo se valida el sistema ante replay, expiración, rollback, concurrencia y cambios de contexto?

## 5. Orden de recuperación de fuentes

**Prioridad 1:** NEURIA DAX v4.6; TICKO-SC-001; paper Beyond the Sandbox y especificación MTE completa.

**Prioridad 2:** DAX v4.5 / EMANTERGIA; MIOD-001 completo; fuentes Dyck TGG, Ligatti y Schneider.

**Prioridad 3:** TICKO-SC-003 / SC-003.1; SCSF-001.

## 6. Regla de integración

Ningún antecedente se incorpora automáticamente al núcleo de IS. Primero se recupera su fuente primaria, se identifica el contrato reutilizable, se verifica su alcance y se conservan sus supuestos y límites. No se construye un componente nuevo si uno existente satisface el mismo contrato con evidencia suficiente.

**Conclusión:** la memoria histórica descubre antecedentes que no estaban suficientemente representados en la primera matriz, especialmente NEURIA/DAX, TICKO/TLA+, MIOD-001 y la formalización de reglas de seguridad. Deben revisarse antes de cerrar la definición de IS.
