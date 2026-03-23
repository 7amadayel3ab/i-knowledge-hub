---
title: VPN Connection Issues
tags: [vpn, network, connectivity, remote-work]
category: Technical Support
audience: [agent, customer]
last_updated: 2026-03-18
source: IT Infrastructure
related_articles: [password-reset]
---

## Goal

Resolve common VPN connection failures for remote workers.

## Steps

1. **Check credentials**  
   - Ensure the user is using the correct username and password (same as Windows login).  
   - If password was recently changed, ask them to restart the VPN client.

2. **Verify network**  
   - Is the user connected to a stable internet connection?  
   - Advise them to try switching from Wi‑Fi to wired, or vice versa.

3. **Restart services**  
   - On Windows: open Command Prompt as admin and run `net stop “Cisco AnyConnect” && net start “Cisco AnyConnect”`.  
   - On Mac: restart the AnyConnect application from the menu bar.

4. **Check server status**  
   - Log in to the network dashboard to see if the VPN gateway is operational.

5. **Escalate if needed**  
   - If none of the above work, escalate to Level 3 Network Team with the user’s IP address and error code.

## Exceptions

- **First‑time users**: Provide the onboarding guide (internal link).