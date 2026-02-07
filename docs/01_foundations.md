# Unit 1: Platform Setup & Configuration

## 1.1 Overview
This guide covers the initial configuration of your Wise.live instance. The platform is structured as an **Institute**, which centralizes all administrative functions, academic delivery, and financial operations.

### Key Concepts
*   **Owner View**: Provides full access to all settings, financial data, and communication logs.
*   **Staff View**: Restricted access for tutors, limited to their assigned students and schedules.
*   **Learner View**: A simplified dashboard for students to access courses and resources.

---

## 1.2 Basic Configuration
Configuring these settings first ensures a professional experience for your students and staff from day one.

### A. Branding (White-Labeling)
Customizing the platform's appearance builds trust and consistency with your existing brand identity.
1.  Navigate to **Settings -> General -> Branding**.
2.  **Logo**: Upload a high-resolution, transparent PNG file. This will replace the default platform logo on the login screen and dashboard.
3.  **Colors**: Enter your primary brand hex code. This color will be applied to buttons, headers, and key interface elements.
4.  **Favicon**: Upload a small icon (16x16 or 32x32) for the browser tab.

### B. Custom Domain Setup
You can host your student portal on your own domain (e.g., `learn.your-academy.com`) instead of the default `wise.live` URL.
1.  Navigate to **Settings -> General -> Domain**.
2.  Enter your desired subdomain (e.g., `portal` or `classes`).
3.  Access your DNS provider (e.g., GoDaddy, Namecheap) and add a **CNAME record** pointing your subdomain to `institutes.wise.live`.
4.  Click **Verify** in the platform settings once the record propagates.

---

## 1.3 Financial Setup (Payment Gateways)
Connecting a payment gateway allows you to automate invoicing and fee collection.

1.  Navigate to **Settings -> Finance**.
2.  **Select Gateway**: Choose the provider that supports your region (Stripe, Wise, Razorpay, etc.).
3.  **Connect Account**: Click **Connect** and log in to your merchant account to authorize the integration.
4.  **Currency**: Verify that the default currency matches your bank account to avoid conversion fees.
