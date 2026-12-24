# The Helmet Oath: VCMI mod

A mod for VCMI (open-source Heroes of Might and Magic III engine). It adds the secondary skill **Redemption**: when a hero wins a battle and an Angel or Archangel survives, some fallen enemies join as human units. The idea: the helmet hides who is inside, so existing sprites work and no new creature art is needed.

## Status
- Config validates against the VCMI 1.7.5 and develop (1.8.0) JSON schemas.
- Loads cleanly in VCMI 1.7.5 next to HotA (headless run, no errors from this mod).
- Play-tested in VCMI 1.7.5 with HotA, all results as the formula predicts (Expert was 15% then, now 12%):
  - Basic, Angels, 25 Magogs killed: 1 Pikeman.
  - Advanced, Angels, Halfling Grenadiers killed: 1 Swordsman.
  - Expert, Angels only, 19 Battle Dwarves killed: 1 Swordsman.
  - Expert, Archangels, 22 Boars killed: 1 Angel.
  - Expert, Archangels, 100 Arch Devils and 31 weak units killed: 15 Angels.
- Applied to the official 1.8 mod list on 2026-12-23: https://github.com/vcmi/vcmi-mods-repository/pull/216 (says: not yet played on 1.8).
- The maintainer asked for Redemption as a submod of New Skills Pack. Sent on 2026-12-23: https://github.com/vcmi-mods/new-skills-pack/pull/15. If it is merged, close the request above; later skill changes go to that pack too.
- Scope for now: Castle only. Other towns come later.
- NOT yet tested: VCMI 1.8, full army without a free slot, AI heroes with the skill.

## Layout
- `helmet-oath/`: the mod itself. The folder name is the mod ID; keep it lower-case.
- `helmet-oath/Content/config/skill.json`: skill, texts, percentages (5/10/12).
- `helmet-oath/Content/config/angels.json`: patches `core:angel` and `core:archangel`.
- Releases: for each new version, run `git archive --format=zip -o helmet-oath.zip HEAD helmet-oath` and attach the file to a GitHub release tagged with the version. The README links to the newest release, and the file must be called `helmet-oath.zip`.
- `screenshots/`: PNGs for the Launcher's Screenshots tab. The official list picks up every PNG in this folder by itself.
- `repository.json`: mod list for the Launcher's "Additional repository" setting.
- `tools/icons.py`: puts `tools/icons-cutout.webp` on `tools/leather.png` and writes the 12 skill icons (needs Pillow).
- `tools/icons-source.webp`: the original artwork on blue. The leather is our own generated texture; never copy textures from the game into this repo.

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
Install by dropping a zip of `helmet-oath/` named `helmet-oath.zip` on the Launcher, then start a new game. Chat cheats: `vcmiskill redemption 3`, `vcmiarchangel`. Leave one army slot free. `vcmiarmy archangel 10` fills every free slot, so merge the stacks before fighting. Battle Mode ends the game before units are raised, and `--testmap` crashes in VCMI 1.7.5, so test on a normal map. For a big battle use hotseat with Extra Options > Allow cheats: `vcmiarmy archDevil 25` on the second player's hero, then `vcmiteleport <x> <y>` next to it. Logs: `VCMI_Client_log.txt`, `VCMI_Server_log.txt`.

## Ideas for later
- Similar skills for other towns: Rampart (Unicorns, Dendroids), Tower (Titans, Stone Golems), Inferno (Devils, Demons), Dungeon (Dragons, Troglodytes), Stronghold (Behemoths, Orcs), Fortress (Hydras, Lizardmen), Conflux (Phoenixes, Air Elementals).
- Submit to the official list: needs a complete, tested mod hosted under the `vcmi-mods` GitHub organization, then a PR to `vcmi/vcmi-mods-repository`.

## References
- Modding docs: https://github.com/vcmi/vcmi/tree/develop/docs/modders
