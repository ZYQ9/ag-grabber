---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "WAN optimization"
title: "Features"
pages: [4708, 4709]
---

# Features

<!-- page 4708 -->

The following features are available through WAN optimization:

## Protocol optimization

Protocol optimization is effective for applications designed for the LAN that do not function well on low bandwidth, high latency networks. See Protocol optimization on page 4716 for more information.

## Byte caching

Byte caching improves caching by accelerating the transfer of similar, but not identical content. See Byte caching on page 4717 for more information.

## Compression

The WAN optimization feature uses gzip compression to reduce the data transfer size. See Compression on page 4718 for more information.

<!-- page 4709 -->

## SSL offloading

SSL is used by many organizations to keep WAN communications private. WAN optimization utilizes the SSL offloading capabilities of the FortiGate FortiASIC hardware to accelerate SSL traffic across the WAN. The FortiGate unit handles SSL encryption and decryption for corporate servers providing SSL encrypted connections over the WAN. See SSL Offloading on page 4712 for more information.

## WAN optimization and HA

You can configure WAN optimization on a FortiGate HA cluster. See HA on page 4721 for more information.

## Secure tunneling

FortiOS WAN optimization supports secure SSL-encrypted tunnels between FortiGate units on the WAN. See Secure tunneling on page 4714 for more information.
