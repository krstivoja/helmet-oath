# The Helmet Oath: VCMI mod

A mod for VCMI (open-source Heroes of Might and Magic III engine). It adds the secondary skill **Redemption**: when a hero wins a battle and an Angel or Archangel survives, some fallen enemies join as human units. The idea: the helmet hides who is inside, so existing sprites work and no new creature art is needed.

## Status
- Config validates against the VCMI 1.7.5 and develop (1.8.0) JSON schemas.
- Loads cleanly in VCMI 1.7.5 next to HotA (headless run, no errors from this mod).
- Played once in VCMI 1.7.5 with HotA: Expert Redemption, 40 Archangels, 22 Boars killed, 1 Angel joined. Skill icon and text show correctly.
- NOT yet played: Basic and Advanced, plain Angels instead of Archangels, large enemy stacks.

## Layout
- `helmet-oath/`: the mod itself. The folder name is the mod ID; keep it lower-case.
- `helmet-oath/Content/config/skill.json`: skill, texts, percentages (5/10/15).
- `helmet-oath/Content/config/angels.json`: patches `core:angel` and `core:archangel`.
- `repository.json`: mod list for the Launcher's "Additional repository" setting.
- `tools/icons.py`: cuts `tools/icons-source.webp` into the 12 skill icons (needs Pillow).

## How it works
- The skill gives only `UNDEAD_RAISE_PERCENTAGE`.
- Angels give the hero `IMPROVED_NECROMANCY` (which unit to raise) through the `HERO` propagator, limited to heroes whose Redemption skill value is at least `bonusMinValue`.
- The engine picks the highest-level unit allowed. See `CGHeroInstance::calculateNecromancy` in the VCMI source.
- Casualties are applied first, so the Angel must survive.

## Rules when editing
- Never give `IMPROVED_NECROMANCY` with an unreachable `addInfo` from the skill: from reading the 1.7.5 source, having only unusable entries leaves no creature to raise and can crash the game.
- Keep `val` in `skill.json` and `bonusMinValue` in `angels.json` in step.
- Keep the limiter on the angel bonuses, or Necromancers with Archangels would raise Angels.
- Bump `version` and `changelog` in `mod.json` for each release.

## Known engine limits
- No cap on units per Angel.
- Only enemy casualties count, and every enemy type counts.
- Each casualty counts as min(its health / raised unit health, 1), times the percentage; the total is rounded down, minimum 1.
- With no free slot, an upgraded stack in the army grows instead, at 2/3 rate (Archangels instead of Angels).
- The after-battle message still mentions necromancy.
- Necropolis buildings and artifacts that boost necromancy also raise the percentage.

## Testing in the game
Install by dropping a zip of `helmet-oath/` named `helmet-oath.zip` on the Launcher, then start a new game. Chat cheats: `vcmiskill redemption 3`, `vcmiarchangel`. Leave one army slot free. `vcmiarmy archangel 10` fills every free slot, so merge the stacks before fighting. Battle Mode ends the game before units are raised, and `--testmap` crashes in VCMI 1.7.5, so test on a normal map. Logs: `VCMI_Client_log.txt`, `VCMI_Server_log.txt`.

## Ideas for later
- Similar skills for other towns: Rampart (Unicorns, Dendroids), Tower (Titans, Stone Golems), Inferno (Devils, Demons), Dungeon (Dragons, Troglodytes), Stronghold (Behemoths, Orcs), Fortress (Hydras, Lizardmen), Conflux (Phoenixes, Air Elementals).
- Submit to the official list: needs a complete, tested mod hosted under the `vcmi-mods` GitHub organization, then a PR to `vcmi/vcmi-mods-repository`.

## References
- Modding docs: https://github.com/vcmi/vcmi/tree/develop/docs/modders
