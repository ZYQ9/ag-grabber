---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Getting started with FortiAP management"
title: "Configuring the FortiGate interface to manage FortiAP units"
pages: [19, 20]
---

# Configuring the FortiGate interface to manage FortiAP units

<!-- page 19 -->

This guide describes how to configure a FortiGate interface to manage FortiAPs.

Based on the above topology, this example uses port16 as the interface used to manage connection to FortiAPs.

**1.** Enable a DHCP server on port16: **a.** From FortiGate, go to *Network > Interfaces*. **b.** Edit port16. **c.** In the *IP/Network Mask* field, enter an IP address for port16. **d.** Enable *DHCP Server*, keeping the default settings. **2.** As it is a minimum management requirement that FortiAP establish a CAPWAP tunnel with the FortiGate, you must enable CAPWAP access on port16 to allow it to manage FortiAPs: **a.** Go to *Network > Interfaces*. **b.** Double-click *port16*. **c.** Under *Administrative Access*, select *Security Fabric Connection*. **d.** Click *OK*. **3.** If required, you can enable the VCI-match feature using the CLI. When VCI-match is enabled, only devices with a VCI name that matches the preconfigured string can acquire an IP address from the DHCP server. To configure VCI-match, run the following commands:

```
config system dhcp server
   edit 1
      set interface port16
      set vci-match enable
      set vci-string "FortiAP"
   next
end
```

<!-- page 20 -->
**4.** To create a new FortiAP entry automatically when a new FortiAP unit is discovered, run the following command. By default, this option is enabled.

```
config system interface
   edit port16
      set allow-access fabric
      set ap-discover enable
   next
end
```

**5.** To allow FortiGate to authorize a newly discovered FortiAP to be controlled by the FortiGate, run the following command. By default, this option is disabled.

```
config system interface
   edit port16
      set allow-access fabric
      set auto-auth-extension-device enable
   next
end
```

For more information, see Configuring the network interface for the AP unit on page 38.
