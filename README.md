# ☁️ Zero-Cost Cloud Platform on Oracle Cloud

> A secure, automated and monitored cloud environment for hosting and testing
> applications, built entirely on Oracle Cloud's **Always Free** tier. Total cost: **$0**.

Built as an internship project. Live demo: https://aditi-free-tier.duckdns.org *(add only if you keep it running)*

## ⚡ At a glance

| | |
|---|---|
| **Cost** | $0 (billing proof in `docs/screenshots/`) |
| **Deploy time** | Push to GitHub, live in under a minute |
| **Rebuild time** | Network and VM recreated with one Terraform command |
| **Security** | Key-only SSH, fail2ban, HTTPS, private internal ports |
| **Visibility** | Live CPU, memory and disk dashboard |

## 🧭 The problem

Teams need a place to deploy and test applications, but paid cloud servers add
recurring costs that are hard to justify for development and testing.
This project shows a complete, production-style workflow can run at zero cost.

## 🏗️ Architecture

```mermaid
flowchart LR
  Dev["Developer"] -->|"git push"| GH["GitHub"]
  GH -->|"GitHub Actions deploy over SSH"| VM
  User["Users"] -->|"HTTPS 443"| NGINX
  TF["Terraform"] -.->|"builds"| VCN
  subgraph OCI["Oracle Cloud Always Free"]
    subgraph VCN["VCN 10.0.0.0/16, ports 22 / 80 / 443 only"]
      subgraph VM["Ubuntu 22.04 VM"]
        NGINX["Nginx + Let's Encrypt"] --> APP["Flask app in Docker"]
        NGINX --> GRAF["Grafana"]
        GRAF --> PROM["Prometheus"]
        PROM --> NODE["Node Exporter"]
      end
    end
  end
```

**In plain words:** users reach Nginx over HTTPS. Nginx passes traffic to the app
or to Grafana, which are hidden from the internet. When code is pushed to GitHub,
a pipeline updates the server automatically. Prometheus watches the server's health
and Grafana draws it.

## 🧰 What was built

| Layer | Tools | What it does |
|---|---|---|
| Network | OCI VCN, subnet, internet gateway, security list | Private network, only ports 22, 80, 443 open |
| Server | Ubuntu 22.04, VM.Standard.E2.1.Micro | Free VM, key-only login, 2 GB swap |
| App | Flask, Docker, Docker Compose | Containerised demo app |
| Web | Nginx, Let's Encrypt, DuckDNS | HTTPS with auto-renewing certificate |
| CI/CD | GitHub Actions | Auto-deploy on every push to `main` |
| Monitoring | Prometheus, Node Exporter, Grafana | Live server health dashboard |
| IaC | Terraform | Network and VM defined as code |
| Security | fail2ban, iptables, unattended-upgrades | Attack blocking, auto security patches |
| Recovery | Boot volume backup, all config in Git | Rebuildable if the server is lost |

## 📸 Proof

| Area | Evidence |
|---|---|
| Network | ![VCN](docs/screenshots/vcn.png) |
| HTTPS | ![HTTPS](docs/screenshots/site-https.png) |
| CI/CD | ![Actions](docs/screenshots/actions-green.png) |
| Monitoring | ![Grafana](docs/screenshots/grafana-dashboard.png) |
| Terraform | ![Apply](docs/screenshots/terraform-apply.png) |
| Security | ![Checks](docs/screenshots/security-checks.png) |
| $0 cost | ![Billing](docs/screenshots/billing-zero.png) |

## 🔒 Security highlights
- Password login disabled, SSH keys only
- fail2ban blocked **[3] IPs after [206] failed login attempts** within the first day, showing how fast public servers get scanned
- App and Grafana listen on `127.0.0.1` only and are reachable only through Nginx
- Dedicated deploy key for CI/CD, stored as a GitHub secret and never in the repo
- Automatic security updates enabled

## 🧗 Challenges and what I learned

| Problem | Cause | Fix |
|---|---|---|
| VM creation failed with a limit error | Free-tier quota for the VM shape | [what you did] |
| SSH connection timed out | Internet gateway and route rule were missing | Added the gateway and a `0.0.0.0/0` route |
| CI/CD run failed | `SERVER_HOST` secret held the wrong text | Re-saved it with the IP only |
| Terraform apply failed | Free-tier VCN quota reached | Freed an unused VCN and re-ran |
| 1 GB RAM too tight | Monitoring stack is memory hungry | Added swap and container memory limits |

## ⚠️ Limitations
Free-tier capacity can run out, idle instances can be reclaimed, there is no
customer support, and a 1 GB VM suits development and testing, not production.
Mitigation: everything is scripted, versioned in Git and backed up, so it can be
rebuilt quickly.

## 🌍 Why this matters
- **Cuts the cost barrier:** small teams, startups and students can run a real
  dev/test environment without a cloud bill.
- **A reusable blueprint:** the repo is a worked example of network, containers,
  HTTPS, CI/CD, monitoring and Infrastructure as Code on a free tier.
- **Shows secure defaults:** key-only access, private services and automatic patching
  are included from day one, not added later.
- **Teaches by doing:** every step is documented with evidence, so others can follow it.

## 🚀 Future work
Alerting from Grafana, automated backups, a load balancer, and running the
Selenium test suite inside the pipeline.

## 📁 Repo layout
```
├── app.py, Dockerfile, docker-compose.yml   # the app
├── monitoring/                              # Prometheus + Grafana
├── terraform/                               # network and VM as code
├── .github/workflows/deploy.yml             # CI/CD pipeline
└── docs/screenshots/                        # proof
```
