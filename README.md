<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/WTavasi/WTavasi/output/terminal-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/WTavasi/WTavasi/output/terminal-light.svg" />
  <img width="100%" alt="Terminal: wyclef@github boots and runs neofetch. Final-year Computer Science and Informatics student seeking cloud, DevOps and networking roles, available January 2027, with live GitHub stats and top languages." src="https://raw.githubusercontent.com/WTavasi/WTavasi/output/terminal-dark.svg" />
</picture>

<p align="center">
  <a href="https://www.linkedin.com/in/WyclefTavasi"><img src="https://img.shields.io/badge/LinkedIn-Wyclef_Tavasi-6E40C9?style=for-the-badge&logo=linkedin&logoColor=FFFFFF&labelColor=2EA043" alt="LinkedIn" /></a>
  <a href="mailto:wycleftavasi@gmail.com"><img src="https://img.shields.io/badge/Email-wycleftavasi%40gmail.com-6E40C9?style=for-the-badge&logo=gmail&logoColor=FFFFFF&labelColor=2EA043" alt="Email" /></a>
</p>

<p align="center"><b>Final-year Computer Science &amp; Informatics student building cloud infrastructure and secure backends.<br />Open to Cloud, DevOps and Networking roles from January 2027.</b></p>

### Featured projects

<!-- BEGIN featured -->
<p align="center">
<a href="https://github.com/WTavasi/elder-emergency-escalation"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/WTavasi/WTavasi/output/project-mzazicare-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/WTavasi/WTavasi/output/project-mzazicare-light.svg" />
  <img width="100%" alt="MzaziCare: Real-time emergency escalation for elders at home (final-year project). 1,450 automated tests. Escalates 57 ms after a missed deadline. Built with NestJS, PostgreSQL, Redis, Flutter, Docker." src="https://raw.githubusercontent.com/WTavasi/WTavasi/output/project-mzazicare-dark.svg" />
</picture></a>
<br /><a href="https://github.com/WTavasi/elder-emergency-escalation">MzaziCare source code</a>
</p>

<p align="center">
<a href="https://github.com/WTavasi/Jamo"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/WTavasi/WTavasi/output/project-jamo-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/WTavasi/WTavasi/output/project-jamo-light.svg" />
  <img width="100%" alt="Jamo: Security-first personal finance app for iPhone. 220+ backend tests. Every change scanned for secrets, unsafe code and vulnerable packages. Built with SwiftUI, NestJS, PostgreSQL, Vault, Docker." src="https://raw.githubusercontent.com/WTavasi/WTavasi/output/project-jamo-dark.svg" />
</picture></a>
<br /><a href="https://github.com/WTavasi/Jamo">Jamo source code</a>
</p>

<p align="center">
<a href="https://github.com/WTavasi/AgentHive"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/WTavasi/WTavasi/output/project-agenthive-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/WTavasi/WTavasi/output/project-agenthive-light.svg" />
  <img width="100%" alt="AgentHive: A distributed system you can break: crash a server and watch its agents recover. After a crash, 31% of agents had to move, against 73% with plain hashing. 56 automated tests. Built with Python, FastAPI, Redis, Docker, Kubernetes." src="https://raw.githubusercontent.com/WTavasi/WTavasi/output/project-agenthive-dark.svg" />
</picture></a>
<br /><a href="https://github.com/WTavasi/AgentHive">AgentHive source code</a> · <a href="https://agenthive-static.vercel.app/">AgentHive live demo</a>
</p>
<!-- END featured -->

<details>
<summary>Project details: what each one does, results and live commit counts</summary>

<!-- BEGIN projects -->
<pre>
<b>$ man mzazicare</b>

<b>PROJECT</b>
    MzaziCare: emergency help for elders at home (final-year project)

<b>WHAT IT DOES</b>
    One SOS press escalates from caregiver to family to emergency services until someone accepts.
    Severity is scored from five weighted factors, with an SMS fallback when push fails, live
    updates and a full audit trail.

<b>RESULTS</b>
    + 1,450 automated tests, 12 of 12 system tests
    + escalates 57 ms after an unanswered deadline
    + care circle sees live updates in 16 ms

<b>BUILT WITH</b>
    NestJS, PostgreSQL, Redis + BullMQ, WebSockets, Flutter, React, Docker, GitHub Actions

<b>LINKS</b>
    <a href="https://github.com/WTavasi/elder-emergency-escalation">source code</a> · 289 commits · pushed 2026-11-26
</pre>

<pre>
<b>$ man jamo</b>

<b>PROJECT</b>
    Jamo: everything you own and owe, in one private place (personal project, iOS)

<b>WHAT IT DOES</b>
    A Kenya-first personal finance app for iPhone, built security-first: sign-up, sign-in, devices
    and recovery came first, then accounts, transactions, goals and multiple currencies. Every
    request is signed with the phone&#x27;s own key, the app is locked with a PIN or Face ID, new devices
    wait 24 hours before changing security settings, and three recovery paths cover a lost phone,
    authenticator or password. It grew out of FinaTrack, my first UIKit app.

<b>RESULTS</b>
    + CI scans secrets, code, dependencies and images (gitleaks, Semgrep, OSV, Trivy)
    + end-to-end sign-up and sign-in test against the full Docker stack
    + 220+ backend tests with coverage thresholds

<b>BUILT WITH</b>
    Swift, SwiftUI, NestJS, PostgreSQL, Prisma, Redis, Vault, Docker, GitHub Actions

<b>LINKS</b>
    <a href="https://github.com/WTavasi/Jamo">source code</a> · 37 commits · pushed 2026-12-22
</pre>

<pre>
<b>$ man agenthive</b>

<b>PROJECT</b>
    AgentHive: crash a server and see who forgets (distributed systems)

<b>WHAT IT DOES</b>
    Each agent&#x27;s memories sit in the RAM of one server, chosen by a consistent hash ring. When
    servers join, leave or crash, a reconciler hands agents over live or restores them from Redis
    snapshots. It runs as local processes, Docker containers or Kubernetes pods with autoscaling,
    and grew out of my consistent hashing load balancer, which is still inside.

<b>RESULTS</b>
    + one of 3 pods crashed: 31% of agents moved, against 73% with hash(id) % N
    + no failed requests in a local stress test with a crash and a new pod
    + 56 tests: 21 for AgentHive, 35 for the load balancer

<b>BUILT WITH</b>
    Python, FastAPI, Flask, WebSockets, Redis, Docker, Kubernetes, Prometheus, JavaScript

<b>LINKS</b>
    <a href="https://github.com/WTavasi/AgentHive">source code</a> · 24 commits · pushed 2026-12-23
    <a href="https://agenthive-static.vercel.app/">live demo</a>
</pre>
<!-- END projects -->

</details>

### Experience

- **Software Engineering Associate, Webmasters KE** (Apr to Dec 2026): built the MzaziCare panic button, voice-triggered alerts, automatic escalation and the login flows.
- **Software Development &amp; IT Support Intern, Delta Creative Solutions** (Jan to Mar 2026): ran apps in Docker on AWS (EC2, S3), monitored with Grafana, took on-call turns, and automated reports that turned two-week delays into early delivery.

### Tech stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/WTavasi/WTavasi/output/stack-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/WTavasi/WTavasi/output/stack-light.svg" />
  <img width="100%" alt="Tech stack. Languages: Python, TypeScript, JavaScript, C++, Swift, HTML, CSS; also Java, Go, Kotlin, C, C#, Dart, Bash, PowerShell. Cloud and DevOps: AWS, Azure, Docker, Kubernetes, Terraform, Ansible, GitHub Actions, GitLab CI, Jenkins, Git, Grafana. Systems: Linux, Ubuntu, Red Hat, Kali. Networking: Cisco routing and switching, VLANs, TCP/IP, DNS, DHCP. Backend and data: Node.js, NestJS, Flask, FastAPI, PostgreSQL, MySQL, MongoDB, Redis, Firebase. Mobile and web: iOS, Flutter, Android Studio, React. Tools: VS Code, Postman, Figma, CMake, Jest, Arduino." src="https://raw.githubusercontent.com/WTavasi/WTavasi/output/stack-dark.svg" />
</picture>

### GitHub activity

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/WTavasi/WTavasi/output/streak-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/WTavasi/WTavasi/output/streak-light.svg" />
  <img width="100%" alt="Contribution streak in a terminal: total contributions, current streak, longest streak and the last 30 days" src="https://raw.githubusercontent.com/WTavasi/WTavasi/output/streak-dark.svg" />
</picture>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/WTavasi/WTavasi/output/snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/WTavasi/WTavasi/output/snake.svg" />
  <img width="100%" alt="A snake eating my contribution graph" src="https://raw.githubusercontent.com/WTavasi/WTavasi/output/snake.svg" />
</picture>

### More about me

<details>
<summary><b>More projects</b></summary>

<!-- BEGIN more-projects -->
<pre>
<a href="https://github.com/WTavasi/Tastify">tastify</a>           world food explorer: 53 dishes, smart search, 245 tests, WCAG 2.2 AA checks in CI
                  Node.js, Express, SQLite, JavaScript, Playwright
<a href="https://github.com/WTavasi/3D-Solar-Navigator">solar-navigator</a>   interactive 3D Solar System, graphics from scratch (team; I ran testing and CI)
                  C++17, CMake, CTest, GitHub Actions
<a href="https://github.com/WTavasi/ThaliaMH">thalia</a>            mental health awareness site (school group project)
                  React 19, React Router 7, Vite
<a href="https://github.com/WTavasi/MataPredict">matapredict</a>       matatu overcrowding prediction (team)
                  Python, scikit-learn, Streamlit
                  <a href="https://matapredict-5seiycsqmwbumdomwionkh.streamlit.app/">live demo</a>
<a href="https://github.com/WTavasi/computing-for-bioinformatics">bioinformatics</a>    fetching gene sequences and BFS/DFS on gene networks
                  Python, Biopython, Jupyter
                  <a href="https://colab.research.google.com/github/WTavasi/computing-for-bioinformatics/blob/main/166082_sequences.ipynb">open in Colab</a>
<a href="https://github.com/WTavasi/FleaMart">fleamart</a>          store for student businesses (team)
                  Java, MySQL, JDBC
</pre>
<!-- END more-projects -->

</details>

<details>
<summary><b>Currently working on</b></summary>

<!-- BEGIN ps -->
<pre>
STATUS     LAST UPDATE   PROJECT
building   2026-11-26    <a href="https://github.com/WTavasi/elder-emergency-escalation">elder-emergency-escalation</a>  <i># final-year project: real-time escalation engine</i>
uploading  -             kubernetes-deployment  <i># multi-service e-commerce app; repo soon</i>
building   2026-12-22    <a href="https://github.com/WTavasi/Jamo">jamo</a>  <i># security-first iPhone finance app; now adding money features</i>
building   2026-12-23    <a href="https://github.com/WTavasi/AgentHive">agenthive</a>  <i># distributed systems demo on a hash ring</i>
building   2026-12-25    <a href="https://github.com/WTavasi/Tastify">tastify</a>  <i># adding more dishes</i>
</pre>
<!-- END ps -->

</details>

<details>
<summary><b>My journey (a git log, with a music branch)</b></summary>

<pre>
* <b>e3a91f0</b> (<b>HEAD -&gt; main</b>) 2027-01 open to cloud roles
* <b>7c3d1b4</b> 2026-12 BSc ICS coursework complete
* <b>5e8a0c7</b> 2026-09 AWS Academy cloud security
* <b>4b1f9e2</b> 2026-04 Webmasters KE: MzaziCare SOS
* <b>3b2f9d1</b> 2026-01 intern, Delta Creative: AWS
* <b>2d71c0a</b> 2025    Cisco CCNA track, Apple Swift
* <b>1e4f7b2</b> 2023-10 Cisco IT Essentials
| * <b>9f2c6a1</b> (<b>music</b>) 2023 principal clarinet
| * <b>61c2b7f</b> 2022-12 clarinet mentor, 13 students
| * <b>4f8e1a3</b> 2021 led a ~50-piece school band
|/
* <b>0a1b2c3</b> init: Nairobi, Kenya
</pre>

<details>
<summary>Full story: roles, dates and what I did</summary>

<pre>
2027-01  Available for full-time cloud, DevOps and
         networking roles.
2026-12  Coursework complete for the BSc in
         Informatics and Computer Science
         (Strathmore University).
2026-09  AWS Academy Graduate: Cloud Foundations
         (June) and Cloud Security Foundations.
2026-04  Software Engineering Associate, Webmasters
         KE: built the MzaziCare panic button,
         voice-triggered alerts, auto escalation and
         the login flows.
2026-01  Software Development &amp; IT Support Intern,
         Delta Creative Solutions: apps in Docker on
         AWS (EC2, S3), Grafana monitoring, on-call,
         and automated reports that turned two-week
         delays into early delivery.
music    Principal clarinet in two orchestras.
         Clarinet mentor to 13 students across
         Nairobi schools. Led a school band of about
         50 to national level and the State House
         winners' gala.
</pre>
</details>

</details>

<details>
<summary><b>Certifications and training</b></summary>

<pre>
certifications/
├── aws-academy/
│   ├── cloud-foundations
│   └── cloud-security-foundations
├── cisco-netacad/
│   ├── ccna-1-introduction-to-networks
│   ├── ccna-2-switching-routing-wireless
│   ├── ccna-3-enterprise-security-automation
│   └── it-essentials
├── apple/
│   └── ios-app-development-with-swift
└── languages/
    └── dele-a1-spanish

4 directories, 8 files
</pre>

</details>

<details>
<summary><b>What's next</b></summary>

<pre>
now        studying for AWS Solutions Architect Associate
soon       publishing my Kubernetes deployment project
next       deploying a project on AWS with Terraform and CI/CD
Jan 2027   starting full-time in cloud / DevOps / networking
</pre>

</details>

<details>
<summary><b>Outside of code</b></summary>

```text
music   Classically trained clarinetist. I compose, arrange and produce, and 
        perform with orchestras and live bands.
film    Star Wars (the prequels, specifically) and The Hunger Games, books included.
art     Visual art and design; always exploring something new.
```

</details>
