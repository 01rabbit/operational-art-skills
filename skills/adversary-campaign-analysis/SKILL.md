---
name: adversary-campaign-analysis
description: Use when reading an attacker's or competitor's campaign as a whole, such as CTI on a threat actor, threat modeling, planning an authorized red team or adversary emulation, or analyzing a competitor's strategy, using the threat methods, defeat mechanisms, center-of-gravity and systems analysis, and intelligence doctrine of current US joint and Army doctrine, the Handbook of Military Sciences, Sun Tzu, and Go Rin no Sho.
---

# Reading the adversary's campaign

Doctrine expects commanders and staffs to understand how threats organize, equip, train, employ, and control their forces, and to keep reassessing them as they adapt (ADP 3-0, 1-39). This skill uses doctrine's own vocabulary for threat methods and for how forces defeat each other to read an attacker's campaign, or a competitor's. It treats offensive concepts as tools for understanding. It does not describe how to intrude into anyone's systems.

Doctrine and classics are stated as they are; applications are marked "Application (by analogy)".

## When to use it

- Writing CTI on a threat actor that goes beyond indicators and techniques
- Threat modeling a business or a mission thread
- Planning an authorized red team or adversary emulation, and deciding what the emulated adversary is trying to achieve
- Analyzing a competitor's moves in business
- Deciding how far AI tools can carry an analysis and where an analyst must judge

## 1. Ask what the opponent is trying to do, not only how

Sun Tzu ranks the forms of generalship: best is to balk the enemy's plans, next to prevent the junction of his forces, next to attack his army, and worst to besiege walled cities (Sunzi III.3). Supreme excellence is breaking resistance without fighting (Sunzi III.2). Doctrine observes that peer threats prefer to achieve their goals without directly engaging US forces, exploit sensitivity to world opinion and casualties, and believe they can endure more and pursue long-term goals better (FM 3-0, 2-37). In conflict they seek to inflict damage quickly and delay a response until their goals are achieved (FM 3-0, 2-38).

Analysts categorize what they know about each threat entity by intent, capability, access, resources, and expertise (ADP 2-0, 1-11). An enemy is a party against which the use of force is authorized; an adversary is potentially hostile, and adversaries pursue competing interests and "are often called competitors" (ADP 2-0, 1-21).

Application (by analogy): Many attackers also prefer not to fight. A ransomware group wants payment, not a technical contest; an espionage group wants to stay unseen. Start with the opponent's objective, then fill in the five elements of the profile. Ask which of your plans and alliances they would most like to break, which is where Sun Tzu says the best strategists aim. A competitor is read the same way: what market position they want, and how they would get it without a price war.

## 2. Classify the opponent's methods

FM 3-0 lists five broad methods peer threats use, often in combination, in conflict and below its threshold: information warfare, systems warfare, preclusion, isolation, and sanctuary (FM 3-0, 2-39).

| Method | Doctrine (short) | Questions for CTI or business (by analogy) |
|---|---|---|
| Information warfare | Orchestrated use of information activities, including cyberspace operations, deception, perception management, legal warfare, and proxies; seen by threats as low-cost and low-risk; obscures activity to prevent detection or attribution; can destroy network-based capabilities, not only disrupt them (FM 3-0, 2-40–2-44) | Is the intrusion part of an influence or pressure campaign? Are proxies or criminal fronts involved? |
| Systems warfare | Identify and isolate or destroy critical subsystems or components to degrade the whole; threats locate critical components and determine patterns of interaction and dependencies among them; peer threats believe a weaker force can defeat a stronger one if it dictates the terms, so they need not match system for system (FM 3-0, 2-45–2-46) | Which of our dependencies (identity, supplier access, a shared library) would the opponent target to bring down the whole? |
| Preclusion | Act in advance to prevent the friendly force from shaping the environment or massing power; antiaccess, and area denial, which is usually meant to limit freedom of action inside an area rather than keep forces out (FM 3-0, 2-48–2-49) | Does the attacker try to disable our response first, such as security tools, backups, or logging, so that we can no longer act freely in our own network? |
| Isolation | Contain a force so it cannot accomplish its mission, including attacking bonds with allies, limiting communications, deceiving the public, and economic coercion (FM 3-0, 2-50) | Does the campaign try to cut us off from partners, customers, or the press, or turn them against us? |
| Sanctuary | Position forces beyond friendly reach through political, legal, and physical boundaries; usually protects only selected elements for a limited time (FM 3-0, 2-52–2-53) | Where is the attacker out of reach: jurisdictions, hosting providers, anonymity services? Which part of their operation is not protected? |

Doctrine notes that peer threats typically have fewer policy and legal restrictions than US forces on how they employ information warfare, giving them an initial advantage (FM 3-0, 2-42), and that threat cyberspace operations are often less encumbered by treaty, law, and policy, which may give them an initial advantage (FM 3-12, 1-86, 1-73).

## 3. Assume persistent presence and a race in time

Army forces must account for constant contact in cyberspace and the electromagnetic spectrum; adversaries try to establish persistent access and wait to create an effect at a time and place of their choosing, in some cases holding covert access for years or decades (FM 3-12, 1-33). When planning deployments, commanders and staffs must assume friendly forces are always under observation and contact (FM 3-12, 1-37). Threats will likely hold the advantage of initiative and timing, and a threat exploiting a previously unknown vulnerability has an asymmetric advantage until a patch or mitigation is deployed (FM 3-12, 1-73). Setting the conditions can be very time consuming, but execution is fast and exceeds the reaction time of most tactical units (FM 3-12, 1-74). State agents probe to find weakness, gain a foothold, and maneuver to a position of advantage; "The weakest link is the entry point" (FM 3-12, 1-94).

Application (by analogy): In threat modeling, write the assumption that a capable opponent may already be inside, and turn it into hunting hypotheses. The slow preparation phase is the defender's best window; once execution starts, it will outrun your meetings, so decide responses in advance (see initiative-and-tempo). Competitors also prepare slowly (hiring, patents, partnerships) and launch fast.

## 4. Read their actions through the defeat mechanisms

Doctrine names four defeat mechanisms: destroy, dislocate, isolate, and disintegrate (ADP 3-0, 4-38). Destroy removes a capability's function (ADP 3-0, 4-39). Dislocate gains a positional advantage that makes the enemy's dispositions less valuable, perhaps irrelevant (ADP 3-0, 4-40). Isolate separates a force from its support (ADP 3-0, 4-41). Disintegrate disrupts command and control and the cohesion of operations (ADP 3-0, 4-42). Combining them creates multiple dilemmas (ADP 3-0, 4-38), and their effects can be described in the physical, information, and human dimensions (ADP 3-0, 4-43).

Application (by analogy): Use the four as a lens on an attacker's campaign. Wiping systems is destruction. Going around your perimeter through a supplier is dislocation: your controls become irrelevant without being defeated. Encrypting backups and cutting communication channels is isolation. Taking over email or collaboration tools during an incident so that the response team cannot coordinate is disintegration. Then ask which of the four your defense is weakest against. Many organizations are ready for destruction and unready for dislocation.

## 5. Break their center of gravity into capabilities, requirements, and vulnerabilities

JP 5-0 analyzes a center of gravity through critical capabilities (the primary abilities essential to the mission), critical requirements (the conditions, resources, and means those capabilities need), and critical vulnerabilities (the aspects of the requirements that are vulnerable to attack) (JP 5-0, IV-25). Critical factors analysis applies explicitly to threat networks such as insurgent, terrorist, and criminal organizations, whose centers of gravity are often hard to target directly (JP 5-0, IV-24). Planners compare a vulnerability's criticality with its accessibility, redundancy, resiliency, and impact on other military and national objectives, and balance those factors against friendly capabilities to affect it (JP 5-0, IV-25). The result is tested: defeating a valid center of gravity should cause the opponent to change its course of action or prevent it from achieving its strategic objectives; if neither occurs in analysis or wargaming, the center of gravity was misidentified and the analysis must be reexamined (JP 5-0, IV-25). Centers of gravity and critical vulnerabilities may change during a campaign, so the conclusions need continuous evaluation (JP 5-0, IV-26). Joint doctrine warns against mirror imaging: a decision that is rational from the threat's perspective may look irrational from ours (JP 5-0, IV-24).

Doctrine also requires commanders to identify and protect their own center of gravity, not only consider the threat's (JP 5-0, IV-22). Protecting it means deciding how, when, where, and why friendly forces are or might become vulnerable, and at times, especially at the strategic level, may mean prioritizing support to other entities such as diplomats or law enforcement even when that increases risk to military operations (JP 5-0, IV-26). Among strategic indirect methods against a center of gravity, JP 5-0 lists depriving the opponent of allies, undermining public support to weaken its will, and breaking the cohesion of its coalitions (JP 5-0, IV-33).

Application (by analogy): Write the attacker's critical capabilities, requirements, and vulnerabilities as a table, and rank the vulnerabilities by how much you or your partners can reach them. Then turn the table around. The indirect methods doctrine lists for the joint force are, by analogy, open to an adversary as well: one that cannot beat your defenses directly may go after your partners, your customers' trust, or your management's will to keep paying for security. Protecting that may depend on legal, communications, and law enforcement liaison as much as on the security team.

## 6. Analyze the system they work through, and yours

FM 3-12 presents systems analysis for protection planning of friendly systems and for targeting of threat systems; something secure in one domain may be vulnerable through interactions and dependencies in another (FM 3-12, 1-155). It is iterative and assesses both friendly and threat capabilities (FM 3-12, 1-157). It applies when a function is to be affected or protected, the system depends on cyberspace or the electromagnetic spectrum, and direct methods do not exist or may impose excessive cost on an attacker (FM 3-12, 1-160). The steps are define, describe, assess, and refine (FM 3-12, 1-161). Describing a system captures actors, information flows, timing, and dependencies on external and shared resources (FM 3-12, 1-164). Weighted ranking by criticality, accessibility, recuperability, vulnerability, effect, and recognizability can be applied to friendly and hostile systems (FM 3-12, 1-165). Systems contain systems, so the focus comes from mission analysis and the commander's priorities (FM 3-12, 1-167). Outputs may include effects chains and short-, medium-, and long-term approaches (FM 3-12, 1-168).

Application (by analogy): The third condition explains attacker behavior: when the direct route is costly, expect them to come through a dependency. Run the analysis on your own mission thread for protection (see defense-in-depth), and on the adversary's operation as CTI shows it, for example a ransomware operation's access brokers, leak site, negotiation channel, and payment path. The nodes you or your partners can lawfully reach (your payment decision, reporting, sharing) are your options; acting on the attacker's infrastructure is for authorized government bodies. A competitor's value chain (suppliers, channels, key staff) can be mapped the same way.

## 7. Look for the opponent's advantages in three dimensions

A relative advantage is a location or condition, in any domain, that gives an opportunity to progress toward an objective; doctrine divides them into physical, information, and human advantages (ADP 3-0, 3-8–3-11). Convergence is an outcome created by the concerted employment of capabilities against combinations of decisive points in any domain (ADP 3-0, 3-15); it leaves the enemy "with more problems than options" (ADP 3-0, 3-17). Categories of decisive points include functions, key terrain or formations, key events, and intangible factors such as morale, will to fight, cohesion, and trust (ADP 3-0, 3-16).

Application (by analogy): An attacker's physical advantage may be a foothold in your network; an information advantage, knowing your organization chart better than your new employees; a human advantage, a patient operator against a tired night shift. Map these for the opponent and for yourself. A campaign that hits identity, backups, and communications at the same time is an attempt to achieve convergence against you: more problems than you can handle.

## 8. Take the attacker's view (敵になる), including how they judge their own campaign

Musashi tells the reader to "become the enemy": put yourself in the opponent's place and think (Go Rin no Sho, Fire: 敵になると云ふ事). His example is a thief barricaded in a house: from outside he looks formidable, but from inside, the whole world is his enemy and he has nowhere to go. Doctrine assigns red teams to explain how others, including the enemy, see the problem and to challenge assumptions (ADP 5-0, 1-70).

Dynamic interaction with adaptable adversaries can complicate assessment (JP 5-0, J-6). During assessment the red team analyzes the situation from the threat's perspective; the most important measure of success may be how the threat assesses its own situation, and even when objective measures show the enemy defeated, it may not believe it is beaten. Where the red team's view of the threat's mindset differs significantly, it is presented as a supplement to the assessment (JP 5-0, J-7).

Application (by analogy): Write a page from the attacker's position: what they know, what they fear, what they cannot afford. A criminal group inside your network also worries about detection, its affiliates, and getting paid; those worries are pressure points. After an eviction, ask whether the attacker thinks it lost: a group that still holds stolen data or a second access path may see itself as winning. A competitor that lost one deal may count the year a success. For how red teams are run, see operational-design-and-reframing.

## 9. Get foreknowledge from people and sources, and fight for it

Sun Tzu says foreknowledge cannot come from spirits, from experience alone, or from deductive calculation; knowledge of the enemy's dispositions must be obtained from other men (Sunzi XIII.5–6), and grudging the expense of it is "the height of inhumanity" (Sunzi XIII.2). Doctrine calls for "fighting for intelligence": proactive, deliberate action to obtain information, in which intelligence drives operations and operations generate intelligence (ADP 2-0, 2-6–2-8). Detailed knowledge of threats has to be built during competition, before conflict (ADP 2-0, 2-10). Collaboration is the central principle of analysis across intelligence organizations (ADP 2-0, 1-29).

Effective intelligence is accurate (drawn from multiple sources, with alternative assessments presented when possible), timely, usable, complete, precise, and reliable, with any doubts about reliability stated up front (ADP 2-0, 3-4); it should also be relevant, predictive of both the most dangerous and the most likely course of action, and tailored (ADP 2-0, 3-5).

Application (by analogy): Invest in human sources of threat knowledge: information sharing groups, peers in your sector, vendors' threat teams, law enforcement contacts. Build them before you need them. In every CTI product, state the most likely and the most dangerous course of action separately, and put your confidence and its reasons first.

## 10. Run CTI as an intelligence process

The intelligence process runs plan and direct, collect, process and exploit, analyze and produce, disseminate and integrate, and evaluate and provide feedback; the steps overlap and recur (ADP 2-0, 4-4). Warning intelligence includes the threat's use of new capabilities or first use of significant existing capabilities, tactics, or courses of action, and estimative intelligence forecasts alternative futures in relative order of probability (ADP 2-0, 3-3). Producing and integrating intelligence is an art, not an exact science, with some uncertainty always present (ADP 2-0, 3-2), and products should, as much as possible, adhere to IC analytic standards such as ICD 203 (ADP 2-0, 3-6). Multidiscipline intelligence takes longer but is more reliable and less susceptible to deception than single-source intelligence (ADP 2-0, 5-12). AI/ML will carry more of processing, but critical thinking and contextual understanding fundamentally require human judgment (ADP 2-0, 1-5). Intelligence support to protection aims to understand how the threat sees and understands friendly forces (ADP 2-0, Table 5-2).

Application (by analogy): Split the CTI product line into warning, current, and estimative work, let an AI tool summarize and sort but not decide intent or attribution, and check your own exposure as the attacker or competitor would see it. See references/intelligence-support.md for the process, products, standards, the human-judgment boundary, and oversight.

## 11. Read indicators, and remember the opponent reads yours

Sun Tzu lists signs: an enemy that keeps quiet near you relies on a strong position; an enemy that tries to provoke battle from a distance wants you to advance; an easy approach may be bait (Sunzi IX.18–20). He also catalogs deception, beginning with "All warfare is based on deception" (Sunzi I.18–24). Musashi teaches to read the opponent's state, its rise and decline and the mood of its people (Go Rin no Sho, Fire: けいきを知ると云ふ事).

Doctrine warns that cyberspace lets threats hide their identity and location and pose as friendly actors (FM 3-12, 1-79), that defenders who discover and stop an attack might not be able to attribute it (FM 3-12, 1-82), and that there is no quick way to identify the source, which complicates understanding intent (FM 3-12, 1-87). An insider is someone who has, or once had, authorized access and acts wittingly or unwittingly (FM 3-12, 1-135); vendors, contractors, and mission partners can pose this risk, and insider activity is generally the hardest to identify (FM 3-12, 1-136).

For information itself, analysis looks at content, purpose, and source: misinformation is unintentional, disinformation is deliberate and malicious, and information for effect is factual information released at a chosen time and place to damage credibility (ADP 3-13, 1-34–1-36). What first appears as misinformation may be the result of disinformation (ADP 3-13, 1-35), and timely documentation and release of statements may mitigate information for effect (ADP 3-13, 1-36).

Application (by analogy): Treat indicators as evidence with an author. A sudden noisy attack may be a diversion; an easy-looking exposed system in an attacker's infrastructure may be a honeypot run by someone else. Keep attribution claims proportional to the evidence. After a breach, sort the rumors: an honest mistake, a planted story, or true facts released at the worst moment by an extortionist or a competitor each need a different answer, and the last is best met by documenting and publishing your own facts early.

## 12. Use what the Handbook says about cyber operations

Brantly and Smeets describe three types of military cyber operations: defensive, espionage, and offensive (Ch. 6). They note that code can be reused and that even precise attacks leave forensic traces, so exploiting a vulnerability has costs beyond its first use (Ch. 6). They call cyber operations transitory: their potential to cause harm depends strongly on timing (Ch. 6). Kitzen describes irregular warfare as favoring an indirect approach aimed at legitimacy and will rather than military defeat (Ch. 9).

Application (by analogy): An attacker's capability decays once it is seen and shared. That is why disclosure and sharing with partners raise the attacker's costs. Many criminal campaigns behave like irregular warfare: they aim at the victim's will to resist, through pressure on customers, regulators, and the press, more than at technical defeat.

## 13. Scope of this skill

This skill is for understanding opponents and for authorized testing of your own environment. Offensive and collection concepts are used at the level of purpose, method, effect, and oversight. It does not cover exploitation techniques or actions against systems you do not own. In doctrine, intelligence operations adhere to the regulations that implement oversight, and commanders consult legal advisers about unclear areas (ADP 2-0, 2-15).

Application (by analogy): CTI, OSINT, and competitive intelligence follow law, privacy rules, contracts, and company policy; ask counsel before collecting in a gray area. Response actions outside your own networks belong to authorized government bodies (in the US, USCYBERCOM when directed; in Japan, the police and the SDF under the 2025 active cyber defense laws), and a private defender's limits come from law. For the legal line on active defense, see defense-in-depth.

## Output

When you use this skill, return:

1. The opponent's objective, how they prefer to avoid a fight, and a profile by intent, capability, access, resources, and expertise
2. The threat methods in play (section 2) and what persistent presence implies (section 3)
3. Their defeat mechanisms against you and the one you are least ready for
4. Their center of gravity broken into critical capabilities, requirements, and vulnerabilities, with the validity test, and the indirect routes they might take against yours
5. A systems view of their operation and of your mission thread, with the nodes you can lawfully reach
6. Relative advantages on both sides in three dimensions
7. A short attacker's-eye view with their pressure points, and how they would judge their own campaign
8. Most likely and most dangerous courses of action, with confidence, sources, and the product type (warning, current, estimative)
9. Indicators to watch, with alternative explanations, including the information category of any public claims

Mark doctrinal and classical statements with their source, and mark each application as "Application (by analogy)".

## Related skills

- defense-in-depth: to turn the analysis into a defensive design, including mission thread defense
- initiative-and-tempo: to act on the analysis in time
- operational-design-and-reframing: for red team conduct and for reframing when the opponent changes
- planning-and-decision: to carry the adversary's courses of action into assumptions, your own courses of action, decision support, and assessment plans
- military-sciences-lens (military-sciences-skills): for the Handbook's further lenses on intelligence and attribution

## Source

- Joint Chiefs of Staff. JP 5-0 *Joint Planning* (1 December 2020). Cited by page.
- Headquarters, Department of the Army. ADP 2-0 *Intelligence* (1 October 2026); ADP 3-0 *Operations* (21 March 2025); ADP 3-13 *Information* (27 November 2023); ADP 5-0 *The Operations Process* (31 July 2019); FM 3-0 *Operations* (21 March 2025); FM 3-12 *Cyberspace and Electromagnetic Warfare Operations* (17 September 2025). Approved for public release; distribution is unlimited.
- Sookermany, A. M. (ed.) *Handbook of Military Sciences*. Springer, 2026. https://doi.org/10.1007/978-3-030-27279-1 (CC BY 4.0). Chapters 6 and 9.
- Sun Tzu, *The Art of War*, translated by Lionel Giles (1910). Public domain.
- 宮本武蔵『五輪書』. Public domain. Checked against 国民思想叢書 必要篇 (1931), National Diet Library Digital Collections.
- The applications to cybersecurity and business are this repository's own analogies, not statements of the sources.
