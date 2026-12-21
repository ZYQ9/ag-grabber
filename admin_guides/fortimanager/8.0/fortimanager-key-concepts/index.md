---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiManager Key Concepts"
title: "FortiManager Key Concepts"
pages: [49, 50]
---

# FortiManager Key Concepts

<!-- page 49 -->

FortiManager is an integrated platform for the centralized management of products in a Fortinet security infrastructure. FortiManager provides centralized policy-based provisioning and configuration management for FortiGate, FortiWiFi, FortiAP, and other devices. For a complete list of supported devices, see the *FortiManager* *8.0.3 Release Notes*.

FortiManager recognizes Security Fabric groups of devices and lets you display the Security Fabric topology as well as view Security Fabric Ratings.

To reduce network delays and to minimize external Internet usage, a FortiManager installation can also act as an on-site FortiGuard Distribution Server (FDS) for your managed devices and FortiClient agents to download updates to their virus and attack signatures, and to use the built-in web filtering and email filter services.

You can also optionally enable the FortiAnalyzer features, which enables you to analyze logs for managed devices and generate reports.

FortiManager scales to manage 10000 or more devices and virtual domains (VDOMs) from a single FortiManager interface. It is primarily designed for medium to large enterprises and managed security service providers.

Using a FortiManager device as part of an organization’s Fortinet security infrastructure can help minimize both initial deployment costs and ongoing operating expenses. It allows fast device provisioning, detailed revision tracking, and thorough auditing.

Inside FortiManager, an object database is shared by several modules, such as *Policies & Objects*, *AP Manager*, *VPN Manager*, *Extender Manager*, and *FortiSwitch Manager*, to provide policy configuration information to FortiGates. Other modules, such as *FortiGuard*, *Device Manager*, and FortiAnalyzer features, use protocols to communicate directly from FortiManager to FortiGates. This chapter describes how these components in FortiManager work together to manage FortiGates.

<!-- page 50 -->

This section contains the following topics:

- Communication through protocols on page 50

- Configuration through Device Manager on page 52

- ADOMs and devices on page 55

- Operations on page 56

- Key features of the FortiManager system on page 65

## Sections

- [Communication through protocols](communication-through-protocols.md) (p. 50)
- [Configuration through Device Manager](configuration-through-device-manager.md) (p. 52)
- [ADOMs and devices](adoms-and-devices.md) (p. 55)
- [Operations](operations.md) (p. 56)
- [Key features of the FortiManager system](key-features-of-the-fortimanager-system.md) (p. 65)
