# Compliance notes: Gram Strike

## 1. Project, files, date

- Project: Principles of Microbiology review game (Gram Strike), Curriculum to Competencies
- Files: index.html, gram-strike-card-bank.js, cinematic.js, ships/*.webp, gram-strike-theme.mp3, gram-strike-share.jpg
- Date: December 7, 2026
- Built from: Vital Strike (drsrennie-stack/battleship-neuro, anatomy-armada.html). The game logic, keyboard model and screen reader text are unchanged from that file. Changes: name, card bank, module menu, Mixed level, colors, intro story, storage keys, leaderboard game id, iframe id.

## 2. WCAG 2.2 level by criterion

| Criterion | Level met | Notes |
|---|---|---|
| 1.1.1 Non-text content | AA | Decorative art and the 3D stage are aria-hidden. Your fleet grid has a text description. Icon buttons (?, music) have accessible names. |
| 1.3.1 Info and relationships | AA | Landmarks (header, main, footer), dialogs with aria-labelledby, label for/id on every input, grouped checkboxes for modules. |
| 1.4.1 Use of color | AA | Hits, misses and sunk ships are announced in words and shown with marks, not color alone. |
| 1.4.3 / 1.4.6 Contrast | AA, AAA for body text | See section 3. Gold eyebrows meet AA, not AAA. |
| 1.4.10 Reflow | AA | Tested at 390 px wide. One column, no sideways scroll. |
| 2.1.1 Keyboard | AA | Whole game playable by keyboard (see section 4). |
| 2.3.3 Animation from interactions | AAA | prefers-reduced-motion skips the intro film, battle scenes, score count-up and radar animation, and shortens waits. |
| 2.4.1 Bypass blocks | AA | Skip link to the game. |
| 2.4.3 Focus order | AA | Focus moves to the question, then the feedback heading, then the grid. |
| 2.4.7 / 2.4.11 Focus visible, not obscured | AA | 3 px gold outline on dark areas, terra outline inside white cards. |
| 2.5.8 Target size | AA | Grid squares and buttons are 44 px or larger on phones. |
| 3.3.2 Labels or instructions | AA | Setup note under the form says what is missing before a game can start. |
| 4.1.2 Name, role, value | AA | aria-expanded on the Modules menu and each module's + button, aria-pressed on Sound and Scenes. |
| 4.1.3 Status messages | AA | A polite live region announces right or wrong, each shot (hit, miss, sunk), enemy shots, and the setup note. |

## 3. Color contrast audit

PRIMARY teaching palette on a navy sea. No sage, no cream, no green.

| Text / background | Ratio | Result |
|---|---|---|
| White #FFFFFF on navy-deep #142a36 | 14.85:1 | AAA |
| Soft text #D5DAE6 on #142a36 | 10.61:1 | AAA |
| Brushed gold #B8924A on #142a36 (eyebrows, labels) | 5.13:1 | AA (not AAA) |
| Brushed gold #B8924A on #0F2430 (grid) | 5.51:1 | AA |
| Terra #C2734D on #142a36 (title word "Strike", big numerals, verdict) | 4.14:1 | AA large text only. Used only at 36 px and up. |
| White on button #A85A34 to #8A4526 | 5.03 to 7.09:1 | AA |
| Navy-deep #142a36 on white card | 14.85:1 | AAA |
| Terra-dark #A0522D on white (card eyebrow, "Your choice" tag) | 5.62:1 | AA |
| Navy #1E3D4C on navy-tint #EDF1F3 (correct answer, completed state) | 10.11:1 | AAA |
| Placeholder gray #9AA6B2 on #142a36 | 5.99:1 | AA |

## 4. Keyboard flow verified

1. Skip link, then music and help buttons.
2. Modules button opens the menu (Enter or Space). Tab moves through module checkboxes and each + button. Escape closes and returns focus.
3. Level and How to play are native selects.
4. Start game. Focus goes to the question. Tab to an answer, Enter to choose.
5. Feedback: focus goes to the result heading. Tab to Go to the grid or Continue.
6. Grid: arrow keys move, Enter fires. Fired squares cannot be chosen again.
7. End screen: focus goes to the result heading. Play again, Change question set and the leaderboard form are reachable in order.

Verified with Playwright in Chrome (keyboard only, 390 px and 1280 px, reduced motion on and off). A full game in Stockpile mode was played to the end screen.

## 5. Screen reader testing

- Automated check only: live region text, accessible names and dialog labels were read back from the page in Chrome.
- Not yet tested by hand with VoiceOver or NVDA. Vital Strike's notes cover the same code paths.

## 6. Known limitations and plan

- Gold eyebrow text meets AA (5.13:1), not the 7:1 AAA target. A lighter gold is outside the palette, so it stays as is unless you want a lighter accent.
- Battle scenes load three.js from cdnjs. If that is blocked (some school networks), the game falls back to the flat grid and still works.
- Leaderboard and two-player matches use the Vital Strike Supabase project. If the database only accepts game "vital-strike", posting a Gram Strike score will fail with a message; the game itself is unaffected.
- Easy has only 5 to 14 questions per module, so a single module repeats questions. The setup note says so and points to Mixed.
- Hand test with VoiceOver (Safari) and NVDA (Chrome) before the first class use.

## 7. Reviewer

Built and checked by Claude for Dr. Sharilyn Rennie. Faculty review pending.
