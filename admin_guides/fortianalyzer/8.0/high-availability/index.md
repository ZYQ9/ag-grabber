---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "High Availability"
title: "High Availability"
pages: [669, 670]
---

# High Availability

<!-- page 669 -->

A FortiAnalyzer high availability (HA) cluster provides the following features:

- Provide real-time redundancy in case a FortiAnalyzer primary unit fails. If the primary unit fails, another unit in the cluster is selected as the primary unit. See If the primary unit fails on page 678.

- Synchronize logs and data securely among multiple FortiAnalyzer units. Some system and configuration settings are also synchronized. See Configuration synchronization on page 673.

- Alleviate the load on the primary unit by using secondary (backup) units for processes such as running reports.

A FortiAnalyzer HA cluster can have a maximum of four units: one primary unit with up to three secondary units. All units in the cluster must be of the same FortiAnalyzer series. All units are visible on the network.

All units must run in the same operation mode: Analyzer or Collector.

**Mixed platforms** All nodes in a FortiAnalyzer-VM HA cluster must use the same platform. For example, you cannot deploy some nodes in the cluster using KVM and some nodes using VMware ESXi; all nodes in the cluster must use only one of these platforms.

**Mixed licenses** When devices with different licenses are used to create an HA cluster, the license that allows for the smallest number of managed devices is used.

<!-- page 670 -->

## Sections

- [Configuring HA options](configuring-ha-options.md) (p. 670)
- [Monitoring HA status](monitoring-ha-status.md) (p. 678)
- [Load balancing](load-balancing.md) (p. 679)
- [Upgrading the FortiAnalyzer firmware for an operating cluster](upgrading-the-fortianalyzer-firmware-for-an-operating-cluster.md) (p. 679)
