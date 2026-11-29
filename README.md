# ☁️ Zero-Cost Cloud Platform on Oracle Cloud

> A secure, automated and monitored cloud environment for hosting and testing
> applications, built entirely on Oracle Cloud's **Always Free** tier. Total cost: **$0**.

**Live demo:** [aditi-free-tier.duckdns.org](https://aditi-free-tier.duckdns.org) (the app) | 
               [aditi-grafana.duckdns.org](https://aditi-grafana.duckdns.org) (monitoring login)

![Cost](https://img.shields.io/badge/monthly%20cost-%240-brightgreen)
![Cloud](https://img.shields.io/badge/cloud-Oracle%20Cloud%20Always%20Free-red)
![IaC](https://img.shields.io/badge/IaC-Terraform-7B42BC)
![Containers](https://img.shields.io/badge/containers-Docker-2496ED)
![CI/CD](https://img.shields.io/badge/CI%2FCD-GitHub%20Actions-2088FF)
![Monitoring](https://img.shields.io/badge/monitoring-Prometheus%20%2B%20Grafana-E6522C)

## ⚡ At a glance

| | |
|---|---|
| **Cost** | $0 (billing proof in `docs/screenshots/`) |
| **Deploy time** | Push to GitHub, live in under a minute |
| **Rebuild time** | Network and VM recreated with one Terraform command |
| **Security** | Key-only SSH, fail2ban, HTTPS, private internal ports |
| **Visibility** | Live CPU, memory and disk dashboard |

## 🧭 The problem

Anyone who wants to build, host or test software needs a server. Cloud servers solve that, but they bill every month, even when you are only learning, prototyping or running a small test.
 
That creates three real problems:
 
1. **Cost blocks learning and experimentation.** Students, early-stage founders and small teams often can't justify a recurring bill for something that may only be a prototype.
2. **"Free" usually means "bare".** A free virtual machine on its own is just an empty box. Turning it into something you can trust takes networking, HTTPS, security hardening, deployment automation and monitoring. Most free-tier tutorials stop at "create a VM".
3. **Free tiers have traps.** Capacity runs out, idle servers get reclaimed, accounts can be flagged, and there is no support line. Setups built by hand are hard to recover when something breaks.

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
| VM creation failed with a limit error | Free-tier quota for the VM shape | Checked Compute → Instances, terminated an old unused instance that was still counting toward the free Micro limit, then recreated the VM |
| SSH connection timed out | Internet gateway and route rule were missing | Added the gateway and a `0.0.0.0/0` route |
| CI/CD run failed | `SERVER_HOST` secret held the wrong text | Re-saved it with the IP only |
| Terraform apply failed | Free-tier VCN quota reached | Freed an unused VCN and re-ran |
| 1 GB RAM too tight | Monitoring stack is memory hungry | Added swap and container memory limits |

## ⚠️ Limitations

- Built for **development, testing and demos**, not for production workloads that need guaranteed uptime.
- Free-tier capacity can run out, idle instances may be reclaimed, and there is no customer support.
- A 1 GB VM limits how many services can run at once.
- Terraform currently rebuilds the network and VM; application setup after that still uses the steps below.

## Run it yourself
 
1. Create an Oracle Cloud Always Free account and note your home region.
2. Create the VCN, security list (22, 80, 443) and an Ubuntu 22.04 VM, or use the Terraform code in `terraform/`.
3. SSH in, add swap, install Docker and Nginx, and open ports 80 and 443 in the server firewall.
4. Clone this repo and run `docker compose up -d --build`.
5. Point a free DuckDNS domain at the VM, then run Certbot for HTTPS.
6. Add `SSH_PRIVATE_KEY`, `SERVER_HOST` and `SERVER_USER` as GitHub Actions secrets to enable auto-deploy.
7. In `monitoring/`, create a `.env` file with `GRAFANA_PASSWORD` and `GRAFANA_DOMAIN`, then run `docker compose up -d`.

## Future work

- Alerting from Grafana to email or Slack
- Automated scheduled backups
- Automated tests in the CI pipeline before each deploy
- Terraform-driven server setup so a full rebuild needs no manual steps
  
## 📁 Repo layout
```
├── app.py, Dockerfile, docker-compose.yml   # the app
├── monitoring/                              # Prometheus + Grafana
├── terraform/                               # network and VM as code
├── .github/workflows/deploy.yml             # CI/CD pipeline
└── docs/screenshots/                        # proof
```

**Built by Aditi** | B.Tech Computer Science Engineering (Cloud Computing) | [GitHub: aditiw035](https://github.com/aditiw035)
