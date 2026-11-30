# ☁️ Zero-Cost Cloud Platform on Oracle Cloud

> A secure, automated and monitored cloud environment for hosting and testing
> applications, built entirely on Oracle Cloud's **Always Free** tier. Total cost: **$0**.

**Live demo:** [aditi-free-tier.duckdns.org](https://aditi-free-tier.duckdns.org) (interactive dashboard) | 
               [aditi-grafana.duckdns.org](https://aditi-grafana.duckdns.org) (monitoring login)

The demo is an interactive dashboard: live server stats read from the real VM, a clickable architecture map, and a deploy pipeline simulator.

![Cost](https://img.shields.io/badge/monthly%20cost-%240-brightgreen)
![Cloud](https://img.shields.io/badge/cloud-Oracle%20Cloud%20Always%20Free-red)
![IaC](https://img.shields.io/badge/IaC-Terraform-7B42BC)
![Containers](https://img.shields.io/badge/containers-Docker-2496ED)
![CI/CD](https://img.shields.io/badge/CI%2FCD-GitHub%20Actions-2088FF)
![Monitoring](https://img.shields.io/badge/monitoring-Prometheus%20%2B%20Grafana-E6522C)

## ⚡ At a glance

| | |
|---|---|
| **Cost** | $0 (billing proof in the proof section below) |
| **Deploy time** | Push to GitHub, live in about a minute |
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
| App | Flask, Docker, Docker Compose | Interactive dashboard with live server stats |
| Web | Nginx, Let's Encrypt, DuckDNS | HTTPS with auto-renewing certificate |
| CI/CD | GitHub Actions | Auto-deploy on every push to `main` |
| Monitoring | Prometheus, Node Exporter, Grafana | Live server health dashboard |
| IaC | Terraform | Network and VM defined as code |
| Security | fail2ban, iptables, unattended-upgrades | Attack blocking, auto security patches |
| Recovery | Boot volume backup, all config in Git | Rebuildable if the server is lost |

## 📸 Proof

| Area | Evidence |
|---|---|
| Network | <img width="1918" height="898" alt="vcn" src="https://github.com/user-attachments/assets/29f46f11-0a8a-4c3a-a3a6-c0db262b6e7d" /> |
| HTTPS | <img width="959" height="511" alt="Screenshot 2026-11-30 153245" src="https://github.com/user-attachments/assets/400c734f-d730-4c5c-b647-c3b29916794a" /> |
| CI/CD | <img width="959" height="509" alt="actions-green" src="https://github.com/user-attachments/assets/d4fabaa0-0b1a-4b60-964d-d0f17af4166d" /> |
| Monitoring | <img width="959" height="509" alt="grafana-dashboard" src="https://github.com/user-attachments/assets/b4d0a8b0-fbef-4254-b3bb-ccf09f788763" /> |
| Terraform | <img width="1918" height="898" alt="terraform-apply" src="https://github.com/user-attachments/assets/69666d6f-118c-4053-b57f-bf38dfc63d33" /> |
| Security | <img width="791" height="199" alt="security-checks" src="https://github.com/user-attachments/assets/9d3a884d-ac58-45e2-bda3-defcf9cc74d3" /> |
| $0 cost | <img width="2481" height="2410" alt="billing-zero" src="https://github.com/user-attachments/assets/976f3090-7075-44d0-8148-a8c4379fad2c" /> |

## 🔒 Security highlights
- Password login disabled, SSH keys only
- fail2ban recorded **876 failed login attempts and banned 34 IPs** within the first few days, showing how fast a public server gets scanned
- App and Grafana listen on `127.0.0.1` only and are reachable only through Nginx
- Dedicated deploy key for CI/CD, stored as a GitHub secret and never in the repo
- Automatic security updates enabled

## Real-world value
 
This project is a **reusable blueprint**, not a one-off demo.
 
- **Students and learners** get a free, realistic environment to practise cloud, DevOps and security skills on without a credit card bill.
- **Startups and solo founders** can run dev, staging and demo environments at no cost while they validate an idea, with the same practices (HTTPS, CI/CD, monitoring) used in real companies.
- **Small teams** get a shared test server that deploys automatically, so testing doesn't depend on someone manually copying files.
- **Cost-conscious engineering (FinOps):** it shows how to design inside a hard spending limit and add budget alerts, a habit that carries over to paid cloud accounts.
- **Disaster-ready by design:** because free tiers have no support, everything is scripted, versioned and backed up, so the whole environment can be rebuilt quickly.

## ⚠️ Limitations

- Built for **development, testing and demos**, not for production workloads that need guaranteed uptime.
- Free-tier capacity can run out, idle instances may be reclaimed, and there is no customer support.
- A 1 GB VM limits how many services can run at once.
- Terraform currently rebuilds the network and VM; application setup after that still uses the steps below.

## 🛠️ Run it yourself

1. Create an Oracle Cloud Always Free account and note your home region.
2. Create the VCN, security list (22, 80, 443) and an Ubuntu 22.04 VM, or use the Terraform code in `terraform/`.
3. SSH in, add swap, install Docker and Nginx, and open ports 80 and 443 in the server firewall.
4. Clone this repo and run `docker compose up -d --build`.
5. Point a free DuckDNS domain at the VM, then run Certbot for HTTPS.
6. Add `SSH_PRIVATE_KEY`, `SERVER_HOST` and `SERVER_USER` as GitHub Actions secrets to enable auto-deploy.
7. In `monitoring/`, create a `.env` file with `GRAFANA_PASSWORD` and `GRAFANA_DOMAIN`, then run `docker compose up -d`.

├── app.py                      # Flask app
├── requirements.txt
├── Dockerfile
├── docker-compose.yml          # app container
├── .github/workflows/deploy.yml  # CI/CD pipeline
├── monitoring/
│   ├── docker-compose.yml      # Prometheus, Node Exporter, Grafana
│   └── prometheus.yml
├── terraform/
│   ├── main.tf                 # VCN, subnet, gateway, firewall, VM
│   └── outputs.tf
└── docs/screenshots/           # proof images

**Built by Aditi** | B.Tech Computer Science Engineering (Cloud Computing) | [GitHub: aditiw035](https://github.com/aditiw035)
