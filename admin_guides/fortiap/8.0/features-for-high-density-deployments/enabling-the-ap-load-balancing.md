---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Features for high-density deployments"
title: "Enabling the AP load balancing"
pages: [355, 356]
---

# Enabling the AP load balancing

<!-- page 355 -->

The performance of an AP degrades if it attempts to serve too many clients. In high-density environments, multiple access points are deployed with some overlap in their coverage areas. The WiFi controller can manage the association of new clients with APs to prevent overloading.

To load-balance between APs, enable AP Handoff in the FortiAP profile.

In the FortiGate GUI, go to *WiFi and Switch Controller > FortiAP Profiles* and edit the relevant profile to set Client Load Balancing to *AP Handoff*.

Or, you can use the CLI:

```
config wireless-controller wtp-profile
   edit FAP221C-default
      set ap-handoff enable
   end
```

When an AP exceeds the threshold (the default is 30 clients), the overloaded AP does not reply to a new client that has a sufficient signal at another AP.

## Setting the AP load balance threshold

The thresholds for AP handoff are set in the FortiAP profile, and is accessible only through the GUI and CLI:

To configure Handoff RSSI and threshold from the GUI, you must enable Advanced Wireless Features (see Advanced Wireless Features on page 206).

**1.** Once you enable Advanced Wireless Features, navigate to *WiFi & Switch Controller > Operation Profiles >* *FortiAP Profiles*. **2.** Select the profile you want. **3.** Under *Advanced Settings*, locate *Handoff RSSI* and enter the signal strength threshold.

<!-- page 356 -->

**4.** In *Handoff threshold*, enter the number of clients at which AP load balancing begins. **5.** When you are finished, click *OK*.

```
config wireless-controller wtp-profile
   edit FAP221C-default
      set handoff-sta-thresh 30
      set handoff-rssi 25
   end
```

`handoff-sta-thresh` sets the number of clients at which AP load balancing begins. It has a range of 5 to 35.

`handoff-rssi` sets the minimum signal strength that a new client must have at an alternate AP for the overloaded AP to ignore the client. It has a range of 20 to 30. RSSI is a relative measure. The higher the number, the stronger the signal.
