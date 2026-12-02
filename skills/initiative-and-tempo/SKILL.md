---
name: initiative-and-tempo
description: Use when deciding how to gain and keep the initiative and how fast to move, such as setting the tempo of incident response, choosing when to act on incomplete information, accepting risk without gambling, exploiting a detection success or a successful product launch, judging when to move from defense to counteroffensive, handling transitions between phases, sizing a reserve, or responding to a competitor's move, using current US joint and Army doctrine, Sun Tzu, and Miyamoto Musashi's Go Rin no Sho.
---

# Initiative and tempo

Doctrine defines operational initiative as "the setting of tempo and terms of action throughout an operation" (ADP 3-0, 3-12), and tempo as "the relative speed and rhythm of military operations over time with respect to the enemy" (ADP 3-0, 4-17). The words relative and rhythm matter: tempo is measured against the opponent, and it is not only speed. FM 3-0 says the same plainly: "It is not absolute speed that matters, but speed relative to the threat" (FM 3-0, 3-78).

This skill collects what current Army doctrine says about seizing and keeping the initiative, accepting risk, building momentum, exploiting success, and managing transitions, and sets it beside Sun Tzu and Musashi, who wrote about the same problems. Doctrine and the classics are stated as they are; carrying them over to security operations or business is marked "Application (by analogy)".

## When to use it

- Deciding the tempo of an incident response: when to contain, when to watch, when to evict
- Deciding whether to act now with partial information or wait for more, and what would count as a gamble
- Exploiting a detection, a takedown, a product launch or a sales win before the window closes
- Judging when to move from holding ground to a counteroffensive, against an attacker or a competitor
- Planning a transition between phases, such as moving from response to recovery or from beta to general availability
- Sizing the surge capacity kept back for the unexpected

## 1. Understand initiative as forcing the other side to react

Seizing the initiative results from forcing an enemy reaction; each reaction reduces the enemy's options and friendly uncertainty while raising the enemy's (ADP 5-0, 4-6). Seizing it pressures enemy commanders into abandoning their preferred options and making costly mistakes (ADP 5-0, 4-5). Retaining it means unrelenting pressure and continuously changing combinations at a tempo the enemy cannot effectively counter (ADP 5-0, 4-7). Exploiting it pressures enemy commanders to abandon their preferred options, react to friendly actions, and make mistakes (ADP 3-0, 3-12).

Sun Tzu says the clever combatant imposes his will on the enemy and does not allow the enemy's will to be imposed on him (Sunzi VI.2). Musashi writes that in a contest it is bad to be led around by the other person and to follow behind; you want to move the opponent freely (Go Rin no Sho, Fire: 枕をおさふる事).

Application (by analogy): In incident response, the attacker holds the initiative while you are reacting to each new alert. You take it back when your actions force the attacker to react: credentials they relied on stop working, a foothold they staged in your environment disappears, the path they used is closed in an order they did not expect. Plan response actions as a sequence that removes options, not as isolated fixes. In business, a company that answers each competitor announcement with its own announcement is reacting; one that sets the release calendar, pricing moves and category language that others must answer holds the initiative.

## 2. Know the three kinds of initiative (三つの先)

Musashi distinguishes three ways of taking the initiative and says every fight begins with one of them (Go Rin no Sho, Fire: 三つの先と云ふ事):

- 懸の先: attacking first yourself
- 待の先: taking the initiative when the opponent attacks you, for example appearing weak, then striking hard when the opponent slackens
- 體々の先: taking the initiative when both sides attack at once

Doctrine reaches the same conclusion for defense. A defending force "does not wait passively to be attacked" (ADP 3-90, 4-4), and the purpose of the defense is to create conditions for the offense that lets the force regain the initiative (ADP 3-90, 4-2). Taking the initiative requires the offense, "even in the defense" (ADP 3-90, 3-1).

Application (by analogy): A defender cannot usually strike first (懸の先) against criminal groups, and must not try outside the law; action outside one's own networks belongs to authorized government bodies (see defense-in-depth). 待の先 is the defender's natural form: let the attacker commit to a path you have prepared, such as a decoy account or a monitored segment, and act decisively when they show themselves. In business, 懸の先 is open to you: a launch that defines the category. 待の先 is letting a competitor commit to a direction before you answer with a prepared move.

## 3. Stop the opponent's move at its start (枕をおさえる)

Musashi's "holding down the pillow" means not letting the opponent raise his head: see the opponent's intention early and stop the strike at the first syllable, so that what follows never happens (Go Rin no Sho, Fire: 枕をおさふる事). Doctrine describes defensive disruption in similar terms: deceive or destroy enemy reconnaissance, separate echelons, and desynchronize the enemy's preparations (ADP 3-90, 4-6).

Application (by analogy): Most intrusions follow a sequence: reconnaissance, initial access, privilege escalation, lateral movement, action on objectives. The cheapest place to stop it is early. Put effort into what the attacker needs first: exposed services, valid credentials, phishing paths. A defense that only detects the final encryption step is holding the pillow too late. In sales, the equivalent is reaching the buyer while requirements are still being written, not at the final price comparison.

## 4. Act to clarify, but make the action meaningful

Doctrine is blunt: "When the immediate situation is unclear, commanders clarify it by action, not by sitting and gathering information" (ADP 5-0, 4-8). Waiting may increase uncertainty by giving the enemy time to seize the initiative (ADP 5-0, 4-8), and waiting for perfect friendly advantages increases risk to maintaining the operational initiative (ADP 3-0, 3-12). ADP 6-0 treats the ability to decide without perfect information, and the willingness to act on imperfect information, as critical to decision making; striking the balance between acting now with imperfect information and acting later with better information is essential to the art of command (ADP 6-0, 2-12). Commanders avoid undue caution, and waiting for perfect intelligence and synchronization may increase risk or close a window of opportunity (ADP 6-0, 1-86). Joint doctrine adds that the volume of data can overwhelm planning, that a good timely decision with incomplete information may present a better solution than waiting for everything, and that operational art helps a commander see the point of diminishing returns in collection and analysis (JP 5-0, IV-1).

Speed alone is not the aim. The ability to generate a higher tempo does not mean acting when the situation calls for waiting: "The aim is meaningful—not merely rapid—action," and a decision to act is meaningful only if it creates an advantage relative to the threat (FM 3-0, 3-79). A small advantage exploited repeatedly can contribute decisively (FM 3-0, 3-79).

Application (by analogy): In an incident, waiting for full forensic certainty before containing a clearly compromised host gives the attacker time. Act to develop the situation, for example by isolating one host and watching how the attacker responds. But ask what each action gains: resetting one password while the attacker holds a dozen sessions is fast and changes nothing. In business, shipping a feature in two weeks to match a competitor is rapid; it is meaningful only if it moves customers. Decide in advance what level of information is "enough" for each decision (see planning-and-decision).

## 5. Accept risk deliberately, and do not mistake it for gambling

Recognizing and acting on opportunity means taking risks, and reasonably estimating and intentionally accepting risk is not gambling (ADP 5-0, 4-10). Doctrine defines gambling in two ways. ADP 5-0 calls it imprudently staking the success of an entire action on a single, improbable event (ADP 5-0, 4-10). ADP 5-0 elsewhere, and ADP 6-0, call it risking the force without a reasonable level of information about the outcome (ADP 5-0, 2-83; ADP 6-0, 1-87). The first is a bet on an unlikely event; the second is acting blind. Check a decision against both. Commanders assess risk with three questions: whether they are minimizing the risk of friendly losses, whether they are risking the success of the operation, and whether they are minimizing the risk of civilian casualties and collateral damage (ADP 5-0, 4-10). Rapid tempo "should not degenerate into haste" (ADP 5-0, 4-14).

FM 3-0 treats risk as a source of opportunity. Commanders accept risk on their own terms to create opportunities (FM 3-0, 3-123). Accepting risk in one domain may create opportunities in others, and against a comparable enemy the greatest opportunity may come from the course of action with the most risk (FM 3-0, 3-124). Commanders avoid undue caution or committing resources to guard against every perceived threat (FM 3-0, 3-125). They also determine how to impose risk on the enemy: seen from the enemy's perspective, they raise the enemy's perceived costs and reduce its perceived benefits, using what the enemy itself regards as detrimental (FM 3-0, 3-126).

Application (by analogy): Do not stake the whole response on one unverified assumption, such as "the attacker has only this one account" (the first kind of gamble), and do not evict before you have scoped the footholds (the second). Read the three questions as: am I minimizing the risk of harm to the business, am I risking the eviction, am I minimizing the risk of collateral damage to customers and partners? Imposing risk on the attacker stays inside your own environment and the law: fast credential revocation, deception assets and visible detection raise the cost the attacker perceives in your network. In business, launching into a new segment with a thin team in the old one is accepted risk; betting the year on one large customer signing is a gamble.

## 6. Hold the initiative in understanding and deciding

An information advantage is "a condition when a force holds the initiative in terms of situational understanding, decision making, and relevant actor behavior" (ADP 3-13, 2-9). Such advantages are often temporary, and the threat is seeking the same (ADP 3-13, 2-10). Enabling and protecting information raise the effectiveness of the friendly decision cycle, influence and attack lower the threat's, and informing can do both (ADP 3-13, 2-51). An information advantage that is not sought or defended is potentially ceded to the threat (ADP 3-13, 2-62).

Application (by analogy): A defender's information advantage is knowing its own estate better than the attacker does: asset inventory, identity relationships, logging that the attacker cannot see or switch off, and an out-of-band channel for the response team. Attacking the threat's information is not a private defender's tool; the defender's levers are enabling, protecting and informing. Informing customers, regulators and staff promptly and accurately keeps the defender from reacting to someone else's account of the breach. In business, the company that learns from its own sales data and customer conversations faster than competitors decides faster; an announcement that sets the terms of a market change forces others to answer.

## 7. Vary the rhythm (拍子)

Musashi devotes much of the Earth scroll to rhythm. Know the matching rhythm and the differing rhythm, know the rhythm of large and small, slow and fast, and above all the counter rhythm (背く拍子); without it, he says, strategy is not sure (Go Rin no Sho, Earth: 兵法の拍子の事). Doctrine lets commanders slow the tempo to deliver synchronized attacks against a coherent and disciplined enemy, and increase it as the enemy loses cohesion (ADP 5-0, 4-15).

Sun Tzu warns against repeating the tactics that won before (Sunzi VI.28). Musashi says the same: doing something once is fine, twice may happen, but do not do it a third time (Go Rin no Sho, Fire: 山海の心と云ふ事).

Application (by analogy): Attackers learn the defender's rhythm: when patching happens, when the SOC is thin, how fast accounts are disabled after an alert. Vary what can be varied, such as the timing of credential rotations, the response pattern to certain alerts, and red team schedules. Against a capable, organized intruder, slow down enough to evict everywhere at once; against a disorganized one, move fast. In business, a fixed quarterly launch cadence lets competitors time their answers; vary the rhythm when predictability helps them more than it helps your customers.

## 8. Exploit success before the window closes

Doctrine says only successes that achieve the end state count, and that a success should trigger a rapid assessment: does it create opportunities, suggest other lines of operations or lines of effort, change the intent, call for a sequel, or allow faster phasing (ADP 5-0, 4-16)? The window of opportunity is temporary because enemies adapt (ADP 3-0, 3-18). Sustainment often determines how deeply success can be exploited (ADP 5-0, 4-17).

Application (by analogy): When a hunt finds an attacker's tool or infrastructure, the value decays quickly. Decide in advance who can act on it and how: block related infrastructure at your own boundary, sweep for the same tool, share indicators with partners and authorities. If your team has no capacity left after containment, you cannot exploit the success; plan reserve capacity for it. In business, a launch that outsells its forecast is exploited only if supply, onboarding and support can keep up; the sales campaign should have a plan for success, not just for the target.

## 9. Know when to move from defense to counteroffensive

A defending commander looks for a window to shift to the offense by anticipating when the enemy will reach its culminating point or need a pause; the enemy will try to hide that it is overextended (ADP 3-90, 4-120). Indicators include the enemy shifting to the defense, heavy losses, piecemeal commitment, its reserves appearing among attacking forces, signs it cannot sustain itself, a noticeable drop in its tempo, and local counterattacks meeting unexpected success (ADP 3-90, 4-120). Commanders should not wait too long: as the enemy nears its culminating point it is dispersed and weakened, and any defensive preparations it makes will be hasty (ADP 3-90, 4-123). The generally preferred method uses forces not previously committed, which are more likely to be rested, at strength, and able to plan; using the current defenders is faster and more likely to surprise (ADP 3-90, 4-124–4-125). If units in contact join the attack, enough must stay in contact to fix the enemy (ADP 3-90, 4-126).

Application (by analogy): For incident response, this is the move from containment to eviction; for a business, the move from defending share to a counter-campaign. See references/defense-to-offense.md for indicators in both settings and the choice between fresh and current teams.

## 10. Treat transitions as dangerous moments

Agility "is about transitions" (ADP 3-0, 3-14), and transitions among operations "are difficult and may create unexpected opportunities for friendly or enemy forces" (ADP 3-90, 1-31). Commanders act on branches or sequels prepared in planning, and improvisation may be needed for the unforeseen (ADP 3-90, 1-31). Doctrine lists anticipating, planning, and executing transitions as an imperative (ADP 3-0, 3-22). Musashi uses the image of crossing a strait: know where the crossing is, read the weather and the ship, and get across (Go Rin no Sho, Fire: 渡を越すと云ふ事).

Application (by analogy): Moving from containment to recovery, handing an incident from the night shift to the day shift, switching EDR vendors, migrating identity providers: these are moments when controls are weakest and attention is elsewhere. In business, moving from beta to general availability, handing an account from sales to customer success, or a reorganization mid-campaign are the same. Plan each transition explicitly: who owns it, what is protected during it, which prepared branch applies if it goes wrong, and what tells you it is complete.

## 11. Keep a reserve, and remake it when you use it

Commanders resource supporting efforts with the minimum assets necessary, accepting risk to weight the main effort, and typically shift the main effort one or more times during execution (ADP 3-0, 3-38–3-39). They size the reserve by uncertainty: "more uncertainty requires a larger reserve", and "Commanders who commit their reserve form a new one" (ADP 3-0, 3-40). FM 3-0 notes that brigades and larger normally retain about a quarter of their force in reserve, though the share depends on the scheme of maneuver and the level of uncertainty (FM 3-0, 6-221). When a force must pause to regenerate, the main drawback is the risk of forfeiting the initiative, so joint doctrine plans as few pauses as possible and alternates them among components to keep pressure on the opponent (JP 5-0, IV-39).

Application (by analogy): A SOC that commits every analyst to the current incident has no reserve for the second one. Keep surge capacity as a reserve: named people, retainer hours with an incident response firm, or a pre-approved budget. The quarter is an Army planning norm for brigades, not a staffing ratio for a SOC; size by your own uncertainty. When the reserve is committed, decide at once what becomes the new one. In a long incident, rest the team in rotation so someone is always pressing the attacker. In business, hold back sales engineers, support staff or marketing budget to reinforce whichever campaign starts to break through.

## 12. Do not press a desperate opponent without thought

Sun Tzu advises leaving an outlet when surrounding an army and not pressing a desperate foe too hard (Sunzi VII.36). Musashi, by contrast, warns that if you leave a lingering mind when the opponent has not collapsed from the bottom, the opponent will recover (Go Rin no Sho, Fire: 底をぬく事). The two are not in conflict: decide deliberately whether you are trying to remove the opponent completely or to make them leave.

Application (by analogy): An attacker who realizes eviction is imminent may destroy data or deploy ransomware early. Plan the eviction so that it happens all at once across the known footholds, and prepare for a destructive reaction. Partial, piecemeal eviction warns the attacker without removing them. In business, a competitor pushed into a corner may start a price war that hurts the whole market; decide whether you want them out of the segment or simply off your key accounts.

## Output

When you use this skill, return:

1. Who holds the initiative now, and what would shift it
2. Which kind of initiative (懸・待・體々) fits the situation
3. The earliest point at which the opponent's sequence can be stopped
4. The decisions to take now on incomplete information, what each gains relative to the opponent, the risks accepted, and what would count as a gamble under either definition
5. The information advantage to gain or protect, and what to communicate first
6. A plan for exploiting success and the capacity reserved for it
7. The indicators that would signal the move from defense to counteroffensive
8. The coming transitions and how each is protected
9. The reserve and how it will be rebuilt after use

Mark each statement from doctrine or the classics with its source, and mark each application as "Application (by analogy)".

## Related skills

- defense-in-depth: for the structure that lets you take the defender's initiative, and the legal limits on action
- mission-command: so that people at the front line can act at the needed tempo
- planning-and-decision: for assumptions, risk decisions, decision points and execution decisions
- campaign-design: to see how a phase fits the whole campaign
- adversary-campaign-analysis: to read the opponent's rhythm

## Source

- Joint Chiefs of Staff. JP 5-0 *Joint Planning* (1 December 2020). Cited by page.
- Headquarters, Department of the Army. ADP 3-0 *Operations* (21 March 2025); ADP 3-13 *Information* (27 November 2023); ADP 3-90 *Offense and Defense* (31 July 2019); ADP 5-0 *The Operations Process* (31 July 2019); ADP 6-0 *Command and Control* (7 July 2026); FM 3-0 *Operations* (21 March 2025). Approved for public release; distribution is unlimited.
- Sun Tzu, *The Art of War*, translated by Lionel Giles (1910). Public domain.
- 宮本武蔵『五輪書』. Public domain. Checked against 国民思想叢書 必要篇 (1931), National Diet Library Digital Collections.
- The applications to cybersecurity and business are this repository's own analogies, not statements of the sources.
