---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "High Availability"
title: "High Availability"
pages: [1217, 1218]
---

# High Availability

<!-- page 1217 -->

FortiManager high availability (HA) provides a solution for a key requirement of critical enterprise management and networking components: enhanced reliability. Understanding what’s required for FortiManager reliability begins with understanding what normal FortiManager operations are and how to make sure normal operations continue if a FortiManager unit fails.

Most of the FortiManager operations involve storing FortiManager and FortiGate configuration and related information in the FortiManager database on the FortiManager unit hard disk. A key way to enhance reliability of FortiManager is to protect the data in the FortiManager database from being lost if the FortiManager unit fails. This can be achieved by dynamically backing up FortiManager database changes to one or more backup FortiManager units. Then, if the operating FortiManager unit fails, a backup FortiManager unit can take the place of the failed unit.

FortiAnalyzer Features must be disabled on FortiManager before you can form a FortiManager HA cluster. A FortiManager HA cluster can have a maximum of five units: one primary unit with up to four backup or secondary units. All units in the cluster must be of the same FortiManager series. All units are visible on the network.

The primary unit and the secondary units can be in the same location or different locations. FortiManager HA supports geographic redundancy so the primary unit and secondary units can be in different locations attached to different networks as long as communication is possible between them (for example, on the Internet, on a WAN, or in a private network).

Administrators connect to the primary unit GUI or CLI to perform FortiManager operations. Managed devices connect with the primary unit for normal management operations (configuration push, auto-update, firmware upgrade, and so on). If FortiManager is used to distribute FortiGuard updates to managed devices, managed devices can connect to the primary FortiManager unit or one of the secondary units.

FortiManager supports manual and automatic (VRRP) failover settings. Automatic failover can be enabled by selecting the VRRP failover mode during HA configuration. See Configuring HA options on page 1220.

When using manual failover settings, you must manually configure one of the secondary units to become the primary unit when the primary unit fails. The new primary unit will keep its IP address. FortiManager's IP address registered on FortiGate will be automatically changed when the new primary unit is selected.

You don't need to reboot the FortiManager device when it is promoted from a backup to the primary unit.

- FortiManager HA can be formed between all types of FortiManager-VM platforms. For example, you can deploy the Primary device using KVM and the secondary using VMware ESXi. The steps to configure HA are unchanged.

- FortiManager HA clusters can be formed using devices on different license types (e.g. Subscription and Perpetual VM licenses).

- Physical FortiManager devices must use the same platform (for example, FMG-1000), but may use different hardware revisions (for example, FMG-1000F and FMG-1000G).

<!-- page 1218 -->

When devices with different licenses are used to create an HA cluster, the license that allows for the smallest number of managed devices is used.

High availability (HA) traffic between FortiManager units is secured using TLS 1.3. With default settings, FortiManager uses the OpenSSL library and automatically selects the strongest encryption algorithms available to ensure that HA traffic is protected using the highest level of cryptographic security available.

## Sections

- [Synchronizing the FortiManager configuration and HA heartbeat](synchronizing-the-fortimanager-configuration-and-ha-heartbeat.md) (p. 1218)
- [If the primary or a backup unit fails](if-the-primary-or-a-backup-unit-fails.md) (p. 1219)
- [FortiManager HA cluster startup steps](fortimanager-ha-cluster-startup-steps.md) (p. 1220)
- [Configuring HA options](configuring-ha-options.md) (p. 1220)
- [Monitoring HA status](monitoring-ha-status.md) (p. 1238)
- [Upgrading the FortiManager firmware for an operating cluster](upgrading-the-fortimanager-firmware-for-an-operating-cluster.md) (p. 1239)
