# Project Report: Career Pathways System

## Executive Summary
The Career Pathways System is a specialized recruitment and placement management platform. It facilitates seamless interaction between institutional managers, corporate entities, and looking-to-be-hired candidates. The system is built on a modular Flask architecture with a focus on professional aesthetics and unique structural logic.

## Core Architecture

### Role-Based Access Control (RBAC)
- **Manager (Admin)**: System oversight, entity verification, and opening authorization.
- **Corporate Partner (Company)**: Listing management and candidate shortlisting.
- **Candidate (Student)**: Profile management, opportunity discovery, and tracking.

### Data Architecture
The system uses an optimized relational schema:
- `SystemAccount`: Central authentication entity.
- `CorporatePartner`: Detailed organizational profiles.
- `Candidate`: Talent pool records.
- `JobOpening`: Managed recruitment opportunities.
- `JobSubmission`: Interaction tracking between candidates and openings.

## Key Features
1. **Moderated Onboarding**: Multi-step verification for corporate entities.
2. **Quality Control**: Administrative review of all job postings.
3. **Talent Pipeline**: Direct submission and shortlisting workflow.
4. **Professional UI**: High-fidelity interface using Teal/Emerald branding tokens.

## Technical Implementation
- **Back-end**: Python/Flask with Blueprint modularization.
- **Database**: SQLite with SQLAlchemy ORM.
- **Front-end**: Jinja2 templates, Bootstrap 5, and Custom CSS.
- **Security**: Password hashing via Werkzeug, Role-gated decorators.

## Conclusion
The system provides a robust, scalable, and professional solution for career placement management, ensuring high user engagement through its intuitive design and well-defined workflows.
