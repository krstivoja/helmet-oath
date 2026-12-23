# The Helmet Oath

Adds the secondary skill **Redemption** to VCMI. Needs VCMI 1.7 or newer and Heroes III data files.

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
