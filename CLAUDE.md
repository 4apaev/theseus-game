Project Memory
================

Instructions here apply to theseus: this repo and the code repos inside it.


## Report Style


report in : [ASD-STE100 simplified technical english](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf)

- short sentences
- active voice - write "turn the switch", not "the switch must be turned"
- one idea per sentence
- use one word for one idea. do not use two words for the same thing
- no filler
- instructions max 20 words per step.

beside general conversations, use this reporting style
for code comments and commit messages.

## Commits

never commit by your self, i'll ask to prepare commits eventualy.
"stage" means `git add` only. "prepare a commit" means stage and draft the message, then stop.
commit only when i say the word "commit".


## Layout

this repo holds the shared art and docs.
each code repo has its own git and its own rules.

- `assets/` - art, blender sources, renders. git LFS tracks the binaries, see `.gitattributes`.
- `docs/` - all the docs of the 3 repos. [readme](docs/readme.md) is the index, `docs/old/` the finished work.
- `backend/` - [4apaev/theseus-backend](https://github.com/4apaev/theseus-backend), rules in [backend](backend/.claude/CLAUDE.md).
- `frontend/` - [4apaev/theseus-front](https://github.com/4apaev/theseus-front), rules in [frontend](frontend/.claude/CLAUDE.md).
- `sketches/` - reference art, mostly downloaded. never commit it.

`.gitignore` excludes `backend/`, `frontend/` and `sketches/`.
never run `git clean -x` here: it deletes the code repos.

a code repo holds only a short `readme.md` and the readmes next to its code.
every other doc goes to `docs/`. link to it with a full github link.
tasks, tech debt and ideas go to the [task board](http://kobi.lan:3456/projects/2/12), not to a file.


## Sessions

more than one claude session works here at the same time. each session owns one lane.
the [board](agents/board.md) lists the lanes, who holds them, and what each does now.

at the start:
1. read the board.
2. run `git all` (status of the 3 repos).
3. take your lane on the board: session name, branch, task, a marker from its legend.

while you work:
- change files of your lane only. for another lane, send its session a message, or ask me.
- shared files (`CLAUDE.md`, `docs/`, `.gitattributes`): change them only when i ask.
- a second session in the same repo works in its own git worktree and branch.
- never stage, revert or format a change you did not make.
- the memory folder is shared. write only facts that hold for every session.

keep the marker true: change it when the lane state changes.

at the end, or when i stop you: write the status, the next step and open questions under your lane.


## Code style

Avoid snake case names (a_b), prefer camelCase.
The code should be compact and laconic, but above all consistent.
Avoid functions with options style object arguments.
Keep functions short, shold be no more than 30 line length.
Ideal is less than 10 lines.

For more complex task preffer classes.

Check what utilities/helpers are already imported or excisting in the project
or as a dependensie before introducing new patterns.
use `garage/utils`, `garage/sync` when possible.

### Comments style

if one liner, use single line coments `//`
if multi line, use coment block `/**/`
don't mess with this style!

## Docs

- [the index](docs/readme.md) - every doc, one line each
- [game](docs/game.md) - the design, "the look" included
- [phase 4](docs/phase.4.md) - the current plan
- [client](docs/client.md) and its [style guide](docs/client.guide.md)
