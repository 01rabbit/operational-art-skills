---
name: initiative-and-tempo
description: Use when deciding how to gain and keep the initiative and how fast to move, such as setting the tempo of incident response, choosing when to act on incomplete information, exploiting a detection success, handling transitions between phases, or responding to a competitor's move, using current US joint and Army doctrine, Sun Tzu, and Miyamoto Musashi's Go Rin no Sho.
---

# Initiative and tempo

Doctrine defines operational initiative as "the setting of tempo and terms of action throughout an operation" (ADP 3-0, 3-12), and tempo as "the relative speed and rhythm of military operations over time with respect to the enemy" (ADP 3-0, 4-17). The two words "relative" and "rhythm" matter: tempo is measured against the opponent, and it is not only speed.

This skill collects what current Army doctrine says about seizing and keeping the initiative, building momentum, exploiting success, and managing transitions, and sets it beside Sun Tzu and Musashi, who wrote about the same problems. Doctrine and the classics are stated as they are; carrying them over to cyber defense or business is marked "Application (by analogy)".

## When to use it

- Deciding the tempo of an incident response: when to contain, when to watch, when to evict
- Deciding whether to act now with partial information or wait for more
- Exploiting a detection or a takedown before the attacker adapts
- Planning a transition between phases, such as moving from response to recovery
- Responding to a competitor's move in business

## 1. Understand initiative as forcing the other side to react

Seizing the initiative results from forcing an enemy reaction; each reaction reduces the enemy's options and friendly uncertainty while raising the enemy's (ADP 5-0, 4-6). Retaining it means continuous pressure and changing combinations at a tempo the enemy cannot counter (ADP 5-0, 4-7). Exploiting it pressures enemy commanders to abandon their preferred options and make mistakes (ADP 3-0, 3-12).

Sun Tzu says the clever combatant imposes his will on the enemy and does not allow the enemy's will to be imposed on him (Sunzi VI.2). Musashi writes that in a contest it is bad to be led around by the other person and to follow behind; you want to move the opponent freely (Go Rin no Sho, Fire: 枕をおさふる事).

Application (by analogy): In incident response, the attacker holds the initiative while you are reacting to each new alert. You take it back when your actions force the attacker to react: credentials they relied on stop working, a staging server disappears, the path they used is closed in an order they did not expect. Plan response actions as a sequence that removes options, not as isolated fixes.

## 2. Know the three kinds of initiative (三つの先)

Musashi distinguishes three ways of taking the initiative and says every fight begins with one of them (Go Rin no Sho, Fire: 三つの先と云ふ事):

- 懸の先: attacking first yourself
- 待の先: taking the initiative when the opponent attacks you, for example appearing weak, then striking hard when the opponent slackens
- 體々の先: taking the initiative when both sides attack at once

Doctrine reaches the same conclusion for defense. A defending force "does not wait passively to be attacked" (ADP 3-90, 4-4), and the defense exists to create conditions for regaining the initiative (ADP 3-90, 4-2). Taking the initiative requires the offense, "even in the defense" (ADP 3-90, 3-1).

Application (by analogy): A defender cannot usually strike first (懸の先) against criminal groups, and should not try outside the law (see defense-in-depth). 待の先 is the defender's natural form: let the attacker commit to a path you have prepared, such as a decoy account or a monitored segment, and act decisively when they show themselves. In business, 待の先 is letting a competitor commit to a direction before you respond with a prepared move.

## 3. Stop the opponent's move at its start (枕をおさえる)

Musashi's "holding down the pillow" means not letting the opponent raise his head: see the opponent's intention early and stop the strike at the first syllable, so that what follows never happens (Go Rin no Sho, Fire: 枕をおさふる事). Doctrine describes defensive disruption in similar terms: deceive or destroy enemy reconnaissance, separate echelons, and desynchronize the enemy's preparations (ADP 3-90, 4-6).

Application (by analogy): Most intrusions follow a sequence: reconnaissance, initial access, privilege escalation, lateral movement, action on objectives. The cheapest place to stop it is early. Put effort into what the attacker needs first: exposed services, valid credentials, phishing paths. A defense that only detects the final encryption step is holding the pillow too late.

## 4. Act to clarify, and do not mistake risk for gambling

Doctrine is blunt: "When the immediate situation is unclear, commanders clarify it by action, not by sitting and gathering information" (ADP 5-0, 4-8). Waiting may increase uncertainty by giving the enemy time (ADP 5-0, 4-8). Mission command calls for the willingness to act on imperfect information (ADP 6-0, 2-12). Joint doctrine adds that the volume of data can overwhelm planning, that a good timely decision with incomplete information may be better than waiting for everything, and that operational art helps a commander see the point of diminishing returns in collection and analysis (JP 5-0, IV-1).

Doctrine also separates this from recklessness. Reasonably estimating and intentionally accepting risk is not gambling; gambling is staking an entire action on a single improbable event (ADP 5-0, 4-10). Commanders ask three questions: am I minimizing friendly losses, am I risking the success of the operation, am I minimizing civilian casualties and collateral damage (ADP 5-0, 4-10). Rapid tempo "should not degenerate into haste" (ADP 5-0, 4-14).

Application (by analogy): In an incident, waiting for full forensic certainty before containing a clearly compromised host gives the attacker time. Act to develop the situation, for example by isolating one host and watching how the attacker responds. But do not stake the whole response on one unverified assumption, such as "the attacker has only this one account". Replace the three questions with: am I protecting the business, am I risking the eviction, am I avoiding collateral damage to customers and partners?

## 5. Vary the rhythm (拍子)

Musashi devotes much of the Earth scroll to rhythm. Know the matching rhythm and the differing rhythm, know the rhythm of large and small, slow and fast, and above all the counter rhythm (背く拍子); without it, he says, strategy is not sure (Go Rin no Sho, Earth: 兵法の拍子の事). Doctrine lets commanders slow the tempo against a coherent enemy and speed it up as the enemy loses cohesion (ADP 5-0, 4-15).

Sun Tzu warns against repeating the tactics that won before (Sunzi VI.28). Musashi says the same: doing something once is fine, twice may happen, but do not do it a third time (Go Rin no Sho, Fire: 山海の心と云ふ事).

Application (by analogy): Attackers learn the defender's rhythm: when patching happens, when the SOC is thin, how fast accounts are disabled after an alert. Vary what can be varied, such as the timing of credential rotations, the response pattern to certain alerts, and red team schedules. Do not reuse the same deception asset or the same playbook response so often that it becomes a signature.

## 6. Exploit success before the window closes

Doctrine says only successes that achieve the end state count, and that a success should trigger a fast assessment: does it create opportunities, suggest other lines of effort, change the intent, call for a sequel, or allow faster phasing (ADP 5-0, 4-16)? The window created by convergence is temporary because enemies adapt (ADP 3-0, 3-18). Sustainment often determines how deeply success can be exploited (ADP 5-0, 4-17).

Application (by analogy): When a hunt finds an attacker's tool or infrastructure, the value decays quickly. Decide in advance who can act on it and how: block related infrastructure, sweep for the same tool, share indicators with partners. If your team has no capacity left after containment, you cannot exploit the success; plan reserve capacity for it.

## 7. Treat transitions as dangerous moments

Agility "is about transitions" (ADP 3-0, 3-14), and transitions among operations "are difficult and may create unexpected opportunities for friendly or enemy forces" (ADP 3-90, 1-31). Doctrine lists anticipating, planning, and executing transitions as an imperative (ADP 3-0, 3-22). Musashi uses the image of crossing a strait: know where the crossing is, read the weather and the ship, and get across (Go Rin no Sho, Fire: 渡を越すと云ふ事).

Application (by analogy): Moving from containment to recovery, handing an incident from the night shift to the day shift, switching from one EDR vendor to another, migrating identity providers: these are moments when controls are weakest and attention is elsewhere. Plan each transition explicitly: who owns it, what is protected during it, and what tells you it is complete.

## 8. Keep a reserve, and remake it when you use it

Commanders size the reserve by uncertainty: "more uncertainty requires a larger reserve", and "Commanders who commit their reserve form a new one" (ADP 3-0, 3-40). Doctrine also notes that reasonable risk-taking includes accepting risk in supporting efforts to weight the main effort (ADP 3-0, 3-39). When a force must pause to regenerate, the main drawback is the risk of forfeiting the initiative, so joint doctrine plans as few pauses as possible and alternates them among components to keep pressure on the opponent (JP 5-0, IV-39).

Application (by analogy): A SOC that commits every analyst to the current incident has no reserve for the second one. Keep named people, retainer hours with an incident response firm, or a pre-approved budget as a reserve. When it is committed, decide at once what becomes the new reserve. In a long incident, rest the team in rotation rather than all at once, so that someone is always pressing the attacker.

## 9. Do not press a desperate opponent without thought

Sun Tzu advises leaving an outlet when surrounding an army and not pressing a desperate foe too hard (Sunzi VII.36). Musashi, by contrast, warns that if you leave a lingering mind when the opponent has not collapsed from the bottom, the opponent will recover (Go Rin no Sho, Fire: 底をぬく事). The two are not in conflict: decide deliberately whether you are trying to remove the opponent completely or to make them leave.

Application (by analogy): An attacker who realizes eviction is imminent may destroy data or deploy ransomware early. Plan the eviction so that it happens all at once across the known footholds, and prepare for a destructive reaction. Partial, piecemeal eviction warns the attacker without removing them.

## Output

When you use this skill, return:

1. Who holds the initiative now, and what would shift it
2. Which kind of initiative (懸・待・體々) fits the situation
3. The earliest point at which the opponent's sequence can be stopped
4. The decisions to take now on incomplete information, with the risks accepted and what would count as gambling
5. A plan for exploiting success and the capacity reserved for it
6. The coming transitions and how each is protected
7. The reserve and how it will be rebuilt after use

Mark each statement from doctrine or the classics with its source, and mark each application as "Application (by analogy)".

## Related skills

- defense-in-depth: for the structure that lets you take the defender's initiative
- mission-command: so that people at the front line can act at the needed tempo
- campaign-design: to see how a phase fits the whole campaign
- adversary-campaign-analysis: to read the opponent's rhythm

## Source

- Joint Chiefs of Staff. JP 5-0 *Joint Planning* (1 December 2020). Cited by page.
- Headquarters, Department of the Army. ADP 3-0 *Operations* (21 March 2025); ADP 3-90 *Offense and Defense* (31 July 2019); ADP 5-0 *The Operations Process* (31 July 2019); ADP 6-0 *Command and Control* (7 July 2026). Approved for public release; distribution is unlimited.
- Sun Tzu, *The Art of War*, translated by Lionel Giles (1910). Public domain.
- 宮本武蔵『五輪書』. Public domain. Checked against 国民思想叢書 必要篇 (1931), National Diet Library Digital Collections.
- The applications to cybersecurity and business are this repository's own analogies, not statements of the sources.
