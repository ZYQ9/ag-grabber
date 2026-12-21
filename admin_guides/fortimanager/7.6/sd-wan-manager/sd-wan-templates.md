---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "SD-WAN Manager"
title: "SD-WAN Templates"
pages: [583, 584]
---

# SD-WAN Templates

<!-- page 583 -->

You can view FortiManager templates used for SD-WAN configuration under *SD-WAN Manager > Templates*.

This section includes the following templates.

<!-- page 584 -->

| **Template type** | **Description** |
|---|---|
| **Template Groups** | Create and assign template groups for use in SD-WAN configurations. You can assign the template group to one or more devices or VDOMs or to a device group. For more information, see Template groups on page 295. |
| **IPsec Tunnel** | IPsec templates are used to standardize IPsec tunnel configurations for consistency and scalability. Templates may be applied to one or more individual devices, or device groups. ADOM-level metadata variables are used to facilitate the templates being assigned to multiple FortiGates, and the tunnel interfaces may be mapped to normalized interfaces to be used in SD-WAN configurations. For more information, see IPsec tunnel templates on page 306. |
| **BGP** | FortiManager includes Border Gateway Protocol (BGP) templates allowing you to provision BGP settings across multiple FortiGate devices. For more information, see BGP templates on page 328. |
| **Static Route** | You can provision static routes to FortiGate devices by using a static route template. For more information, see Static route templates on page 326 |
| **CLI** | You can create CLI templates and assign them to devices. You can also create CLI template groups of multiple CLI scripts, and assign the CLI template group to devices, instead of assigning individual scripts to devices. For more information, see CLI templates on page 336. |
