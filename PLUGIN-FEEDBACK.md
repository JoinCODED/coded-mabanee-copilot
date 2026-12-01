# Plugin feedback (coded-workshop-builder 0.4.0) · from the Mabanee build, 1 Dec 2026

1. **Client mix misses the day-page timeline.** The animated "light" circle on the day timeline is drawn with inline CODED blues (`fill="rgba(47,116,214,.16)" stroke="#6F9CE8"`), not mixed to the client colors, and its `.viz-lbl.hot` label fails contrast (2.8:1) in the glow state. qa.cjs pages reports it on every day page. Kit cannot fix it (engine file).
2. **surveys.py final survey.** It writes `q_can1`, `q_can2` for the first two "I can" items; surveys.md says they must be `q_4` and `q_5`. It also leaves out `q_ai` and `q_safe` for an AI workshop. Fixed by hand in the portal draft.
3. **surveys.py PRE intro.** The `q_intro` text drops the closing sentence "It is not graded: it shows us how much you learned in the <workshop>." from surveys.md. Added by hand in the portal.
4. **Flag answers that are short numbers** ("24") collide with other text on the lab page and trip the "flag answer shows on the public lab page" check; worth a hint in SCHEMA.md (use a word).
5. **Leftover-words list** flags "Najma" (an old build). New kits can pick a colliding name without knowing; worth listing the leftover words in SCHEMA.md or KIT-SPEC.
