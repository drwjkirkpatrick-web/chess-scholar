# Handoff: Chess Scholar Error-Repair Campaign (for GLM-5.3)

> Written 2026-11-27 by the kimi-k3 session. Everything below is self-contained.
> State file: `~/projects/chess-scholar/Project_state.md` (read it too; update it when done).

## Goal

The chess-scholar lesson files contain LLM-authored ```pgn example games that drift into **illegal chess** mid-game (moves that cannot exist). Every one of the 50 ```pgn fences must replay legally (chess.js 1.4). After repairs, the site build pipeline turns each fence into a live replay board — so correctness here = correctness on the site for thousands of visual learners.

## Environment

- Jetson 8GB · Node 22 · chess.js 1.4 lives in `~/projects/chess-scholar-web/node_modules` (run harnesses from inside `~/projects/chess-scholar-web/`)
- Curriculum repo (edit targets): `~/projects/chess-scholar/lessons/lesson-NN-*.md`
- Web repo (do NOT edit lessons elsewhere): `~/projects/chess-scholar-web/`
- Verification harness (already built, do not rewrite): `~/projects/chess-scholar-web/__verify_pgn.mjs`

**Verify one file:** `cd ~/projects/chess-scholar-web && node __verify_pgn.mjs ~/projects/chess-scholar/lessons/lesson-NN-name.md`
PASS = fence loads via chess.js `loadPgn` AND bisects cleanly ply-by-ply. FAIL prints the failing token, ply number, side to move, last 8 moves, the position FEN, and ~140 chars of context around the failure.

**For chess analysis from a FEN:** scratch .mjs inside `~/projects/chess-scholar-web/` (chess.js resolves there), e.g. `new Chess(fen).moves()` lists every legal move. Delete scratch files when done.

## Rules (exactly what worked for the first 9 fixes)

1. Edit ONLY your file, ONLY inside its ```pgn fence(s). (Exception: lesson-56's header/Analysis fix is parent-owned — see "Step 0" below.)
2. Never change the opening moves or the header tag values — errors are mid/late-game.
3. Minimal chessically-coherent repair. Common root causes seen so far: (a) move written for the WRONG twin piece (other bishop/knight/rook was meant), (b) a piece moved twice or after its capture, (c) capture notation on an empty square (stray `x`), (d) target square occupied by the mover's own piece, (e) blocked diagonal/path.
4. Famous historical games → restore the canonical published score (wave precedents: Greco 1620 in lesson-52; Kasparov–Karpov 1985.01.21 WCh Zaitsev in lesson-56). Otherwise choose a legal continuation that preserves the lesson's theme and written result.
5. Re-verify until ALL PASS after every edit. Iterate — the first fix sometimes reveals the next illegal move deeper in the line (lesson-60 needed five).
6. **Never fake it.** If the tail is truly incoherent, truncate the movetext at the last legal ply with a `*` result and mark it FLAG-FOR-REVIEW in your report.
7. Report per fence: failing ply+token, original text, replacement text, one-line rationale, final verify status. Plain and factual.

### Work pattern

You may either fix files yourself serially (verifier loop per file) or fan out subagent waves — max 6 concurrent, ONE FILE per subagent, each with these rules plus that file's diagnosis from the table below. Subagents verify with the same harness. After each wave, re-run `__verify_pgn.mjs` on the files yourself (trust but verify).

## Step 0 (parent-owned, do FIRST, before waves)

**lesson-56-ruy-lopez.md** — the fence moves are fixed but its tags/narrative are stale:
- Header tags: set `[Date "1985.01.21"]`, `[White "Kasparov, Garry"]`, `[Black "Karpov, Anatoly"]`, `[Result "1/2-1/2"]` (current ones claim Karpov-white, 0-1).
- The Analysis paragraph after the fence (line ~133) claims "Kasparov, playing Black, survives White's tiny edge and then explodes in the endgame… one mistake turns the tables" — rewrite briefly to match the repaired game: Kasparov (White) vs Karpov, Zaitsev/Closed Ruy Lopez, balanced draw (38 moves, `1/2-1/2`). Two or three sentences: the Ruy Lopez lets White squeeze without winning — champion-level defense holds.

## Step 1 — Repair the remaining 35 files

Already DONE and verified (skip): lesson-52, 54, 55, 56, 57, 58, 60, 61, 62.

**Remaining, with per-file failure diagnoses from the central audit (ply = first illegal move, tail = last 8 legal moves before it):**

| File | Fails at | Recent legal moves before failure |
|---|---|---|
| lesson-63-sicilian-dragon | ply 48 `Rxa2` | Nd7 Qd2 Nb6 Qxa5 Rxc2 Qb5 Nd7 Rh2 |
| lesson-64-sicilian-scheveningen | ply 63 `Bxe2` | Kh2 Qe7 Rf2 Qe5 Qxe5 Rxe5 Re2 Rxe2 |
| lesson-65-sicilian-taimanov | ply 26 `Rb8` | d6 a4 O-O Kh1 Bd7 Nb3 b6 Bf3 |
| lesson-66-sicilian-kan | ply 33 `Bd5` | Bc2 Nxf3 Qxf3 Be5 Qe2 Qc7 Bb3 Na5 |
| lesson-67-sicilian-classical | ply 31 `Bd3` | exf6ep Nxf6 Be3 Qd8 Nd6 Bxd6 Qxd6 Qe7 |
| lesson-68-sicilian-alapin | ply 43 `Qxa5` | Bd3 Bc6 Be4 Bxe4 Nxe4 Nxe4 Rxc8 Qxc8 |
| lesson-69-sicilian-closed | ply 45 `Nxd2` | b4 cxb4 cxb4 dxe4 dxe4 Qxd2 Rxd2 Rxd2 |
| lesson-70-sicilian-grand-prix | ply 52 `Rh6` | f5 Raf1 Rd7 Qxg6 Rg7 Qe8 Kh7 Rh3 |
| lesson-71-french-winawer | ply 38 `Nd6` | O-O Ne1 Nc4 Bc2 f5 exf6 Bxf6 Nd3 |
| lesson-72-french-classical-tarrasch | ply 46 `Qe6` | exf5 Nxf5 Rfe8 Rd4 Qc6 Nd6 Re7 Rf5 |
| lesson-73-caro-kann | ply 94 `Kc7` | Rg7 Qb8 Kc5 Qc8 Rf7 Ke4 Kb6 b4 |
| lesson-74-pirc-defense | ply 33 `Bxf6` | Rae1 Bb7 Bc4 e6 Bd4 e5 fxe5 dxe5 |
| lesson-75-modern-defense | ply 25 `Nf4` | O-O-O Nbd7 Kb1 Nb6 Nh3 b4 Ne2 Be6 |
| lesson-76-alekhine-defense | ply 33 `Bc5` | e6 fxe6 dxe6 Bc6 Qg4 Bh4 g3 Bf6 |
| lesson-77-scandinavian | ply 50 `c4` | Nf4 Red1 Rd6 c4 Rxd4 Rxd4 c5 Rd7 |
| lesson-78-rare-defenses | ply 32 `Nd7` | Nc4 b3 N4xe5 dxe5 d4 Bf4 Bc5 Re2 |
| lesson-79-queens-gambit-declined | ply 54 `Rxc1` | c4 Nxc4 Qe6 Ne3 Nxe3 Qxe3 Qxe3 fxe3 |
| lesson-80-queens-gambit-accepted | ply 59 `Nxe7+` | dxc5 Ne6 Nb5 Rc8 Nbd4 Nxc5 Nf5 Ra8 |
| lesson-81-slav-defense | ply 42 `Rd8` | Nb4 Kb3 Nd5 Bc4 f6 Nd3 Ke7 Rac1 |
| lesson-82-semi-slav | ply 26 `Qxd4` | c5 e5 cxd4 Ne4 Bb7 Nxd4 Nxe5 Nxe6 |
| lesson-83-london-system | ply 45 `Bb7` | Bd3 Nd7 Qe3 Qd6 Qe2 Qc5 Be4 Nf6 |
| lesson-84-torre-colle | ply 44 `Re8` | Nd7 Qb2 Rac8 Rac1 Qd8 Rc2 g6 Rce2 |
| lesson-85-stonewall-attack | ply 30 `Nf6` | Qc7 Qh4 h6 Ne5 Be7 Nxg4 Nxg4 Qxg4 |
| lesson-86-kings-indian | ply 23 `Nxf5` | d5 Ne7 Ne1 Nd7 Nd3 f5 exf5 Nxf5 |
| lesson-87-grunfeld | ply 44 `Qc5` | Qb4 Qe3 Bd7 h3 a4 Bc2 Bd4 Qd3 |
| lesson-88-nimzo-indian | ply 55 `Bd3` | cxb6 axb6 Bb5 Rf8 Ne5 Bc8 Rc4 Bd7 |
| lesson-89-queens-indian | ply 54 `Qxf4` | Nf6 Rf1 Rac8 Rf2 Re8 Rh6 Qd6 Qf4 |
| lesson-91-benoni | ply 36 `Nfd7` | c4 Be2 Nc5 Be3 Bd7 e5 dxe5 fxe5 |
| lesson-92-benko-gambit | ply 61 `Rf3` | Qxg5 Qd5 Qxd5 exd5 Rxd5 Rxa2 Kg3 Re8 |
| lesson-93-english-opening | ply 30 `Qxd4` | a6 Bb3 c5 Rfd1 cxd4 exd4 Bxf3 Qxf3 |
| lesson-94-reti-opening | ply 36 `Rc7` | Qc7 a4 Rfd8 a5 Rdc8 Qe2 cxd4 cxd4 |
| lesson-95-kings-indian-attack | ply 28 `Ne6` | O-O Nc4 Qc7 Ne3 Rfe8 Nf5 Bf8 Bg5 |
| lesson-96-nimzo-larsen | ply 24 `Ne6` | Nc6 Nf3 d5 d4 cxd4 Nxd4 Nxd4 Qd1 |
| lesson-97-transpositions | ply 47 `Rxd8+` | g4 Bg6 Ne5 Nxe5 dxe5 Bg5 Qc2 Bxc2 |
| lesson-99-building-repertoire | ply 60 `Nxf7` | exf5 Rxf5 Nh7 Rcf1 Qe8 Qg3 Rf7 Rxf7 |

**Regenerate the audit centrally anytime** (finds any fence still failing):
`node ~/projects/chess-scholar-web/__verify_pgn.mjs ~/projects/chess-scholar/lessons/*.md 2>&1 | grep -v PASS`

## Step 2 — Central re-audit

1. All 50 pgn fences: `__verify_pgn.mjs` on all lesson files — expect zero FAIL lines.
2. Any FLAG-FOR-REVIEW truncation → hand-fix yourself before continuing.

## Step 3 — Sync lesson content into the web repo

`rsync -a --include='lesson-*.md' ~/projects/chess-scholar/lessons/ ~/projects/chess-scholar-web/content/lessons/` (or cp the 100 files). Verify: `diff -qr` shows no lesson-*.md diffs.

## Step 4 — Build & verify the site

1. `cd ~/projects/chess-scholar-web && npm run build` → expect 105/105 pages, no warnings.
2. Spot-check exported pages: `out/lessons/lesson-52-italian-game/index.html` contains the repaired Greco line ("Ne7"); a repaired Volume-2 page (e.g. lesson-74) shows its replay; `grep -rl "coming soon" out/lessons/` returns nothing.
3. Remove dev harnesses and any subagent scratch files: `rm -f __verify_pgn.mjs __pipeline_test.mjs` then `git status` must show NO scratch files (`__*.mjs`) and NO `scratch/` dirs.

## Step 5 — Commit & push both repos

- chess-scholar: commit content repairs (message e.g. "Fix: 44 illegal PGN game lines replayed legally; diagram+caption mismatches; metadata drift vs lessons.json; Loyd Excelsior impossible setup") — include Project_state.md and this handoff doc.
- chess-scholar-web: commit lesson-content parser upgrade, dead-code removal, content sync (message e.g. "Site: real example boards on 92+/100 lessons (position descriptions, inline FENs); repaired PGN replays from curriculum fixes; drop unused deps").
- Push both `origin main` (user normally pushes — they told this session to push; confirm with them if unsure).

## Step 6 — Deploy & live-verify

1. `cd ~/projects/chess-scholar-web && vercel --prod --yes` — wait for Ready.
2. Live checks on https://chess-scholar-web.vercel.app: lesson-01 (setup boards from position descriptions), lesson-11 (fork diagrams — black queen on c7), lesson-52 (Greco replay, "Move 0/33"), one repaired deep line (e.g. lesson-73 caro-kann board reaches its endgame), /lessons index intact.

## Step 7 — Close out

- Update `Project_state.md` (checkboxes, session log, Next Step → done/idle).
- Update holographic fact #211 (fact_store update) with the final state.
- Report to Walker: files fixed (count), any flags, board counts per category, live URL verified.

## Success criteria (all must hold)

- [ ] `__verify_pgn.mjs` clean on all 100 lesson files (0 illegal moves remain)
- [ ] lesson-56 headers + Analysis match the repaired draw
- [ ] content/ synced 1:1
- [ ] npm build 105/105 clean, no scratch files committed
- [ ] Both repos pushed; site redeployed; 4 live spot-checks pass
- [ ] Project_state.md + fact #211 updated
