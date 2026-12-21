---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Features for high-density deployments"
title: "Managing the FortiAP group and assigning a dynamic VLAN"
pages: [333, 334]
---

# Managing the FortiAP group and assigning a dynamic VLAN

<!-- page 333 -->

You can create FortiAP groups to manage multiple APs at once. Grouping an AP enables you to apply specific profile settings and assign VLANs to all the APs in that group, simplifying the administrative workload. Each AP can belong to one group only.

To create a FortiAP group, navigate to *WiFi and Switch Controller > Managed FortiAPs* and click *Create New >* *Managed AP Group*.

In addition, VLANs can be assigned dynamically based on FortiAP groups. Dynamic VLAN assignment allows the same SSID to be deployed to many APs, avoiding the need to produce multiple SSIDs.

**1.** Navigate to *WiFi and Switch Controller > SSIDs* to define an SSID. **2.** Enable *VLAN Pooling* and select *Managed AP Group* to assign a VLAN ID to a specified group. You can also choose other methods of assigning VLAN IDs:

<!-- page 334 -->

- *Round Robin*: Assigns the next VLAN ID to each device as it is detected.

- *Hash*: Always assigns the same VLAN ID to a specific device. **3.** Under VLAN pooling, click *Create New* to enter the VLAN ID you want to assign and the AP group you want to apply the ID to. **4.** Click *OK* to save.
