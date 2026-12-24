# Statement of Applicability — draft rationale review

25 December 2026. AI-assisted intern exercise, pending learner and owner review. This supplements the baseline master workbook, preserving the 92/1 draft applicability decisions and implementation statuses. Reasons describe the fictional scope, not control implementation proof. The 93 identifiers are from the existing workbook and public BIS reference; only the five risk-specific mapping sets in RISK-REVIEW.md were cross-checked in detail. Validate the complete SoA against an authorized copy of the standard before use.

| Control reference | Draft decision | Scope-specific proposed rationale | Existing owner |
|---|---|---|---|
| A.5.1 | Applicable | The SaaS team needs approved rules across engineering, HR, IT and support. | GRC Lead |
| A.5.2 | Applicable | Cloud, application and data owners must know who handles security decisions and evidence. | GRC Lead |
| A.5.3 | Applicable | Finance payment changes and privileged deployments need distinct initiation and approval. | Finance Lead |
| A.5.4 | Applicable | Managers need to ensure the 150 staff follow approved policies and resolve exceptions. | CEO |
| A.5.5 | Applicable | An incident involving customer data may require contact with relevant authorities; Legal must identify them. | Legal Lead |
| A.5.6 | Applicable | Security staff need reliable professional contacts to track issues affecting SaaS and AWS. | Security Lead |
| A.5.7 | Applicable | Threat updates can help prioritize exposed vulnerabilities, phishing and credential abuse. | Security Lead |
| A.5.8 | Applicable | Product and cloud projects need early security requirements and sign-off before deployment. | Engineering Lead |
| A.5.9 | Applicable | The 20 listed assets require verified owners, classification and maintenance as the service changes. | IT Manager |
| A.5.10 | Applicable | Staff handling endpoints, customer data and cloud services need clear acceptable-use rules. | HR Lead |
| A.5.11 | Applicable | Leaving employees or contractors may retain laptops, keys or company information. | HR Lead |
| A.5.12 | Applicable | Customer databases, code and HR records warrant different protections from public marketing. | GRC Lead |
| A.5.13 | Applicable | Support exports and shared documents should carry labels that guide handling decisions. | GRC Lead |
| A.5.14 | Applicable | Customer attachments and supplier exchanges may expose confidential information in transit. | Security Lead |
| A.5.15 | Applicable | Production and HR system access should be restricted to approved business needs. | IT Manager |
| A.5.16 | Applicable | Joiners, movers, leavers and service identities require an accountable lifecycle. | IT Manager |
| A.5.17 | Applicable | Privileged credentials and CI/CD tokens are sensitive and require secure handling. | Security Lead |
| A.5.18 | Applicable | Stale HR permissions and cloud roles create excess access; recertification is necessary. | IT Manager |
| A.5.19 | Applicable | Third-party services process or support customer information and create dependency risk. | Vendor Manager |
| A.5.20 | Applicable | Supplier contracts must address data safeguards, incident escalation and exit obligations relevant to the service. | Legal Lead |
| A.5.21 | Applicable | Cloud platforms, package dependencies and managed services introduce supply-chain exposure. | Vendor Manager |
| A.5.22 | Applicable | Supplier assurance can become stale and service changes can affect exposure. | Vendor Manager |
| A.5.23 | Applicable | AWS responsibilities must be allocated explicitly across Nexora and providers. | Cloud Lead |
| A.5.24 | Applicable | Cloud, endpoint and account incidents need predefined escalation, roles and playbooks. | Security Lead |
| A.5.25 | Applicable | Security events must be evaluated consistently so real incidents are escalated. | Security Lead |
| A.5.26 | Applicable | An affected customer service requires coordinated containment, recovery and communication. | Security Lead |
| A.5.27 | Applicable | Lessons from restore failures, phishing and incidents should inform future controls. | Security Lead |
| A.5.28 | Applicable | Incident investigations require traceable logs and controlled evidence handling. | Security Lead |
| A.5.29 | Applicable | Continuity arrangements must preserve security when normal email or service workflows fail. | Operations Lead |
| A.5.30 | Applicable | SaaS availability depends on planned IT recovery and tested cross-team coordination. | Cloud Lead |
| A.5.31 | Applicable | Customer contracts and potential privacy obligations must be identified by Legal before claiming compliance. | Legal Lead |
| A.5.32 | Applicable | Source code, dependencies and licensed tools require controlled use and rights management. | Legal Lead |
| A.5.33 | Applicable | Approval tickets, security logs and HR records require integrity, retention and controlled access. | GRC Lead |
| A.5.34 | Applicable | Customer and employee records include personal information; safeguards must reflect confirmed obligations. | Legal Lead |
| A.5.35 | Applicable | An assessor independent of control operations should review the proposed ISMS. | GRC Lead |
| A.5.36 | Applicable | Policy adherence needs periodic testing, exception tracking and escalation. | GRC Lead |
| A.5.37 | Applicable | Production operations, restoration and incident handling need current operating instructions. | IT Manager |
| A.6.1 | Applicable | Staff with sensitive production or HR access warrant risk-based lawful screening. | HR Lead |
| A.6.2 | Applicable | Employment terms should define security duties for staff with access to information. | HR Lead |
| A.6.3 | Applicable | Recurring phishing exposure and hybrid work require role-relevant training. | HR Lead |
| A.6.4 | Applicable | An approved HR process is needed to address security policy breaches consistently. | HR Lead |
| A.6.5 | Applicable | Staff leaving or changing roles still have continuing confidentiality responsibilities where applicable. | HR Lead |
| A.6.6 | Applicable | Employees and contractors accessing customer records or code may need confidentiality undertakings. | Legal Lead |
| A.6.7 | Applicable | Hybrid working creates endpoint loss, insecure connectivity and shoulder-surfing risks. | IT Manager |
| A.6.8 | Applicable | Staff need a clear route to report suspicious messages, lost devices and unusual activity. | Security Lead |
| A.7.1 | Applicable | Nexora's own offices need controlled boundaries even though AWS operates provider facilities. | Facilities Lead |
| A.7.2 | Applicable | Badge access and visitor records address unauthorized office entry. | Facilities Lead |
| A.7.3 | Applicable | Workspaces containing equipment and confidential documents need physical protection. | Facilities Lead |
| A.7.4 | Applicable | Office access events should be monitored proportionately and lawfully; confirm arrangements with Facilities. | Facilities Lead |
| A.7.5 | Applicable | Power interruption, fire and local environmental events may disrupt office operations. | Facilities Lead |
| A.7.6 | Applicable | Restricted office or equipment areas need rules for staff and visitors. | Facilities Lead |
| A.7.7 | Applicable | Hybrid work and shared desks can expose unattended paperwork or unlocked screens. | Facilities Lead |
| A.7.8 | Applicable | Office equipment should be placed to reduce unauthorized access and accidental damage. | Facilities Lead |
| A.7.9 | Applicable | Laptops used away from the office can be lost or stolen. | IT Manager |
| A.7.10 | Applicable | Removable media and storage devices can retain restricted data; verify actual media use. | IT Manager |
| A.7.11 | Applicable | Office utilities support connectivity and equipment; provider responsibilities require separate assurance. | Facilities Lead |
| A.7.12 | Applicable | Office network and power cabling may be damaged or interfered with. | Facilities Lead |
| A.7.13 | Applicable | Endpoint and office equipment maintenance must maintain data safeguards. | IT Manager |
| A.7.14 | Applicable | Retired laptops and media may retain customer or employee information. | IT Manager |
| A.8.1 | Applicable | Managed endpoints are a major entry point for malware and data loss. | IT Manager |
| A.8.2 | Applicable | Overprivileged cloud roles and admin credentials can expose production data. | Security Lead |
| A.8.3 | Applicable | Application, HR and support access must enforce authorized information boundaries. | Engineering Lead |
| A.8.4 | Applicable | Source repositories contain proprietary code and may contain sensitive configuration. | Engineering Lead |
| A.8.5 | Applicable | Privileged MFA gaps and persistent tokens increase account compromise exposure. | Security Lead |
| A.8.6 | Applicable | Service availability depends on monitoring and forecasting compute and storage capacity. | Platform Lead |
| A.8.7 | Applicable | Endpoint ransomware and malicious downloads warrant malware defenses and coverage checks. | IT Manager |
| A.8.8 | Applicable | Exposed unpatched production services create the highest simulated residual risk. | Platform Lead |
| A.8.9 | Applicable | Cloud bucket settings and network rules can drift from intended secure baselines. | Cloud Lead |
| A.8.10 | Applicable | Manual HR cleanup and retention gaps can leave unnecessary sensitive records. | Legal Lead |
| A.8.11 | Applicable | Production information used in testing may require approved masking where synthetic data is insufficient. | Engineering Lead |
| A.8.12 | Applicable | Support exports and CI logs can disclose sensitive data or credentials. | Security Lead |
| A.8.13 | Applicable | Existing snapshots do not establish recoverability without representative restore testing. | Cloud Lead |
| A.8.14 | Applicable | Critical SaaS workloads may require redundancy to achieve agreed availability requirements. | Cloud Lead |
| A.8.15 | Applicable | Cloud, application and access logs are needed to reconstruct actions and incidents. | Security Lead |
| A.8.16 | Applicable | Incomplete monitoring coverage can delay detection of suspicious critical-service activity. | Security Lead |
| A.8.17 | Applicable | Consistent clocks support correlation of security logs across hosts and services. | Security Lead |
| A.8.18 | Applicable | Powerful administrative utilities can bypass normal application restrictions. | IT Manager |
| A.8.19 | Applicable | Unapproved software installation on production systems can introduce vulnerabilities or malware. | IT Manager |
| A.8.20 | Applicable | Exposed ingress and broad network permissions create unauthorized access paths. | Network Lead |
| A.8.21 | Applicable | Cloud network service security and availability need defined service requirements and oversight. | Network Lead |
| A.8.22 | Applicable | Separation of public, production and management network zones reduces lateral exposure. | Network Lead |
| A.8.23 | Applicable | Web browsing can expose staff to phishing and malicious downloads. | IT Manager |
| A.8.24 | Applicable | Lost endpoints and stored restricted records require approved encryption and key management. | Security Lead |
| A.8.25 | Applicable | Internal SaaS development needs security controls throughout the delivery lifecycle. | Engineering Lead |
| A.8.26 | Applicable | APIs and customer applications need defined authorization and security requirements. | Engineering Lead |
| A.8.27 | Applicable | Cloud architecture and tenant isolation must be designed around secure boundaries. | Engineering Lead |
| A.8.28 | Applicable | Input handling and authorization flaws warrant secure coding and code review. | Engineering Lead |
| A.8.29 | Applicable | API authorization edge cases should be tested before release. | QA Lead |
| A.8.30 | Not applicable | Draft exclusion: development is assumed internal. Confirm supplier scope and revisit if any outsourced coding is introduced. | Engineering Lead |
| A.8.31 | Applicable | Separate production and testing accounts reduce exposure but must also restrict data flows. | Cloud Lead |
| A.8.32 | Applicable | Normal and emergency production changes require approval and retrospective review. | Engineering Lead |
| A.8.33 | Applicable | Unapproved copies of production records in test must be identified, protected or replaced with synthetic data. | QA Lead |
| A.8.34 | Applicable | Any audit testing should be scoped and approved to avoid impacting live SaaS services. | GRC Lead |

Reference: [BIS Annex A table](https://www.services.bis.gov.in/tmp/LITD23420436_29122022_1.pdf#page=15). [Risk review and mapping recommendations](RISK-REVIEW.md).

Learner task: challenge at least five applicability decisions against the scenario, document your own rationale, identify evidence to request and record a review date. Approval remains pending.
