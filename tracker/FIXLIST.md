# Chess Scholar — Fix List (2026-12-02)

Living list of known pending fixes, ordered by priority. Each item: what, where, how to verify.
Ground rule for every chess claim: verify with chess.js/python-chess before changing text.
After edits: sync `content/lessons/` mirror in chess-scholar-web, rebuild, deploy, commit + push both repos.

## Phase A — remaining lesson content fixes (from the 2026-11/12 review)

- [x] **lesson-16 (deflection)** (2026-12-02): broken Nd6 example replaced with verified `1.Nxc7! Rxc7 2.Rxa5` skeleton; illegal `Qh8+ Rxh8` example replaced with verified `1.Qxe5+! Rxe5 2.Rxa8+` skeleton (d7-Knight guard, both king moves covered); Position-3 self-argument blob (~19 lines) replaced with verified `1.Nxf7+!` skeleton; Diagram 4 double-version collapsed into one clean no-deflection case; FEN line added under every new fence; grids now match their FENs (6/6 boards render correctly in the web audit — 51 clean).
- [x] **lesson-17 (decoys)** (2026-12-02): every example was broken at move 1 — `Qh8+` blocked by Black's own h7 pawn, Greek-Gift `Bxh7+` blocked by Black's f7 pawn (wrong bishop route), Position 3 captured the Black king (`Rxh8+` with king on h8). Rebuilt with three chess.js-verified sacrifices: smothered-mate queen sac (`1.Qg8+! Rxg8 2.Nf7#`, Rxg8 is the only legal reply), Greek Gift with the correct d3-bishop route + h4-pawn guard (`1.Bxh7+ Kxh7 2.Ng5+! — Qxg5?? hxg5 loses the Queen; Kg8/Kh8/Kg6 all met by checks`), Queen-decoy corridor mate (`1.Qxd8+! Rxd8 2.Rxd8#`, Rxd8 the only legal reply); Historical Note corrected (Immortal = 22.Qf6+!! … 23.Be7#, per source PGN; Opera = 16.Qb8+!! Nxb8 17.Rd8# — both replayed move-for-move in chess.js); ~110 lines of authoring self-talk removed; FEN lines added under every fence; 6/6 boards render exactly.
- [x] **lesson-20 (mate-in-2)** (2026-12-02): the heaviest one — ~330 lines of authoring self-argument & multiple dead ends replaced with three chess.js-verified positions: (1) `1.Qd8+! Ne8 2.Qxe8#` (check + the ONLY legal reply is the block; brute-force-searched with python-chess to confirm Ne8 is literally the only legal move and Qxe8 is mate); (2) `1.Qxg8+! Kxg8 2.Ra8#` (the author's own correct idea, kept & verified — Kxg8 forced, corridor mate); (3) a defense-finder: the same crew with a Black Rf8 added, where `1.Qd8?` isn't even check and `Rxd8!` wins the Queen (proven safe: no White mate-in-1 exists after Rxd8); Diagram 4 is a genuine NOT-mate-in-2 (`1.Qh8+??` illegal, `1.Re8+?? Nxe8!`); composer name fixed (Henry Dudeney, not "Henry Hook"); file went 516 → 264 lines. Lesson-19's checked mate-in-1s remain the ground truth for the step's build.
- [ ] **lessons 31/32/33**: piece lists containing "O-O" make kingless/ambiguous boards. Rewrite fences as explicit White + Black piece lists (with both kings).
- [ ] **lessons 38/39/40**: same "O-O" piece-list issue.
- [ ] **lesson-11 (forks), Diagram 2**: contains a `Bxe3+` line that is legally refuted. Decision needed from Walker: (a) reword the prose to keep the geometry, or (b) swap the target piece so the fork is real. Blocked on a design call — do not silently edit.

## Phase B — verification debt (accept, document, or fix)

- [ ] **lesson-45**: PGN headers say the 1987 Karpov–Kasparov Seville match was played in "Moscow RUS" — headers appear fabricated. Verify the historical venue and correct headers + text, or mark the game as "reconstructed for teaching" in the lesson.
- [ ] **lesson-100**: the inserted Berlin endgame line was re-derived by replaying a constructed move list, not cited from a source game score. Ideally cite the actual game or label it "constructed position".
- [x] **lesson-47**: "Step 4 — Test" rebuild push confirmed (2026-12-01).
- [ ] **Final sweep**: after Phase A — full audit (`__toolkit.mjs verify` 50/50 PASS, 0 multi-king, 0 excess-piece), `npm run build` (105/105), Vercel deploy, live spot-check of 3 lessons, then cleanup of untracked `__*.mjs` tooling.

## Phase C — new findings (2026-12-02 chess-LLM eval)

- [ ] **lesson-19, guided Position 3**: the lesson presents Qb8# as the solution, but the position also has **Qe8#** (verified with python-chess: e8 checks along the empty 8th rank, king boxed by a7/b7). Add a one-line note "any mate counts" or list both solutions. Not an error — a completeness polish.
- [ ] **Puzzle fences lack machine-readable FENs** across lessons 09/19 (and likely 13, 20): exercises are described in prose. Adding a one-line `FEN: ...` under each puzzle fence makes every lesson puzzle automatically verifiable by script. Recommend doing this during the Phase A/B edits, lesson by lesson. (Serves the goal of "notation + board for visual learners".)
- [ ] **Chess-LLM eval harness**: working script lives at `~/models/__chess_eval.py` (8 lesson-19 mate-in-1s + 1 no-mate trap, run via `llama-server --port 8099`). Candidate to copy into `scripts/` and turn into a permanent lesson sanity check once FENs land.

## Context / tools

- Chess LLM test result (2026-12-02): `MAIN-Lab/smollm2-135m-chess` Q8_0 (135M) solved **7/7** lesson mate-in-1s (one alternate mate), 8/8 legal, handled the no-mate trap correctly. IN-DISTRIBUTION result (textbook patterns); expect ~44% on hard general puzzles per the model card. Usable as a beginner "Chess Buddy", not for verification.
- GGUFs: `~/models/smollm2-135m-chess-{F16,Q8_0}.gguf` (converted from HF safetensors with build-2570 `convert_hf_to_gguf.py`).
