<<<<<<< HEAD
# Campusly Student Management

Campusly is a polished, responsive student and department management dashboard built around the existing Django REST APIs. The interface brings the daily campus overview, student directory, department directory, and registration forms into one cohesive workspace.

## Experience

- **Campus dashboard:** animated campus illustration, live API-powered summary counts, and quick routes into student and department management.
- **Student profiles:** responsive student cards with department, course, current status, roll number, and an academic progress indicator.
- **Department directory:** department cards with status, short code, department lead, description, and a one-click email link.
- **Fast discovery:** search departments and filter students by department and status.
- **Guided registration:** student and department forms with inline validation, helpful feedback, and a live student preview.
- **Responsive navigation:** compact mobile sidebar with dismissible scrim and Escape-key support.
- **Accessible motion:** inline SVG illustrations, restrained hover and entrance animations, visible keyboard focus, and reduced-motion support.
- **Visual system:** Manrope and DM Sans typography, a calm navy/blue/teal palette, soft gradients, layered cards, and consistent spacing.

The UI consumes the existing API; it does not add, remove, or change API endpoints or request payloads.

## Run locally

The repository contains two Django projects: the API service and the browser-facing client. Start both services in separate terminals.

### 1. Configure and run the API

The API project is configured for MySQL. Create the database and configure the local database connection in `StudentManagementProject/StudentManagementProject/settings.py`, then run:

```bash
cd StudentManagementProject
../env/bin/python manage.py migrate
../env/bin/python manage.py runserver 127.0.0.1:8000
```

Install the packages listed in the root `requirements.txt` into your Python environment if they are not already installed.

### 2. Run the client

In another terminal:

```bash
cd StudentManagementClient
../env/bin/python manage.py check
../env/bin/python manage.py runserver 127.0.0.1:8001
```

Open [http://127.0.0.1:8001/](http://127.0.0.1:8001/). The client is configured to request the API at `http://127.0.0.1:8000/api`; use the same host and ports so the existing CORS configuration applies.

## Existing API routes used

| Purpose | Route |
| --- | --- |
| Department list, search, and creation | `GET/POST /api/departments/` |
| Student list, search, filters, and creation | `GET/POST /api/students/` |
| Dashboard summary statistics | `GET /api/dashboard/summary/` |

Student list filters use the existing `department` and `student_status` query parameters. Search and creation continue to use the current serializers and API behavior.

## Screenshots and outputs

The browser captures are stored in [`output/screenshots/`](./output/screenshots/):

- `dashboard-desktop.png` — desktop dashboard and animated illustration
- `students-desktop.png` — student profile directory
- `departments-desktop.png` — department cards
- `add-student-desktop.png` — student registration and live profile preview
- `add-department-desktop.png` — department registration
- `dashboard-mobile.png` — responsive mobile dashboard
- `students-mobile.png` — responsive mobile student directory

<details>
<summary>Open the screenshot gallery</summary>

### Desktop dashboard
![Campus dashboard on desktop](./output/screenshots/dashboard-desktop.png)

### Student directory
![Student profile cards on desktop](./output/screenshots/students-desktop.png)

### Department directory
![Department cards on desktop](./output/screenshots/departments-desktop.png)

### Student registration
![Student registration form and profile preview](./output/screenshots/add-student-desktop.png)

### Department registration
![Department registration form](./output/screenshots/add-department-desktop.png)

### Mobile dashboard
![Campus dashboard on mobile](./output/screenshots/dashboard-mobile.png)

### Mobile student directory
![Student profile cards on mobile](./output/screenshots/students-mobile.png)

</details>

## Project layout

```text
StudentManagementProject/       Django REST API
StudentManagementClient/        Django templates and static UI
output/screenshots/              Captured desktop and mobile screens
requirements.txt                 Python dependencies
```
=======
# StudentDepartmentManagementSystem
>>>>>>> ec0dbce563aad68718b6ef4f7829431fb508ac77
