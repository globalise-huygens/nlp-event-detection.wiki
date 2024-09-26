Welcome to the nlp-event-detection wiki! This is the place where the most recent information for annotators is stored

# GLOBALISE event classes and arguments

This Wiki page contains information on CEO/GLOBALISE events for annotators.

This document is structured as follows: static events are headers and the dynamic events that influence them are listed underneath. Each event is defined alongside its arguments.

This is version 3 of the event wiki. See version 2 here: [Wiki Version 2](https://pad.nixnet.services/1drIdKhVQPmh_-LJzyWdAQ) and version 1 here: [Wiki Version 1](https://pad.nixnet.services/s/-hPRT1JZp#)

**NB: 'Satellites' are event arguments that are not _participants_ of an event and are not necessary for the semantics of an event, but contain relevant information. An example is the _location_ of a 'StartingAWar' event. Satellites will not be listed in this wiki except for some events related to _Translocation_ but should always be annotated when possible.** 

When [cloning this wiki](https://github.com/globalise-huygens/nlp-event-detection.wiki.git), the `get_tagset.py` script (included in the wiki repo) can be used to generate two tagset JSON files that can be used in the annotation tool.


## BeingAtAPlace

Static Event where some entity is at a location.

Arguments:

- Patient = The person or object that is at a place
- Location = The place where Patient is at

#### Translocation

DynamicEvent where physical objects or animate beings change from location.

Arguments:

- Patient = The person or object undergoing the translocation 
- Instrument = Vehicle (for example a boat)
- Agent = The person or object carrying out the translocation (for example the captain of a ship)

Satellites:

- Source = From where is Patient being translocated
- Target = The planned end of the translocation
- Path = An intermediary stop that might be mentioned in the Translocation activity

Examples:
- "affgesonden" *evokes Translocation*
- "cruijssen" *isOfType Translocation*

#### Leaving

The subclass of [Translocation](https://github.com/globalise-huygens/nlp-event-detection/wiki#Translocation) where someone or something leaves a location.

Arguments:

- Agent = The object, person or group of people that are leaving
- Cargo = Cargo
- Instrument = Vehicle (boat)

Satellites:

- Source = Where the leaving is taking place
- Target = Where the Agent is planning to go

#### Arriving

The subclass of [Translocation](https://github.com/globalise-huygens/nlp-event-detection/wiki#Translocation) where someone or something arrives at a location.

Arguments:

- Agent = The object, person or group of people that are arriving
- Cargo = Cargo
- Instrument = Vehicle (boat)

Satellites:

- Source = Where the leaving is taking place
- Target = Where the Agent is arriving

#### Voyage

The subclass of [Translocation](https://github.com/globalise-huygens/nlp-event-detection/wiki#Translocation) where a ship or group of ships travels for a longer period of time.

Arguments:

- Patient = Who/what is undergoing the voyage
- Agent = Commissioning authority
- Cargo = Cargo
- Instrument = Vehicle (boat)

Satellites:

- Source = Where the voyage started
- Target = The planned endpoint of the voyage
- Path = An intermediary stop that might be mentioned in the Translocation activity

#### Transportation

The subclass of [Translocation](https://github.com/globalise-huygens/nlp-event-detection/wiki#Translocation) where physical objects and animate beings together change from location and the physical object is not the means of translocation.

Arguments:

- Patient = Who or what is being transported (cargo)
- Agent = Who is transporting
- Instrument = with what is it being transported (ship)

Satellites:

- Source = From where is Patient being transported
- Target = What is the planned endpoint of the transportation
- Path = An intermediary stop that might be mentioned in the Translocation activity

Examples:
- "affgelaedene" *evokes Transportation*

## HavingInPossession

Property where someone holds on to someone or something for a period of time.

Arguments:

- Agent = The person or organization that has something or someone in possession
- Patient = The person or object that the Agent has in their possession

#### ChangeOfPossession

DynamicEvent where some entity changes possession. Note that this often but not necessarily implies a change of location of the entity.

Arguments:

- Patient = The person or thing that is changing possession
- Agent = Possessor1
- Agent = Possessor2

#### Getting

The subclass of [ChangeOfPossession](https://github.com/globalise-huygens/nlp-event-detection/wiki#ChangeOfPossession) where a person gets or receives some item.

Arguments:

- Agent = The person or organization that gets something
- Patient = The thing that the person or organization is getting
- Instrument = From whom 

#### LosingPossession

The subclass of [ChangeOfPossession](https://github.com/globalise-huygens/nlp-event-detection/wiki#ChangeOfPossession) where a person or organization loses possession of something.

Arguments:

- Agent = The person or organization that loses something
- Patient = The thing that the person or organization is losing

#### Giving

The subclass of [ChangeOfPossession](https://github.com/globalise-huygens/nlp-event-detection/wiki#ChangeOfPossession) where a person gives something to someone else.

Arguments:

- Agent = The person or organization that gives
- Patient = The (animate) object that the person or organization is giving
- Beneficiary = The person or organization that receives the (animate) object

#### Trade

The subclass of [ChangeOfPossession](https://github.com/globalise-huygens/nlp-event-detection/wiki#ChangeOfPossession) where some item changes of ownership in exchange for money or other goods.

Arguments:

- Agent = The person(s)/party exhanging something
- Patient = The entity that changes ownership

#### FinancialTransaction

The subclass of [ChangeOfPossession](https://github.com/globalise-huygens/nlp-event-detection/wiki#Trade) where a monetary value changes ownership.

Arguments:

- Agent = The person(s)/party exhanging money
- Patient = The entity that changes ownership (the money)


#### Buying

The subclass of [Trade](https://github.com/globalise-huygens/nlp-event-detection/wiki#Trade) where some entity changes of ownership in exchange for another entity or money.

Arguments:

- Agent = The person or organization that is buying
- Patient = The (animate) object that is being bought
- Beneficiary = The person or organization from whom the (animate) object is being bought
- Instrument = The entity Patient is being bought with (money or a good for example)

#### Selling

The subclass of [Trade](https://github.com/globalise-huygens/nlp-event-detection/wiki#Trade) where some entity changes of ownership in exchange for another entity or money.

Arguments:

- Agent = The person or organization that is selling
- Patient = The (animate) object(s) that is being sold
- Beneficiary = The person or organization to whom the (animate) object(s) is being sold
- Instrument = The entity Patient is being sold for (money or a good for example)

## BeingInARelationship

Property where persons or organizations are in some relationship.

Arguments:

- Patient = the person(s) or organization(s) in a relationship

#### BeginningARelationship

The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) where people or organizations start or form a relationship with each other

Arguments:

- AgentPatient = The person(s) or organization(s) beginning a relationship

#### EndingARelationship

The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) where people or organizations end a relationship with each other.

Arguments:

- AgentPatient = The person(s) or organization(s) ending a relationship

#### AlteringARelationship

The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) where the status or nature of a relationship is altered. This class assumes an existing relationship both before and after the event of altering. 

Arguments:

(- Agent = An outside party altering a relationship of two other entities, in which case the two entities in the relationship that is being altered are the patients)
- AgentPatient = The person(s) or organization(s) who are in an existing relationship and who alter the relationship

## BeingLeader

Property where someone is leader of some group of persons or organization

Arguments:

- Patient = The person that is being a leader

#### Replacing

The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) where someone or something is replaced with someone or something else in a specific role or function.

Arguments:

- Patient = The person that is being replaced
- Agent = The person that replaces
- Beneficiary = The person that Patient is being replaced with

#### Election

The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) where someone is elected to be in a specific role or function.

Arguments:

- Patient = The person that is being elected
- Agent = The person/organization that elects

## BeingEmployed

Property where someone is working in a position and is compensated for her work by some form of payment.

Arguments:

- Agent = The person or organization who is doing the employing
- Patient = The person that is being employed

#### [Replacing](https://github.com/globalise-huygens/nlp-event-detection/wiki#Replacing)

#### JoiningAnOrganization

The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) where someone starts working as an employee for some organization.

Arguments:

- Agent = The person that joins an organization
- Patient = The organization that is joined

#### LeavingAnOrganization

The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) where a person stops working as an employee for an organization.

Arguments:

- Agent = The person that leaves an organization
- Patient = The organization that is being left

## HavingContractualAgreement

Static event where two polities have a contractual agreement.

Arguments:

- Patient = the person(s) or organization(s) that are collaborating under a contract

## Collaboration

Static event where two people, polities or organisations are in some way collaborating (not always voluntarily).

Arguments:

- Patient = the person(s) or organization(s) that are collaborating

#### BeginningContractualAgreement

The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) where two parties enter in an agreement described in a contract.

Arguments:

- AgentPatient = The person(s) or organization(s) beginning a contractual agreement

#### EndingContractualAgreement

The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) where a contract between two parties is broken by one or both of the parties involved, either by illegally breaking the contract or ending it together.

Arguments:

- AgentPatient = The person(s) or organization(s) ending a contract

#### ExtendingContractualAgreement

The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) where a contract between two parties is extended by one or both of the parties involved.

Arguments:

- AgentPatient = The person(s) or organization(s) extending a contract

## Unrest

The subclass of [StaticEvent](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialInteraction) where there is unrest within an organization or polity.

#### Uprising

The subclass of [ViolentContest](https://github.com/globalise-huygens/nlp-event-detection/wiki#ViolentContest) where humans rise against some authority.

Arguments:

- Agent = The humans that are rising against some authority
- Patient = The authority against whom some group of people is rising

#### Riot

The subclass of [Uprising](https://github.com/globalise-huygens/nlp-event-detection/wiki#ViolentContest) where some group of people engage in a violent disturbance of the public order.

Arguments:

- Agent = The group of people that engages in a violent disturbance of the public order
- Patient = The establishment /public order that is being disturbed

#### Mutiny

The subclass of [Uprising](https://github.com/globalise-huygens/nlp-event-detection/wiki#Uprising) where a group of people rise against some authority, especially used for rebellion at ships or in armies.

Arguments:

- Agent = The humans that are rising against some authority, either on a ship or within an army
- Patient = The authority (ship or army) against whom some group of people is rising

#### PoliticalRevolution

The subclass of [Uprising](https://github.com/globalise-huygens/nlp-event-detection/wiki#Uprising) where some government is violently overthrown and replaced by another government.

Arguments:

- Agent = The group of people overthrowing a government
- Patient = The government that is being overthrown

## BeingInConflict

Property where two people or groups of people are in conflict with each other

Arguments:

- Patient = The person(s) or organization(s) participating in the conflict

#### StartingConflict

The subclass of [SocialInteraction](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialInteraction) where a conflict is being started.

Arguments:

- AgentPatient = The group(s) of people or organization(s) starting the conflict.

#### EndingConflict

The subclass of [SocialInteraction](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialInteraction) where a conflict is made to come to an end.

Arguments:

- AgentPatient = The group(s) of people or organization(s) ending the conflict

#### StartingAWar

The subclass of [StartingConflict](https://github.com/globalise-huygens/nlp-event-detection/wiki#StartingConflict) where an armed conflict between different groups of people, two or more countries, etc. is being started.

Arguments:

- AgentPatient = The group(s) of people or organization(s) participating in the war

#### EndingAWar

The subclass of [EndingConflict](https://github.com/globalise-huygens/nlp-event-detection/wiki#EndingConflict) where an armed conflict between different groups of people, two or more countries, etc. is made to come to an end.

Arguments:

- AgentPatient = The group(s) of people or organization(s) ending the war

#### Besieging

The subclass of [Attacking](https://github.com/globalise-huygens/nlp-event-detection/wiki#Attacking) where some location is being surrounded and blocked by enemy troops with the aim to cause the surrender of the besieged.

Arguments:

- Agent = The organization or group of people that are besieging
- Patient = The area or group of people that are being besieged
- Instrument = Any instrument(s) being used to besiege/block

#### Invasion

The subclass of [Attacking](https://github.com/globalise-huygens/nlp-event-detection/wiki#Attacking) where some country or location is unwelcomely intruded by some armed forces.

Arguments:

- Agent = The organization or group of people that is invading
- Patient = The area, country or polity that is being invaded

## Occupation

Property where some group of people, e.g. military have control over some region, e.g. a country or a building.

Arguments:

- Agent = The organization that is occupying
- Patient = The area or group of people that is being occupied

#### TakingUnderControl

The subclass of [SocialInteraction](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialInteraction) where someone takes control over some person, group of persons or entity (ship).

Arguments:

- Agent = The person or organization taking some entity under control
- Patient = The entity that is being taken under control

#### Enslaving

The subclass of [TakingUnderControl](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialInteraction) where someone takes control over some person or group of persons.

Arguments:

- Agent = The person or organization taking people
- Patient = The person or group of persons that is being taken under control

#### [Besieging](https://github.com/globalise-huygens/nlp-event-detection/wiki#Besieging)

## BeingDead

Property where some organism is dead.

Arguments:

- Patient = The person or animal that is dead

#### Dying

The subclass of [InternalChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#InternalChange) where someone is dying, ultimately resulting in death.

Arguments:

- Patient = The person or animal that is dying

#### Killing

The subclass of [Attacking](https://github.com/globalise-huygens/nlp-event-detection/wiki#Attacking) where someone kills an animate being.

Arguments:

- Patient = The person or animal being killed
- Agent = The killer

## BeingDestroyed

Property where something is in a destroyed state.

Arguments:

- Patient = The object that is destroyed

#### Destroying

The subclass of [InternalChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#InternalChange) where something gets destroyed.

Arguments:

- Agent = The person, organization, object or event that is causing something to be destroyed
- Patient = The object that is being destroyed
- Instrument = The object used by the agent to destroy the patient

#### Sinking

DynamicEvent where a ship stops floating and submerges below the water surface.

Arguments:

- Patient = What is sinking (ship)
- Agent = What is directly causing the ship to sink

## HavingAMedicalCondition

Property where some human or animal suffers from a medical condition such as diseases, chronic diseases and disabilities.

Arguments:

Patient = The person that is suffering from a medical condition

#### Healing

The subclass of [ScalarChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#ScalarChange) where a human or animal heals after some injury or illness.

Arguments:

- Patient = The person that is healing
- Agent = The person or medicine that is causing Patient to heal

#### FallingIll

The subclass of [ScalarChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#ScalarChange) where a human or animal falls ill or suffers an injury.

Arguments:

- Patient = The person that is falling ill or suffers an injury
- Agent = The thing that is causing the illness/injury

## BeingDamaged

Static event where some entity is in a damaged state

Arguments:

Patient = The object that is damaged

#### Repairing

The subclass of [ScalarChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#ScalarChange) where some tangible object is modified in such way that it works properly again or can be taken back into it’s intended function.

Arguments:

- Agent = The person or organization that is repairing
- Patient = The object that is being repaired

#### Damaging

The subclass of [ScalarChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#ScalarChange) where some tangible entity gets damaged.

Arguments:

- Agent = The group of people, person, object or event that is causing damage
- Patient = The object or organization that is being damaged
- Instrument = The instrument used to damage the Patient (if the agent is a sentient being)

#### Punishing

The subclass of [SocialInteraction](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialInteraction) where a person or group of people gets punished, which could be in the form of a physical attack, official sentencing in some type of court or any other punishment inflicted by some authority on an individual or set of individuals.

Arguments

- Agent = The authority/ person sentencing or inflicting the punishment
- Patient = The individual or set of individuals being punished

## HavingInternalStatePlus

Static event where someone or something (which can also be something intangible) is in a better state relatively to an earlier moment.

Arguments:

Patient = The person or object that is having internal state +

#### [Repairing](https://github.com/globalise-huygens/nlp-event-detection/wiki#Repairing)

#### [Healing](https://github.com/globalise-huygens/nlp-event-detection/wiki#Healing)

## HavingInternalStateMin

Static event where someone or something (which can also be something intangible) is in a worse state relatively to an earlier moment

Arguments:

Patient = The person or object that is having internal state -

#### [Damaging](https://github.com/globalise-huygens/nlp-event-detection/wiki#Damaging)

#### [FallingIll](https://github.com/globalise-huygens/nlp-event-detection/wiki#FallingIll)

## Dynamic events that do not automatically implicate a change of state

### Production
Dynamic event that indicates the production of a commodity

Arguments:
- Agent: The authority / group of people / individual producing something
- Patient: The commodity being produced
- Instrument: Instrument used to produce 

### Mismanagement

Dynamic event that indicates that a region is being mismanaged. 

Arguments:

- Agent = The person or organization causing mismanagement
- Patient = The (group of) people or area being mismanaged.

### SocialInteraction

Dynamic event where people interact. This is a high-level umbrella event, which means it is generally too broad to annotate with. When you want to annotate events that indicate a communicative interaction of some sort, use [Communication](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialInteraction).

Arguments:

- AgentPatient = The person(s) entering in and undergoing some type of social interaction

### Communication

Dynamic event that indicates a communicative interaction between two people, organisations or groups of people. Examples of communication events are giving orders, replying to letters, confessions, conversations.

Arguments:

- Agent = The entity/ies sending a message
- Beneficiary = The entity/ies receiving a message
- Patient = The message that is being communicated

#### Request

The subclass of [SocialInteraction](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialInteraction) where a person or organization requests something.

Arguments:

- Agent = The person(s) or organization(s) requesting someting
- Instrument = The person or organization being requested someting
- Patient = The thing being requested

#### ForceToAct

The subclass of [SocialInteraction](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialInteraction) where a person or organization forces a second party to act in some way, do or not do something. Giving orders through written communication does not fall under ForceToAct. Forcing to act goes beyond having a duty to do something: there is a known or implied consequence involved. 

Arguments:

- Agent = The person(s) or organization(s) forcing a person, group of persons or organization
- Instrument = The person, group of persons or organization being forced
- Patient = The thing/act that is being forced to do


#### Encounter

The subclass of [SocialInteraction](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialInteraction) where people, organizations or ships meet each other, either planned or unplanned.

Arguments:

- Patient = The entities undergoing the encounter

#### Visit

The subclass of [SocialInteraction](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialInteraction) where a person or organization goes to visit another person or organization. This event includes diplomatic and non-diplomatic visits.

Arguments:

- Agent = The entity paying a visit
- Patient = The entity being visited

#### ViolentContest

The subclass of [SocialInteraction](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialInteraction) where two parties interact in a hostile manner using violence.

Arguments:

- AgentPatient = The person(s) or organization(s) participating in the violent contest

#### Attacking

The subclass of [ViolentContest](https://github.com/globalise-huygens/nlp-event-detection/wiki#ViolentContest) where someone or something is assaulted with the intention to cause some harm.

Arguments:

- Agent = The person/organization/group of people that attacks
- Patient = The person/organization/group of people that is under attack
- Instrument = Any weapon(s) being used to attack

### SocialStatusChange

Dynamic event where the social status of a person or organization is altered in some way.

Arguments:

- Agent = The person(s) causing the social status change
- Patient = The person(s) undergoing the social status change (i.e., whose status is changed)

#### RelationshipChange

A subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange).
Different from [AlteringARelationship](https://github.com/globalise-huygens/nlp-event-detection/wiki#AlteringARelationship), the change can include the beginning or the end of a relationship. 

Arguments:

- AgentPatient = The person(s) causing and/or undergoing the relationship change

### InternalChange

DynamicEvent where some internal quality of a person or entity changes.

Arguments:

- Patient = The person or entity undergoing internal change
- Agent = The person or entity causing internal change

#### ScalarChange

The subclass of [InternalChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#InternalChange) where something changes position on a scale.

Arguments:

- Patient = The person or entity undergoing the scalar change
- Agent = The person or entity causing the scalar change

##### QuantityChange

The subclass of [ScalarChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#ScalarChange) where some quantity is altered.

Arguments:

- Patient = The person or entity undergoing the quantity change
- Agent = The person or entity causing the quantity change

###### Increasing

The subclass of [QuantityChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#QuantityChange) where some physical quantity or value is increased

Arguments:

- Patient = The thing or concept that is being increased
- Agent = The thing that causes Patient to increase

###### Decreasing

The subclass of [QuantityChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#QuantityChange) where some physical quantity or value is decreased.

Arguments:

- Patient = The thing or concept that is being decreased
- Agent = The thing that causes Patient to decrease

## Static events that are not automatically implicated by any dynamic event

### BeingInDebt

DynamicEvent where a person or organization has a debt

patient = The person / organization / entity that has a debt

### BeingAtPeace

DynamicEvent where two parties are explicitly at peace.

patient = The person(s) / organization(s) that are at peace

## Referral types (how a mention is related to an event class)

### isOfType

ObjectProperty: Where a mention directly refers to an instance of an event class without an extra interpretation step

### evokes

ObjectProperty: Where a mention indirectly refers to an instance of an event class, for example when an argument of an event in itself also evokes an event ('thief') or when an extra interpretation step is needed to infer the relationship between mention and event class ('afvaardigen' implies leaving)

## EventArgument

### Agent

### Patient

### AgentPatient

### Instrument

### Cargo

### Time

### Location

### Source

### Target

### Path

