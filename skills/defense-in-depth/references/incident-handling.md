# Graduated postures, watch-or-evict decisions, and incident handling

This file expands section 10 of SKILL.md. It draws on FM 3-12's emission control plan and its cyber incident response appendix. The appendix itself refers to NIST SP 800-61 for incident response courses of action (FM 3-12, A-29).

## Graduated postures

- An emission control plan provides progressively more restrictive conditions based on the tactical situation and threat, from normal operation with basic precautions to removing most emitters from operation (FM 3-12, 3-40). Units exercise the plan, including transitions between conditions, so that they can change quickly (FM 3-12, 3-40). Commanders should consider a middle condition as the baseline in the field and rehearse moving to the most restrictive ones (FM 3-12, 3-41).
- A complete plan requires integration with the scheme of maneuver, operating criteria for each type of emitter by condition, and triggers for transition (FM 3-12, 4-34). Elements within one unit may operate under different conditions (FM 3-12, 4-33).
- Staffs determine the minimum required capabilities for each phase (FM 3-12, 4-37), and detailed criteria inform the commander's risk decisions (FM 3-12, 4-38).
- Triggers are conditions- or event-based, can occur at any level, and should be rehearsed; significant enemy activity may justify an immediate jump to the most restrictive condition (FM 3-12, 4-39).

Application (by analogy): Define alert postures for the security team and the business together. For each level, list which remote access paths stay open, which services the business must keep running, how staff communicate if the main channels are suspect, and the trigger to move up or down. Allow one business unit or site to sit at a higher level than the rest. Rehearse the move to the top level, including the business decisions it forces.

## Watch or evict

- Adversaries may establish persistent access and wait to create an effect at the time and place of their choosing (FM 3-12, 1-33). Setting up a significant attack can take a long time, but execution is fast and can exceed the reaction time of most units (FM 3-12, 1-74).
- When approving targets, commanders may need to make an intelligence gain-loss decision, balancing the value of collection against the utility of eliminating the threat capability (FM 3-12, 3-54). Some targets require such a decision at a high level (FM 3-12, 4-116).

Application (by analogy): Leaving a discovered intruder in place to learn its scope is a gain-loss decision of the same shape: what you learn against what the attacker may do while you watch. Make it explicitly, at a named level, with a time limit and with triggers that end the watch at once (for example, signs of preparation for destructive action, data staging, or movement toward backups). Watching never extends to acting on systems you do not own.

## Types of incident action

Organizations combine technical actions, command actions, and legal and policy actions (FM 3-12, A-24). Technical actions contain or eradicate and restore systems (FM 3-12, A-25). Command actions direct resources and changes to operations and require leader intervention, notification, escalation, or approval (FM 3-12, A-26). Legal and policy actions cover liability, privacy, and nondisclosure and service level agreements (FM 3-12, A-27).

Application (by analogy): An incident plan that has only technical steps is missing two thirds of the work. Name who changes business operations, who notifies customers and regulators, and who reviews contracts with suppliers.

## Response sequence

- Courses of action cover responding to the incident, restoring the system, returning it to operation, and assessing residual risk (FM 3-12, A-29). They are analyzed and selected at the lowest echelon practicable, and people with key roles are notified and kept informed (FM 3-12, A-30).
- Implementation may involve users, vendors, Internet service providers, other organizations, and external law enforcement; international coordination may be needed if attacking hosts are in a foreign nation (FM 3-12, A-31).
- Containment consists of short-term actions to stop the attacker's access and limit damage; while the intruder has access, the system cannot be properly analyzed or restored (FM 3-12, A-32).
- Eradication eliminates the attacker's presence and every access method, including weaknesses in physical security and human error; otherwise the system can easily be compromised again (FM 3-12, A-33). It may need long-term policy or configuration changes (FM 3-12, A-34), and techniques include removing malware, fixing or mitigating vulnerabilities, and changing access controls (FM 3-12, A-35–A-38).
- Recovery restores integrity and returns systems to normal operation with measures against recurrence (FM 3-12, A-39). The integrity of all data and software on an affected system is suspect, and reinstalling from trusted media with current patches is the only way to be sure (FM 3-12, A-40). Containment blocks may need to be removed (FM 3-12, A-41), and passwords may need to change on all systems that trust the affected one (FM 3-12, A-42).
- Data from all incidents must be preserved; with approval, recovery may sometimes proceed without full technical analysis, after weighing the risk that the root cause remains (FM 3-12, A-43–A-44).
- An after action review identifies infrastructure, configuration, and policy problems and unclear roles and authorities (FM 3-12, A-45), and its data can show whether responses are solving problems over time (FM 3-12, A-46–A-47).

Application (by analogy): Contain fast, but do not declare recovery until eradication has removed every access path, including the accounts and trusts the attacker used. When a business owner wants the system back before analysis is finished, make that a recorded decision with the residual risk stated. When the attacker's infrastructure is abroad or belongs to someone else, the path runs through law enforcement and national authorities, not through your own actions.
