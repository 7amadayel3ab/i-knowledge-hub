---
title: Password Reset (Self-Service)
tags: [password, account, security, IT-support]
category: Technical Support
audience: [agent, customer]
last_updated: 2026-03-20
source: IT Operations
related_articles: [troubleshooting-vpn]
---

## Goal

Securely reset a user’s password when they have forgotten it or need to change it.

## Steps

1. **Verify identity**  
   - Ask the user to provide their employee ID and answer a security question.  
   - If the user is on the phone, use two‑factor authentication via SMS.

2. **Navigate to the admin portal**  
   - Open the Identity Management System (IMS) at `https://ims.company.com`.  
   - Log in with your admin credentials.

3. **Locate the user**  
   - Search by employee ID or full name.  
   - Confirm the user’s department and location.

4. **Initiate password reset**  
   - Click “Reset Password”.  
   - Select “Send temporary password via email” (preferred) or “Generate temporary password”.

5. **Notify the user**  
   - Inform them they will receive an email with instructions.  
   - Advise them to set a new password that meets complexity requirements.

## Exceptions

- **VIP users**: Follow the VIP exception guidance (see `exceptions/vip-customer-exception.md`).
- **System unavailable**: If IMS is down, escalate to Level 2 support.

## References

- Corporate security policy #SP-203
- IMS admin guide (internal)