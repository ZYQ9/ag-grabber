---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Features for high-density deployments"
title: "Setting the Application Control feature"
pages: [333, 333]
---

# Setting the Application Control feature

<!-- page 333 -->

To prevent particular application types from consuming too much bandwidth, you can use the FortiOS Application Control feature.

**1.** Go to *Security Profiles > Application Control*. You can use the default profile or create a new one. **2.** Click the category, select *Traffic Shaping* and then select the priority for the category. Repeat for each category to be controlled. **3.** Select *Apply*. **4.** Go to *Policy & Objects > Firewall Policy* and edit your Firewall policy. **5.** In the *Security Profiles* section, enable *Application Control* and select the security profile that you edited. **6.** Click *OK*.
