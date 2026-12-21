---
product: "FortiSwitchOS"
version: "7.6.7"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9c663509-50a3-11f1-a33a-02356ffb40d9/FortiSwitchOS-7.6.7-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/7.6.7/fortiswitchos-administration-guide"
chapter: "Router"
title: "ARP table"
pages: [507, 508]
---

# ARP table

<!-- page 507 -->

The ARP Table page lists the IP address, number of minutes that the ARP entry has been in the ARP table, MAC address, and interface for each ARP table entry. The ARP table entries are manually added with the `config system` `artp-table` command or provided by dynamic ARP inspection (DAI).

To view the ARP table entries in the GUI:

Go to Router > ARP Table.

<!-- page 508 -->

To view the ARP table entries in the CLI:

```
get system arp
```
