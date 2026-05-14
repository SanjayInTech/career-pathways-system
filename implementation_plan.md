# Implementation Plan - Placement Portal Application

Building a comprehensive placement portal to manage interactions between the Institute (Admin), Companies, and Students.

## Proposed Changes

### Database Layer
- **[NEW] models.py**: Define SQLAlchemy models for `User`, `Company`, `Student`, `PlacementDrive`, and `Application`.
- **[NEW] init_db.py**: Script to create the database and seed an initial admin user.

### Web Application
- **[NEW] app.py**: Main entry point, Flask application configuration, and basic routing.
- **[NEW] routes/**: Modularized routing for better organization.
  - `auth.py`: Login and registration.
  - `admin.py`: Admin-specific actions.
  - `company.py`: Company-specific actions.
  - `student.py`: Student-specific actions.

### Templates (Jinja2 + Bootstrap)
- **[NEW] template/base.html**: Main layout with navigation.
- **[NEW] template/auth/login.html**: Login page.
- **[NEW] template/auth/register_company.html**: Company registration.
- **[NEW] template/auth/register_student.html**: Student registration.
- **[NEW] template/admin/dashboard.html**: Admin portal.
- **[NEW] template/company/dashboard.html**: Company portal.
- **[NEW] template/student/dashboard.html**: Student portal.

## Verification Plan

### Automated Tests
- I will use the browser tool to verify login/registration flows.
- I will verify database state after various actions (approval, application).

### Manual Verification
- Test role-based access control (RBAC).
- Verify that students cannot apply twice to the same drive.
- Verify that only approved companies can create drives.
