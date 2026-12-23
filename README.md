# The Helmet Oath

Adds the secondary skill **Redemption** to VCMI. Needs VCMI 1.7 or newer and Heroes III data files.

| Level | Angel survives | Archangel survives | Rate |
|---|---|---|---|
| Basic | Pikemen | Pikemen | 5% |
| Advanced | Swordsmen | Swordsmen | 10% |
| Expert | Swordsmen | Crusaders | 15% |

- `helmet-oath/Content/config/skill.json`: the skill, its texts and percentages
- `helmet-oath/Content/config/angels.json`: which unit each kind of Angel raises

If you change a percentage in `skill.json`, change the matching `bonusMinValue` in `angels.json`.
