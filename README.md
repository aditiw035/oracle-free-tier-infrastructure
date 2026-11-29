# oracle-free-tier-infrastructure
# Zero-Cost Cloud Infrastructure on Oracle Cloud (Always Free)

Internship project: design and deploy a secure, automated, monitored
cloud environment on Oracle Cloud's Always Free tier at $0 cost.

## Architecture
![Architecture](docs/architecture-diagram.png)

## What was built
- VCN with public subnet, internet gateway, route table, security list (ports 22, 80, 443 only)
- Ubuntu 22.04 VM (VM.Standard.E2.1.M<img width="959" height="449" alt="vcn" src="https://github.com/user-attachments/assets/9cf25f90-38bb-4147-8bba-d9ba8011215a" />
icro, Always Free) with SSH key login only
- Flask app containerised with Docker and Docker Compose
- Nginx reverse proxy with free HTTPS (Let's Encrypt, auto-renewal)
- CI/CD: GitHub Actions deploys to the server on every push to main
- Monitoring: Prometheus, Node Exporter and Grafana dashboard
- Terraform code that recreates the network and VM
- Hardening: fail2ban, UFW/iptables, key-only SSH, automatic security updates, boot volume backup

## Tech stack
OCI, Ubuntu, Docker, Nginx, Certbot, GitHub Actions, Prometheus, Grafana, Terraform, Bash

## Proof
| Area | Screenshot |
|---|---|
| Network | ![Uploading vcn.png…]()
 |
| HTTPS | docs/screenshots/https.png |
| CI/CD run | docs/screenshots/actions.png |
| Monitoring | docs/screenshots/grafana.png |
| Terraform apply/destroy | docs/screenshots/terraform-apply.png |
| Security checks | docs/screenshots/security.png |
| $0 billing | docs/screenshots/billing.png |

## Results
- Runs entirely within Always Free limits, billing shows $0
- Auto-deploy takes under a minute from push to live
- fail2ban blocked [3] attacking IPs after [206] failed SSH attempts in the first day
- Environment can be rebuilt from code

## Challenges and fixes
- [VM capacity/limit errors] ...
- [SSH timeout: missing internet gateway route] ...
- [CI/CD failure: wrong host secret] ...
- [Terraform: VCN quota] ...
- 1 GB RAM: added swap and set container memory limits

## Limitations
Free-tier capacity can run out, idle instances can be reclaimed, there is
no support, and the 1 GB VM suits dev/test only, not production.

## Future work
Add alerting, a load balancer, and automated backups.
