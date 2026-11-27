# Chess Scholar — Curriculum Framework
## A Perfectly Scaffolded Chess Teaching Program

---

## Philosophy

Chess Scholar uses a **piece-persona system** where each chess piece becomes a mentor character. Just as Safari Coder uses Kenyan animals (Simba the Lion, Tembo the Elephant) to scaffold coding concepts, Chess Scholar uses the six chess pieces — Pawn, Knight, Bishop, Rook, Queen, King — as pedagogical archetypes, each representing a phase of chess mastery.

**Core principles:**
- **One concept at a time** — no lesson introduces more than one new idea
- **Physical board first, digital second** — every lesson starts with a real board
- **Puzzles before theory** — students encounter positions before memorizing rules
- **Persona-driven** — each piece has a personality trait that maps to a life skill
- **Spaced repetition** — concepts return across multiple lessons in new contexts

---

## The Six Skill Tiers (Piece Personas)

| Tier | Piece | Persona Trait | Skill Range | Approx. Rating |
|------|-------|---------------|-------------|----------------|
| ♙ Pawn Tier | Pawn | Patience & Foundation | Complete beginner → knows all rules | 0–400 |
| ♘ Knight Tier | Knight | Creativity & Tactics | Basic tactics → pattern recognition | 400–800 |
| ♗ Bishop Tier | Bishop | Vision & Strategy | Openings → strategic planning | 800–1200 |
| ♖ Rook Tier | Rook | Power & Calculation | Intermediate tactics → combinations | 1200–1600 |
| ♕ Queen Tier | Queen | Mastery & Synthesis | Advanced play → competitive readiness | 1600–2000 |
| ♔ King Tier | King | Wisdom & Teaching | Mastery → teaching others | 2000+ |

---

## The 50 Lessons: Overview Map

### ♙ PAWN TIER (Lessons 1–10): The Foundation
Building from absolute zero to a player who knows all rules, can complete a game, and understands the basic goal.

1. **The Board & The Pawn** — Meet the Pawn; learn the board, ranks, files, algebraic notation
2. **The Rook** — Straight lines; castles and corridors
3. **The Bishop** — Diagonal vision; color squares
4. **The Queen** — Combining Rook + Bishop powers
5. **The King** — The most important piece; the object of the game
6. **The Knight** — The L-shape; jumping over pieces
7. **Special Moves: Castling** — Safety first; king + rook teamwork
8. **Special Moves: En Passant & Promotion** — Pawn surprises; the underdog's reward
9. **Check & Checkmate** — Threatening the King; ending the game
10. **Stalemate & Draws** — When nobody wins; the art of escaping

### ♘ KNIGHT TIER (Lessons 11–20): Tactics & Patterns
Building pattern recognition through the four core tactical motifs.

11. **Forks** — One piece attacks two; the Knight's signature move
12. **Pins** — Holding a piece hostage; line-of-sight pressure
13. **Skewers** — Reverse pins; the X-ray attack
14. **Discovered Attacks** — Unleashing hidden power; piece coordination
15. **Removing the Defender** — Breaking protection; attacking the guard
16. **Deflection** — Forcing a piece away; overworking defenders
17. **Decoys & sacrifices** — Luring the enemy; the art of giving
18. **Back-rank Mates** — The rook's corridor of doom
19. **Mate in 1 Patterns** — Recognizing immediate checkmate
20. **Mate in 2 Introduction** — Thinking one move ahead

### ♗ BISHOP TIER (Lessons 21–30): Strategy & Planning
Transition from "what can I capture?" to "what should I plan?"

21. **Opening Principles** — Control the center; develop pieces; castle early
22. **The Italian Game & Spanish Game** — Classic openings for White
23. **The Sicilian Defense** — Black's sharpest weapon
24. **Pawn Structures** — Chains, islands, and passed pawns
25. **Piece Activity & Outposts** — Where pieces are strongest
26. **Space & Initiative** — Controlling more squares; forcing moves
27. **Weaknesses: Doubled, Isolated, Backward Pawns** — Targeting structural flaws
28. **The Bishop Pair** — Why two bishops beat bishop + knight
29. **Good vs Bad Bishops** — Pawn chains and diagonal control
30. **Planning in the Middlegame** — Creating a plan from a position

### ♖ ROOK TIER (Lessons 31–40): Calculation & Combinations
Deep calculation, complex tactics, and endgame technique.

31. **Calculation Technique** — Candidate moves; forcing lines
32. **Advanced Tactics: Zwischenzug** — The in-between move
33. **Advanced Tactics: Desperado** — Going down swinging
34. **Rook Endgames** — Lucena and Philidor positions
35. **Pawn Endgames** — Opposition, triangulation, the square
36. **Minor Piece Endgames** — Bishop vs Knight; same-color bishops
37. **Attacking the Castled King** — Breaking through on the kingside
38. **Counterplay & Defense** — Prophylaxis; meeting threats with threats
39. **Positional Sacrifices** — Giving material for long-term advantage
40. **Transition to Endgame** — When to trade; simplifying to a win

### ♕ QUEEN TIER (Lessons 41–45): Mastery & Synthesis
Advanced concepts for competitive play.

41. **Advanced Opening Theory** — Main lines and deviations
42. **Prophylactic Thinking** — What does my opponent want?
43. **The Initiative vs Material** — When to sacrifice; compensation
44. **Time Trouble & Practical Play** — Clock management; intuition
45. **Analysis & Self-Review** — Using engines; learning from mistakes

### ♔ KING TIER (Lessons 46–50): Wisdom & Teaching
The highest level: teaching, creating, and mastering the game.

46. **Teaching Chess to Others** — The art of explanation; finding the right level
47. **Creating Studies & Puzzles** — Composing original positions
48. **Blindfold Chess** — Visualization training
49. **Chess Psychology** — Confidence, tilt, sportsmanship
50. **Your Chess Journey** — Setting goals; tournament preparation; lifelong learning

---

## Web Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Framework | Next.js 14 (App Router) | Static site generation for Vercel |
| Board | react-chessboard | Interactive chessboard component |
| Engine | chess.js | Move validation, FEN generation, PGN |
| Styling | Tailwind CSS | Responsive design, lesson cards |
| Animation | Framer Motion | Piece movement animations, transitions |
| Diagrams | chess.js → FEN → react-chessboard | Every lesson position rendered live |
| Puzzles | Interactive board with validation | Students play moves; system checks correctness |

---

## Lesson Card Schema (for lessons.json)

```json
{
  "number": 1,
  "slug": "lesson-01-the-board-and-the-pawn",
  "title": "The Board & The Pawn",
  "tier": "pawn",
  "tierEmoji": "♙",
  "duration": "60 min",
  "ageGroup": "8-10",
  "tool": "Physical board",
  "piece": {
    "name": "Pawn",
    "emoji": "♙",
    "trait": "Patience & Foundation",
    "value": 1
  },
  "learningOutcomes": [...],
  "inquiryQuestion": "...",
  "hasAssessment": true,
  "hasDifferentiation": true,
  "hasTeacherReflection": true
}
```

---

## Spaced Repetition Map

| Concept | Introduced | Revisited | Reinforced |
|---------|-----------|-----------|------------|
| Pawn moves | L1 | L8, L24, L35 | L45 |
| Knight forks | L11 | L20, L31 | L42 |
| Castling | L7 | L21, L37 | L46 |
| Opposition | L35 | L40 | L48 |
| Opening principles | L21 | L30, L41 | L50 |

---

## Assessment Philosophy

Every lesson uses the **BE/AE/ME/EE** rubric:
- **BE (Below Expectation):** Cannot demonstrate the skill even with help
- **AE (Approaching):** Can demonstrate with prompting or partial help
- **ME (Meets Expectation):** Demonstrates independently and consistently
- **EE (Exceeds Expectation):** Demonstrates plus extends to novel situations

---

## Extended Activities Philosophy

Every lesson includes:
1. A **Physical Activity** (can be done without a computer)
2. A **Digital Activity** (using the web app board)
3. A **Teaching Activity** (explain the concept to a peer)
4. A **Puzzle Activity** (solve 3–5 puzzles on the theme)

---

## Differentiation Philosophy

| Support Level | Accommodation |
|---------------|---------------|
| Visual learners | Large-print diagrams; colored squares |
| Kinesthetic learners | Physical pieces; body chess (standing on a grid) |
| Advanced learners | Additional puzzles; teaching roles |
| Struggling learners | Simplified positions; fewer pieces on board |
| Low-resource settings | Paper boards work fine; no computer required |

---

## Integration with Existing Safari Coder Architecture

Chess Scholar mirrors Safari Coder's structure:

```
chess-scholar/
├── lessons/                  # 50 lesson markdown files
├── tests/                    # Test suites for puzzle validation
├── tracker/                  # Student progress tracking (JSON)
├── prompts/                  # Build prompts for each lesson
├── research/                 # Chess concept reference documents
├── docs/                     # Curriculum framework, pedagogy docs
└── scripts/                  # Generation scripts

chess-scholar-web/            # Next.js site (mirrors safari-coder-web)
├── src/
│   ├── app/
│   │   ├── layout.jsx        # Root layout with chess theme
│   │   ├── page.jsx          # Homepage
│   │   ├── lessons/
│   │   │   ├── page.jsx      # Lesson grid with tier filter
│   │   │   └── [slug]/       # Individual lesson page
│   │   ├── about/
│   │   └── puzzles/
│   ├── components/
│   │   ├── Header.jsx
│   │   ├── Footer.jsx
│   │   ├── PageShell.jsx
│   │   ├── LessonCard.jsx    # Chess-themed card
│   │   ├── ChessBoard.jsx    # react-chessboard wrapper
│   │   └── PuzzleWidget.jsx  # Interactive puzzle component
│   ├── data/
│   │   └── lessons.json      # 50 lesson metadata
│   └── lib/
│       ├── data-client.js    # Data fetching
│       └── chess-engine.js   # chess.js wrapper
```

---

## Color Palette (Chess Theme)

```css
--chess-light: #EBECD0;       /* Cream board squares */
--chess-dark: #779556;        /* Green board squares */
--chess-bark: #5D4037;        /* Dark wood (header, text) */
--chess-gold: #D4AF37;        /* Gold accents (buttons, highlights) */
--chess-cream: #F5F5DC;       /* Page background */
--chess-accent: #8B4513;        /* Leather/board edge */
--pawn: #A0A0A0;              /* Pawn tier gray */
--knight: #CD853F;            /* Knight tier bronze */
--bishop: #4169E1;            /* Bishop tier blue */
--rook: #8B0000;              /* Rook tier crimson */
--queen: #9932CC;             /* Queen tier purple */
--king: #FFD700;              /* King tier gold */
```
