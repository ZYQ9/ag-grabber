---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "AP Manager"
title: "WiFi profiles and settings for per-device management"
pages: [801, 802]
---

# WiFi profiles and settings for per-device management

<!-- page 801 -->

When per-device management is enabled, you can configure changes on each managed access point.

The following steps provide an overview of using per-device access point management:

**1.** Enable per-device management. See Enabling FortiAP per-device management on page 801. **2.** Configure profiles for each managed access point. See Creating profiles on page 801. **3.** Install changes to managed access points. See Installing changes to FortiAP devices on page 742.

## Enabling FortiAP per-device management

When per-device management is enabled, you can configure changes on each managed FortiAP.

**To enable access point per-device management:**

**1.** Go to *System Settings > ADOMs*. **2.** Double-click the ADOM to open it for editing. **3.** Beside *Central Management*, clear the *FortiAP* checkbox, and click *OK*. Central management is disabled, and per-device management is enabled for *AP Manager*.

## Creating profiles

**To create profiles:**

**1.** Go to *AP Manager > Managed FortiAPs*. **2.** Select a device from the list. **3.** Go to the *Operation Profiles > FortiAP Profiles* tab. **4.** In the toolbar, click *Create New*. The *Create New FortiAP Profile* pane opens. **5.** Configure the profile settings, and click *OK*. The changes are saved to the FortiGate database.

<!-- page 802 -->
