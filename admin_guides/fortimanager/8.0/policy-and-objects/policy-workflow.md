---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Policy & Objects"
title: "Policy workflow"
pages: [425, 426]
---

# Policy workflow

<!-- page 425 -->

An administrator will typically carry out two main functions with their devices through FortiManager:

<!-- page 426 -->

**1.** Provisioning new devices or VDOMs on the network. See Provisioning new devices on page 426. **2.** Managing the day-to-day operations of managed devices and VDOMs. See Day-to-day management of devices on page 426.

## Provisioning new devices

There are multiple steps to provision a new device or VDOM to be managed by the FortiManager unit:

**1.** In the *Device Manager* pane, create a new VDOM or add a new device. **2.** Assign a system template to the provisioned device (optional). **3.** In the *Policy & Objects* pane, configure any dynamic objects you wish to assign to the new VDOM or device. **4.** Determine how a policy will be defined for the new device: does the new device or VDOM have a new policy package unique to itself, or will the device or VDOM use a package that is implemented elsewhere? **5.** Run the *Install Wizard* to install any objects and policies for the new device, or create a new policy package. **6.** If the new device uses an existing policy package, modify the installation targets of that package to include the new device.

## Day-to-day management of devices

An administrator will often have to modify various objects for the devices they are responsible for managing. A typical set of tasks to manage an already provisioned device will include:

**1.** Adding, deleting, or editing various objects, such as firewall information, security profiles, user access rights, antivirus signatures, etc. **2.** Adding, deleting, or editing all of the policy packages or individual policies within a policy package. This can include changing the order of operation, adding new policies, or modifying information or access permissions in the policy package. **3.** Installing updates to devices.
