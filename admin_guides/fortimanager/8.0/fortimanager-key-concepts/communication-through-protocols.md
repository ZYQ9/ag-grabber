---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiManager Key Concepts"
title: "Communication through protocols"
pages: [50, 52]
---

# Communication through protocols

<!-- page 50 -->

FortiManager contains several modules that are used to configure managed devices. Some modules use their own protocol to communicate directly with managed devices, and other modules provide information to the

<!-- page 51 -->

*Device Manager* module for installation to managed devices.

The following modules use protocols to directly communicate with managed devices and provide configuration information:

- FortiGuard

- FortiAnalyzer features

- Device Manager

For information about modules that provide information to *Device Manager*, see Configuration through Device Manager on page 52.

## FortiGuard

FortiManager can act as a local FortiGuard server to provide FortiGuard services, such as AV engines and signatures, IPS engines and signatures, web filtering lookups, and firmware upgrades to your FortiGates.

FortiManager provides the resources by communicating with the FortiGuard Distribution Network (FDN) on a regular basis to keep the local services up to date, and providing the information to managed devices through the *FortiGuard* module. The *FortiGuard* module communicates with devices by using the FortiGuard protocol.

The *FortiGuard* module is often used to keep FortiGates up to date when FortiGates are not permitted to access the Internet.

For more information, see FortiGuard on page 1037.

## Device Manager

The *Device Manager* module contains all devices that are managed by FortiManager. You can create new device groups, provision and add devices, and install policy packages and device settings. The *Device Manager* module communicates with managed devices by using the FortiGate-FortiManager (FGFM) protocol. See Device Manager on page 97.

## FortiAnalyzer features

When FortiAnalyzer features are enabled, the following additional modules become available in FortiManager:

- FortiView

- Log View

- Incidents & Alerts

- Reports

FortiAnalyzer features include tools for viewing and analyzing log messages, and the feature communicates with managed devices by using the logging protocol.

For details on each of these modules, see the FortiAnalyzer Administration Guide.

<!-- page 52 -->
