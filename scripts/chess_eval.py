#!/usr/bin/env python3
"""Eval MAIN-Lab/smollm2-135m-chess Q8_0 GGUF against verified mate-in-1
puzzles from chess-scholar lessons 09/19 via llama-server /completion."""
import json, urllib.request, chess

URL = "http://127.0.0.1:8099/completion"

PUZZLES = [  # (FEN, verified mate-in-1 UCI, label) — ground truth from lesson files
    ("6k1/5ppp/8/8/8/8/8/3Q4 w - - 0 1", "d1d8", "19 guided #1 back-rank"),
    ("6rk/6pp/8/4N3/8/8/8/6K1 w - - 0 1", "e5f7", "19 guided #2 smothered"),
    ("k7/pp6/8/4Q3/8/8/7B/4K3 w - - 0 1", "e5b8", "19 guided #3 corner"),
    ("6k1/5ppp/8/8/Q7/8/8/4K3 w - - 0 1", "a4a8", "19 guided #4 corridor"),
    ("6k1/5ppp/8/8/8/8/8/4R1K1 w - - 0 1", "e1e8", "19 concept corridor"),
    ("k7/p1K5/1Q6/8/8/8/8/8 w - - 0 1", "b6b8", "19 concept corner-KQ"),
    ("2k5/1ppp4/8/8/8/8/8/R3K3 w - - 0 1", "a1a8", "19 diagram #7 back-rank rook"),
    ("6k1/5pp1/7p/8/8/8/8/3QK3 w - - 0 1", None,   "19 diagram #5 NO-MATE"),
]

def render(board):
    rows = []
    for r in range(7, -1, -1):
        cells = []
        for f in range(8):
            pc = board.piece_at(r * 8 + f)
            cells.append(pc.symbol() if pc else ".")
        rows.append(f"{r+1} " + " ".join(cells) + " ")
    return "\n".join(rows)

def castling(board):
    out = ""
    for c in "KQkq":
        color = {"K": chess.WHITE, "Q": chess.WHITE, "k": chess.BLACK, "q": chess.BLACK}[c]
        sq = {"K": chess.A1, "Q": chess.H1, "k": chess.A8, "q": chess.H8}[c]
        if board.has_castling_rights(color) and board.is_castling_right(sq, color):
            out += c
    return out or "-"

def prompt(board):
    side = "White" if board.turn == chess.WHITE else "Black"
    return (f"Chess puzzle. Find the best move. Answer in UCI (e.g. e2e4). \n"
            f"{render(board)}\n"
            f"a b c d e f g h \n"
            f"{side} to move. Castling: {castling(board)} \n"
            f"Best move:")

def ask(p):
    body = json.dumps({"prompt": p, "n_predict": 6, "temperature": 0.0, "cache_prompt": False}).encode()
    req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.loads(r.read())
    return data["content"]

def parse_uci(text):
    import re
    m = re.search(r"[a-h][1-8][a-h][1-8]", text)
    return m.group(0) if m else None

mates = legal_ct = parse_ok = 0
print(f"{'puzzle':34s} {'expected':8s} {'got':8s} verdict")
for fen, expected, label in PUZZLES:
    b = chess.Board(fen)
    if expected:
        b2 = b.copy(); mv = chess.Move.from_uci(expected)
        b2.push(mv)
        assert b2.is_checkmate(), f"GROUND TRUTH BROKEN: {label} {expected}"
    got_raw = ask(prompt(b))
    got = parse_uci(got_raw)
    verdict = "?"
    if got:
        parse_ok += 1
        mv = chess.Move.from_uci(got)
        if mv in list(b.legal_moves):
            legal_ct += 1
            b3 = b.copy(); b3.push(mv)
            if b3.is_checkmate():
                if expected and mv == chess.Move.from_uci(expected):
                    verdict = "MATE-FOUND (exact)"
                    mates += 1
                elif expected:
                    verdict = "different mate found"
                    mates += 1
                else:
                    verdict = "FALSE MATE (position has none!)"
            else:
                verdict = "legal, not mate"
        else:
            verdict = "ILLEGAL move"
    else:
        verdict = "no UCI parsed"
    print(f"{label:34s} {str(expected):8s} {str(got):8s} {verdict}")

n_pos = sum(1 for _, e, _ in PUZZLES if e)
print(f"\nSummary: {mates}/{n_pos} mate-in-1 solved | {parse_ok}/{len(PUZZLES)} produced UCI | {legal_ct}/{len(PUZZLES)} legal")
