---
name: defense-in-depth
description: Use when designing or reviewing how an organization defends its networks and business, such as building a SOC's defensive concept, deciding what to protect first and where to accept risk, choosing between holding systems and buying time, protecting critical mission threads and supply chains, planning threat hunting and graduated alert postures, handing an incident over to another team, or deciding how far active defense may go under Japanese and US rules, using the defense and protection doctrine of the US Army, Sun Tzu, and Go Rin no Sho.
---

# Defense in depth

In Army doctrine the offense is more decisive and the defense "is usually stronger" (ADP 3-90, 4-1). The defense alone normally cannot decide the outcome; its purpose is to create conditions for the offense that let the force regain the initiative (ADP 3-90, 4-1–4-2). This skill uses that view, the protection doctrine of ADP 3-37, and the cyberspace defense concepts of FM 3-12 to design defenses for networks and for the business that depends on them. Doctrine and classics are stated as they are; applications are marked "Application (by analogy)".

## When to use it

- Writing or reviewing a SOC's or a company's defensive concept
- Deciding what to protect first, and writing down where risk is accepted
- Deciding which systems to hold at all costs and where to trade space for time
- Protecting a business process that depends on many systems, suppliers, and people
- Planning threat hunting, alert postures, and decisions to watch or evict an intruder
- Handing work over between shifts, teams, or an outside incident response firm
- Deciding how far "active defense" can go

## 1. Make yourself undefeatable first, and assume the attacker will come

Sun Tzu writes that skilled fighters first put themselves beyond the possibility of defeat, and that securing against defeat lies in our own hands while the chance to defeat the enemy is provided by the enemy (Sunzi IV.1–2). He also says to rely not on the enemy's not coming but on our own readiness, not on the chance of his not attacking but on having made our position unassailable (Sunzi VIII.11).

Doctrine describes the defender's built-in strength: occupying positions before the attack and improving them with the time available. The defender stops improving only when it retrogrades or begins to engage, and even in combat it uses lulls to improve positions and repair damage (ADP 3-90, 4-3).

Application (by analogy): The defender chooses the terrain. Use the time before an incident to shape your own network: reduce exposed services, separate administrative paths, make recovery independent. Keep improving between incidents and in the quiet hours of a long one.

## 2. Decide what to protect first, and say where risk is accepted

Protection requires understanding the threat, prioritizing critical capabilities, areas, and information and the dependencies between them, and being willing to accept more risk where things are exposed but less significant or less likely to be targeted (ADP 3-37, 1-3). There are seldom enough resources to protect every critical asset at the same level, so commanders decide on acceptable risk (ADP 3-37, 3-32). The key factors are criticality, vulnerability, and the probability of surveillance or attack (ADP 3-37, 3-48–3-49). Criticality is set by the impact of loss and includes whether a function can be substantially duplicated and how long that takes (ADP 3-37, 3-40). The vulnerability assessment looks at one's own force "through the eyes of an enemy targeting analyst" (ADP 3-37, 3-42). An irreplaceable asset may become the top priority, and not every priority will receive continuous protection (ADP 3-37, 3-51, 3-57). Harm comes from hostile actions, from nonhostile activities such as accidents, network compromises, and equipment malfunctions, and from environmental conditions (ADP 3-37, 1-10).

Application (by analogy): Rank systems and business processes by impact of loss, time to replace, exposure, and how often attackers go after that kind of asset. Treat outages, mistakes, and disasters as part of the same list. Then write the accepted-risk list: what is not protected, why, and who signed it. See references/protection-priorities.md.

## 3. Use the seven characteristics of the defense

Doctrine lists disruption, flexibility, maneuver, mass and concentration, operations in depth, preparation, and security as the characteristics commanders use to regain the initiative (ADP 3-90, 4-5).

| Characteristic | Doctrine (short) | Application (by analogy) |
|---|---|---|
| Disruption | Desynchronize the attacker's preparations: deceive or destroy reconnaissance, separate echelons, spoiling attacks, counterattacks (ADP 3-90, 4-6) | Break the attacker's sequence early: deny reconnaissance, use decoys, block the attacker's command-and-control traffic at your own egress, evict before staging completes |
| Flexibility | Plans that anticipate enemy action; shift the main effort (ADP 3-90, 4-7) | Playbooks with branches; be able to move analysts and tooling to where the attacker is |
| Maneuver | Seek positions of advantage even in defense (ADP 3-90, 4-8) | Change the terrain under the attacker: rotate credentials, re-segment, move critical services |
| Mass and concentration | Concentrate effects; may give up ground to gain time; concentration raises the risk of large losses, so hide it with deception and concealment (ADP 3-90, 4-9–4-10) | Concentrate monitoring and response on the decisive points and accept lighter coverage elsewhere, consciously; a single concentrated control point is also a single target |
| Operations in depth | Apply combat power simultaneously throughout the area, disrupting the enemy's long-range fires, sustainment, and C2 so it cannot keep its tempo; a security area and a main battle area (ADP 3-90, 4-12) | Act at the same time against the attacker's staging and persistence inside your own environment (footholds, stolen tokens, scheduled tasks) while defending the core |
| Preparation | Study terrain and enemy, prepare engagement areas, use obstacles to channel, place collection for early warning (ADP 3-90, 4-13) | Know your network better than the attacker; build choke points (bastion hosts, privileged access workstations) where detection is strongest |
| Security | Deny enemy reconnaissance, give early warning, use deception to misrepresent friendly positions (ADP 3-90, 4-14) | Limit what attackers can learn from outside; honeytokens; early warning on reconnaissance |

Sun Tzu's version: the skilled defender is one whose opponent does not know what to attack (Sunzi VI.8). He also warns that a force that tries to be strong everywhere is weak everywhere (Sunzi VI.17).

## 4. Choose the type of defense deliberately

Doctrine has three types (ADP 3-90, 4-15–4-20):

- Area defense focuses on terrain: deny the enemy access to designated terrain for a specific time, from mutually supporting prepared positions (ADP 3-90, 4-16).
- Mobile defense focuses on the enemy: let the enemy advance to where a striking force, holding the bulk of available combat power, can hit it decisively, supported by a fixing force (ADP 3-90, 4-17). It requires an area of considerable depth and is normally run by divisions and larger formations (ADP 3-90, 4-18).
- Retrograde focuses on friendly movement. A delay trades space for time; a withdrawal disengages to preserve the force or free it for a new mission; a retirement moves away while out of contact. The higher commander must approve it before it starts, firm control is a prerequisite, and it is always part of a larger scheme to regain the initiative (ADP 3-90, 4-19–4-20).

Application (by analogy): An area defense fits the systems you must keep under your control: the identity provider, backups, payment systems. A mobile defense fits threat hunting and deception, but only when there is depth (the attacker can be allowed to advance without reaching what must be held) and when most of the response capacity can be committed to the strike; a small team usually cannot do both. Retrograde fits business continuity: shutting a service to slow an attacker is a delay, pulling staff and systems back to protect them is a withdrawal, and moving operations to another site before contact is a retirement. Each needs prior approval, firm control, and a plan for how to return.

## 5. Apply the five protection principles, with layers that fail differently

ADP 3-37 names five protection principles: comprehensive, integrated, layered, redundant, and enduring (ADP 3-37, 1-24).

- Comprehensive: integrate all complementary and reinforcing protection tasks; base priorities, in most cases, on the degree to which threats and hazards can disrupt operations; identify what is unprotected and "clearly delineate where the commander has accepted risk"; start from data on threats and hazards (ADP 3-37, 1-25–1-26).
- Integrated: vertically, horizontally, and with partners, in both the operations and the targeting processes (ADP 3-37, 1-28–1-29).
- Layered: protection capabilities are deliberately arrayed, and layering gives strength and depth across time and space; the chapter 3 introduction adds that it varies across time, space, and effect (ADP 3-37, 1-31–1-32, 2-58).
- Redundant: backups that replace the primary without a gap; typically added where vulnerabilities or failures are identified or anticipated, verified by assessment, and limited by available assets (ADP 3-37, 1-33–1-34).
- Enduring: protection that lasts over time and anticipates transitions (ADP 3-37, 1-35–1-36).

Combined arms gives the reason layers must differ. Complementary capabilities cover the vulnerabilities of one system with a different one; reinforcing capabilities combine similar systems to amplify an effect (ADP 3-0, 3-4–3-6). Commanders keep adjusting combinations as the situation changes (ADP 3-0, 3-7).

Doctrine also cautions that the level of a threat is not the same as its impact; a low-level threat can be catastrophic (ADP 3-37, 1-15).

Application (by analogy): "Defense in depth" in security often means only stacking tools. Two layers from the same vendor, or two controls that both trust the same identity provider, reinforce each other but fail together; you also need complementary layers that fail differently (for example, network controls plus identity controls plus offline backups). Check all five principles: Is there a written accepted-risk list? Has the backup control been tested, not just bought? Will the protection survive staff turnover and a long incident? And do not rate a phishing-capable criminal as "low" just because the group is small.

## 6. Make detection reach someone who can respond

Physical security doctrine combines deterrence, detection, assessment, delay, and response (ADP 3-37, A-51). A detection measure senses an act, assesses whether the detection is valid, and communicates to a response force; "A detection system must provide all three of these capabilities to be effective" (ADP 3-37, A-51). Delay measures slow or prevent the aggressor's movement toward the asset, most measures depend on a response force, and systems must be designed so they do not interfere with it (ADP 3-37, A-51). Security systems should be scalable to the threat and layered in depth (ADP 3-37, A-50). Antiterrorism adds assess, detect, warn, defend, and recover (ADP 3-37, A-55). Adversaries observe patterns, which random measures help counter (ADP 3-37, A-52), and long quiet periods must not breed a false sense of security (ADP 3-37, A-40).

Application (by analogy): An alert that no one validates, or that never reaches someone with authority to act, is not detection. For each critical asset, trace the chain: what senses, who confirms, who is told, what slows the attacker until they act, and who recovers the business afterward. Vary the timing of checks and drills so that an attacker cannot learn your routine.

## 7. Assume you are observed, and reduce what you show

Leaders must assume they are under constant observation from one or more domains (FM 3-0, 3-60), and friendly forces are typically in continuous electromagnetic and influence contact, including through cyberspace (FM 3-0, 3-62). Adversaries reconnoiter friendly networks to find vulnerabilities (FM 3-0, 4-11), may in some cases keep covert access for years before acting (FM 3-12, 1-33). For state threats, the weakest link is the entry point (FM 3-12, 1-94). Concentrated, static forces are easy to find; dispersion and deception improve survivability, balanced against mission effectiveness (FM 3-0, 3-64). Command posts should be hard to detect, dispersed so one strike cannot destroy more than one node, and focused on minimum functions (FM 3-0, 3-65). As risk to the force rises, leaders tighten emission control, balancing risk to the force against risk to the mission (FM 3-0, 3-73).

Application (by analogy): Assume your external footprint, your staff's public profiles, and your suppliers are being studied. Reduce what you expose, keep the security team's own tooling and out-of-band channel off the main identity system, and avoid single nodes whose loss takes down monitoring, identity, and backups together. In the business, the same applies to a single site, a single supplier, or a single person who knows how to restore.

## 8. Defend mission threads, not points

FM 3-12 describes mission thread defense as "a change from traditional point defenses in cyberspace that failed to account for mission, network, and data interdependencies" (FM 3-12, 2-18). A mission thread includes the systems, people, data, timing, and interfaces that complete a mission (FM 3-12, 2-18). Systems analysis identifies the mission-relevant terrain in cyberspace: the devices, links, operating systems, services, applications, ports, protocols, hardware, and software a mission depends on, some of it outside the organization's control (FM 3-12, 1-163). The describe step records dependencies on external and shared resources and assumptions such as available power (FM 3-12, 1-164). The steps are define, describe, assess, and refine (FM 3-12, 1-161). A link or node may be critical in one domain and most vulnerable to physical or electromagnetic attack in another (FM 3-12, 1-165).

Doctrine tells commanders to anticipate that the supply chain will be under continuous observation and warns that adversaries can disrupt civil infrastructure such as power, transportation, and communications (ADP 3-37, 1-59), and it requires that contracts with outside carriers meet security requirements when custody of equipment is transferred (ADP 3-37, 2-39). Degraded conditions can come from insufficient resources as well as from threats, and continuity plans, primary-alternate-contingency-emergency communication plans, and disciplined initiative mitigate them (FM 3-12, 1-53–1-54).

Application (by analogy): Pick a business process, such as "ship orders" or "pay suppliers", and map every system, account, supplier, contract, and person it depends on. That map is your mission-relevant terrain. Protect the thread as a whole, including dependencies outside your control (SaaS, managed service providers, logistics partners, power), and nodes that are protected in cyberspace but exposed physically or contractually. Write the security requirements into contracts at the points where custody of data or goods changes hands.

## 9. Use security operations and hunting to buy warning and time

Security operations orient on the protected force, while reconnaissance orients on the enemy and terrain (ADP 3-90, 5-6). Screen, guard, and cover give increasing security, but more combat power in security means less for the main body (ADP 3-90, 5-7–5-8). The five security fundamentals start with early and accurate warning and reaction time and maneuver space (ADP 3-90, 5-10), and one reconnaissance fundamental is not to keep reconnaissance assets in reserve (ADP 3-90, 5-3).

Hunt is a tactical mission task in friendly controlled or contested cyberspace to identify and characterize threat presence, analogous to reconnaissance and security tasks (FM 3-12, 5-12). Hunts are conducted on the assumption that threats "may already be present in friendly networks and may have the initiative"; they may be analogous to reconnaissance, counterreconnaissance, or movement to contact (FM 3-12, 2-19). Hunts develop the situation, preserve options to seize the initiative, and answer the commander's critical information requirements (FM 3-12, 5-13). A movement to contact is used when the enemy situation is vague, makes initial contact with a small element while keeping strength to develop the situation, and on contact has five options: attack, defend, bypass, delay, or withdraw (ADP 3-90, 3-14). Making initial contact with sensors or the smallest element possible is an imperative (ADP 3-0, 3-22). Defense in cyberspace involves "building or changing the terrain, consolidating information, and restricting routes" (FM 3-12, 2-9).

Application (by analogy): Give each hunt a stated objective (learn the terrain, find the attacker's scouting, or establish contact and develop the situation), make first contact with telemetry and small, reversible actions, and decide in advance what you will do on contact. Do not leave threat intelligence and hunt staff idle "in reserve". See references/security-operations.md for the security and reconnaissance fundamentals and for handovers between shifts, teams, and outside firms.

## 10. Set graduated postures and decide deliberately whether to watch or evict

FM 3-12's emission control plan provides progressively more restrictive conditions, with operating criteria for each emitter, triggers for transition, and rehearsal of the transitions (FM 3-12, 3-40–3-41, 4-33–4-39). Staffs determine the minimum capabilities required for each phase (FM 3-12, 4-37). Setting up a significant cyberspace attack can take a long time, but execution can outrun most units' decision-making (FM 3-12, 1-74). When approving targets, commanders may face an intelligence gain-loss decision that balances the value of continued collection against the utility of removing the threat (FM 3-12, 3-54, 4-116).

Application (by analogy): Define four or five alert postures with the measures, the services that must stay up, and the triggers for each, and rehearse moving between them. Watching an intruder to learn its scope is a gain-loss decision: name who makes it, what is gained, and the trigger that ends the watch at once, because the attacker can act faster than you can decide. When you evict, remove every access method together. See references/incident-handling.md for incident actions and the response sequence.

## 11. Know where active defense ends

FM 3-12 divides defensive cyberspace operations into internal defensive measures inside the defended portion of cyberspace (FM 3-12, 2-11) and response actions outside it "without the permission of the owner of the affected system" (FM 3-12, 2-15). Response actions use the same actions as offensive operations for defensive purposes, may rise to the level of use of force, and are undertaken by cyber mission forces under USCYBERCOM authorities and rules of engagement (FM 3-12, 2-15, 5-113). USCYBERCOM conducts operations outside the DOD network "when directed" (FM 3-12, F-23), and the Cyber National Mission Force acts outside it only when authorized (FM 3-12, F-29). Decisions weigh whether hostilities exist or are imminent, the certainty of attribution, the damage done or expected, and national policy, and require a coordinated military order and interagency coordination (FM 3-12, 5-114). The network owner hardens its own portion and does not take actions that would affect networks outside its responsibility (FM 3-12, 2-16). FM 3-12 addresses Department of Defense authorities only; it says nothing about what private companies may do.

In Japan, the active cyber defense laws enacted in May 2025 put access and neutralization measures against servers used in attacks into force from 1 October 2026, carried out by the police and the Self-Defense Forces under defined conditions. Operators of critical infrastructure gained duties such as incident reporting; private companies did not gain any power to act on other parties' systems. (Laws: 令和七年法律第四十二号・第四十三号; check the current text before relying on this.)

Writers on active defense often split it into annoyance (raising the attacker's cost), attribution, and attack (hacking back). Military doctrine reserves response actions to national forces under specific orders; it is law, not doctrine, that puts the third outside what a private defender may do.

Application (by analogy): A company may do everything inside its own environment: deception, honeytokens, tarpits, rapid credential invalidation, blocking command-and-control at its own egress, decoy data that identifies the thief when opened inside your network, and attribution from what reaches you. It may share what it learns with partners and authorities. It should not access, alter, or disable systems it does not own, even ones used to attack it. When a response would need that, hand evidence to the authorities who hold the power, through the cooperation channels the law sets up.

## 12. Show readiness to discourage the attack, and decide what to conceal

Musashi describes "holding down the shadow": when the opponent's intention to strike shows, make your readiness to stop it visible, and the opponent changes his mind (Go Rin no Sho, Fire: 影をおさふる事). Doctrine describes countering aggression in a crisis as changing the adversary's risk calculus by immediately raising its costs (ADP 3-0, 1-23).

ADP 3-13 adds a caution: the decision to conceal or reveal is a constant push and pull, and revealing information for deterrence "can also provide valuable intelligence to a threat force" (ADP 3-13, 2-67).

Application (by analogy): Visible signs of a hard target, such as fast patching of edge devices, phishing-resistant authentication, and a known record of reporting attackers to the police, can push opportunistic groups elsewhere. Decide what to show and what to hide: publishing your detection logic helps attackers more than it deters them.

## Output

When you use this skill, return:

1. A prioritized list of what to protect (criticality, vulnerability, probability), and the accepted-risk list with who accepted each item
2. What must be held (area defense), where an attacker may be let in to be struck (mobile defense, only with depth and capacity), and what may be given up for time (retrograde), with who approves the last
3. A check against the seven characteristics of the defense and the five protection principles, noting which layers are complementary and which only reinforcing
4. For each critical asset, the detection-to-response chain and its weakest link
5. What the organization exposes to observation and the single nodes to remove
6. One or more mission threads mapped to their dependencies, including suppliers and contracts
7. The objective of each hunt, the alert postures with triggers, and who decides to watch or evict
8. The line between internal measures and anything that would need authorities, and what to reveal and what to conceal

Mark doctrinal and classical statements with their source, and mark each application as "Application (by analogy)".

## Related skills

- planning-and-decision: for risk decisions, triggers and decision support, running estimates, and assessment plans
- initiative-and-tempo: to regain the initiative from the defense
- adversary-campaign-analysis: to know what the attacker is trying to do
- mission-command: to let defenders act fast within intent
- campaign-design: to fit defensive operations into a campaign

## Source

- Headquarters, Department of the Army. ADP 3-0 *Operations* (21 March 2025); ADP 3-13 *Information* (27 November 2023); ADP 3-37 *Protection* (6 April 2026); ADP 3-90 *Offense and Defense* (31 July 2019); FM 3-0 *Operations* (21 March 2025); FM 3-12 *Cyberspace and Electromagnetic Warfare Operations* (17 September 2025). Approved for public release; distribution is unlimited.
- 重要電子計算機に対する不正な行為による被害の防止に関する法律（令和七年法律第四十二号）及び同法の施行に伴う関係法律の整備等に関する法律（令和七年法律第四十三号）. For an overview, see NIDS Commentary No. 394 (National Institute for Defense Studies, 29 August 2025).
- Sun Tzu, *The Art of War*, translated by Lionel Giles (1910). Public domain.
- 宮本武蔵『五輪書』. Public domain. Checked against 国民思想叢書 必要篇 (1931), National Diet Library Digital Collections.
- The applications to cybersecurity and business are this repository's own analogies, not statements of the sources.
