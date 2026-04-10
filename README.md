\# 🛡️ QRadar Custom Offense Rules



Custom IBM QRadar SIEM rules deployed via REST API for detecting security threats on Windows Server environments.



\## 📋 Overview



This repository contains 10 custom offense rules for IBM QRadar SIEM.

Rules are written in JSON format and deployed automatically via QRadar REST API.



\## 🏗️ Repository Structure

qradar-custom-rules/

├── rules/                  # JSON rule definitions

│   ├── rule\_01\_new\_user\_created.json

│   ├── rule\_02\_admin\_group\_add.json

│   ├── rule\_03\_brute\_force.json

│   ├── rule\_04\_successful\_logon\_after\_failures.json

│   ├── rule\_05\_account\_enabled.json

│   ├── rule\_06\_account\_deleted.json

│   ├── rule\_07\_rdp\_logon.json

│   ├── rule\_08\_after\_hours\_logon.json

│   ├── rule\_09\_account\_lockout.json

│   └── rule\_10\_audit\_log\_cleared.json

├── scripts/

│   └── deploy\_rules.py     # API deployment script

└── README.md

\## 🚨 Rules List



| # | Rule Name | Event ID | Severity |

|---|-----------|----------|----------|

| 1 | New Local User Created | 4720 | High |

| 2 | User Added to Administrators Group | 4728/4732 | Critical |

| 3 | Brute Force Login Attempt | 4625 | High |

| 4 | Successful Logon After Failures | 4624+4625 | Critical |

| 5 | User Account Enabled | 4722 | Medium |

| 6 | User Account Deleted | 4726 | High |

| 7 | RDP Logon Detected | 4624 (Type 10) | High |

| 8 | Logon Outside Business Hours | 4624 | Medium |

| 9 | Multiple Accounts Locked Out | 4740 | High |

| 10 | Audit Log Cleared | 1102 | Critical |



\## 🚀 Deployment



\### Requirements

\- Python 3.x

\- `requests` library

\- QRadar API Token



\### Setup



```bash

pip install requests

```



\### Deploy Rules to QRadar



```bash

python scripts/deploy\_rules.py

```



\## 🔧 Environment



\- \*\*SIEM:\*\* IBM QRadar

\- \*\*Log Source:\*\* Windows Server (Hyper-V)

\- \*\*Deployment:\*\* REST API (SEC Token Auth)



\## 👤 Author



\*\*Jasur Haji\*\*  

Security Operations | SIEM Engineering

