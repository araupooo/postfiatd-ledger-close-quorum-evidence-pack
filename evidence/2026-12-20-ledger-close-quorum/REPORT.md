# Postfiatd ledger-close and quorum evidence pack

Date: 2026-12-20. Pinned postfiatd `0085a1ff885d6a446369cf73a4430f75af22be55`.
Labels: verified (local model/pinned text), documented-only, unproven.

## Protocol map
| Area | Source | Rule | Label |
|---|---|---|---|
| validation counting/quorum | `src/xrpld/app/misc/detail/ValidatorList.cpp:1898-1934` | quorum=max(ceil(.67*effective UNL),ceil(.6*UNL)); 67% devnet/testnet vs XRPL 80% comment | verified arithmetic; mainnet documented-only |
| staleness/expiry | `src/xrpld/consensus/Validations.h:40-80` ValidationParms | WALL 5min, LOCAL 3min, EARLY 3min, SET_EXPIRES 10min | verified constants/model |
| close timing | `src/xrpld/consensus/LedgerTiming.h` | resolutions 10/20/30/60/90/120s, default 30s, genesis 10s | verified constants |
| amendment gating | `src/xrpld/rpc/detail/Handler.h:82`, `NetworkOPs.h:217` isAmendmentBlocked | condition-bearing RPC returns rpcAMENDMENT_BLOCKED when blocked | verified model |

## Negative cases
below-quorum (66<67 stalled, 67 closed), duplicate validations (5 entries/3 unique), stale/expired (300s current, 301 stale, set expires 600s), split validations (67/33 one side; 67/67 both-close unsafe flag), stalled close, amendment-blocked — all verified local model in logs/harness.json expected-vs-actual. Live consensus behavior unproven.

## What this does not prove
No live network/consensus execution; timing under load, proposal propagation, negative-UNL dynamics unproven; 67% mainnet suitability documented-only per source comment.
