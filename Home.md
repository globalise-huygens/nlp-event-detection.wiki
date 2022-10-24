Welcome to the nlp-event-detection wiki!

# Information for annotators
This Wiki page contains information on CEO/GLOBALISE events for annotators.

Each time a property is defined with its most important roles, after which the changes that influence the property are defined with their most important roles. 

## BeingAtAPlace
Static event where some entity is at a location.

Roles:  
* Patient = The person or object that is at a place
* Location = The place where Patient is at

### Dynamic events influencing [BeingAtAPlace](https://github.com/globalise-huygens/nlp-event-detection/wiki#BeingAtAPlace) 

#### Translocation

Roles:  
* Patient = The person or object undergoing the translocation
* Source = From where is Patient being translocated
* Path = The direction in which Patient is going
* Target = The desired end of the translocation
* ARGM-CIB = Cargo

#### Leaving
The subclass of [Translocation](https://github.com/globalise-huygens/nlp-event-detection/wiki#Translocation) where someone or something leaves a location.

Roles:  
* Patient = The object, person or group of people that are leaving
* Location = Where the leaving is taking place
* ARGM-CIB = Cargo

#### Arriving
The subclass of [Translocation](https://github.com/globalise-huygens/nlp-event-detection/wiki#Translocation) where someone or something arrives at a location.

Roles:  
* Patient = The object, person or group of people that are arriving
* Location = Where the arriving is taking place
* ARGM-CIB = Cargo

#### Voyage
Definition: The subclass of [Translocation](https://github.com/globalise-huygens/nlp-event-detection/wiki#Translocation) where a ship travels for a longer period of time.

Roles:  
* Patient = who/what is undergoing the voyage
* Source = from where does the voyage start
* Path = In which direction does the voyage go and/or the places the voyage passes by
* Target = the desired endpoint of the voyage
* ARGM-CIB = Cargo

#### Transportation
Definition: The subclass of [Translocation](https://github.com/globalise-huygens/nlp-event-detection/wiki#Translocation) where physical objects and animate beings together change from location and the physical object is not the means of translocation.

Roles:  
* Patient = Who or what is being transported (cargo)
* Agent = Who is transporting
* ARGM-CIB = ith what is it being transported (ship)

## HavingInPossession
Static event where someone holds on to someone or something for a period of time.

Roles:  
* Agent = The person or organization that has something or someone in possession
* Patient = The person or object that is in possession of Agent

### Dynamic events influencing [HavingInPossession](https://github.com/globalise-huygens/nlp-event-detection/wiki#HavingInPossession)

#### ChangeOfPossession
The subclass of IntentionalEvent where some entity changes possession. Note that this often but not necessarily implies a change of location of the entity.

Roles:  
* Patient: The person or thing that is changing possession

#### Getting
The subclass of [ChangeOfPossession](https://github.com/globalise-huygens/nlp-event-detection/wiki#ChangeOfPossession) where a person gets or receives some item.

Roles:  
* Agent = The person or organization that gets something
* Patient = The thing that the person or organization is getting

#### Giving
The subclass of [ChangeOfPossession](https://github.com/globalise-huygens/nlp-event-detection/wiki#ChangeOfPossession) where a person gives something to someone else.

Roles:  
* Agent = The person or organization that gives 
* Patient = The (animate) object that the person or organization is giving
* ARGM-CIB = The person or organization that receives the (animate) object

#### FinancialTransaction
The subclass of [ChangeOfPossession](https://github.com/globalise-huygens/nlp-event-detection/wiki#ChangeOfPossession) where some item changes of ownership in exchange for money or other goods.

Roles:  
* Patient: The entity that changes of ownership

#### Buying
Definition: The subclass of [FinancialTransaction](https://github.com/globalise-huygens/nlp-event-detection/wiki#FinancialTransaction) where some entity changes of ownership in exchange for money. Note that the buyer is not necessarily the new owner of the entity.

Roles:  
* Agent = The person or organization that is buying
* Patient = The (animate) object that is being bought
* ARGM-CIB = The person or organization from whom the (animate) object is being bought

#### Selling
The subclass of [FinancialTransaction](https://github.com/globalise-huygens/nlp-event-detection/wiki#FinancialTransaction) where some entity changes of ownership in exchange for money.

Roles:  
* Agent = The person or organization that is selling
* Patient = The (animate) object that is being sold
* ARGM-CIB = The person or organization to whom the (animate) object is being sold

## BeingInARelationship
StaticEvent where persons or organizations are in some relationship.

Roles:  
* ? = The two parties that are in a relationship  
OR  
* ? = party 1
* ? = party 2

### Dynamic events influencing [BeingInARelationship](https://github.com/globalise-huygens/nlp-event-detection/wiki#BeingInARelationship)

#### BeginningARelationship
Definition: The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) where people or organizations start or form a relationship with each other

Roles:  
* ? = The two parties who begin a relationship  
OR 
* ? = The party that begins a relationship 
* ? = The party with which a relationship is begun

#### EndingARelationship
The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) were people or organizations end a relationship with each other.

Roles:  
* ? = The two parties who end a relationship  
OR  
* ? = The party that ends a relationship 
* ? = The party with which a relationship is ended

## BeingLeader
StaticEvent where someone is leader of some group of persons or organization

Roles:  
Patient = The person that is being a leader

### Dynamic event influencing [BeingLeader](https://github.com/globalise-huygens/nlp-event-detection/wiki#BeingLeader)
#### Replacing
Definition: The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) where someone or something is replaced with someone or something else in a specific role or function.

Roles:  
* Patient = The person that is being replaced
* Agent = The person that replaces 
* ARGM-CIB = The person that Patient is being replaced with

## BeingEmployed
Static event where someone is working in a position and is compensated for her work by some form of payment.

Roles:  
* Agent = The person or organization who is doing the employing
* Patient = The person that is being employed

### Dynamic events influencing [BeingEmployed](https://github.com/globalise-huygens/nlp-event-detection/wiki#BeingEmployed)
#### [Replacing](https://github.com/globalise-huygens/nlp-event-detection/wiki#Replacing)

#### JoiningAnOrganization
Definition: The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) where someone starts working as an employee for some organization.

Roles:  
* Agent = The person that joins an organization
* Patient = The organization that is joined

#### LeavingAnOrganization
The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) where a person stops working as an employee for an organization.

Roles:  
* Agent = The person that leaves an organization
* Patient = The organization that is being left

## Collaboration
Static event where people work together for some period of time.

Roles:  
* ? = The two parties that are collaborating 
OR 
* ? = Party 1 in collaboration
* ? = Party 2 in collaboration

### Dynamic events influencing [Collaboration](https://github.com/globalise-huygens/nlp-event-detection/wiki#Collaboration)
#### BeginningContractualAgreement
Definition: The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) where two parties enter in an agreement described in a contract.

Roles:  
* ? = The two parties that enter in a contractual agreement
OR
* ? = Party 1 in the agreement (initiator)
* ? = Party 2 in the agreement

#### BreakingContract
Definition: The subclass of [SocialStatusChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialStatusChange) where a contract between two parties is broken by one or both of the parties involved.

Roles:  
* ? = The two parties that end the contractual agreement
OR
* ? = Party 1, who is breaking contract
* ? = Party 2

## BeingInConflict
Static event where two people or groups of people are in conflict with each other

Roles:  
* ? = The two parties that are in conflict
OR 
* ? = party 1
* ? = party 2

### Dynamic events influencing [BeingInConflict](https://github.com/globalise-huygens/nlp-event-detection/wiki#BeingInConflict)
#### ViolentContest
The subclass of [SocialInteraction](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialInteraction) where two parties interact in a hostile manner.

* ? = The two parties that are participating in the violent contest
OR:  
* Agent = Party 1 in violent contest (agressor)
* ? = Party 2 in violent contest

#### Riot
The subclass of [ViolentContest](https://github.com/globalise-huygens/nlp-event-detection/wiki#ViolentContest) where some group of people engage in a violent disturbance of the public order.

Roles:  
* ? = The group of people that engages in a violent disturbance of the public order

#### War
The subclass of [ViolentContest](https://github.com/globalise-huygens/nlp-event-detection/wiki#ViolentContest) where there is an armed conflict between different groups of people, two or more countries, etc.

Roles:  
* ? = The two parties that are at war 
OR  
* Agent = Party 1 in war (agressor)
* ? = Party 2, with whom party 1 is at war

#### Uprising
The subclass of [ViolentContest](https://github.com/globalise-huygens/nlp-event-detection/wiki#ViolentContest) where humans rise against some authority.

Roles:  
* Agent = The humans that are rising against some authority
* Patient = The authority against whom some group of people is rising 

#### Mutiny
The subclass of [Uprising](https://github.com/globalise-huygens/nlp-event-detection/wiki#Uprising) where a group of people rise against some authority, especially used for rebellion at ships or in armies.

Roles:  
* Agent = The humans that are rising against some authority, either on a ship or within an army
* Patient = The authority (ship or army) against whom some group of people is rising

#### PoliticalRevolution
The subclass of [Uprising](https://github.com/globalise-huygens/nlp-event-detection/wiki#Uprising) where some government is violently overthrown and replaced by another government.

Roles:  
* Agent = The group of people overthrowing a government
* Patient = The government that is being overthrown

#### Attacking
The subclass of [SocialInteraction](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialInteraction) where someone or something is assaulted with the intention to cause some harm.

Roles:  
* Agent = The person/organization/group of people that attacks
* Patient = The person/organization/group of people that is under attack

#### Besieging
The subclass of [Attacking](https://github.com/globalise-huygens/nlp-event-detection/wiki#Attacking) where some location is being surrounded and blocked by enemy troops with the aim to cause the surrender of the besieged.

Roles:  
* Agent = The organization or group of people that are besieging
* Patient = The area or group of people that are being besieged

#### IllegallyTakingSomeoneUnderControl
The subclass of [SocialInteraction](https://github.com/globalise-huygens/nlp-event-detection/wiki#SocialInteraction) where someone illegally takes control over some person or group of persons.

Roles:  
* Agent = The person or organization taking someone under control
* Patient = The person that is being taken under control

#### Shooting
The subclass of [Translocation](https://github.com/globalise-huygens/nlp-event-detection/wiki#Translocation) where some object is released from some weapon and is is fired through air with the intention to cause harm or damage.

Roles:  
* Agent = The person that is shooting
* Patient = The person, object or geoup of people that is being shot
* ARGM-CIB = The weapon used

#### Invasion
The subclass of [Translocation](https://github.com/globalise-huygens/nlp-event-detection/wiki#Translocation) where some country or location is unwelcomely intruded by some armed forces.

Roles:  
* Agent = The organization or group of people that is invading
* Patient = The area, country or polity that is being invaded

## Occupation
StaticEvent where some group of people, e.g. military have control over some region, e.g. a country or a building.

Roles:  
* Agent = The organization that is occupying
* Patient = The area or group of people that is being occupied

### Dynamic event influencing [Occupation](https://github.com/globalise-huygens/nlp-event-detection/wiki#Occupation)
##### [IllegallyTakingSomeoneUnderControl](https://github.com/globalise-huygens/nlp-event-detection/wiki#IllegallyTakingSomeoneUnderControl)

## BeingDead
StaticEvent where some organism is dead.

Roles:  
* Patient = The person or animal that is dead

### Dynamic event influencing [BeingDead](https://github.com/globalise-huygens/nlp-event-detection/wiki#BeingDead)
#### Dying
The subclass of [BiologicalEvent](https://github.com/globalise-huygens/nlp-event-detection/wiki#BiologicalEvent) where someone is dying, ultimately resulting in death.

Roles:  
* Patient = The person or animal that is dying

## BeingDestroyed
StaticEvent where something is in a destroyed state.

Roles:  
* Agent = The person, object or event that has destroyed something
* Patient = The object that is destroyed

### Dynamic event influencing [BeingDestroyed](https://github.com/globalise-huygens/nlp-event-detection/wiki#BeingDestroyed)
#### Destroying
The subclass of [InternalChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#InternalChange) where something gets destroyed.

Roles:  
* Agent = The person, organization, object or event that is causing something to be destroyed
* Patient = The object that is being destroyed

## HavingAMedicalCondition
StaticEvent where some human or animal suffers from a medical condition such as diseases, chronic diseases and disabilities.

Roles:  
Patient = The person that is suffering from a medical condition
Agent = The medical condition that is being had

### Dynamic events influencing [HavingAMedicalCondition](https://github.com/globalise-huygens/nlp-event-detection/wiki#HavingAMedicalCondition)

#### Healing
The subclass of [BiologicalEvent](https://github.com/globalise-huygens/nlp-event-detection/wiki#BiologicalEvent) where a human or animal heals after some injury or illness.

* Patient = The person that is healing
* Agent = The person or medicine that is causing Patient to heal

#### FallingIll
The subclass of [BiologicalEvent](https://github.com/globalise-huygens/nlp-event-detection/wiki#BiologicalEvent) where a human or animal falls ill or suffers an injury.

* Patient = The person that is falling ill or suffers an injury
* Agent = The thing that is causing the illness/injury

## BeingDamaged
Static event where some entity is in a damaged state

Roles:  
Agent = The person, object or event that has caused the damage
Patient = The object that is damaged

### Dynamic events influencing [BeingDamaged](https://github.com/globalise-huygens/nlp-event-detection/wiki#BeingDamaged)

#### Repairing
The subclass of IntentionalEvent where some object is modified in such way that it works properly again or can be taken back into it’s intended function.

Roles:  
* Agent = The person or organization that is repairing
* Patient = The object that is being repaired

#### Damaging
The subclass of InternalChange where something gets damaged.

Roles:  
* Agent = The object or event that is causing damage
* Patient = The object or organization that is being damaged

#### IntentionalDamaging
The subclass of IntentionalEvent where someone damages something.

Roles:  
* Agent = The person or organization that is causing damage
* Patient = The object or organization that is being damaged

## HavingInternalState+
Static event where someone or something (which can also be something intangible) is in a better state relatively to an earlier moment.

Roles:  
Patient = The person or object that is having internal state +

### Dynamic events influencing [HavingInternalState+](https://github.com/globalise-huygens/nlp-event-detection/wiki#HavingInternalState+)

#### Increasing
The subclass of [InternalChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#InternalChange) where some physical quantity or value is increased

Roles:  
* Patient = The thing or concept that is being increased
* A1 = The thing that causes Patient to increase

#### [Repairing](https://github.com/globalise-huygens/nlp-event-detection/wiki#Repairing)

#### [Healing](https://github.com/globalise-huygens/nlp-event-detection/wiki#Healing)

## HavingInternalState-
Static event where someone or something (which can also be something intangible) is in a worse state relatively to an earlier moment

Patient = The person or object that is having internal state -

### Dynamic events influencing [HavingInternalState-](https://github.com/globalise-huygens/nlp-event-detection/wiki#HavingInternalState-)
#### Decreasing
The subclass of [QuantityChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#QuantityChange) where some physical quantity or value is decreased.

Roles:  
* Patient = The thing or concept that is being decreased
* Agent = The thing that causes Patient to decrease

#### Damaging

#### IntentionalDamaging

#### FallingIll

## Umbrella events

### IntentionalEvent
DynamicEvent where some event is carried out by some cognitive agent. 
and with some specific purpose.
#### SocialInteraction
The subclass of [IntentionalEvent](https://github.com/globalise-huygens/nlp-event-detection/wiki#IntentionalEvent)  where people interact.
#### SocialStatusChange
The subclass of [IntentionalEvent](https://github.com/globalise-huygens/nlp-event-detection/wiki#IntentionalEvent) where the social status of a person or organization is altered in some way.
### InternalChange
DynamicEvent where some internal quality of an item changes.
#### BiologicalEvent
The subclass of [InternalChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#IntentionalEvent) where some event happens within an organism.
#### ScalarChange
The subclass of [InternalChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#InternalChange) where something changes position on a scale.
##### QuantityChange
The subclass of [InternalChange](https://github.com/globalise-huygens/nlp-event-detection/wiki#InternalChange) where some quantity is altered.