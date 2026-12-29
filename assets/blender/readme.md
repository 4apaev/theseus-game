# model sources

editable blender sources and their build scripts live here. the exports
are in `../exports/toy/`. `npm run sync` in the client repo compresses
them into its `public/`.

```text
blender/
    toy/            the toy look: ships, stations, modules, orbit parts, icarus
    scripts/        the build scripts. toykit.py is the shared kit of the toy look
    renders/        model previews
    painted/        the notes of the painted fleet. its models are archived
```

[agents/style.md](../../agents/style.md) describes the toy look.

## export convention

- keep a consistent scale, origin, and forward direction across models:
  blender z up, bow +x; glb y up, bow +x. roots sit at the ship spine.
- keep selectable assemblies separate and name them.
- use named empty objects for attachment sockets.
- keep preview lights and cameras out of the game asset export.
- the names of lamps and moving parts follow the
  [painted fleet](painted/readme.md), "one mesh per material".

## the painted look

the painted look and the older ship studies are archived since
2026-12-29. git history holds every file. the [painted fleet](painted/readme.md)
and the [ship studies](ship-studies.md) describe them.
