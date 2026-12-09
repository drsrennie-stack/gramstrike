# Gram Strike

Principles of Microbiology review game. It is a copy of Vital Strike (drsrennie-stack/battleship-neuro) with the microbiology question cards. A right answer earns a shot at the hidden enemy fleet, a hit earns another shot, and a wrong answer lets the enemy fire back. Sink all four ships to win.

## Files

| File | What it does |
|---|---|
| index.html | The game |
| gram-strike-card-bank.js | 1,801 questions, 156 competencies, 18 modules (Solano BIOL 014 + ARC BIOL 440 combined) |
| cinematic.js | Battle scenes (same as Vital Strike, relabeled) |
| ships/ | Ship pictures for the battle scenes |
| gram-strike-theme.mp3 | Theme music (the Vital Strike track) |
| gram-strike-share.jpg | Picture shown when the link is shared |
| compliance-notes.md | Accessibility notes |

## Choosing questions

- **Modules:** check whole modules, or open a module with + and check single competencies. Competencies that are on only one campus outline are tagged "Solano only" or "ARC only".
- **Level:** Easy uses the DOK 1 cards (5 to 14 per module). Advanced uses DOK 2 and 3. Mixed uses every card. With one module on Easy, questions repeat, and the page says so.
- Every answer shows why the right answer is right and why each other choice is wrong.

## Put it online

1. Make a new GitHub repo named `gram-strike` and upload everything in this folder.
2. Settings, Pages, deploy from the main branch.
3. The address is `https://drsrennie-stack.github.io/gramstrike/`. The link preview tags in index.html already point there. If you use a different repo name, change `og:url` and `og:image`.
4. Kajabi: use the Vital Strike iframe code with the new address and the ID `gram-strike`.

## Shared with Vital Strike

- Class leaderboard and Play a classmate use the same Supabase project as Vital Strike. Scores are saved with game `gram-strike`, and match codes use their own channel, so they do not mix with Vital Strike.
- Rank, best score and settings are stored on the device under new names, so a student's Vital Strike rank does not carry over.

## Updating the cards

When the microbiology bank changes, rebuild the card bank from the project folder:

```
node source/make_bank.js ../.. gram-strike-card-bank.js
```

(Run from this folder. The first path is the principles-of-microbiology folder.)
