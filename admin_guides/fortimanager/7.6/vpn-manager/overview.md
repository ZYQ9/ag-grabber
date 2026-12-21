---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "VPN Manager"
title: "Overview"
pages: [709, 710]
---

# Overview

<!-- page 709 -->

When central VPN management is enabled, you can use the *VPN Manager* pane to configure IPsec VPN settings that you can install to one or more devices. The settings are stored as objects in the objects database. You can then select the objects in policies for policy packages on the *Policy & Objects* pane. You install the IPsec VPN settings to one or more devices by installing the policy package to the devices.

You must enable central VPN management to access the settings on the *VPN Manager* *> IPsec VPN Communities* pane. However, you can access the settings on the *Agentless VPN* panes without enabling central VPN management. See Enabling central VPN management on page 710.

You can also configure VPN settings directly on a FortiGate by using *Device Manager*, and the configuration is stored in the device database. When you create a VPN configuration by using *VPN Manager*, FortiManager copies the VPN configuration from the objects database to the device database before installing the

<!-- page 710 -->

configuration to FortiGates. In addition, FortiManager checks for differences between the configuration in the device database and the configuration on FortiGate. If any differences are found, FortiManager only installs the configuration differences to FortiGate. This process helps avoid conflicts.

If you are using both *Device Manager* and *VPN Manager* to configure VPN settings, you should avoid using *Device Manager* to modify the settings created by *VPN Manager*, because when installing a policy package again, the settings from *VPN Manager* will override the previous changes to those settings from *Device Manager*. *Device Manager* should only be used to create or modify VPN configurations that are not created by *VPN* *Manager*.

**To create IPsec VPN settings:**

**1.** Enable central VPN management. See Enabling central VPN management on page 710. **2.** Create a VPN community, sometimes called a VPN topology. See Creating IPsec VPN communities on page 727. **3.** Create a managed gateway. See Creating managed gateways on page 735.

**To create agentless VPN settings:**

**1.** Create custom profiles. See Creating Agentless VPN portal profiles on page 748. Alternately, you can skip this step, and use the default portal profiles. **2.** Add an agentless VPN to a device, and select a portal profile. See Creating Agentless VPNs on page 744.

**To install VPN objects to devices:**

**1.** Plan the VPN security policies. See VPN security policies on page 754. **2.** In a policy package, create VPN security policies, and select the VPN settings. See Creating policies on page 401. **3.** Edit the installation targets for the policy package to add all of the devices onto which you want to install the policy defined VPN settings. See Policy package installation targets on page 395. **4.** Install the policy package to the devices. See Install a policy package on page 391.
