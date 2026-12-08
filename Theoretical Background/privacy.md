# Privacy in volunteer climate computing

Reference notes for the Privacy section of the [CPDN mini-seminar report](../report/cpdn-data-and-privacy.tex).

## Participant metadata and linkability

Climateprediction.net (CPDN) works with two types of records. Scientific records describe simulations and their outputs. Participation records describe volunteer accounts, host capabilities and contributions. CPDN's policy treats the registration email address as private to the project. A chosen account name and contribution summary may appear publicly. CPDN reports collecting hardware attributes, including processor type and memory, to match work to hosts. Its policy describes hardware information as publicly visible and withholds attributes that reveal host location, including network addresses. [CPDN Rules and Policies](https://climateprediction.net/volunteer-your-computer/rules-and-policies)

Volunteers can use a pseudonym as their public account name. This gives them **pseudonymity** in the public profile. A reader can associate contributions with that name and may identify its owner if they reuse it on an identifiable profile elsewhere. The operator can associate the account with its registration email. A passive network observer may infer participation from the communicating endpoints or traffic timing. [FDS 6.1 Introduction to Privacy](https://drive.google.com/file/d/1j4RkuiCz38g1n4rAYguLqwcuhJhxdQMT/view) · [FDS 6.2a Requirements for Privacy Mechanisms](https://drive.google.com/file/d/1yoUZz3QsvNHUpAoDIOOiH_bwPyWfJMzz/view)

## Trust boundaries and data minimisation

CPDN reports testing and signing its executables. Given a trusted verification key and control of the signing key, code signing authenticates the executable and detects modification after signing. Runtime privileges and isolation determine the application's access to local files. Volunteers can use BOINC preferences to control the resources allocated to a project. [CPDN Rules and Policies](https://climateprediction.net/volunteer-your-computer/rules-and-policies) · [BOINC Security in Volunteer Computing](https://github.com/BOINC/boinc/wiki/Security-in-volunteer-computing) · [BOINC Usage Rules](https://github.com/BOINC/boinc/wiki/Usage_rules)

A data-minimising design can expose scientific provenance through run identifiers, model versions, parameters and file manifests. The scheduler and credit service can resolve host or account associations through a restricted internal mapping. This preserves the information needed to compare results and reduces the number of records that a public observer can link to a volunteer. [FDS 6.1 Introduction to Privacy](https://drive.google.com/file/d/1j4RkuiCz38g1n4rAYguLqwcuhJhxdQMT/view)

## Candidate privacy-preserving mechanisms

A public histogram of volunteer counts by region could provide **participant-level differential privacy**. Under add/remove adjacency with one contribution per participant to a fixed set of bins, the histogram has ℓ₁ sensitivity 1. A trusted curator can add independent Laplace noise with scale 1/ε to each bin. Smaller ε reduces disclosure and increases error, with larger relative effects on small counts. Repeated releases consume a cumulative privacy budget. [FDS 6.2b Differential Privacy](https://drive.google.com/file/d/1WDVBnY5hV299kc7um714UEBAvAoUEUnQ/view)

A relay-based **anonymous communication** design could reduce the visibility of a volunteer host's source address to the project. An observer with access to both ends of a flow may correlate it by timing or volume. An authenticated account also allows the project to link work allocation and contribution records. [FDS 6.4 Anonymous Communication](https://drive.google.com/file/d/1CQianr7jjqB01smLYerVu0DKtjZCCHFe/view)

**Homomorphic encryption** could protect sensitive inputs in a related study, for instance one that uses household measurements. Volunteer hosts could evaluate supported statistics on ciphertexts and return encrypted results for the key holder. Feasibility depends on the permitted operations, numerical representation and computational overhead. [FDS 6.3 Homomorphic Encryption](https://drive.google.com/file/d/1ZtAzxncrSVtt3GZxTxL4tOEXP8T6pxtQ/view)
