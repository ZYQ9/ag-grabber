---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "Router"
title: "ARP table"
pages: [543, 544]
---

# ARP table

<!-- page 543 -->

The ARP Table page lists the IP address, number of minutes that the ARP entry has been in the ARP table, MAC address, and interface for each ARP table entry. The ARP table entries are manually added with the `config system` `artp-table` command or provided by dynamic ARP inspection (DAI).

To view the ARP table entries in the GUI:

Go to Router > ARP Table.

<!-- page 544 -->

To view the ARP table entries in the CLI:

```
get system arp
```
