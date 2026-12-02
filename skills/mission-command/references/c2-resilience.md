# Protecting and sustaining your own command and control

This file expands sections 8–10 of SKILL.md. Doctrine is stated as written; applications are marked "Application (by analogy)". Everything here concerns your own systems and people. Actions against systems you do not own or are not authorized to test are out of scope; response outside your own networks belongs to authorized government bodies, and private defenders' limits come from law.

## What a C2 node must do

A C2 node is assessed on its ability to build and maintain situational understanding, plan, conduct data orchestration, analytics, and knowledge management, control operations, assess operations, coordinate with internal and external organizations, and run its own administration; any node can be configured for any function, but no single node can do all of them at once (ADP 6-0, 4-59). Data orchestration, analytics, and knowledge management turn raw data into the understanding a node needs (ADP 6-0, 4-62).

Application (by analogy): List the functions your incident response needs (detect and scope, decide, contain, preserve evidence, coordinate with legal and vendors, inform leadership) and note which tool, room, or team carries each today. Where one tool carries most of them, you have found the node an attacker will go after first.

## Survivability factors

The enemy conducts systematic counter-C2 operations rather than occasional strikes, so survivability considers size, positioning, dispersion, hardening, signature management, deception, mobility, and redundancy (ADP 6-0, 4-68).

| Factor | Doctrine | Application (by analogy) |
|---|---|---|
| Size | Large nodes ease coordination but are easier to detect and attack; nodes that are too small cannot sustain continuous, high-tempo work, so commanders decide where to accept risk (ADP 6-0, 4-69) | A single all-hands war room channel is convenient and easy to watch; a set of small workstream channels is harder to watch but needs a coordinator |
| Positioning | Commanders weigh positioning for effectiveness against the risk to the node (ADP 6-0, 4-70) | Run the response from a tenant, network, or device pool that is not the one under attack, even if it is less convenient |
| Dispersion | Separating nodes reduces vulnerability, and computing and communication technology lets dispersed nodes stay effective (ADP 6-0, 4-71) | Spread admin and response capability across regions or providers so one compromise does not remove all of it |
| Hardening | Nodes are hardened against electromagnetic and physical effects, especially when dispersion and mobility are limited (ADP 6-0, 4-72) | Harden the accounts and devices of the response team first (phishing-resistant MFA, dedicated admin workstations) |
| Signature management | Physical and electromagnetic signatures need continuous attention (ADP 6-0, 4-74) | Responses have signatures too: a burst of password resets or EDR isolations can tell the intruder they are seen; decide what the attacker may observe and when |
| Deception | Tactical deception misleads enemy observers and shifts targeting away from actual nodes (ADP 6-0, 4-75) | At concept level only and inside your own environment: do not reveal the real response channel in places the attacker can read. Anything aimed outside your own systems is out of scope |
| Mobility | Nodes move as the situation requires, on irregular schedules, to hinder detection (ADP 6-0, 4-76) | Be ready to move the response to a new workspace if the current one may be exposed |
| Redundancy | Essential functions and critical data are replicated across nodes so the loss of any one does not stop C2 (ADP 6-0, 4-77) | Keep copies of the contact list, playbooks, asset inventory, and evidence store where the primary identity provider cannot reach or delete them |

Information also flows through informal channels between individuals, which provide important redundancy (ADP 6-0, 4-81). Mission command is less vulnerable to disrupted communications because it relies on subordinates' ability to coordinate among themselves (ADP 6-0, 3-6).

Application (by analogy): Personal phone trees and peer contacts at vendors are part of your C2 system. Write them down and protect them like any other node.

## Degraded operations

FM 3-0 asks that operating with degraded connectivity be trained and rehearsed as a cultural norm rather than started when communications break down, and lists proficiencies including employing all available C2 systems, a non-digital COP, analog information management, monitoring crosstalk across echelons, and manual running estimates (FM 3-0, 8-24). (FM 3-0, published in 2025, still uses the term "command post"; ADP 6-0 of 2026 uses "C2 node".) Most units keep two PACE plans, one toward higher and one toward subordinates (ADP 6-0, 4-94).

Application (by analogy): Keep a printed or offline incident board (timeline, affected assets, decisions, open questions) that can be maintained without the ticketing system, and rehearse updating it by phone.

## Continuity and organization

The second in command is the commander's principal assistant (ADP 6-0, 4-20) and has responsibilities during the commander's temporary absence, succession of command, and delegation of authority (ADP 6-0, 4-22). Delegating authority to the second in command decentralizes decision making while the commander keeps overall command (ADP 6-0, 4-26). Commanders reconcile the need for flexible, temporary teams with the shared understanding and trust that come from stable working relationships (ADP 6-0, 4-89).

Application (by analogy): For an incident that runs for days, write the handover as a short order: current intent, open decisions, CCIR status, and what the outgoing commander would do next. Ad hoc teams from many departments need time to learn each other's ways; give them a rehearsal or at least a shared vocabulary before they take a shift alone.
