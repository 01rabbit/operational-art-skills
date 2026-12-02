---
name: defense-in-depth
description: Use when designing or reviewing how an organization defends its networks and business, such as building a SOC's defensive concept, choosing between holding systems and buying time, protecting critical mission threads, planning threat hunting, or deciding how far active defense may go under Japanese and US rules, using the defense and protection doctrine of the US Army, Sun Tzu, and Go Rin no Sho.
---

# Defense in depth

In Army doctrine the defense is the stronger form and the offense the more decisive one (ADP 3-90, 4-1). The defense alone normally cannot decide the outcome; its purpose is to create conditions that let the force regain the initiative (ADP 3-90, 4-1–4-2). This skill uses that view, the protection principles of ADP 3-37, and the cyberspace defense concepts of FM 3-12 to design defenses for networks and businesses. Doctrine and classics are stated as they are; applications are marked "Application (by analogy)".

## When to use it

- Writing or reviewing a SOC's or a company's defensive concept
- Deciding which systems to hold at all costs and where to trade time for space
- Protecting a mission or business process that depends on many systems
- Planning threat hunting
- Deciding how far "active defense" can go

## 1. Make yourself undefeatable first, and assume the attacker will come

Sun Tzu writes that skilled fighters first put themselves beyond the possibility of defeat, and that securing against defeat lies in our own hands while the chance to defeat the enemy is provided by the enemy (Sunzi IV.1–2). He also says to rely not on the enemy's not coming but on our own readiness, not on the chance of his not attacking but on having made our position unassailable (Sunzi VIII.11).

Doctrine describes the defender's built-in strength: occupying positions before the attack and improving them with the time available; the defender stops improving only when it retrogrades or begins to fight (ADP 3-90, 4-3).

Application (by analogy): The defender chooses the terrain. Use the time before an incident to shape your own network: reduce exposed services, separate administrative paths, make recovery independent. Keep improving between incidents; the moment you stop is when the position starts to decay.

## 2. Use the seven characteristics of the defense

Doctrine lists disruption, flexibility, maneuver, mass and concentration, operations in depth, preparation, and security (ADP 3-90, 4-5).

| Characteristic | Doctrine (short) | Application (by analogy) |
|---|---|---|
| Disruption | Desynchronize the attacker's preparations: deceive or destroy reconnaissance, separate echelons, spoiling attacks, counterattacks (ADP 3-90, 4-6) | Break the attacker's sequence early: deny reconnaissance, use decoys, cut command-and-control channels, evict before staging completes |
| Flexibility | Plans that anticipate enemy action; shift the main effort (ADP 3-90, 4-7) | Playbooks with branches; be able to move analysts and tooling to where the attacker is |
| Maneuver | Seek positions of advantage even in defense (ADP 3-90, 4-8) | Change the terrain under the attacker: rotate credentials, re-segment, move critical services |
| Mass and concentration | Concentrate effects; may give up ground to gain time; hide concentrations with deception (ADP 3-90, 4-9–4-10) | Concentrate monitoring and response on the decisive points; accept lighter coverage elsewhere, consciously |
| Operations in depth | Apply combat power throughout the area; a security area and a main battle area (ADP 3-90, 4-12) | Detection at the edge, in the middle, and at the crown jewels, so that one failure does not end the defense |
| Preparation | Study terrain and enemy, prepare engagement areas, use obstacles to channel, place collection for early warning (ADP 3-90, 4-13) | Know your network better than the attacker; build choke points (bastion hosts, privileged access workstations) where detection is strongest |
| Security | Deny enemy reconnaissance, give early warning, use deception to misrepresent friendly positions (ADP 3-90, 4-14) | Limit what attackers can learn from outside; honeytokens; early warning on reconnaissance |

Sun Tzu's version: the skilled defender is one whose opponent does not know what to attack (Sunzi VI.8). He also warns that a force that tries to be strong everywhere is weak everywhere (Sunzi VI.17).

## 3. Choose the type of defense deliberately

Doctrine has three types (ADP 3-90, 4-15–4-20):

- Area defense focuses on terrain: deny the enemy access to designated terrain for a specific time, from mutually supporting prepared positions (ADP 3-90, 4-16).
- Mobile defense focuses on the enemy: let the enemy advance to where a striking force can hit it decisively, supported by a fixing force (ADP 3-90, 4-17).
- Retrograde focuses on friendly movement: delay, withdrawal, or retirement, trading space for time; it requires higher approval and is always part of a larger plan to regain the initiative (ADP 3-90, 4-19–4-20).

Application (by analogy): An area defense fits the systems you must keep under your control: the identity provider, backups, payment systems. A mobile defense fits threat hunting and deception: let the attacker reach a monitored area and then evict decisively. Retrograde fits business continuity: deliberately shutting down a service or a site to protect the rest is a delay or withdrawal, and like its military counterpart it needs prior approval and a plan for how to return.

## 4. Apply the five protection principles

ADP 3-37 names five protection principles: comprehensive, integrated, layered, redundant, and enduring (ADP 3-37, 1-24).

- Comprehensive: identify unprotected capabilities, areas, or information, and "clearly delineate where the commander has accepted risk"; start from data on threats and hazards (ADP 3-37, 1-25–1-26).
- Integrated: vertically, horizontally, and with partners, in both the operations and the targeting processes (ADP 3-37, 1-28–1-29).
- Layered: protection arrayed so that layers differ in time, space, or effect (ADP 3-37, 1-31–1-32).
- Redundant: backups that replace the primary without a gap, verified by assessment and limited by available assets (ADP 3-37, 1-33–1-34).
- Enduring: protection that lasts over time and anticipates transitions (ADP 3-37, 1-35–1-36).

Doctrine also cautions that the level of a threat is not the same as its impact; a low-level threat can be catastrophic (ADP 3-37, 1-15).

Application (by analogy): "Defense in depth" in security often means only stacking tools. Check all five: Is there a written list of what is unprotected and who accepted that? Do the layers fail differently, or do they all depend on the same agent or the same identity provider? Has the backup control been tested, not just bought? Will the protection survive staff turnover and a long incident? And do not rate a phishing-capable criminal as "low" just because the group is small.

## 5. Defend mission threads, not points

FM 3-12 describes mission thread defense as "a change from traditional point defenses in cyberspace that failed to account for mission, network, and data interdependencies" (FM 3-12, 2-18). A mission thread includes the systems, people, data, timing, and interfaces that complete a mission (FM 3-12, 2-18). Systems analysis identifies the mission-relevant terrain in cyberspace: the devices, links, operating systems, services, applications, ports, protocols, hardware, and software a mission depends on, some of it outside the organization's control (FM 3-12, 1-163). The steps are define, describe, assess, and refine (FM 3-12, 1-161). A node may be critical in one domain and most vulnerable in another, for example a communications site that matters for cyberspace but is easiest to attack physically (FM 3-12, 1-165).

Application (by analogy): Pick a business process, such as "ship orders" or "pay suppliers", and map every system, account, supplier, and person it depends on. That map is your mission-relevant terrain. Protect the thread as a whole. Look especially for dependencies outside your control, such as a SaaS provider or a managed service provider, and for nodes that are protected in cyberspace but exposed physically or contractually.

## 6. Hunt on the assumption that the attacker is already inside

Defensive cyber forces hunt on the assumption that threats "may already be present in friendly networks and may have the initiative"; a hunt can be like reconnaissance, counter-reconnaissance, or a movement to contact (FM 3-12, 2-19). A movement to contact aims to make initial contact with a small element while keeping enough strength to develop the situation (ADP 3-90, 3-14). Doctrine also lists making initial contact with sensors, unmanned systems, or the smallest element possible as an imperative (ADP 3-0, 3-22).

Defense, in FM 3-12's words, involves "building or changing the terrain, consolidating information, and restricting routes" (FM 3-12, 2-9).

Application (by analogy): Frame each hunt by its purpose: reconnaissance (learn the terrain), counter-reconnaissance (find the attacker's scouting), or movement to contact (find and fix an intruder). Make first contact with telemetry and small, reversible actions, not with a full-scale response that tips off the attacker before you understand them.

## 7. Know where active defense ends

FM 3-12 divides defensive cyberspace operations into internal defensive measures, which happen inside the defended portion of cyberspace (FM 3-12, 2-11), and response actions, which happen outside it "without the permission of the owner of the affected system" (FM 3-12, 2-15). Response actions use the same actions as offensive operations but for defensive purposes, and they are carried out by cyber mission forces under USCYBERCOM authorities and rules of engagement (FM 3-12, 2-15). The network owner hardens its own portion; actions that affect others are coordinated higher up (FM 3-12, 2-16).

In Japan, the active cyber defense laws enacted in May 2025 put access and neutralization measures against servers used in attacks into force from 1 October 2026, carried out by the police and the Self-Defense Forces under defined conditions. Operators of critical infrastructure gained duties such as incident reporting; private companies did not gain any power to act on other parties' systems. (Laws: 令和七年法律第四十二号・第四十三号; check the current text before relying on this.)

Writers on active defense often split it into annoyance (raising the attacker's cost), attribution, and attack (hacking back). Doctrine and law place the third outside what a private defender may do.

Application (by analogy): A company may do everything inside its own environment: deception, honeytokens, tarpits, rapid credential invalidation, decoy data that identifies the thief when opened inside your network, and attribution from what reaches you. It may share what it learns with partners and authorities. It should not access, alter, or disable systems it does not own, even ones used to attack it. When a response would need that, the right move is to hand over evidence to the authorities who hold the power, through the cooperation channels the law sets up.

## 8. Show readiness to discourage the attack

Musashi describes "holding down the shadow": when the opponent's intention to strike shows, make your readiness to stop it visible, and the opponent changes his mind (Go Rin no Sho, Fire: 影をおさふる事). Doctrine describes countering aggression in a crisis as changing the adversary's risk calculus by immediately raising its costs (ADP 3-0, 1-23).

ADP 3-13 adds a caution: revealing information for deterrence also gives the threat intelligence, so the decision to reveal or conceal is a constant trade-off (ADP 3-13, 2-67).

Application (by analogy): Visible signs of a hard target, such as fast patching of edge devices, phishing-resistant authentication, and a known record of reporting attackers to the police, can push opportunistic groups elsewhere. Decide what to show and what to hide: publishing your detection logic helps attackers more than it deters them.

## Output

When you use this skill, return:

1. What must be held (area defense), where to let the attacker in to strike (mobile defense), and what may be given up for time (retrograde), with who approves the last
2. A check against the seven characteristics of the defense
3. A check against the five protection principles, including the list of accepted risks
4. One or more mission threads mapped to their dependencies
5. The purpose of each planned hunt
6. The line between internal measures and anything that would need authorities
7. What to reveal and what to conceal

Mark doctrinal and classical statements with their source, and mark each application as "Application (by analogy)".

## Related skills

- initiative-and-tempo: to regain the initiative from the defense
- adversary-campaign-analysis: to know what the attacker is trying to do
- mission-command: to let defenders act fast within intent
- campaign-design: to fit defensive operations into a campaign

## Source

- Headquarters, Department of the Army. ADP 3-0 *Operations* (21 March 2025); ADP 3-13 *Information* (27 November 2023); ADP 3-37 *Protection* (6 April 2026); ADP 3-90 *Offense and Defense* (31 July 2019); FM 3-12 *Cyberspace and Electromagnetic Warfare Operations* (17 September 2025). Approved for public release; distribution is unlimited.
- 重要電子計算機に対する不正な行為による被害の防止に関する法律（令和七年法律第四十二号）及び同法の施行に伴う関係法律の整備等に関する法律（令和七年法律第四十三号）. For an overview, see NIDS Commentary No. 394 (National Institute for Defense Studies, 29 August 2025).
- Sun Tzu, *The Art of War*, translated by Lionel Giles (1910). Public domain.
- 宮本武蔵『五輪書』. Public domain. Checked against 国民思想叢書 必要篇 (1931), National Diet Library Digital Collections.
- The applications to cybersecurity and business are this repository's own analogies, not statements of the sources.
