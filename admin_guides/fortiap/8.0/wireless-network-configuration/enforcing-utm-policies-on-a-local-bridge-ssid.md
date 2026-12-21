---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Enforcing UTM policies on a local bridge SSID"
pages: [171, 172]
---

# Enforcing UTM policies on a local bridge SSID

<!-- page 171 -->

If a bridge mode SSID is configured for a UTM capable FortiAP, you can add security profiles to the wireless controller configuration that enables you to apply security profile features to the traffic over the bridge SSID.

For information on how to configure security profiles, see Bridge mode security profiles on page 372

<!-- page 172 -->

However, not all FortiAPs are UTM capable. You can use the Security Rating check to review your managed FortiAPs and check if any UTM incapable FortiAPs are broadcasting SSIDs that contain security profiles.

**To run the Security Rating:**

**1.** Go to *Security Fabric > Security Rating* and click *Run Now* to run the security rating check. **2.** Select the *Security Posture* scorecard and search for *FortiAP UTM SSID Compatibility* to find the result. If there are any UTM incapable FortiAPs broadcasting SSIDs with security profiles, the result will show as *Failed*.
