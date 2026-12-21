---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "WAN optimization"
title: "Prerequisites"
pages: [5506, 5507]
---

# Prerequisites

<!-- page 5506 -->

FortiGate WAN optimization is proprietary to Fortinet Inc.. It will not work with other vendors’ WAN optimization or offloading features.

Before you begin to configure WAN optimization, please go through the following steps:

**1.** To use WAN optimization, your FortiGate unit must support it and not all FortiGate units do. In general, your FortiGate unit must include a hard disk to support these features. See Feature Platform Matrix. **2.** If the physical FortiGate has only one hard disk, make sure it is selected for WAN optimization. See Disk usage on page 5507 for more information. **3.** For FortiGate-VM, ensure you create two virtual disks besides the boot disk for WAN optimization to work. **4.** To be able to configure WAN optimization from the GUI you should begin by going to *System > Feature* *Visibility* and turning on *WAN Opt. & Cache*. **5.** If you enable virtual domains (VDOMs) on the FortiGate unit, WAN optimization is available separately for each VDOM.

At this stage, the following installation and configuration conditions are assumed:

- For WAN optimization you have already successfully installed two or more FortiGate units at various locations across your WAN.

- You have administrative access to the GUI or CLI.

- The FortiGate units are integrated into your WAN or other networks.

- The system time, DNS settings, administrator password, and network interfaces have been configured.

- Firmware, FortiGuard Antivirus, and FortiGuard Antispam updates are completed.

<!-- page 5507 -->

- Your Fortinet products have been registered. Register your Fortinet Inc. products at the Fortinet Technical Support website, https://support.fortinet.com.
