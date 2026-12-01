# IS-001 — Addendum Re-pull
## Agente: Investigador Forense
## Pieza 02 — Recuperación adicional H-06 a H-09

**Estado documental:** recibido del agente y preservado para análisis.  
**Resultado declarado:** apareció evidencia textual nueva, pero incompleta y sin verificación por repositorio. No se afirma implementación de IS. Clasificaciones conservadoras.

## 1. Nuevos hallazgos

### H-06 — Evidence Graph: grafo como laboratorio de procedencia
- **Fecha aproximada:** 2026-07-31 a 2026-08-06.
- **Fuente:** conversaciones recuperadas; sin conversation ID, repo o commit verificable. Código solo como snippet de chat.
- **Problema:** separar evento documentado, interpretación posterior y mitología popular. El grafo es laboratorio de procedencia, no máquina de decidir verdad absoluta.
- **Nodos/aristas:** nodos como Tesla, Edison, patentes, empresas, disputas y narrativas. Aristas con claim, from, to, relation_type, source, confidence HIGH/MEDIUM/LOW y R: 1/0. Tipos citados: causal, temporal, semántica, temporal_laboral, anecdotal, causal_robo, competencia_comercial.
- **Regla central:** una arista “ocurrió antes que” no equivale a “causó”. EVENTO ≠ INTERPRETACIÓN ≠ CAUSALIDAD.
- **Regla de No-Herencia:** si A→B está VERIFIED como temporal, A→B como causal permanece HYPOTHESIS hasta evidencia propia. Validez no hereda entre tipos de relación. Snippet: if edge.relation_type != claimed_type: R = 0.
- **Resultados reportados en chat:** test_edison_tesla.py con 4 aristas: VERIFIED 2 / HYPOTHESIS 2; Lincoln-Kennedy: VERIFIED 3 / HYPOTHESIS 3. Sin archivos, logs o ejecución verificable.
- **Límites:** no hay tratamiento de ciclos, concurrencia ni firma de aristas; no hay prevención formal de ciclo de autorización.
- **Aporte potencial:** nodos y aristas tipadas, relation_type obligatorio y regla de no-herencia.
- **Clasificación del agente:** IMPLEMENTED_UNVERIFIED.

### H-07 — Firma de Estado / Hilo firmado / I_A / S_t
- **Fecha:** 2026-07-22 a 2026-07-30.
- **Fuente:** conversaciones recuperadas, sin IDs ni artefactos verificables.
- **Problema:** distinguir trayectorias mediante invariantes sin afirmar reconstrucción causal total.
- **Definiciones:** S_t = (x, y, z, t, E, H, C...), incluyendo coordenadas, tiempo, temperatura, entorno, decisiones humanas y contexto. “La firma no está en un solo dato, sino en la relación entre ellos”. Evento firmado si invariantes permiten distinguir su trayectoria en un espacio de estados.
- **Fórmula propuesta en conversación:** I_A = H(G_0 || M(P) || Π_0 || Γ || ℰ). Se distingue firma ontológica (no verificable) de firma epistemológica (distinguibilidad con invariantes observables).
- **Snippet:** SHA256 a la entrada y registro local firmas.log; filtro de palabras que detiene y registra alertas. No es firma asimétrica.
- **Límites:** snippet sin repo/tests; SHA256 + log local no protege contra suplantación externa; filtro de palabras es frágil y no evalúa semánticamente evidencia; la firma no reconstruye toda la cadena causal.
- **Aporte:** firma epistemológica candidata basada en invariantes y separación ontológica/epistemológica.
- **Clasificación:** DESIGNED_ONLY para I_A/S_t; IMPLEMENTED_UNVERIFIED para snippet SHA256 + log.

### H-08 — SYNC_PROTOCOL / StarkCore Cosmos: GatedCosmosExecutor, AttestedDAG, Temporal Validator
- **Fecha aproximada:** 2026-07-31 12:08-12:09 UTC, según salida ls -lh mostrada en chat.
- **Fuente:** texto pegado por el usuario con terminal ~/solvens-core y archivo SYNC_PROTOCOL.md copiado a ~/starkcore/docs/. Sin hash, repo remoto o commit.
- **Problema:** constitución de ejecución verificable: Identidad → Evidencia → Validación → Admisión → Ejecución. Nada ejecuta sin demostrar que sigue siendo el artefacto publicado.
- **Reglas:** no aceptar identidad mutable; no ejecutar antes de validar; no confundir scaffold con implementación; no sustituir evidencia por narrativa; reproducir, medir, verificar y documentar.
- **Componentes descritos:** SeedChannel/Channel 7 hace canonicalización + SHA256; AttestedDAG verifica identidad publicada antes del scheduler y bloquea lo no verificado; Temporal Validator produce OK o E401 BLOCK según restricción temporal; GatedCosmosExecutor compara expected con real + policies al ejecutar.
- **Riesgos reconocidos:** providers y HTTP routing eran scaffold; published_hashes en memoria se pierde al reiniciar; identity_hash es SHA256 sin firma asimétrica; PROOFS_LOG con utcnow() cambia hash.
- **Tests:** se afirmaron 4 tests reproducibles en chat, pero no hay logs/archivos verificables fuera del chat.
- **Pendientes expresos:** providers reales, red/HTTP routing real, firmas criptográficas completas, persistencia de evidencia, scheduler productivo y benchmarks reales.
- **Siguiente paso propuesto en chat:** cosmos/runtime/evidence_store.py como JSONL append-only con seed_identity + attestation + temporal_check + execution_decision; después cosmos/security/signed_channel.py con SHA256 + Ed25519.
- **Aporte:** antecedente conceptual más cercano al borde de ejecución: Gate antes de execute(), identidad publicada, validación temporal y requisito de evidencia append-only.
- **Clasificación:** IMPLEMENTED_UNVERIFIED.

### H-09 — Permisos: hallazgo negativo parcial
- **Fecha:** 2026-07-18 y 2026-08-06.
- **Fuente:** conversaciones recuperadas; sin relación directa con IS.
- **Contenido:** configuración de token GitHub repo + workflow y superposición de aplicaciones sobre apps bancarias/billeteras.
- **Aporte:** principio de mínimo privilegio, pero no modelo de delegación, autoridad externa ni permisos revocables para IS.
- **Clasificación:** KNOWN_GAP para permisos/delegación en IS.

## 2. Matriz actualizada

| Necesidad IS | Antes | Después del re-pull |
|---|---|---|
| Ontología objetos/estados/eventos/relaciones | Parcial | H-06 aporta nodos y aristas tipadas, relation_type obligatorio |
| Identidad, persistencia, procedencia | Parcial | H-08 aporta identidad publicada y Gate; persistencia sigue pendiente |
| Observación/inferencia/predicción | Fuerte en ATANOR | Se mantiene; H-06 añade no-herencia |
| Causalidad/concurrencia/temporalidad | Débil | H-06 separa temporal de causal; concurrencia sigue NOT_FOUND |
| Grafos/ciclos/dependencias | Parcial | H-06 aporta grafo dirigido tipado; ciclos siguen NOT_FOUND |
| Propósito y reglas acotadas | Media | Se mantiene |
| Autoridad externa/permisos/delegación | Fuerte conceptual en StarkCore | Sin mejora real; H-09 es operativo, no modelo |
| Evidencia e incertidumbre | Fuerte | H-06 añade confidence y R por arista |
| Firma/integridad/memoria | Débil | H-07 aporta S_t/I_A; firma asimétrica pendiente |
| Independencia del observador | Fuerte | Se mantiene |
| Anti-autoautorización/mutación silenciosa | Fuerte conceptual | H-08 aporta comparación expected vs real + policies, no verificada |
| Verificación en borde | Débil | H-08 describe GatedCosmosExecutor, Temporal Validator y AttestedDAG; sin verificación externa |

## 3. Tensiones nuevas
- H-06 exige evidencia separada por relation_type; H-07 propone invariantes de firma que sobreviven a cambios. Resolver si la firma de estado se propaga a aristas o cada arista requiere firma propia.
- H-08 usa SHA256 como identidad; H-07 propone distinguir trayectorias mediante invariantes. Un hash global cambia ante cualquier cambio mínimo. Se plantea separar hash estable e identidad temporal, pendiente de formalización.
- Los pendientes de H-08 confirman que el material descrito era scaffold/Gate y no sistema productivo.

## 4. Diez aportaciones potenciales actualizadas
1. Regla de No-Herencia entre relation_type.
2. Arista declara relation_type + source + confidence + R.
3. S_t como tupla de estado y firma por invariantes I_A.
4. Gate publish(expected) → execute(expected == real + policies).
5. No aceptar identidad mutable ni ejecutar antes de validar.
6. AttestedDAG + Temporal Validator E401 como patrón de borde.
7. evidence_store.py append-only como requisito.
8. Evolución propuesta SHA256 + Ed25519.
9. Separar firma ontológica y epistemológica.
10. CORROBORATION ≠ CERTAINTY y R/U/D separados.

## 5. Vacíos persistentes
- Manejo de ciclos en grafos dirigidos: NOT_FOUND.
- Modelo de concurrencia: NOT_FOUND.
- Delegación, revocación y autoridad externa formal: NOT_FOUND / KNOWN_GAP.
- Firma asimétrica implementada: NOT_FOUND.
- Persistencia append-only implementada y verificada: NOT_FOUND.
- Tests reproducibles fuera del chat: NOT_FOUND.
- Repo, commit y hash verificables de los artefactos H-06 a H-08: NOT_FOUND.

## 6. Procedencia y estado
No se proporcionaron IDs de conversación, URLs propias, commits ni hashes. Los resultados y snippets son referencias de memoria conversacional. IMPLEMENTED_UNVERIFIED es la clasificación propuesta por el agente, no una verificación independiente de este repositorio. No se reprodujeron pruebas ni se inspeccionaron repositorios fuente.

## 7. Inventario JSON resumido
```json
{
  "report": "IS-001 Addendum Re-pull",
  "new_findings": [
    {"id":"H-06","name":"Evidence Graph Tesla-Edison Lincoln-Kennedy","date":"2026-07-31 to 2026-08-06","classification":"IMPLEMENTED_UNVERIFIED","key_rule":"Validity does not inherit across relation_type. Temporal VERIFIED != Causal VERIFIED.","fields":["claim","from","to","relation_type","source","confidence","R"],"code_verified":false,"tests_verified":false},
    {"id":"H-07","name":"Signed thread S_t I_A","date":"2026-07-22 to 2026-07-30","classification":"DESIGNED_ONLY; SHA256 snippet IMPLEMENTED_UNVERIFIED","formula_user":"S_t = (x,y,z,t,E,H,C...)","formula_proposed":"I_A = H(G0 || M(P) || Pi0 || Gamma || E)","asymmetric_signature":false},
    {"id":"H-08","name":"SYNC_PROTOCOL StarkCore Cosmos","date":"2026-07-31","classification":"IMPLEMENTED_UNVERIFIED","components":["SeedChannel","AttestedDAG","Temporal Validator E401","GatedCosmosExecutor"],"claimed_tests":"4 tests claimed in chat, not verified","pending":["real providers","real HTTP routing","full crypto signatures","evidence persistence","productive scheduler","real benchmarks"],"next_proposed":["cosmos/runtime/evidence_store.py append-only JSONL","cosmos/security/signed_channel.py SHA256+Ed25519"]},
    {"id":"H-09","name":"Permissions GitHub overlay","date":"2026-07-18 and 2026-08-06","classification":"KNOWN_GAP","contributes_to_IS":"least privilege only; no delegation model"}
  ],
  "still_not_found":["directed graph cycles handling","concurrency model","delegation/revocation/authority model","asymmetric signature implementation","verified persistent append-only evidence store","verified source repo/commit/file hash"]
}
```
