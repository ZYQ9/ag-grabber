---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "High Availability"
title: "High Availability"
pages: [4585, 4585]
---

# High Availability

<!-- page 4585 -->

Whether your FortiGate is used as a security gateway, an internal segmentation firewall, in the cloud, or in an MSSP environment, as long as there is critical traffic passing through it, there is risk of it being a single point of failure. Physical outages can occur due to power failures, physical link failures, transceiver failures, or power supply failures. Non-physical outages can be caused by routing, resource issues, or kernel panic.

Network outages cause disruptions to business operations, downtime, and frustration for users and in some situations may have financial setbacks. In designing your network and architecture, it is important to weigh the risks and consequences associated with unexpected outages.

There are many ways to build redundancy and resiliency. In a switching network, you can accomplish this by adding redundant links and switches in partial or full mesh topologies. Using redundant and aggregate links, you can avoid a single link failure causing a network to go down. Using SD-WAN, you can build redundant and intelligent WAN load balancing and failover architectures.

FortiGate HA offers several solutions for adding redundancy in the case where a failure occurs on the FortiGate, or is detected by the FortiGate through monitored links, routes, and other health checks. These solutions support fast failover to avoid lengthy network outages and disruptions to your traffic.

## Sections

- [FortiGate Clustering Protocol (FGCP)](fortigate-clustering-protocol-fgcp.md) (p. 4585)
- [FortiGate Session Life Support Protocol (FGSP)](fortigate-session-life-support-protocol-fgsp.md) (p. 4585)
- [VRRP](vrrp.md) (p. 4586)
- [FGCP](fgcp.md) (p. 4586)
- [FGSP](fgsp.md) (p. 4746)
- [Standalone configuration synchronization](standalone-configuration-synchronization.md) (p. 4822)
- [VRRP](vrrp-2.md) (p. 4827)
