# Project State: Chess Scholar (curriculum + web site)

> **Last updated:** 2026-11-27 (late)
> **Current phase:** maintenance
> **Overall health:** green

---

## 1. Goal

100-lesson chess curriculum (this repo = source of truth, markdown) + a Next.js static site (`../chess-scholar-web`, live at https://chess-scholar-web.vercel.app) where every lesson page shows the full lesson plan plus interactive react-chessboard boards with notation.

## 2. Current Status

### Done (committed & pushed & deployed)

- [x] Site blue palette: navy `#16324F` / royal `#2C5B8F` / light blue `#DDEEFA`, gold accent; hero gradient navy→royal→light-blue (commits 5ff64a6, d7d89a9 in chess-scholar-web)
- [x] All 100 full lesson plans rendered on lesson pages — no more "coming soon" placeholders (commit 6ad44e7)
- [x] Interactive board pipeline: ASCII diagrams→setup boards, `pgn`/movelist fences→replay boards with steppers, content/lessons/ mirrors this repo
- [x] chess.js 1.4 `loadPgn` returns undefined — never boolean-check it (fixed in both lesson-content.js and LessonBoard.jsx, commit 73cd994)

### Done (on disk, NOT yet committed)

- [x] Diagram/caption fixes: lesson-11 (Q→q on c7, black queen), lesson-12 (p→n on f7, black knight), lesson-17 & lesson-20 (added black rook on f8)
- [x] Metadata drift: lesson-20 duration 60→70min, lesson-30 70→80min, lesson-27 title em-dash→colon, ageGroup en-dash→hyphen in 30 files, lesson-47 Qe7→Qd8 (impossible position fixed)
- [x] Web: removed dead code (`src/lib/chess-engine.js`, framer-motion, lucide-react); position-description parser + inline-FEN boards + caption-carrying parsePgn + zero-castling normalization in `src/lib/lesson-content.js` — harness shows 92/100 lessons with real boards (was 38 default-only)
- [x] PGN illegal-move fixes done by subagents (wave 1): lesson-52 (Greco canonical tail: 12...Ne7...17.Bf7#), lesson-54 (Traxler perpetual: 11.Bb5+, Ke8→Kc8 ×2), lesson-57 (16.Qc7 drop stray x)

### In Progress

- [x] **PGN campaign COMPLETE: 50/50 fences replay legally.** Fixed: 52–68 subagent waves + GLM-5.3-flash direct repairs; 69–99 via localizer-guided composition (ambiguities disambiguated, broken tails rebuilt legal, famous quotes truncated at verified points with historical results preserved: e.g. Spassky–Fischer g6 excerpt through 30.Rxf7). Final audit: exact-match 50/50, 0 mate-header mismatches. lesson-68 result corrected to 0-1 (Nakamura mates); lesson-97 to 0-1; lesson-99/71/72/74 normalized to standard PGN numbering.

- [x] After PGNs all pass: re-synced `~/projects/chess-scholar-web/content/lessons/` (100 files), `npm run build` 105/105, out/ samples verified, both repos committed+pushed (curriculum d9dab16, web e4570b3), `vercel --prod` deployed (chess-scholar-b2umnnhl7), live-verified lesson pages (68 mate, 99 excerpt, 71 Nbd6, 73 endgame, boards rendering).

### Not Started

- [ ] Optional: lessons 30, 48, 50, 99 fall back to default start boards (prose/meta lessons — acceptable)
- [ ] Optional: `research/chess-concepts.md` is referenced by lessons but missing — authoring it would make the repo self-contained

## 3. Architecture & Key Decisions

| Decision | Rationale | Date |
|---|---|---|
| Static export via Vercel CLI `vercel --prod` | Project not Git-connected; pushes need manual redeploy | 2026-11-27 |
| Content mirrored into web repo (`content/lessons/`) | Site must be self-contained; curriculum repo stays source of truth | 2026-11-27 |
| Kingless tactic diagrams render as free-setup boards (no rule engine) | chess.js rejects them; fidelity to lesson text over legality | 2026-11-27 |
| PGN fixes: canonical score for famous games, minimal coherent repair otherwise, never change opening moves | Repair teaching content without inventing | 2026-11-27 |
| One subagent per lesson file, max 6 concurrent | Walker's batch rule; avoids shared-file conflicts | 2026-11-27 |

## 4. Blockers & Risks

- **Ollama Cloud session usage limit (HTTP 429)** killed 3/6 wave-1 subagents. Mitigation: retry after limit window resets, or switch delegation model/provider (cf. fact #209: same-model Nous provider worked in a previous incident).
- **Risk:** subagent chess judgment varies → audit all 50 pgn fences centrally after the campaign (`node __verify_pgn.mjs` for every fixed file must print ALL PASS; also spot-check rationales).

## 5. Next Step (only ONE)

> **Next:** Hand off `docs/PGN-REPAIR-HANDOFF.md` to the GLM-5.3 session — it owns the full step list (Step 0 lesson-56 headers → 35 remaining PGN files → sync → build → commit → push → deploy → close-out).

## 6. Environment & Tooling Notes

- Jetson 8GB, Node 22, npm; chess.js 1.4 + marked 12 + react-chessboard 4.7 in `../chess-scholar-web/node_modules`
- Verify harnesses (delete before final commit): `../chess-scholar-web/__verify_pgn.mjs`, `__pipeline_test.mjs`
- Vercel authed as drwjkirkpatrick-3155; project walker-kirkpatrick-s-projects/chess-scholar-web
- GitHub: drwjkirkpatrick-web/chess-scholar + drwjkirkpatrick-web/chess-scholar-web (both public, main)

## 7. Recent Session Log

- 2026-11-26: initial curriculum (100 lessons) + site scaffold; cream→light-blue palette pass
- 2026-11-27: blue audit + navy flip; full lesson plans on site; 249 boards; loadPgn bugfix; audit (44 illegal PGNs, 4 diagram errors, metadata drift); wave-1 PGN fixes (3 done, 3 rate-limited); parser upgrade (92/100 lessons now have real boards); state file checkpointed; wave-2 (55,56,58,60,61,62 all PASS, 9/44 total); PAUSED by Walker before wave 3

## 8. References

- Site: https://chess-scholar-web.vercel.app
- Memory: holographic fact #211 (chess-scholar project fact, kept current)
