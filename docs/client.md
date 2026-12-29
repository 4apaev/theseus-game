client
================================================

the shape of the client in `frontend/`, and how it talks to the gateway.
the look is in [game.md](game.md), "the look". the html, css and type
rules are in the [style guide](client.guide.md).


the idea
------------------------------------------------

one world, places, cards. a place is a 3D scene in the toy look. the
player acts on a thing in the scene, and a card opens next to it. the
server decides every rule. the client sends a command, folds the result
in, and shows it.


layers
------------------------------------------------

```text
src/
    core/       the wire and the truth: client, session, fold, effects, chart, transport/
    content/    data: the fleet, station kinds, palettes, skins, fixtures
    world/      one renderer: the stage, the sky, the loader, the ship, the plane
    places/     one class per place, the router, their helpers
    kit/        the lit elements over the stage: top line, cards, tray, toasts, log
    wiki/       the pages of the wiki. `rules.md` is the "how to play" page
    components/ `element.ts`, the base class of the lit elements
    sound.ts    the cues and the bed of each place, made with web audio
    settings.ts the player's settings, in this browser only
    util.speak.ts  the voice at an arrival
    shell.ts    boots the client, mounts the stage and the kit, starts the router
```

`core` has no dom elements and no three.js, so node tests cover it.
`places` connect the session, the stage and the kit.


state
------------------------------------------------

3 states, kept apart:

- **the session**: the server's truth, immutable. a rest read or `fold()`
  makes a new one. the client adds 4 things of its own: the log, the
  destination, the origin, and the known peers.
- **the ui state**: what the player does now: the selection, a drag, the
  open card. each place owns its part.
- **the world**: the scene. it follows the other two. it is never a
  source of truth.


the loop
------------------------------------------------

```text
command → 202 → feed → fold → { session, refresh }
                    │              │        └→ the client reads these again over rest
                    │              └→ the places sync
                    └→ effects → the place animates, a sound plays
```

- **a command** gets a 202 with a correlation id. `pending.ts` holds its
  label until the event comes back, or for 15 seconds.
- **an effect** is a small record: the wallet, the cargo, a departure, an
  arrival, the rig, a letter. it only animates. it never changes state.


transport
------------------------------------------------

| file                             | role                                                                  |
|----------------------------------|-----------------------------------------------------------------------|
| `src/core/client.ts`             | `GameClient`: auth, hydrate, commands. it owns the api, the feed and the pending commands |
| `src/core/session.ts`            | the session, its lookups, `legTime()` for the eta                     |
| `src/core/events.ts`             | `fold(session, frame)` and `flavor()`, the text of an event           |
| `src/core/effects.ts`            | which event gives which effect                                        |
| `src/core/transport/api.ts`      | the fetch wrapper, the bearer token, a 401 logs out                   |
| `src/core/transport/feed.ts`     | the websocket, reconnect with backoff, an idle limit of 45 s          |
| `src/core/transport/pending.ts`  | correlation id → command label                                        |
| `src/core/transport/validate.ts` | the wire parsers. every row and every frame passes here               |
| `src/core/transport/types.ts`    | the types of the wire                                                 |
| `src/core/fixture.ts`            | `FixtureClient`, a `GameClient` on a recorded session, no gateway     |
| `src/core/script.ts`             | the events that answer a command on a fixture                         |

the gateway has no cors headers. the dev server proxies `/api`, rest and
websocket, so the browser sees one origin. production needs the same
proxy, or same-origin serving.


the wire rules
------------------------------------------------

- **the owner.** the gateway removes the `pid` from another player's
  event. an event with our `pid` is ours. never compare `sid`: before
  the first ship, our own `ship.created` looks like a stranger's.
- **wallet.** `wallet.debited` and `wallet.credited` carry the new
  `balance`. no refetch.
- **numbers.** postgres numerics arrive as strings. the parsers coerce them.
- **no local flips.** a countdown at zero waits for `ship.arrived`.
- **hops.** `to` in a travel command is the final stop. the server plots
  the hops. each hop is its own departed and arrived pair.
- **headroom.** a buy sends `price_unit_max` = price · 1.1, a sell
  `price_unit_min` = price · 0.9. the card shows the plain price.
- **the session.** a register 202 gets one delayed login. `/me` lags the
  projection after a register, so hydrate retries it. a logout clears
  the session.
- **reconnect.** the wait is `min(1s · 2ⁿ, 10s)`. hydrate runs before the
  socket opens again, so rest fills the gap.
- **validation.** typescript types do not check a value from a socket.
  every payload passes `validate.ts` before it touches the session.


places
------------------------------------------------

the url hash names the place, so a reload keeps it. a place has
`enter(session)`, `sync(session)` and `leave()`, and it can take an
effect. escape goes back to the port. in transit the `transit` place
shows; only the wiki opens then too.

| hash | does | commands |
| --- | --- | --- |
| `#port` | the station, its planet, the ships at the pads. the home | |
| `#exchange` | one good at a time: who makes it, who wants it | buy, sell |
| `#hold` | a cell per unit of capacity. a good fills cells by its volume, as crates, barrels or tanks | |
| `#rigging` | a tile per slot, power routes from the reactor | install, remove, rename. a preview is a plain read |
| `#chart` | the stars, one system, the course | travel |
| `#comms` | the ansible net, the station channel, letters | send |
| `#orbit` | plan a burn. the server flies no maneuver yet | |
| `#wiki` | the reference: `#wiki/goods/water` | |
| transit | the ship on its trip, the countdown | |


the chart
------------------------------------------------

`src/core/chart.ts` holds the model and has no renderer. `places/atlas.ts`
draws it.

- star positions are in light years, from the hipparcos-yale-gliese
  catalogue. the universe's route lengths are the straight lines between
  them. a system that the table does not know sits on a ring.
- orbit radii are in au. the chart compresses them, or titan crushes the
  inner system into one dot. the order holds. a station that the table
  does not know gets its place in the system's list as its radius, in au.
- the course is the shortest travel time for this ship, with the server's
  own model. a fast route does not help a slow ship. a route between
  stars holds one speed; an in-system route speeds up to the middle,
  turns and brakes. a long one coasts at the route's top speed between.
- the client remembers the destination as `session.course` until the
  arrival or a rejection. a reload forgets it.


the world
------------------------------------------------

- **one renderer**, so one webgl context. a place adds its things on
  enter and disposes them on leave.
- **the camera** orbits a target. the sky turns with it and never moves.
- **anchors**: a world point maps to a screen point, so labels and cards
  follow their things.
- **the clock**: with reduced motion, or "calm motion" in the settings,
  ambient motion stops. flights keep their time.
- **the art**: the models are in `assets/exports/toy/`. `npm run sync`
  compresses them into `public/models/toy/` and makes the icons. an
  export keeps its names, extras and materials: the client reads berths,
  sockets and colour roles by them.


the style of the kit
------------------------------------------------

`kit/kit.css` holds the layout, `kit/toy.css` the toy look over it. the
palette of `?theme=` sets the `--toy-*` variables; the 3D materials read
the same palette by role. the rounded sans is the local sf pro rounded,
with a system fallback. the project does not distribute apple fonts.

a label in the scene is a button, so the keyboard reaches it. the burn
of `#orbit` needs a pointer: that is a gap.


fixtures and checks
------------------------------------------------

`?fixture=docked`, `transit` or `full` boots on a recorded session, with
no gateway. a command gets scripted events.

`npm run check` runs the lint, the node tests, the types, the build, and
the screen checks: each place on its fixture in headless chromium,
against `test/screens/`.


decisions
------------------------------------------------

- **lit, not react.** lit-html and reactive-element weigh about 5 kb,
  react and react-dom about 45 kb. the scene code is imperative and
  handles resize, picking and disposal, so `@react-three/fiber` does not
  pay for a migration.
- **the lint rules are the backend's.** `scripts/eslint.rules.js` is a
  copy of the backend's file.


asked of the server
------------------------------------------------

- the destination on the ship row, so a reload keeps the course.
- system positions and orbit radii in `/api/universe`. the client has its
  own tables until then.
- the sender's name on a message. until then a stranger shows as
  `pilot` and 4 characters of the pid.
- a cell position on each cargo piece, and a `cargo.arrange` command.
- a tug service: a price, a tow time, payment in kind.

[phase 4](phase.4.md) holds the first three.
