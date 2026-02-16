# PhD Lifecycle Management System - Testing Guide

## 1. Access the System
*   **URL:** [http://localhost:8000](http://localhost:8000)
*   **Username:** `Administrator`
*   **Password:** `admin`

## 2. Prerequisite Setup
Before creating a student, you must create the master data.

### 2.1 Create a Department
1.  Search for **"Department List"**.
2.  Click **Add Department**.
3.  Enter **Department Name** (e.g., "Computer Science", "Physics").
4.  Save.

### 2.2 Create a Supervisor
1.  Search for **"Supervisor List"**.
2.  Click **Add Supervisor**.
3.  Enter **Full Name** (e.g., "Dr. Alice Smith").
4.  Select the **Department** you created.
5.  Enter **Email** (e.g., "alice@example.com").
6.  Save.

## 3. Core Workflow Testing (Student Lifecycle)

### 3.1 Create a Student (Applicant)
1.  Search for **"Student List"**.
2.  Click **Add Student**.
3.  Fill in the details:
    *   **Registration No:** (e.g., "PHD-CS-2024-001")
    *   **First Name:** "John"
    *   **Last Name:** "Doe"
    *   **Email:** "john@example.com"
    *   **Department:** "Computer Science"
    *   **Supervisor:** "Dr. Alice Smith"
    *   **Date of Admission:** Today's date.
4.  Save.
5.  **Verify State:** The document state (top right) should be **"Applicant"**.

### 3.2 Approve Enrollment
1.  In the Student record, click the **Actions** button (or looking for the workflow action button).
2.  Select **"Approve Enrollment"**.
3.  **Verify State:** The state should change to **"Enrolled"**.

### 3.3 Start Research
1.  Click **"Start Research"**.
2.  **Verify State:** The state should change to **"Research Phase"**.

### 3.4 Progress Review (Optional but Recommended)
1.  Search for **"Progress Review List"**.
2.  Click **Add Progress Review**.
3.  Select the **Student**.
    *   *Note:* The Supervisor field should auto-fetch.
4.  Set **Review Date** and **Report Status** ("Satisfactory").
5.  Save.

### 3.5 Submit Thesis
*Note: This can only be done if the student is in the "Research Phase".*

1.  Search for **"Thesis Submission List"**.
2.  Click **Add Thesis Submission**.
3.  Select the **Student**.
4.  Enter **Thesis Title**.
5.  Attach a dummy file to **Thesis File**.
6.  Save.

### 3.6 Move Student to "Thesis Submitted"
1.  Go back to the **Student** record.
2.  Click **"Submit Thesis"** (Workflow Action).
3.  **Verify State:** The state should change to **"Thesis Submitted"**.

### 3.7 Examination & Graduation
1.  Click **"Send for Examination"** -> State becomes **"Examination"**.
2.  Click **"Approve Graduation"** -> State becomes **"Graduated"**.

## 4. Troubleshooting
*   If you don't see the specific Lists, use the **Search Bar** (Ctrl+G).
*   If a Workflow Action is missing, ensure you are logged in as **Administrator** (who has System Manager role).
