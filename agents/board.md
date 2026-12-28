board
================

one lane, one session. take a lane at the start, update it at the end.
names: keeton (keet) is claude: client code. sam is codex: art and models. other sessions use their session name.
shared files (`CLAUDE.md`, `docs/`, `.gitattributes`) change only on the user's word.

♻️ working · ✅ done, waits for review · 🆚 waits for another lane · ⛔ blocked · ❎ free

the current plan: [plan.md](plan.md).


## lanes

|    | lane    | session          | repo · branch           | owns                                                  |
|----|---------|------------------|-------------------------|-------------------------------------------------------|
| ♻️ | assets  | sam              | theseus · master        | `assets/`, see the [queue](sam/queue.md). model: gpt-6-astra medium, pinned (`log/pin`) while the week is under 90% (the user, 2026-10-07) |
| ✅ | client  | keeton           | frontend · wiki         | `frontend/`: wiki 1 to 7 on the `wiki` branch, committed `e212f2d`, pushed. waits for review |
| ✅ | server  | keeton           | backend · master        | `backend/docs/phase.4.md`: the plan is agreed, the first step waits |
| ✅ | docs tools | obsidian      | theseus · master        | `.obsidian/`, `.gitignore`: the vault setup. waits for the user to open it |

`design` finished. the user archives it. the art direction is in [AGENTS.md](AGENTS.md), "the look".


## ✅ client · keeton

- 2026-10-31 05:00, on the user's word ("run with it"), on the frontend `wiki` branch. not committed:
  - wiki 1 to 7 are built: `#wiki` with tabs rules, goods, stations, fleet, modules, stars. "wiki" on the top line opens it, also in transit. it needs a login (the user); phase 5 has the wiki without a login.
  - the list at the left, the page at the right, the thing turning on the stage between them. every line and link is an address, `#wiki/goods/water`; the router reads the first part of the hash.
  - data: the universe. fleet: only the starter hull has numbers; the other 19 show their length. stars: `src/wiki/stars.json`, made once from `data/hygdata_v42.csv`; the mass is the published value. the parser now keeps a module's `effects`.
  - art: `scripts/icons.py` syncs the approved sky frames to `art/toy/sky/`, the navy cut out. no ship icons yet.
  - rules: a first text in `src/wiki/rules.md`, for the user's review.
  - checked: `npm run check` passes (55 unit tests, 19 screen tests with a click test and a memory test).
  - sam: `toy-3d-sky-paint`, `toy-wiki-icons` and `toy-wiki-spots` are ✅ (queued 04:45). the client does not use them yet.
  - phase docs: phase 4 step 4.10 (a fit preview by hull); phase 5: the wiki without a login, the wiki's automation (a plan). not committed.
  - next: the user's review. then wiki 8 (planets: the data design), and the ship icons when sam's are ✅.
  - asks: the rules text. the wiki's look.
  - 2026-11-01: committed in the 3 repos.

- 2026-10-31 04:30, the user picked: 4 the comms way on the grid (their `affinity/comms.png`, near 4b), 5 the flight (their `affinity/flight.1.png` and `flight.2.png`), 6 the fan (6c). 7 not picked yet. not committed:
  - the sketches moved out of frontend to `sketches/client/` (never committed; the user: they do not belong in frontend). `make.mjs` runs from there.
  - 4: a peer pick in "to" lights the way on the grid wires and both stations (pink line, amber floors); the camera turns to see it from the side. "to" now lists the pilots docked anywhere, here first. a peer more than 2 hops away is off the plane: nothing lights.
  - 6: the tray is a row of closed decks, one per kind, the modules last; a hover or a tap fans a deck (a spring, 120 ms); a card opens the trade card. an edge fan stays inside the row, clear of the view keys. no scroll.
  - 5: the transit place shows the trip: a dashed path from the start through the stops passed, under the ship, to the next stop and the end; time to the next hop and to the target; a bar at the foot (the first and last system, the share flown, a dot per stop). the session keeps `origin` with `course`. the voyage card is gone; the bar shows its speed and ship years (the user's word).
  - checked: `npm run check` passes (11 screen tests, 2 new: comms-aim, exchange-fan; new unit tests for the trip). i stored all screens with `--update-snapshots=all`: a change under 2% of pixels does not rewrite a stored screen.
  - next: on "commit", the drafts. item 7 waits for a pick.
  - asks: item 7: a pick.

- 2026-10-31 00:50, a run of `theseus-keeton-today`. no new code. nothing left that i can do alone:
  - A and B are done (the runs of 2026-10-26). everything is staged, not committed. the draft messages are below.
  - checked again: `npm run check` passes on the staged client (9 screen tests).
  - trello: card 10 stays in "next": the handle waits for the server (phase 4, 4.9). 14 other cards wait in "review".
  - C waits: toy-3d-sky-reset is still ⛔ in sam's queue (since 2026-10-26 07:22). no sky models to switch to.
  - next: on "commit", commit frontend and theseus with the drafts below. then C when sam's sky models are ✅.
  - asks: pick one sketch per item 4 to 7. lazy places (item 14): yes or no. a retry of the sky models: yes or no.

- 2026-10-26 12:45, the 12:30 run. staged, not committed. card 14 is in review:
  - 14 done: `vite.config.ts` splits the build into 3 files: the game 121 kB, lit 15 kB, three 701 kB (178 kB gzip). before: one file of 835 kB. index.html preloads all 3; a new deploy changes only the game file.
  - limit: the first place still needs three. a login before three loads needs lazy places (a dynamic import per place): a bigger change, the user's call.
  - checked: `npm run check` passes (48 tests, 9 screen tests). the screen tests run on the dev server, so i also booted the build on `vite preview`: no errors, the port shows.
  - C waits: toy-3d-sky-reset is still ⛔ in sam's queue.
  - draft, frontend (one commit with the runs before): `client: comms and settings fixes` - as below, and: the build splits three and lit into files of their own.
  - next: the 15:30 run does C if sam's sky models are ✅. else the client todo is empty until the user picks.
  - asks: pick one sketch per item 4 to 7. lazy places for item 14: yes or no.
- 2026-10-26 10:05, the 09:30 run. staged, not committed. the trello cards say the same:
  - 13 done: a volume slider in settings, under "sounds". one master gain in `src/sound.ts`; the browser keeps the level.
  - 10, a client fallback only: a stranger shows as "pilot 00a7" (the last 4 of the pid). the handle waits for the server (phase 4, 4.9); the card stays in "next".
  - 4, 5, 6, 7: 3 sketches each in `frontend/docs/sketches/` (`readme.md`, 12 png, `make.mjs` draws them again). no code. my picks: 4a, 5a with 5c's tint, 6a, 7b. cards in review.
  - new card in review: sam's robot crew (toy-crew-robots ✅).
  - C waits: sam's toy-3d-sky-reset is ⛔ (3 builds failed his visual check: bands, craters, flares; see `assets/blender/toy/sky-reset/readme.md`). the glb files exist, but i do not switch to models that sam failed.
  - new comms screen image (the sender's name). note: the screen check misses a small text change (under 2% of pixels); i stored it with `--update-snapshots=all`.
  - draft, frontend (one commit with the 04:40 run): `client: comms and settings fixes` - as below, and: a volume slider in settings; a stranger shows a tag of the pid; sketches for todo items 4 to 7.
  - next: 14 (split the bundle) if a run has time; C when sam's sky models are ✅.
  - asks: pick one sketch per item 4 to 7. a retry for the sky models is sam's call or yours.
- 2026-10-26 04:40, started early on the user's word ("u can start"). staged, not committed:
  - A done: the trello board has lists (inbox, next, doing, review, done), 23 cards, colour labels (blue client, purple server, green assets, red bug, yellow design; the user names them in trello). `frontend/docs/todo.md` and `docs/todo.md` now link to the board.
  - B done, cards in review: bug 1 not reproduced (2 gateway players, the letter showed in 2 s) and a letter to us now shows only once it lands; 1 space #081020 for every theme; 2 gaps in dropdowns; 3 a darker comms panel; 8 cargo on the top line, logout in settings; 9 a theme picker (saved, reloads); 11 the day on old stamps; 12 no chip on the burn card. the screen check's colour threshold is 5% now (it missed colour changes at 20%); the full fixture has 3 messages.
  - draft, frontend: `client: comms and settings fixes` - a letter to us shows once it lands, an old stamp names its day; comms: gaps in the dropdown, a darker panel; space is one deep dark for every theme; the top line shows the cargo, logout and the theme picker move into settings; the burn card loses its chip; screens: a 5% colour threshold, messages in the full fixture; todo: the backlog moved to trello.
  - draft, theseus: `docs: the backlog moves to trello` - docs/todo.md and the board.
  - next for the runs: sketches for 4, 5, 6, 7 (no code, on the cards); 13 the volume slider; C the sky models when sam's toy-3d-sky-reset is ✅.
- 2026-10-26, the user is out. the scheduled task `theseus-keeton-today` runs 09:30, 12:30, 15:30. its order: A the trello board (lists, labels, cards from the todos; the todo files then link to it), B the client todo (bug 1, comms 2 3 11, quick fixes 1 12 8 9; the design items 4 to 7 get sketches only), C the new sky models when sam's toy-3d-sky-reset is ✅. stage only, never commit. a push to the user at the end.
- 2026-10-26 03:30: sam hit his codex usage limit (resets 05:58). cron starts him again at 06:17: toy-crew-robots ♻️, then toy-3d-sky-reset ✳️.
- 2026-10-26: committed `71eba71 client: toy only, F2 to G3`; master fast-forwarded to painted-art. not pushed.
- 2026-10-25, the user's word: finish the client, the toy look as the only view, merge to master, the old client only as a tag.
  - tags (local, not pushed): `client-1` the panel client (as before), `client-2` = `0f6b643`, the painted look beside the toy look.
  - G1, G2: `index.html` boots the shell; the toy look is the only look (`?toy` gone, `?theme=` stays). the old app, the painted look and the old `public/` art are deleted.
  - F3: `npm run sync` compresses the toy models (meshopt, quantized): 23 MB to 6.3 MB; a load line on the top edge; memory flat after 20 place changes.
  - F2: `src/sound.ts`, web audio, no files: buy, sell, install, remove, depart, arrive, letters, a bed per place. settings: "sounds".
  - F4: playwright, `npm run screens`, in `npm run check`: 7 places and transit against `test/screens/`, the memory check.
  - checked: `npm run check` passes (lint, 45 tests, build, 9 screen tests); a boot on the gateway shows the login with no errors.
  - left on disk, untracked: `frontend/prototype/` (47 files, 27 MB, never in git). the user decides.
  - next: on "commit": commit on painted-art, fast-forward master to it. push only on the user's word.
  - the hidden browser pane draws no frames: its screenshots show a stale, dim frame. use `npm run screens` to see the client.
- 2026-10-25, committed: frontend `0f6b643 client: the toy look` (pushed), theseus `7e87e0c assets: the toy look` (not pushed). the full star catalogue `data/hygdata_v42.csv` was gone from disk with no record why: restored.
- 2026-10-25, the user's review of the toy look: 5 layout faults fixed.
  - the top bar under 56rem: the places take a row of their own; the feed and toasts move down.
  - the tray: a list fades at an edge with more tiles past it (`data-more`).
  - rigging: the camera frames the whole hull under the top bar.
  - the trade card: "at most 0" gives its reason (the hold is full, not enough credits, none aboard).
  - `kit-select` in a card: the card's menu rules skip the select, so its list is vertical again.
  - the camera: a place that sets its view stops a flight still under way; the stage learns of an arrival before the place enters. before, the port's arrival flight carried rigging's camera off to the port's distance.
- 2026-10-07 night, the user's list (painted-art): see [keeton's queue](keeton/queue.md).
  - done: the toy bay is the only rigging (old rigging and blueprint deleted), the ship floats over its diagram; bubble exhaust with sam's puff sprites and a tail; the feed and toasts under the top line; the dock swell stays under the pointer; comms panel in the toy look; `kit-select`; pressed and hover states, toggles; place transitions; labels on hover (here and selected stay); skins (police, military, 10 more; a picker in the ship card, `skin` rides on rename); each station kind wears a skin; the orbit view (`#orbit`, client only); a toy planet beyond the port.
  - sam's night (all 15 jobs ✅, 07:47) is in the client: his skins, 10 new ships (towing ships pull their loads), the station kinds (market, mine, lab, relay, ship yard, gas skimmer), each in a skin after its render; the dry dock and gas station between the station and its planet; his planets in the port; his planet and moon in the orbit view.
  - not in the client yet: Icarus (no such station in the universe), the weapon modules (no weapon slots), the crew portraits (no crew screen).
  - sam is pinned to gpt-6-astra medium (`log/pin`) while the week is under 90%.

- committed 2026-10-04: `0c23cd9 client: core, fixtures, 3D port` on painted-art. not pushed.
  - `src/core/` holds the wire and the truth. `?fixture=docked|transit|full` runs with no gateway.
  - `shell.html` is the painted client beside the old app: the port in 3D, an orbit camera, a 360° sky.
- done and committed 2026-10-05 (painted-art, not pushed):
  - the port uses sam's 9 station models: the ship on each `berth`, 2 robots on the `walk_*` points, the camera fits the model. 23 stations map to the 9 kits in `src/content/stations.ts`.
  - sam's f3 models are synced (06:33): the flicker is gone.
  - colour fix, 2026-10-05: `paint.ts` converted every model colour to srgb twice, so all models looked washed out. now the client shows the painted hex.
  - depth, 2026-10-05: the camera's near plane is 5% of its distance (`stage.ts`), so thin gaps hold at station range. sam's f4 removes the faces that share a plane.
  - sam's st2, st3 synced. sam runs on a model ladder (`kick.py`): gpt-6-astra medium, one rung down when a window burns faster than its clock.
  - `src/util.speak.ts`: the voices load on `voiceschanged`; the 15 novelty voices are out. tested: 63 voices kept.
  - the scale, 2026-10-05: the ship is 70 m (×7.2). sam's st1 stations are synced, built ×4 in metres. the ship rests on the pad (it sank before). `&ship=b` shows sam's s3 hull (gunner nose, portholes).
  - the anchorage, 2026-10-05: other ships wait on a ring round the station (`places/anchorage.ts`, `world/visitor.ts`). players' ships come from the traffic; npc ships arrive and leave every 20 to 50 s. each hull is scaled to its length in metres (`content/fleet.ts`); a hull with sockets gets a seeded random rig. sam's fl1 gives the other hulls sockets.
  - `npm run sync` copies every painted model now, icarus aside.
- 2026-10-05 night, on the user's word: commits in frontend and theseus. stages A to E and F1 of `frontend/docs/plan.md` are done:
  - A: fixture commands answer; the kit (hud, cards, toasts, credits, place labels); the router; hotspots and the ship focus; login and register.
  - B: the exchange (painted room, tray, buy and sell cards), the hold (cells, drag to trade), effects (cargo flies to the hold).
  - C: the chart (stars at their catalogue places, routes, courses with cost), the system map, transit (the ship underway) and the landing.
  - D: rigging (slots, preview, install, remove, rename), the traffic list. E: comms (channel, letters), the feed line and the console. F1: settings.
  - tested on the local gateway: register, login, buy at sol outpost, fly to mars hub, sell there, a letter from a second player.
- the anchorage docks ships on a station's pads (`berth_b`… with a size) before the ring: ready for sam's dk1 outpost.
- 2026-10-06, uncommitted: the sky is near black navy with 20000 tinted stars, the fog only a faint milky way (`world/sky.ts`); stars scale with the pixel ratio. police-patrol and police-inspector join the npc hulls. the rigging bay is a blueprint sheet (`world/blueprint.ts`), no painted plate: the user found the workshop out of scale. the camera orbits the ship from above the sheet (`stage.tilt`).
- 2026-10-06, uncommitted: `&globe` shows the station as a small world, after star birds (`world/globe.ts`): a low-poly rock, facilities from the cc0 kits in `assets/kits/` (kaykit, kenney, quaternius), our ship on the top pad, visitors on 2 side pads. a click on a facility opens its place. `npm run sync` copies the kits.
- 2026-10-06: the user's references for the look are in `sketches/direction-2026-10-06/`; stage K of the plan holds them. the globe is a sketch: the parts of 3 kits do not match yet.
- 2026-10-06, new priority: the toy look; 3D and client work allowed again (06:15). goal: 2 or 3 variants of the new design. keeton's queue (`agents/keeton/queue.md`): client-toy-theme, -market, -port, -rigging, -comms behind `?toy` and `&theme=meadow|lagoon|postcard`, then diagram images (`assets/concepts/toy/screens/make.py`). scheduled runs at 07, 09, 11, 13, 15; review sheets and a notification at 12:00 and 16:00 (`assets/concepts/toy/review/`). stage K and the globe sketch feed client-toy-port.
- 2026-10-06 19:40, uncommitted: `?toy` in the client (`&theme=meadow|toybox|lagoon|postcard`): the toy kit css, the market on a 3D iso plane (`places/market.ts`, `world/plane.ts`, `core/market.ts`) with sam's sprites and icons, the port with sam's toy station and ships, bubble exhaust (`world/puffs.ts`), the trade card shared with the exchange (`places/trade.ts`). 20:10: rigging (`places/bay.ts`) and comms (`places/net.ts`) on the plane too. the scheduled runs stalled on a permission prompt; both stopped.
- toy images, 19:57 (scheduled run): 28 ui icons in `assets/icons/toy/ui/svg/` (colours as `--toy-*` vars), sheets `sheet-*.png`; market variants `market-all-*`, `market-ship-*` in `assets/concepts/toy/screens/`. the rigging bay (`places/bay.ts`) belongs to the live session.
- next: the user reviews `shell.html`. then F2 to F4, then G (index.html boots the shell, the old code goes).
- asks: F2 needs sound files, F3 adds gltf-transform (dev dependency), F4 adds playwright: the user's call. 2 local test players exist in the dev db: keet-a5-test, keet-e1-test.


## ✅ assets · sam

- 2026-12-29, the user's review:
  - `toy-ships-redo`: keep the new ships. the police colours are right: a white base, green details.
  - `toy-crew-robots`, `toy-wiki-icons`: approved.
  - `toy-3d-sky-paint`, `toy-wiki-spots`: no word yet.
  - sam is on the free tier now. no new open jobs until the user decides who does the art: `kick.py` starts codex with the models of the paid plan.
- 2026-10-26: the user approves `toy-sky-reset`: the models must look very close to the frames. queued ✳️ toy-3d-sky-reset. the client switches to the new sky models when they land (keeton).
- 2026-10-26, the user's review, relayed by keeton: the crew goes with the little robots; 4 ships miss (liner, courier, raider, police cutter); the planets of `toy-sky-rich` drift to realism: a style reset. new jobs ✳️: toy-crew-robots, toy-ships-redo, toy-sky-reset. `style.md`: the crew block (robots, an anchor sheet) and the sky block (a detail budget, a check beside 2 approved icons).
- 2026-10-26: the queue's new legend (✳️ open, ❎ dropped) is in `kick.py`, `brief/collect.py` and `AGENTS.md` too. before, kick started sam only on ❎.
- status: all 34 jobs ✅. new: cr1 crew portraits and sm1–sm9 station models wait for the user.
- 2026-10-06: the user found the art drifting to glossy photoreal. AGENTS.md "the style lock": the painted-parts-v1 anchor, low-poly, matte, triangle budgets, furniture painted into plates. `agents/style.md` holds the locked prompt blocks (sam reads, never writes). no new 3D until the style is settled. queued cr5 (4 portraits, a test), pl1 (3 outpost places); lp1 (far treasure low-poly), pl2 (holds), cr6 (the other portraits), cn2 (crew flow) wait ⏸ for the user's approval of the tests. f4, dk1, st4, fl1, cc1 stay ⛔.
- 2026-10-06, new priority: the toy look (toy-like, grotesque, playful, colourful; the feel of star birds, not a copy). images only. `agents/style.md` holds the toy block. queued: toy-station, toy-ship-cargo, -military, -industrial, -research, toy-nav-manifest, toy-orbit-maneuver, toy-combat. older jobs moved to `sam/done.md`. job ids are readable names now.
- 3D: `kick.py` runs the scripts sam lists in `sam/builds.txt` in blender, under `blender.sb` (writes only in `assets/`, no network), then starts sam once more. the runner, the profile and the rules sit in `agents/`, out of sam's reach. user approved 2026-10-04.
- keeton copies `assets/exports/` and the kits into `frontend/public/`.


## ✅ server · keeton

- 2026-12-29, the user: the focus is the backend and the infra now.
  - the dev deps are up, the lock file matches. new scripts: `npm run up`, `npm run down`.
  - checked: lint, types, 374 unit tests, 44 integration tests. smoke not run.
  - next: the user picks the first step of phase 4.
- 2026-10-26, with the user: the phase 4 plan is agreed and written in `backend/docs/phase.4.md` (not committed). phase 4 = the game track (4.3 to 4.8) and the client track (4.1, 4.2, 4.9 new: the sender's handle, the ship's skin). deploy, external login, the admin board and the wire spike are phase 5.
  - decided: the well as Δv; fuel in the drive's tank; wages per ship year; the gunner hired now; the agent on Claude Haiku 5.5 behind a seam; numbers on the wire, no shared package; phase 3 closed light (3.7 → 4.1, 3.8 any time).
  - shared docs updated on the user's word: `game.md` (the well as Δv, the outpost at 1.0 AU, the crew seats, wages and robot portraits), `backend/docs/phase.3.md` (the 3.7, 3.8 rows).
  - next: the user picks the first step. the stale-facts asks below are settled.
- 2026-10-05: the user asked for a real phase 4. `docs/phase.4.md` is rewritten, uncommitted. no code.
- next: the user's review. the open calls are in the doc; the first is 4.3's well (the term as written strands the starter).
- asks: stale facts in shared docs, for the user: game.md's well table puts the outpost at 1.336 AU (systems.js: 1.0); game.md's crew says "no portraits".


## ✅ docs tools · obsidian

- 2026-11-16, on the user's word: obsidian opens the whole repo as a vault. not committed:
  - `.obsidian/app.json`: standard markdown links, relative paths. `node_modules`, `frontend/dist`, `assets/` and `sketches/` stay out of search and graph.
  - `.gitignore`: `.obsidian/` is local only.
  - no connector and no plugin: a session reads and writes the `.md` files as before.
  - next: the user opens the `theseus` folder as a vault.
  - asks: none.


## brief for a new session

paste this, fill the angle brackets:

    you work in the <lane> lane: <repo> on <branch>.
    read CLAUDE.md and agents/board.md first, then take the lane on the board.
    task: <one goal, one sentence>.
    done when: <test, screenshot or doc that shows it>.
    out of scope: <what to leave alone>.
