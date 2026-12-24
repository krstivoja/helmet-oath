# The Helmet Oath

Adds the secondary skill **Redemption** to VCMI. Needs VCMI 1.7 or newer and Heroes III data files.

## Install

You need VCMI 1.7 or newer, already set up with your own Heroes III files.
The mod does not include the game.

### From a zip file

1. Download [the latest version](https://github.com/krstivoja/helmet-oath/releases/latest/download/helmet-oath.zip), or use the zip someone sent you. Do not unpack it.
2. Open the VCMI Launcher.
3. Drag the zip file onto the Launcher window.
4. In **Mods**, check that **The Helmet Oath** has a green check mark. If not, select it and click **Enable**.
5. Start a new game.

The file name must be `helmet-oath.zip`, `helmet-oath-main.zip` or start with `helmet-oath.`, because the Launcher takes the mod's ID from it.
Rename a file such as `helmet-oath (1).zip` first.
If Safari unpacked the download, turn off "Open safe files after downloading" in its settings and download it again.

### From the Launcher, with updates

1. In **Settings**, turn on **Additional repository** and enter `https://raw.githubusercontent.com/krstivoja/helmet-oath/main/repository.json`.
2. In **Mods**, click **Reload repositories**.
3. Select **The Helmet Oath** and click **Install**.

### By hand

Unpack the zip and copy the inner `helmet-oath` folder, the one with `mod.json` in it, into the VCMI `Mods` folder:

- Windows: `Documents\My Games\vcmi\Mods`
- macOS: `~/Library/Application Support/vcmi/Mods`
- Linux: `~/.local/share/vcmi/Mods`

Then enable the mod in the Launcher.

### Use it in the game

Play as Castle.
Knights and Clerics can be offered Redemption when they level up.
The hero needs an Angel or Archangel in the army, and it must survive the battle; without one, nobody joins.
For multiplayer, every player needs the same version of the mod.

### Try it quickly with cheats

To see the skill without waiting for a level-up, select your hero on the map, press **Tab** to open the chat, and enter these one at a time:

| Cheat | What it does |
|---|---|
| `vcmiskill redemption 3` | Gives the hero Expert Redemption. Use `2` for Advanced, `1` for Basic, or `0` to remove it. |
| `vcmiarchangel` | Puts 5 Archangels in every empty army slot. |

Merge the Archangels so that one army slot is empty, then win a battle with at least one of them still alive.

## The story

Necromancers raise the dead as slaves.
Bones without will, marching for a master they never chose.
The Angels of Erathia hold the same power over death, and it shames them to see it used so.

So after every battle they walk the field and do what the Necromancers never do: they ask.
To each of the fallen they offer one more life, on one condition.
Take the helmet, swear the oath, and spend that life mending what your first one broke.

The helmet closes over the face, and the old name is never spoken again.
Orc, pirate or heretic, whoever swears marches on as a soldier of Erathia, and no one asks who they were.

Most are given a pike.
The proven are given a sword.
And those lifted by an Archangel's own hand do not rise as men at all.

## The skill

| Level | Angel survives | Archangel survives | Rate (up to) |
|---|---|---|---|
| Basic | Pikemen | Pikemen | 5% |
| Advanced | Swordsmen | Swordsmen | 10% |
| Expert | Swordsmen | Angels | 12% |

The rate is a maximum.
An enemy with less health than the unit it becomes counts for less: a Boar has 25 health and an Angel 200, so it takes eight Boars to count as one.
At least one unit always joins.

- `helmet-oath/Content/config/skill.json`: the skill, its texts and percentages
- `helmet-oath/Content/config/angels.json`: which unit each kind of Angel raises

If you change a percentage in `skill.json`, change the matching `bonusMinValue` in `angels.json`.
