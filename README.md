# Chess Scholar

A perfectly scaffolded chess teaching program with 50 lessons, from absolute beginner to master teacher.

## 🏗️ Project Structure

```
chess-scholar/                # Lesson content & curriculum (source of truth)
├── lessons/                  # 100 lesson markdown files (50 Foundations + 50 Opening Encyclopedia)
├── docs/
│   ├── CURRICULUM-FRAMEWORK.md   # Pedagogy, tiers, assessment philosophy
│   └── LESSON-TEMPLATE.md      # Template for lesson authors

chess-scholar-web/            # Next.js Vercel site (mirrors lessons/ in content/lessons/)
├── src/
│   ├── app/                  # Next.js App Router pages
│   ├── components/           # React components (incl. interactive chessboards)
│   ├── data/
│   │   └── lessons.json      # 100 lesson metadata records
│   └── lib/                  # Data client, content pipeline, chess engine wrapper
├── content/lessons/          # Full lesson plans served on the site
├── package.json
├── next.config.js
└── tailwind.config.js
```

## 📚 The Six Skill Tiers

| Tier | Piece | Lessons | Skill Range | Approx. Rating |
|------|-------|---------|-------------|----------------|
| ♙ Pawn | Pawn | 1–10 | Complete beginner → knows all rules | 0–400 |
| ♘ Knight | Knight | 11–20 | Basic tactics → pattern recognition | 400–800 |
| ♗ Bishop | Bishop | 21–30 | Openings → strategic planning | 800–1200 |
| ♖ Rook | Rook | 31–40 | Intermediate tactics → combinations | 1200–1600 |
| ♕ Queen | Queen | 41–45 | Advanced play → competitive readiness | 1600–2000 |
| ♔ King | King | 46–50 | Mastery → teaching others | 2000+ |

## 🛠️ Web Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Framework | Next.js 14 (App Router) | Static site generation for Vercel |
| Board | react-chessboard | Interactive chessboard component |
| Engine | chess.js | Move validation, FEN generation, PGN |
| Styling | Tailwind CSS | Responsive design, lesson cards |
| Animation | Framer Motion | Piece movement animations |

## 🚀 Deploy to Vercel

```bash
cd chess-scholar-web
npm install
npm run build   # generates static out/ directory
vercel --prod   # deploy
```

## 🎓 Pedagogy

- **Piece-Persona System:** Each chess piece becomes a mentor character
- **One Concept Per Lesson:** No lesson introduces more than one new idea
- **Physical Board First:** Every lesson starts with a real board
- **Puzzles Before Theory:** Students encounter positions before memorizing rules
- **Spaced Repetition:** Concepts return across multiple lessons in new contexts

## 📖 License

MIT — open for schools, clubs, and individual learners.
