---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Access point configuration"
title: "FortiAP groups"
pages: [271, 272]
---

# FortiAP groups

<!-- page 271 -->

FortiAP groups facilitate the management of a large numbers of FortiAPs. For example, you can group APs based on the floor or section of the office they are installed on. Each AP can belong to one group only. Grouping an AP enables you to assign VLANs to all the APs in that group, simplifying the administrative workload. This feature is useful in large deployments as you can break down the broadcast domain, rather than putting all wireless clients into a single subnet. You can also apply security inspections and firewall rules based on the location of the wireless clients, providing you with more granular control over wireless traffic.

Through the VLAN pool feature, a FortiAP group can be associated with a VLAN to which WiFi clients will be assigned. For more details about VLAN pool assignment, see VLAN assignment by FortiAP group on page 133.

<!-- page 272 -->

Once you create a FortiAP group and add FortiAPs to it, you can go to *Managed FortiAPs > Group* and easily identify which AP belongs to which areas.

**To create a FortiAP group - GUI:**

**1.** Go to *WiFi and Switch Controller > Managed FortiAPs* and go to the *Group* tab. **2.** Click *Create new*. **3.** Give the group a *Name*. **4.** Choose *Members*. **5.** Click *OK*.

**To create a FortiAP group - CLI:**

In this example, `wtp-group-1` is created with two devices added.

```
config wireless-controller wtp-group
  edit wtp-group-1
    set wtps "FP233GTF22000023" "FWF81F-WIFI0"
  next
end
```
