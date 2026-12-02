# Privacy in Distributed Climate Modelling

## 1. Privacy in a Small Weather Model

A conventional weather model processes environmental data such
as temperature, atmospheric pressure, humidity and wind velocity.

These data are generally not personal or privacy-sensitive.
When running the model locally, no external participants or
third-party computing resources are involved.

However, privacy becomes relevant when scaling climate
simulations to private computers through volunteer computing.

## 2. Privacy in CPDN and BOINC

Climateprediction.net (CPDN) introduces a trust relationship
between researchers and volunteers.

Volunteers execute externally provided software on their
private computers, while researchers receive information
about participating users and their devices.

### Personal data collection

According to the CPDN privacy policy, the project collects
account and computer information.

| Data | Purpose | Publicly visible |
|---|---|---|
| Username | Account identification | Yes |
| Email address | Account management | No |
| CPU and memory | Task assignment | Potentially |
| Network address | Network communication | No |
| Computing contributions | Participation statistics | Potentially |

Volunteers can choose a pseudonym instead of revealing their
real identity. However, this provides pseudonymity rather
than complete anonymity because the project still requires
an email address.

### Protection of volunteer computers

Running external software introduces potential risks:

- Unauthorized access to private files.
- Malicious or compromised software.
- Exposure of personal or device information.

CPDN addresses software security through digitally signed
executables, application testing and protected servers.

BOINC also allows volunteers to control when and how much
of their computing resources are used.

Digital signatures protect software authenticity and
integrity, but do not themselves guarantee privacy.

## 3. Connection to FDS Chapter 6

### 6.1 Privacy by Design

CPDN can reduce privacy risks by separating scientific
simulation results from personal volunteer information.

Only information necessary for account management and task
assignment should be collected.

### 6.2 Differential Privacy

Differential privacy could be applied when publishing
statistics about volunteers, such as:

- Number of participants per geographical region.
- Average computing contribution per participant.
- Distribution of hardware configurations.

This would reduce the risk of identifying individual
volunteers through statistical queries.

Applying differential privacy directly to conventional
climate simulation results is generally unnecessary,
as these do not typically contain personal information.

### 6.3 Homomorphic Encryption

Homomorphic encryption could theoretically allow volunteers
to process sensitive research data without accessing its
original values.

For conventional climate modelling, however, the benefits
would generally not justify the computational overhead,
because atmospheric data are not inherently personal.

It could become relevant when climate models are combined
with sensitive health, mobility or household energy data.

### 6.4 Anonymous Communication

Anonymous communication could prevent observers from
linking network activity to individual volunteers.

However, CPDN requires account management, task assignment
and result attribution, which introduces a trade-off
between anonymity and operational requirements.

The use of pseudonyms is not equivalent to anonymous
network communication.

## 4. Conclusion

| Privacy aspect | Small weather model | CPDN / BOINC |
|---|---|---|
| Personal data | Generally unnecessary | Volunteer information |
| External software | Not required | Executed on private devices |
| Identity protection | Generally irrelevant | Pseudonymous participation |
| Anonymous communication | Not required | Potential improvement |
| Differential privacy | Generally unnecessary | Potential volunteer statistics |
| Homomorphic encryption | Generally unnecessary | Potential sensitive workloads |

The main privacy challenge in CPDN does not originate from
the climate model itself, but from distributing computation
across privately owned computers.

Privacy therefore becomes an architectural consideration
when scaling from local modelling to volunteer computing.

Differential privacy, homomorphic encryption and anonymous
communication are potential extensions, not verified
privacy mechanisms currently implemented by CPDN.

## References

1. [CPDN — Rules and Policies](https://climateprediction.net/volunteer-your-computer/rules-and-policies)

2. [BOINC — Usage Rules and Privacy Policy](https://github.com/BOINC/boinc/wiki/Usage_rules)

3. [BOINC — Security in Volunteer Computing](https://github.com/BOINC/boinc/wiki/Security-in-volunteer-computing)

4. [BOINC — Volunteer Computing](https://github.com/BOINC/boinc/wiki/VolunteerComputing)

5. Foundations of Distributed Systems, University of Basel,
   HS26 — Chapter 6: Privacy.