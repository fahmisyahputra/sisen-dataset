# Enterprise Log Dataset Generator

This repository contains a Python script designed to generate a synthetic enterprise event log dataset. The generated data simulates a software development lifecycle involving various roles, activities, and workflows within an organization. This dataset is intended for use in Process Mining and Graph Database analysis, specifically for importing into **Neo4j**.

## Repository Contents

- **`enterprise_log.py`**: The main Python script that generates the dataset.
- **`enterprise_log_2024.csv`**: The output dataset containing 200 simulated project cases from the year 2024.
- **`requirements.txt`**: List of Python dependencies (mainly `pandas`).

## `enterprise_log.py` Explained

The script is structured to simulate a realistic organizational environment and project workflow. Here is a breakdown of its logic:

### 1. Organization Setup
The script defines a fictional organization with **12 distinct roles** and over **30 employees**.
- **Roles include**: Project Manager, Product Owner, Business Analyst, Solution Architect, UI/UX Designer, Tech Lead, Backend Dev, Frontend Dev, Database Admin, QA Engineer, Security Engineer, and DevOps Engineer.
- **Personnel**: Specific names are mapped to each role (e.g., 'Andi' is a Project Manager, 'Mamat' is a Backend Dev).

### 2. Activity Mapping
Each role is assigned specific activities that they perform during a project.
- *Example*: A **UI/UX Designer** performs 'Create Wireframe', 'Design Mockup', and 'Usability Test'.
- *Example*: A **DevOps Engineer** handles 'Setup CI/CD', 'Deploy to Staging', and 'Deploy to Production'.

### 3. Case Generation (Projects)
The script generates **200 unique cases** (Projects), labeled `PROJ-001` to `PROJ-200`.
- **Timeline**: Project start dates are randomly distributed throughout the year 2024.
- **Squad Formation**: For each project, a dynamic "squad" is formed by randomly selecting 1-2 employees for each role. This ensures that not every employee works on every project, creating realistic resource allocation patterns.

### 4. Workflow Simulation
Each project follows a predefined sequential workflow representing a standard software development lifecycle (SDLC):
1.  **Initiation**: Roadmap (PO) -> Charter (PM) -> Requirements (BA).
2.  **Design**: Wireframes (UI/UX) -> Architecture (Architect) -> Schema (DBA).
3.  **Development**: API Dev (Backend) -> UI Impl (Frontend).
4.  **Review & QA**: Merge Request (Tech Lead) -> Manual Test (QA).
5.  **Fixing**: Bug Fixing (Backend) -> Regression Testing (QA).
6.  **Finalization**: Vulnerability Scan (Security) -> Acceptance (PO) -> Deployment (DevOps) -> Close (PM).

*Note: The script adds random time delays (2 to 48 hours) between activities to simulate realistic work durations.*

## Dataset: `enterprise_log_2024.csv`

The output CSV file contains the generated event log with the following columns:

| Column | Description |
| :--- | :--- |
| **CaseID** | Unique identifier for the project (e.g., `PROJ-001`). |
| **Activity** | The specific task performed (e.g., `Create Charter`, `API Development`). |
| **User** | The name of the employee who performed the activity. |
| **Role** | The job title/role of the employee. |
| **Timestamp** | The exact date and time the activity was completed (YYYY-MM-DD HH:MM:SS). |
| **Month** | The month of the activity (YYYY-MM), useful for aggregation. |

### Usage with Neo4j
This dataset is structured to be easily imported into Neo4j for graph analysis. You can model the data using nodes such as `(:Person)`, `(:Role)`, `(:Activity)`, and `(:Project)`, and relationships like `(:Person)-[:HAS_ROLE]->(:Role)` or `(:Person)-[:PERFORMED]->(:Activity)`.
