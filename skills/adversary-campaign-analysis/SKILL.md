---
name: adversary-campaign-analysis
description: Use when reading an attacker's or competitor's campaign as a whole, such as CTI on a threat actor, threat modeling, planning an authorized red team or adversary emulation, or analyzing a competitor's strategy, using the threat methods, defeat mechanisms, and center-of-gravity analysis of current US joint and Army doctrine, the Handbook of Military Sciences, Sun Tzu, and Go Rin no Sho.
---

# Reading the adversary's campaign

Doctrine expects commanders and staffs to understand how threats organize, equip, train, employ, and control their forces, and to keep reassessing them as they adapt (ADP 3-0, 1-39). This skill uses doctrine's own vocabulary for threat methods and for how forces defeat each other to read an attacker's campaign, or a competitor's. It treats offensive concepts as tools for understanding. It does not describe how to intrude into anyone's systems.

Doctrine and classics are stated as they are; applications are marked "Application (by analogy)".

## When to use it

- Writing CTI on a threat actor that goes beyond indicators and techniques
- Threat modeling a business or a mission thread
- Planning an authorized red team or adversary emulation, and deciding what the emulated adversary is trying to achieve
- Analyzing a competitor's moves in business

## 1. Ask what the opponent is trying to do, not only how

Sun Tzu ranks the forms of generalship: best is to balk the enemy's plans, next to prevent the junction of his forces, next to attack his army, and worst to besiege walled cities (Sunzi III.3). Supreme excellence is breaking resistance without fighting (Sunzi III.2). Doctrine observes that peer threats prefer to achieve their goals without directly engaging US forces (FM 3-0, 2-37).

Application (by analogy): Many attackers also prefer not to fight. A ransomware group wants payment, not a technical contest; an espionage group wants to stay unseen. Start the analysis with the opponent's objective and their preferred way of avoiding a fight. Then ask which of your plans and alliances they would most like to break, which is where Sun Tzu says the best strategists aim.

## 2. Classify the opponent's methods

FM 3-0 lists five broad methods peer threats use, often in combination: information warfare, systems warfare, preclusion, isolation, and sanctuary (FM 3-0, 2-39).

| Method | Doctrine (short) | Questions for CTI or business (by analogy) |
|---|---|---|
| Information warfare | Orchestrated use of information activities, including cyberspace operations, deception, perception management, legal warfare, and proxies; seen by threats as low-cost and low-risk; aims to avoid attribution (FM 3-0, 2-40–2-43) | Is the intrusion part of an influence or pressure campaign? Are proxies or criminal fronts involved? |
| Systems warfare | Identify and isolate or destroy critical subsystems or components to degrade the whole; a weaker force can beat a stronger one if it dictates the terms; no need to match system for system (FM 3-0, 2-45–2-46) | Which of our dependencies (identity, supplier access, a shared library) would the opponent target to bring down the whole? |
| Preclusion | Act in advance to prevent the friendly force from shaping the environment or massing power; antiaccess and area denial (FM 3-0, 2-48–2-49) | Does the attacker try to disable our response first, such as security tools, backups, or logging? |
| Isolation | Contain a force so it cannot accomplish its mission, including attacking bonds with allies, limiting communications, deceiving the public, and economic coercion (FM 3-0, 2-50) | Does the campaign try to cut us off from partners, customers, or the press, or turn them against us? |
| Sanctuary | Position forces beyond friendly reach through political, legal, and physical boundaries; usually protects only selected elements for a limited time (FM 3-0, 2-52–2-53) | Where is the attacker out of reach: jurisdictions, hosting providers, anonymity services? Which part of their operation is not protected? |

Doctrine notes that threats often operate under fewer legal and policy limits, which gives them an initial advantage (FM 3-0, 2-42; FM 3-12, 1-86).

## 3. Read their actions through the defeat mechanisms

Doctrine names four defeat mechanisms: destroy, dislocate, isolate, and disintegrate (ADP 3-0, 4-38). Destroy removes a capability's function (ADP 3-0, 4-39). Dislocate gains a positional advantage that makes the enemy's dispositions less valuable, perhaps irrelevant (ADP 3-0, 4-40). Isolate separates a force from its support (ADP 3-0, 4-41). Disintegrate disrupts command and control and the cohesion of operations (ADP 3-0, 4-42). Combining them creates multiple dilemmas (ADP 3-0, 4-38), and their effects can be described in the physical, information, and human dimensions (ADP 3-0, 4-43).

Application (by analogy): Use the four as a lens on an attacker's campaign. Wiping systems is destruction. Going around your perimeter through a supplier is dislocation: your controls become irrelevant without being defeated. Encrypting backups and cutting communication channels is isolation. Taking over email or collaboration tools during an incident so that the response team cannot coordinate is disintegration. Then ask which of the four your defense is weakest against. Many organizations are ready for destruction and unready for dislocation.

## 4. Break their center of gravity into capabilities, requirements, and vulnerabilities

JP 5-0 analyzes a center of gravity through critical capabilities (the primary abilities essential to the mission), critical requirements (the conditions, resources, and means those capabilities need), and critical vulnerabilities (the aspects of the requirements that are open to attack) (JP 5-0, IV-25). The analysis applies explicitly to threat networks such as insurgent, terrorist, and criminal organizations, whose centers of gravity are often hard to target directly (JP 5-0, IV-24). Vulnerabilities are weighed by criticality against accessibility, redundancy, and resiliency (JP 5-0, IV-25), and the result is tested: if defeating the center of gravity would not change the threat's course of action, the analysis was wrong (JP 5-0, IV-25). Joint doctrine warns against mirror imaging: a decision that is rational from the threat's perspective may look irrational from ours (JP 5-0, IV-24).

The same framework runs in reverse. At the strategic level, indirect ways to defeat a center of gravity include depriving the opponent of allies, weakening its will by undermining public support, and breaking the cohesion of its coalitions (JP 5-0, IV-33).

Application (by analogy): Write the attacker's critical capabilities, requirements, and vulnerabilities as a table, and rank the vulnerabilities by how much you or your partners can reach them. Then turn the table around: an attacker that cannot beat your defenses directly may go after your partners, your customers' trust, or your management's will to keep paying for security. That is an indirect approach against your center of gravity.

## 5. Look for the opponent's advantages in three dimensions

A relative advantage is a location or condition, in any domain, that gives an opportunity to progress toward an objective; doctrine divides them into physical, information, and human advantages (ADP 3-0, 3-8–3-11). Convergence attacks combinations of decisive points to leave the enemy "with more problems than options" (ADP 3-0, 3-15, 3-17). Decisive points include functions, key terrain, key events, and intangible factors such as morale and trust (ADP 3-0, 3-16).

Application (by analogy): An attacker's physical advantage may be a foothold in your network; an information advantage, knowing your organization chart better than your new employees; a human advantage, a patient operator against a tired night shift. Map these for the opponent and for yourself. A campaign that hits identity, backups, and communications at the same time is convergence aimed at giving you more problems than you can handle.

## 6. Take the attacker's view (敵になる)

Musashi tells the reader to "become the enemy": put yourself in the opponent's place and think (Go Rin no Sho, Fire: 敵になると云ふ事). His example is a thief barricaded in a house: from outside he looks formidable, but from inside, the whole world is his enemy and he has nowhere to go. Doctrine assigns red teams to explain how others, including the enemy, see the problem and to challenge assumptions (ADP 5-0, 1-70).

Application (by analogy): Write a page from the attacker's position: what they know, what they fear, what they cannot afford. A criminal group inside your network is also worried about detection, about its affiliates, and about getting paid. Those worries are pressure points. In red team planning, start from this page rather than from a list of techniques.

## 7. Get foreknowledge from people and sources, and fight for it

Sun Tzu says foreknowledge cannot come from spirits, from experience alone, or from deductive calculation; knowledge of the enemy's dispositions must be obtained from other men (Sunzi XIII.5–6), and grudging the expense of it is "the height of inhumanity" (Sunzi XIII.2). Doctrine calls for "fighting for intelligence": proactive, deliberate action to obtain information, in which intelligence drives operations and operations generate intelligence (ADP 2-0, 2-6–2-8). Detailed knowledge of threats has to be built during competition, before conflict (ADP 2-0, 2-10).

Effective intelligence is accurate (drawn from multiple sources, with alternative assessments presented when possible), timely, usable, complete, precise, and reliable, with any doubts about reliability stated up front (ADP 2-0, 3-4); it should also be relevant, predictive of both the most dangerous and the most likely course of action, and tailored (ADP 2-0, 3-5).

Application (by analogy): Invest in human sources of threat knowledge: information sharing groups, peers in your sector, vendors' threat teams, law enforcement contacts. Build them before you need them. In every CTI product, state the most likely and the most dangerous course of action separately, and put your confidence and its reasons first.

## 8. Read indicators, and remember the opponent reads yours

Sun Tzu lists signs: an enemy that keeps quiet near you relies on a strong position; an enemy that tries to provoke battle from a distance wants you to advance; an easy approach may be bait (Sunzi IX.18–20). He also catalogs deception, beginning with "All warfare is based on deception" (Sunzi I.18–24). Musashi teaches to read the opponent's state, its rise and decline and the mood of its people (Go Rin no Sho, Fire: けいきを知ると云ふ事).

Doctrine warns that cyberspace lets threats hide their identity and location and pose as friendly actors (FM 3-12, 1-79), that attribution may be impossible even after an attack is stopped (FM 3-12, 1-82), and that insiders, including vendors and contractors, are among the hardest threats to see (FM 3-12, 1-136).

Application (by analogy): Treat indicators as evidence with an author. A sudden noisy attack may be a diversion; an easy-looking exposed system in an attacker's infrastructure may be a honeypot run by someone else. Keep attribution claims proportional to the evidence.

## 9. Use what the Handbook says about cyber operations

Brantly and Smeets describe three types of military cyber operations: defensive, espionage, and offensive (Ch. 6). They note that code can be reused and that even precise attacks leave forensic traces, so exploiting a vulnerability has costs beyond its first use (Ch. 6). They call cyber operations transitory: their potential to cause harm depends strongly on timing (Ch. 6). Kitzen describes irregular warfare as favoring an indirect approach aimed at legitimacy and will rather than military defeat (Ch. 9).

Application (by analogy): An attacker's capability decays once it is seen and shared. That is why disclosure and sharing with partners raise the attacker's costs. Many criminal campaigns behave like irregular warfare: they aim at the victim's will to resist, through pressure on customers, regulators, and the press, more than at technical defeat.

## 10. Scope of this skill

This skill is for understanding opponents and for authorized testing of your own environment. Offensive concepts are used at the level of purpose, method, and effect. It does not cover exploitation techniques or actions against systems you do not own. For the legal line on active defense, see defense-in-depth.

## Output

When you use this skill, return:

1. The opponent's objective and how they prefer to avoid a fight
2. The threat methods in play (section 2)
3. Their defeat mechanisms against you and the one you are least ready for
4. Their center of gravity broken into critical capabilities, requirements, and vulnerabilities, and the indirect routes they might take against yours
5. Relative advantages on both sides in three dimensions
6. A short attacker's-eye view with their pressure points
7. Most likely and most dangerous courses of action, with confidence and sources
8. Indicators to watch, with alternative explanations

Mark doctrinal and classical statements with their source, and mark each application as "Application (by analogy)".

## Related skills

- defense-in-depth: to turn the analysis into a defensive design
- initiative-and-tempo: to act on the analysis in time
- military-sciences-lens (military-sciences-skills): for the Handbook's further lenses on intelligence and attribution

## Source

- Joint Chiefs of Staff. JP 5-0 *Joint Planning* (1 December 2020). Cited by page.
- Headquarters, Department of the Army. ADP 2-0 *Intelligence* (1 October 2026); ADP 3-0 *Operations* (21 March 2025); ADP 5-0 *The Operations Process* (31 July 2019); FM 3-0 *Operations* (21 March 2025); FM 3-12 *Cyberspace and Electromagnetic Warfare Operations* (17 September 2025). Approved for public release; distribution is unlimited.
- Sookermany, A. M. (ed.) *Handbook of Military Sciences*. Springer, 2026. https://doi.org/10.1007/978-3-030-27279-1 (CC BY 4.0). Chapters 6 and 9.
- Sun Tzu, *The Art of War*, translated by Lionel Giles (1910). Public domain.
- 宮本武蔵『五輪書』. Public domain. Checked against 国民思想叢書 必要篇 (1931), National Diet Library Digital Collections.
- The applications to cybersecurity and business are this repository's own analogies, not statements of the sources.
