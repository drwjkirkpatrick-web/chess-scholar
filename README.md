# Chess Scholar

A complete chess teaching program — **100 lesson plans in two volumes**, from a pawn's first step to tournament preparation — in which every chess diagram, game score, and piece claim is machine-verified against chess.js before it reaches a student.

**The interactive site:** https://chess-scholar-web.vercel.app ([chess-scholar-web](https://github.com/drwjkirkpatrick-web/chess-scholar-web))

## What makes this corpus different

Most chess curricula are written once and trusted forever. This one is **verified continuously**:

- **Piece-for-piece review.** A permanent checker (`review-pieces.mjs` in the web repo) compares every rendered board against the pieces its lesson text describes — fence by fence, FEN by FEN, square by square — across all 100 lessons and 400+ boards. Current verdict: **ALL CLEAN**.
- **Every PGN replays.** All game scores run through chess.js move-for-move; headers must match results (mate claims asserted, draws verified).
- **"Famous games" are suspect until sourced.** The repair history is recorded in `tracker/FIXLIST.md` — fabricated world-championship attributions were caught and relabeled, and genuine masterpieces (the 2000 Kasparov–Kramnik Berlin, Torre's 1925 Windmill over Lasker) were restored to their authentic scores with provenance notes.
- **Forcedness is proven, not asserted.** "Mate in 1" lessons assert the mate by enumerating every reply; "no mate exists" drills prove the negative the same way.

The result is a corpus where the pieces on the board always match the words on the page.

## Project structure

```
chess-scholar/                # Lesson content & curriculum (source of truth)
├── lessons/                  # 100 lesson markdown files + LESSON-TEMPLATE.md
├── documents of record:
│   ├── docs/CURRICULUM-FRAMEWORK.md   # Pedagogy, tiers, assessment philosophy
│   ├── docs/OPENINGS-CURRICULUM.md    # Volume 2 opening arc
│   ├── docs/PGN-REPAIR-HANDOFF.md     # Routes for source-verifying game scores
│   └── tracker/FIXLIST.md             # The full repair ledger (all items resolved)
│
chess-scholar-web/            # Next.js site (mirrors lessons/ into content/lessons/)
├── src/lib/lesson-content.js # Markdown → boards pipeline
├── scripts/review-pieces.mjs # The piece-vs-description corpus checker
├── content/lessons/          # Served lesson plans
└── ...                       # Build config, Vercel deployment
```

## The curriculum

**Volume 1 — Foundations (Lessons 1–50).** Six tiers, each taught through a piece-persona: every piece becomes a mentor character with its own voice.

| Tier | Piece | Lessons | Skill arc | Approx. rating |
|------|-------|---------|-----------|----------------|
| ♙ Pawn | Pawn | 1–10 | Complete beginner → knows all rules | 0–400 |
| ♘ Knight | Knight | 11–20 | Basic tactics → pattern recognition | 400–800 |
| ♗ Bishop | Bishop | 21–30 | Openings → strategic planning | 800–1200 |
| ♖ Rook | Rook | 31–40 | Intermediate tactics → combinations | 1200–1600 |
| ♕ Queen | Queen | 41–45 | Advanced play → competitive readiness | 1600–2000 |
| ♔ King | King | 46–50 | Mastery → teaching others | 2000+ |

**Volume 2 — Opening Encyclopedia (Lessons 51–100).** Twenty-five openings and four mastery lessons: repertoire building, transpositions, traps, and tournament preparation, graded from Bishop-tier (Slav, Torre, Colle) through King-tier (opening preparation against a specific opponent).

## Pedagogy

- **Piece-Persona System** — each piece becomes a mentor character
- **One Concept Per Lesson** — no lesson introduces more than one new idea
- **Physical Board First** — every lesson starts with a real board
- **Puzzles Before Theory** — students meet positions before memorizing rules
- **Spaced Repetition** — concepts return across lessons in new contexts

## Verification workflow

The corpus is maintained machine-first. A typical repair cycle:

1. Extract every chess claim from a lesson into a harness (`__verify<NN>.mjs` in the web repo).
2. Expect failures — the authored lines are the defects.
3. Repair to the verified contract in `docs/PGN-REPAIR-HANDOFF.md` and the lesson conventions.
4. Gate on `review-pieces.mjs` → `REVIEW: ALL CLEAN`, then build (105/105 pages) and deploy.

## License

MIT — open for schools, clubs, and individual learners.
