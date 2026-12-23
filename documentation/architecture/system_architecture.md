# TicketRouter — System Architecture Diagrams

TicketRouter strictly separates synchronous **live ticket routing** from asynchronous **offline training, experiment tracking, CI/CD publishing, and drift monitoring**. Live predictions never call Google Colab, DVC, MLflow, or Evidently.

---

## 1. Horizontal End-to-End Architecture

![Horizontal Architecture](../../assets/architecture/system-architecture-horizontal.png)

## 2. Vertical Data Flow Architecture

![Vertical Architecture](../../assets/architecture/system-architecture-vertical.png)

## 3. Three-Tier Cloud Architecture

![Three-Tier Architecture](../../assets/architecture/three-tier-architecture.png)

---

### Related References
- [CI/CD Architecture](ci_cd_architecture.md)
- [Source Code Map](source_code_map.md)
- [Final Project Report](../project_reports/final_project_report.md)
