# Zero-Cost Cloud Infrastructure on Oracle Cloud

![Cost](https://img.shields.io/badge/monthly%20cost-%240-brightgreen)
![Cloud](https://img.shields.io/badge/cloud-Oracle%20Cloud%20Always%20Free-red)
![IaC](https://img.shields.io/badge/IaC-Terraform-7B42BC)
![Containers](https://img.shields.io/badge/containers-Docker-2496ED)
![CI/CD](https://img.shields.io/badge/CI%2FCD-GitHub%20Actions-2088FF)
![Monitoring](https://img.shields.io/badge/monitoring-Prometheus%20%2B%20Grafana-E6522C)

> A secure, automated and monitored cloud environment, built entirely inside Oracle Cloud's Always Free tier. Total bill: **$0**.

**Live demo:** [aditi-free-tier.duckdns.org](https://aditi-free-tier.duckdns.org) (the app) | [aditi-grafana.duckdns.org](https://aditi-grafana.duckdns.org) (monitoring login)

---

## The problem

Anyone who wants to build, host or test software needs a server. Cloud servers solve that, but they bill every month, even when you are only learning, prototyping or running a small test.

That creates three real problems:

1. **Cost blocks learning and experimentation.** Students, early-stage founders and small teams often can't justify a recurring bill for something that may only be a prototype.
2. **"Free" usually means "bare".** A free virtual machine on its own is just an empty box. Turning it into something you can trust takes networking, HTTPS, security hardening, deployment automation and monitoring. Most free-tier tutorials stop at "create a VM".
3. **Free tiers have traps.** Capacity runs out, idle servers get reclaimed, accounts can be flagged, and there is no support line. Setups built by hand are hard to recover when something breaks.

## The goal

Prove that a **production-style environment** (not just a single VM) can be designed, secured, automated and monitored with **zero infrastructure spend**, and that it can be **rebuilt from code** if it is ever lost.

---

## What I built

| Layer | What it does | Tools |
|---|---|---|
| **Network** | Private network with a public subnet, internet gateway, route table and a firewall that only allows ports 22, 80 and 443 | OCI VCN, security lists |
| **Compute** | One Always Free Ubuntu 22.04 VM, key-only SSH login, 2 GB swap added to cope with 1 GB RAM | OCI VM.Standard.E2.1.Micro |
| **Containers** | The web app runs in a Docker container, started with one command | Docker, Docker Compose, Flask, Gunicorn |
| **Web and HTTPS** | Nginx reverse proxy with free, auto-renewing HTTPS certificates | Nginx, Let's Encrypt (Certbot), DuckDNS |
| **CI/CD** | Every push to `main` automatically deploys to the server | GitHub Actions, SSH deploy key |
| **Monitoring** | Live dashboards for CPU, memory, disk, network and uptime | Prometheus, Node Exporter, Grafana |
| **Infrastructure as Code** | The network and VM can be recreated with one command | Terraform |
| **Security** | Intrusion blocking, private internal ports, automatic security updates, backups | fail2ban, iptables, unattended-upgrades, boot volume backup |
| **Cost control** | Budget alert that warns if spend ever reaches $1 | OCI Budgets |

---

## Architecture

```
  Developer ──git push──▶ GitHub ──GitHub Actions──▶ SSH deploy ─┐
                                                                 │
  Users ──HTTPS (443)──▶ Internet Gateway                        │
                              │                                  │
  ┌───────────── VCN 10.0.0.0/16 ──────────────────────────────┐ │
  │  Public subnet 10.0.0.0/24                                 │ │
  │  ┌──────────────────────────────────────────────────────┐  │ │
  │  │  Ubuntu 22.04 VM  (Always Free, 1 GB RAM + 2 GB swap)│◀─┼─┘
  │  │                                                      │  │
  │  │   Nginx :80/:443  (HTTPS, reverse proxy)             │  │
  │  │     ├─▶ Docker: Flask app        (127.0.0.1:5000)    │  │
  │  │     └─▶ Docker: Grafana          (127.0.0.1:3000)    │  │
  │  │                                                      │  │
  │  │   Docker: Prometheus + Node Exporter (internal only) │  │
  │  │   fail2ban | key-only SSH | auto security updates    │  │
  │  └──────────────────────────────────────────────────────┘  │
  │  Security list: only ports 22, 80, 443 open                │
  └────────────────────────────────────────────────────────────┘

  Terraform recreates the network and VM as code.
  Backups: boot volume backup + all configs stored in this repo.
```

**How it flows:** code is pushed to GitHub, GitHub Actions logs in to the server and redeploys the container, and users reach the app over HTTPS through Nginx. Prometheus collects server metrics and Grafana draws them. The app and Grafana listen only on the server itself, so the only way in is through Nginx.

---

## Results

- **$0 total cost**, verified on the OCI billing page, with a $1 budget alert as a safety net.
- **Auto-deploy in under a minute** from `git push` to the live site.
- **HTTPS with automatic renewal**, verified with a renewal dry run.
- **Uptime:** all four containers ran continuously for 14 to 20 hours without a restart at the time of the final check.
- **Real attacks blocked:** within the first day, fail2ban recorded over 200 failed SSH login attempts from automated scanners and banned the offending IPs. Password login is disabled, so only my key works.
- **Rebuildable:** the network and VM were created and destroyed with Terraform (`apply` and `destroy`) without touching the live environment.

---

## Proof (screenshots)

### Network and compute
| | |
|---|---|
| ![VCN](docs/screenshots/vcn.png) | ![Ingress rules](docs/screenshots/ingress-rules.png) |
| VCN with public subnet | Firewall: only 22, 80, 443 open |
| ![Route rules](docs/screenshots/route-rules.png) | ![VM running](docs/screenshots/vm-running.png) |
| Route to the internet gateway | Always Free VM running |

### Server and containers
| | |
|---|---|
| ![Swap](docs/screenshots/swap.png) | ![Docker](docs/screenshots/docker-ps.png) |
| 2 GB swap for a 1 GB server | All four containers up |

### HTTPS, CI/CD and monitoring
| | |
|---|---|
| ![Site HTTPS](docs/screenshots/site-https.png) | ![Certbot](docs/screenshots/certbot-renew.png) |
| App served over HTTPS | Certificate auto-renewal check |
| ![Actions](docs/screenshots/actions-green.png) | ![Auto deploy](docs/screenshots/auto-deploy-proof.png) |
| Successful GitHub Actions deploy | Change pushed, live site updated |
| ![Grafana HTTPS](docs/screenshots/grafana-https.png) | ![Dashboard](docs/screenshots/grafana-dashboard.png) |
| Grafana served over HTTPS | Live CPU, memory, disk dashboard |

### Terraform
| | |
|---|---|
| ![Plan](docs/screenshots/terraform-plan.png) | ![Apply](docs/screenshots/terraform-apply.png) |
| `terraform plan` | `terraform apply` |
| ![Destroy](docs/screenshots/terraform-destroy.png) | |
| `terraform destroy` | |

### Security and cost
| | |
|---|---|
| ![Security checks](docs/screenshots/security-checks.png) | ![fail2ban](docs/screenshots/fail2ban.png) |
| Key-only SSH, private internal ports | fail2ban active |
| ![Backup](docs/screenshots/boot-backup.png) | ![Billing](docs/screenshots/billing-zero.png) |
| Boot volume backup | $0 on the billing page |
| ![Budget](docs/screenshots/budget.png) | |
| $1 budget alert | |

---

## Challenges and how I solved them

| Problem | Cause | Fix |
|---|---|---|
| VM creation failed with a service-limit error | Free-tier compute limit | Checked the limits page and existing instances before retrying |
| SSH connection timed out | Subnet had no route to an internet gateway | Added the gateway and a `0.0.0.0/0` route rule |
| Server froze during updates | Interactive prompt blocked the terminal | Used non-interactive installs for all later steps |
| App unreachable after adding Nginx | Port conflict | Bound the app to `127.0.0.1` so Nginx owns the public ports |
| First CI/CD run failed | A deploy secret held the wrong host value | Re-saved the secret and re-ran the pipeline |
| Only 1 GB of RAM | Docker, Prometheus and Grafana together are memory-hungry | Added 2 GB swap and set a memory limit on every container |
| Terraform key generation failed | Cloud Shell runs in FIPS mode and blocks ed25519 keys | Switched to an RSA key |
| Terraform apply hit a quota error | Account VCN limit was reached | Removed an unused VCN, then applied successfully |

---

## Real-world value

This project is a **reusable blueprint**, not a one-off demo.

- **Students and learners** get a free, realistic environment to practise cloud, DevOps and security skills on without a credit card bill.
- **Startups and solo founders** can run dev, staging and demo environments at no cost while they validate an idea, with the same practices (HTTPS, CI/CD, monitoring) used in real companies.
- **Small teams** get a shared test server that deploys automatically, so testing doesn't depend on someone manually copying files.
- **Cost-conscious engineering (FinOps):** it shows how to design inside a hard spending limit and add budget alerts, a habit that carries over to paid cloud accounts.
- **Disaster-ready by design:** because free tiers have no support, everything is scripted, versioned and backed up, so the whole environment can be rebuilt quickly.

---

## Limitations (honest view)

- Built for **development, testing and demos**, not for production workloads that need guaranteed uptime.
- Free-tier capacity can run out, idle instances may be reclaimed, and there is no customer support.
- A 1 GB VM limits how many services can run at once.
- Terraform currently rebuilds the network and VM; application setup after that still uses the steps below.

---

## Run it yourself

1. Create an Oracle Cloud Always Free account and note your home region.
2. Create the VCN, security list (22, 80, 443) and an Ubuntu 22.04 VM, or use the Terraform code in `terraform/`.
3. SSH in, add swap, install Docker and Nginx, and open ports 80 and 443 in the server firewall.
4. Clone this repo and run `docker compose up -d --build`.
5. Point a free DuckDNS domain at the VM, then run Certbot for HTTPS.
6. Add `SSH_PRIVATE_KEY`, `SERVER_HOST` and `SERVER_USER` as GitHub Actions secrets to enable auto-deploy.
7. In `monitoring/`, create a `.env` file with `GRAFANA_PASSWORD` and `GRAFANA_DOMAIN`, then run `docker compose up -d`.

```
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
```

---

## Security notes

- No keys, passwords or tokens are stored in this repo. Deploy credentials live in GitHub Actions secrets, and the Grafana password lives in a `.env` file on the server only.
- Terraform state and variable files are excluded through `.gitignore`.
- Only ports 22, 80 and 443 are open. The app, Grafana and Prometheus are not directly reachable from the internet.

---

## Future improvements

- Alerting from Grafana to email or Slack
- Automated scheduled backups
- Automated tests in the CI pipeline before each deploy
- Terraform-driven server setup so a full rebuild needs no manual steps

---

## Skills demonstrated

Cloud architecture on OCI, networking and firewalls, Linux administration, Docker, Nginx and TLS, CI/CD with GitHub Actions, Infrastructure as Code with Terraform, monitoring and observability, cloud security hardening, cost control, backup and recovery, and technical documentation.

---

**Built by Aditi** | B.Tech Computer Science Engineering (Cloud Computing) | [GitHub: aditiw035](https://github.com/aditiw035)
