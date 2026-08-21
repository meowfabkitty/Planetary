# Planetary AI Core

## Control loop

`observe -> model -> explain -> recommend -> human/local approval -> decide -> implement -> audit -> feedback`

The AI layer is advisory by default. Consequential physical actions remain behind explicit authorization and audit controls.

## OpenAI integration boundary

`agents_sdk.py` isolates provider-specific orchestration from the Planetary Intelligence core. This allows model/provider changes without changing the governance, safety, or protocol layers.

## Design principles

- Simulation-first.
- Local autonomy under degraded connectivity.
- Explainable recommendations with provenance.
- Human/local authorization for consequential actions.
- No model-level bypass of constitutional or security controls.
- Full auditability for consequential recommendations and actions.
