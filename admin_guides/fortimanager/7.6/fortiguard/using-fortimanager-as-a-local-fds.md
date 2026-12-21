---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "FortiGuard"
title: "Using FortiManager as a local FDS"
pages: [914, 915]
---

# Using FortiManager as a local FDS

<!-- page 914 -->

In FortiGuard Management, you can configure the FortiManager system to act as a local FDS, or use a web proxy server to connect to the FDN.

FortiManager systems acting as a local FDS synchronize their FortiGuard service update packages with the FDN, then provide FortiGuard these updates and look up replies to your private network’s FortiGate devices. The local FDS provides a faster connection, reducing Internet connection load and the time required to apply frequent updates, such as antivirus signatures, to many devices.

As an example, you might enable FortiGuard services to FortiGate devices on the built-in FDS, then specify the FortiManager system’s IP address as the override server on your devices. Instead of burdening your Internet connection with all the devices downloading antivirus updates separately, the FortiManager system would use the Internet connection once to download the FortiGate antivirus package update, then redistribute the package to the devices.

**FortiManager FDS updates available per platform**

To see a list of which updates are available per platform when FortiManager is acting as a local FDS, see the FortiManager Release Notes.

**Prerequisites for using FortiManager as a local FDS:**

Before you can use your FortiManager system as a local FDS, you must:

- Register your devices with Fortinet Customer Service & Support and enable the FortiGuard service licenses. See your device documentation for more information on registering your products.

- FortiManager must have a valid FortiCare Elite or FortiCare Premium support contract.

- If the FortiManager system’s Unregistered Device Options do not allow service to unauthorized devices, add your devices to the device list, or change the option to allow service to unauthorized devices. For more information, see the *FortiManager CLI Reference*. For information about FDN service connection attempt handling or adding devices, see Device Manager on page 93.

- Enable and configure the FortiManager system’s built-in FDS. For more information, see Configuring network interfaces on page 1039.

- Connect the FortiManager system to the FDN. The FortiManager system must retrieve service update packages from the FDN before it can redistribute them to devices and FortiClient agents on the device list. For more information, see Connecting the built-in FDS to the FDN on page 943.

- Configure each device or FortiClient endpoint to use the FortiManager system’s built-in FDS as their override server. You can do this when adding a FortiGate system. For more information, see Add devices on page 96 and Configuring devices to use the built-in FDS.

<!-- page 915 -->
