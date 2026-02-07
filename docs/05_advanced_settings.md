# Unit 5: Advanced Settings & Configuration

## 5.1 Managing Permissions & Access
Wise uses a streamlined permission model. Instead of complex role editing, permissions are managed through **Settings** and **User Status**.

### A. Operational Restrictions (Instructor Settings)
You can define what your tutors are allowed to change in their daily work.
1.  Navigate to **Settings -> Instructor Settings**.
2.  **Instructor Restrictions**: Toggle these controls to lock down the interface:
    *   **Restrict editing sessions**: Prevents tutors from rescheduling or cancelling classes without your approval.
    *   **Restrict editing content**: Ensures only you can upload or delete course materials.

### B. Financial Access (Owner Only)
**Promoting an Instructor to Admin does NOT give them access to the Finance tab.**
*   **Admins**: Can manage Students, Courses, and Reports.
*   **Finance Tab**: Visible *only* to the Institute Owner by default.
*   **How to Grant Access**: If you need a specific Admin to see financial data, you must **contact your Account Manager** to enable this permission manually.

---

## 5.2 Terminology (Keywords)
Wise allows you to rename core platform terms to match your business model.
*   *Example*: Rename "Instructor" to "Mentor" or "Coach".
*   *Example*: Rename "Course" to "Module" or "Program".

1.  Navigate to **Settings -> General -> Keywords**.
2.  Find the term you want to change (e.g., "Student").
3.  Enter your singular and plural replacements (e.g., "Learner", "Learners").
4.  **Save**. The interface will update globally to reflect your new terminology.

---

## 5.3 Integrations
Connect external tools to streamline operations.

### A. Video Conferencing
1.  Navigate to **Settings -> Live Sessions**.
2.  **Built-in**: **Zoom** is integrated by default.
3.  **External**: You can connect **Lessonspace** or **Pencil Spaces** if you prefer those whiteboards.
4.  **Automation**: Enable "Auto-record sessions" to ensure every class is saved to the cloud automatically.

### B. Webhooks (Developer Access)
For advanced automation (e.g., syncing data to Salesforce or HubSpot).
1.  Navigate to **Settings -> Developer Settings**.
2.  **Add Webhook**: Enter your endpoint URL and select the event triggers (e.g., `student.created`, `payment.received`).
