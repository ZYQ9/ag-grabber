---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "VPN Manager"
title: "Enabling central VPN management"
pages: [710, 711]
---

# Enabling central VPN management

<!-- page 710 -->

You can enable centralized VPN management from the *VPN Manager > IPsec VPN* pane.

You can also enable centralized VPN management by editing an ADOM. When ADOMs are disabled, you can enable centralized VPN management by using the *Dashboard* pane.

Regardless of how you enable centralized VPN management, you use the *VPN Manager* module for centralized VPN management.

<!-- page 711 -->

**To enable central VPN management:**

**1.** Go to *VPN Manager > IPsec VPN Communities* The VPN management status pane includes a message indicating that centralized VPN management is currently disabled. **2.** Select *Enable*.

**To enable central VPN management for an ADOM:**

**1.** Ensure that you are in the correct ADOM. **2.** Go to *System Settings > ADOMs*. **3.** Right-click an ADOM, and select *Edit*. **4.** In the *Central Management* field, select the *VPN* checkbox. **5.** Click *OK*. Centralized VPN management is enabled for the ADOM.

**To enable central VPN management when ADOMs are disabled:**

**1.** Go to *Dashboard*. **2.** In the *System Information* widget, in the *VPN Management Mode* field, select *Change VPN Management* *Mode*. The *Change VPN Management Mode* dialog box is displayed. **3.** Click *OK*.
