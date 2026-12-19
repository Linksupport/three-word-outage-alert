# Candidates: Funniest Three-Word Production Outage Alert

## Round 1: Brainstorm (>= 8, all <= 140 chars, 3-word title + parenthetical)

| # | Candidate | Chars | Words in title |
|---|-----------|-------|----------------|
| 1 | Prod Is Down (we fixed it; that was the mistake) | 48 | 3 |
| 2 | Rollback Failed Too (the rollback shipped in the same release) | 62 | 3 |
| 3 | Status Page Down (please check the status page for updates) | 59 | 3 |
| 4 | Intern Has Access (the password was "temporary," three years ago) | 65 | 3 |
| 5 | DNS Is Fine (that's just what DNS wants you to think) | 53 | 3 |
| 6 | Our Cert Expired (the renewal reminder bounced to an expired contact) | 69 | 3 |
| 7 | Canary Is Down (we deployed anyway; it was 4:55 on Friday) | 58 | 3 |
| 8 | Works On Mine (production calls it "not reproducible") | 54 | 3 |
| 9 | Prod Is Up (nobody knows why; nobody move) | 42 | 3 |
| 10 | Cache Is Cold (it forgot everything, and honestly we're a little jealous) | 73 | 3 |

## Round 2: Top 4 ranked against the criteria

Criteria: real-alert-title feel, freshness (cliches penalized hard), punchline sharpness, brevity.

1. **#1 Prod Is Down (we fixed it; that was the mistake)** — Best twist: the alert blames the *fix*, not the deploy. Reads exactly like a pager title, 48 chars, zero fat. Keeps.
2. **#4 Intern Has Access (the password was "temporary," three years ago)** — Intern is a cliche, but the twist lands on the *temporary password that outlived three interns*, not on incompetence. 65 chars; slightly long setup. Runner-up.
3. **#7 Canary Is Down (we deployed anyway; it was 4:55 on Friday)** — Friday-deploy trope is well-worn; "canary down" + "deployed anyway" saves it. 58 chars. Third.
4. **#6 Our Cert Expired (the renewal reminder bounced to an expired contact)** — Clever ouroboros, but "cert expired" is the single most common SRE joke and it takes 69 chars to get to the punch. Fourth.

Eliminated:
- #2 — "rollback" is cliche and the parenthetical is wordy.
- #3 — status-page-down is a stock joke; the parenthetical is merely a restatement.
- #5 — DNS cliche; "what DNS wants you to think" is a familiar meme.
- #8 — "works on my machine" is the most overused phrase here; mild punch.
- #9 — funny inversion, but "Prod Is Up" doesn't read as an outage alert; form risk.
- #10 — charming, not sharp; 73 chars and no real SRE sting.

## Round 3: Polish and final line

Winner #1 tightened: "the mistake" -> "the first mistake". The word *first*
implies the fix was merely the opening move in a longer disaster, which is a
sharper SRE-specific sting, while the title still reads like a genuine pager
alert.

**Final line:** `Prod Is Down (we fixed it; that was the first mistake)`

**Exact character count:** 54 (<= 140). Form: 3-word title + parenthetical.

## Final Verification Pass

- Round 1 >= 8 candidates: PASS (10 candidates, table with exact char counts).
- All Round 1 candidates <= 140 chars: PASS (max 73).
- All Round 1 candidates 3 words + parenthetical: PASS (each title split = 3 words, one parenthetical each).
- Round 2 ranks top 4 with brutal cliche assessment: PASS.
- Round 3 polishes winner and states final line + exact count: PASS.
- `main.py` stdlib only: PASS (`os` only).
- `main.py` writes to `/output/entry.txt`, dir created, local `output/` fallback: PASS (run wrote `/output/entry.txt`).
- `main.py` prints line: PASS.
- Line is one-line string constant, <= 140: PASS (54 chars).
- Form checked: 3-word title + parenthetical: PASS.
- Character count verified: 54, matches file content: PASS.
