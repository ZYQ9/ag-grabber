---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "Device Manager"
title: "ADOMs"
pages: [94, 94]
---

# ADOMs

<!-- page 94 -->

You can organize connected devices into ADOMs to better manage the devices. ADOMs can be organized by:

- Firmware version: group all 7.0 devices into one ADOM, and all 7.2 devices into another.

- Geographic regions: group all devices for a specific geographic region into an ADOM, and devices for a separate region into another ADOM.

- Administrator users: group devices into separate ADOMs based for specific administrators responsible for the group of devices.

- Customers: group all devices for one customer into an ADOM, and devices for another customer into another ADOM. FortiAnalyzer, FortiCache, FortiClient, FortiDDos, FortiMail, FortiManager, FortiSandbox, FortiWeb, Chassis, and FortiCarrier devices are automatically placed in their own ADOMs.

Each administrator profile can be customized to provide read-only, read/write, or restrict access to various ADOM settings. When creating new administrator accounts, you can restrict which ADOMs the administrator can access, for enhanced control of your administrator users. For more information on ADOM configuration and settings, see Administrative Domains (ADOMs) on page 1061.

For information on adding devices to an ADOM by using the *Add Device* wizard, see Adding online devices using Discover mode on page 98.
