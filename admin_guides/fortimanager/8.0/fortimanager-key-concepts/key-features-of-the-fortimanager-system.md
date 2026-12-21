---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiManager Key Concepts"
title: "Key features of the FortiManager system"
pages: [65, 67]
---

# Key features of the FortiManager system

<!-- page 65 -->

## Security Fabric

FortiManager can recognize a Security Fabric group of devices and display all units in the group on the *Device* *Manager* pane, and you can manage the units in the Security Fabric group as if they were a single device. See Adding a Security Fabric group on page 132.You can also display the security fabric topology (see Displaying Security Fabric topology on page 178) and view Security Fabric Ratings (see Fabric View on page 851).

## Configuration revision control and tracking

Your FortiManager unit records and maintains the history of all configuration changes made over time. Revisions can be scheduled for deployment or rolled back to a previous configuration when needed.

## Centralized management

FortiManager can centrally manage the configurations of multiple devices from a single console. Configurations can then be built in a central repository and deployed to multiple devices when required.

## Administrative domains

FortiManager can segregate management of large deployments by grouping devices into geographic or functional ADOMs. See Administrative Domains (ADOMs) on page 1190.

## Local FortiGuard service provisioning

A FortiGate device can use the FortiManager unit for antivirus, intrusion prevention, web filtering, and email filtering to optimize performance of rating lookups, and definition and signature downloads. See FortiGuard on page 1037.

## Firmware management

FortiManager can centrally manage firmware images and schedule managed devices for upgrade using firmware templates.

<!-- page 66 -->

## Scripting

FortiManager supports CLI or Tcl based scripts to simplify configuration deployments. See Scripts on page 276.

## Logging and reporting

FortiManager can also be used to log traffic from managed devices and generate Structured Query Language (SQL) based reports. FortiManager also integrates FortiAnalyzer logging and reporting features.

## Fortinet device life cycle management

The management tasks for devices in a Fortinet security infrastructure follow a typical life cycle:

- *Deployment*: An administrator completes configuration of the Fortinet devices in their network after initial installation.

- *Monitoring*: The administrator monitors the status and health of devices in the security infrastructure, including resource monitoring and network usage. External threats to your network infrastructure can be monitored and alerts generated to advise.

- *Maintenance*: The administrator performs configuration updates as needed to keep devices up-to-date.

- *Upgrading*: Virus definitions, attack and data loss prevention signatures, web and email filtering services, and device firmware images are all kept current to provide continuous protection for devices in the security infrastructure.

<!-- page 67 -->
