# operational-art-skills

![Turn a goal into a campaign of operations: 7 skills for cybersecurity and business](docs/banner.png)

English | [日本語](README.ja.md)

A set of Claude skills that applies operational art to cybersecurity and business: how to turn a goal into a sequence of operations, how to frame a problem before planning it, how to take and keep the initiative, how to build a defense, how to read an opponent's campaign, how to delegate, and how to plan and decide in detail.

The skills draw on these sources and keep them apart:

- Current US Army doctrine, read in December 2026: ADP 3-0 *Operations* (2025), ADP 5-0 *The Operations Process*, ADP 6-0 *Command and Control* (July 2026), ADP 3-90 *Offense and Defense*, ADP 3-37 *Protection* (2026), ADP 2-0 *Intelligence* (2026), ADP 3-13 *Information*, FM 3-0 *Operations* (2025), FM 5-0 *Planning and Orders Production* (2024, incl. Change 1 of 2025), and FM 3-12 *Cyberspace and Electromagnetic Warfare Operations* (2025)
- Joint doctrine: JP 5-0 *Joint Planning* (December 2020), for operational design, center-of-gravity analysis, and red teams
- The *Handbook of Military Sciences* (Springer, 2026, CC BY 4.0), for the academic critique of operational art and of military cyber operations
- Sun Tzu, *The Art of War*, in Lionel Giles's 1910 translation
- Miyamoto Musashi, *Go Rin no Sho*, checked against a 1931 printed edition in the National Diet Library Digital Collections
- The 指揮の要訣 (essentials of command) of the Imperial Japanese Army manuals of 1926, 1929, and 1938, and two 2023 articles by Higuchi Shunsaku on its history and on Boyd, for using mission command in Japanese organizations

It is a companion to [military-sciences-skills](https://github.com/01rabbit/military-sciences-skills), which covers the whole Handbook. That repository keeps a single source; this one combines doctrine, the classics, and the Handbook around operations.

## Skills

| Skill | Use it when you need to |
|---|---|
| [campaign-design](skills/campaign-design/SKILL.md) | Turn a security strategy or business goal into a sequence of operations over months or years, using the elements of operational art |
| [operational-design-and-reframing](skills/operational-design-and-reframing/SKILL.md) | Frame the environment and the problem before planning, write an operational approach, avoid the planning pitfalls, measure progress, and decide in advance what would make you reframe |
| [initiative-and-tempo](skills/initiative-and-tempo/SKILL.md) | Decide how to take and keep the initiative and how fast to move: incident response tempo, acting on incomplete information, exploiting success, transitions, reserves |
| [defense-in-depth](skills/defense-in-depth/SKILL.md) | Design or review a defense with the characteristics and types of the defense, the protection principles, mission thread defense, threat hunting, and the legal limits of active defense in the US and Japan |
| [adversary-campaign-analysis](skills/adversary-campaign-analysis/SKILL.md) | Read an attacker's or competitor's campaign as a whole with the threat methods and defeat mechanisms of doctrine, for CTI, threat modeling, or red team planning |
| [mission-command](skills/mission-command/SKILL.md) | Write intent, issue mission orders, set the level of control, tie information requirements to decisions, protect your own command and control, and plan command when systems are degraded |
| [planning-and-decision](skills/planning-and-decision/SKILL.md) | Plan in detail after design: facts and assumptions, courses of action and wargaming, risk decisions, decision points and decision support, running estimates, rehearsals, decisions during execution, and the assessment plan |

## How the skills are written

Each skill separates what a source says from how it applies to security or business. Every statement from a source carries a citation:

| Source | Citation |
|---|---|
| Army doctrine | (ADP 3-0, 4-17) = publication, paragraph |
| Joint doctrine | (JP 5-0, IV-25) = publication, page |
| Handbook of Military Sciences | (Ch. 3) |
| Sun Tzu | (Sunzi VI.28) = chapter VI, verse 28 in Giles's numbering |
| Go Rin no Sho | (Go Rin no Sho, Fire: 枕をおさふる事) = scroll and section |
| Imperial Army manuals | (Sento Koyo Soan, art. 6), (Sento Koyo Soan, Koryo art. 5) = manual and article |
| Higuchi's articles | (Higuchi 2023a), (Higuchi 2023b) |

Applications to cybersecurity and business are marked "Application (by analogy)" in English and 「当てはめ（類推）」 in Japanese. They are this repository's analogies, not claims of the sources. The classics are used as vocabulary next to doctrine, not as decorative sayings; the Handbook itself questions how far Sun Tzu's maxims help in the field (Ch. 3).

### Scope

The skills treat offensive concepts as tools for understanding an opponent and for authorized testing of your own environment. They do not describe exploitation techniques or actions against systems you do not own. Where active defense is discussed, the skills follow FM 3-12 in reserving response actions outside one's own networks to national cyber forces acting when directed, and note that it is law, not doctrine, that places hacking back outside what a private defender may do (in Japan, the 2025 active cyber defense laws give these powers to the police and the Self-Defense Forces).

## Verification

Every publication listed in [docs/sources.json](docs/sources.json) was read in full, front matter to index, before the skills were revised, and every citation in the skills was then checked in context against the cited paragraph and its neighbours.

Longer material sits in `references/` files inside each skill. The checks below cover those files as well as SKILL.md.


`scripts/check.py` validates the skills and checks that the English and Japanese versions of each skill cite exactly the same set of sources. It runs on every pull request.

`scripts/verify_sources.py` checks every citation against local copies of the sources: that each doctrine paragraph and Sun Tzu verse exists, that each Go Rin no Sho section can be found, and that every quotation attributed to doctrine, Sun Tzu, or the Handbook appears verbatim. The source texts are not in this repository, so this check runs locally:

```sh
python3 scripts/verify_sources.py path/to/source-texts
```

The Army doctrine was downloaded from armypubs.army.mil and JP 5-0 from a public US Marine Corps website, and all were converted with `pdftotext -layout`. If a publication is revised, its paragraph numbers can change; the dates in [docs/sources.json](docs/sources.json) record which versions were read.

## Installation

### claude.ai

Download the zip for the skill you want from [Releases](../../releases) and upload it from the skills section of Claude's settings. `<skill-name>.zip` is the English version and `<skill-name>-ja.zip` the Japanese one. Both install under the same skill name, so pick one language per skill. To build the zips yourself:

```sh
python3 scripts/package.py
```

### Claude Code

```sh
cp -r skills/* ~/.claude/skills/                # English, all projects
cp -r skills-ja/* ~/.claude/skills/             # Japanese, all projects
```

## Repository layout

```
skills/<skill-name>/SKILL.md      the skills, in English
skills/<skill-name>/references/   longer material each skill points to
skills-ja/<skill-name>/SKILL.md   the same skills, in Japanese
docs/sources.json                 the sources, their versions, and how they are cited
docs/coverage.md                  source-to-skill table (generated)
scripts/check.py                  validation and bilingual citation check
scripts/verify_sources.py         citation and quotation check against local source texts
scripts/package.py                builds dist/*.zip
```

## License and sources

The skills are released under CC BY 4.0 (see [LICENSE](LICENSE)). See [NOTICE.md](NOTICE.md) for the sources, their licenses, and the attribution they require.
