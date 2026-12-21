---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Configuring firewall policies for the SSID"
pages: [169, 171]
---

# Configuring firewall policies for the SSID

<!-- page 169 -->

For users on the WiFi LAN to communicate with other networks, firewall policies are required. This section describes creating a WiFi network to Internet policy.

Before you create firewall policies, you need to define any firewall addresses you will need.

<!-- page 170 -->

To enable IPv6 addresses, go to *System > Feature Visibility* and enable *IPv6*.

**To create a firewall address for WiFi users - GUI:**

**1.** Go to *Policy & Objects > Addresses*. **2.** Select *Create New > Address* and enter the following information:

| **Category** | Select *Address* to create an IPv4 address. |
|---|---|
| **Name** | Enter a name for the address. For example, wifi_net. |
| **Type** | Select *Subnet.* |
| **IP/Netmask** | Enter the subnet address. For example, 10.10.110.0/24. |
| **Interface** | Select the interface where this address is used. For example, example_ wifi. |

**3.** When you are finished, click *OK*

**To create a firewall address for WiFi users - CLI:**

```
config firewall address
   edit "wifi_net"
      set associated-interface "example_wifi"
      set subnet 10.10.110.0 255.255.255.0
   end
```

**To create a firewall policy - GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and select *Create New*. **2.** In *Incoming Interface*, select the wireless interface. **3.** In *Source Address*, select the address of your WiFi network, wifi_net for example. **4.** In *Outgoing Interface*, select the Internet interface, for example, *port1*. **5.** In *Destination Address*, select *All*. **6.** In *Service*, select ALL, or select the particular services that you want to allow, and then select the right arrow button to move the service to the *Selected Services* list. **7.** In *Schedule*, select *always*, unless you want to define a schedule for limited hours. **8.** In *Action*, select ACCEPT. **9.** Select *Enable NAT*. **10.** Optionally, set up UTM features for wireless users. **11.** Select *OK*.

**To create a firewall policy - CLI:**

```
config firewall policy
   edit 0
      set srcintf "example_wifi"
      set dstintf "port1"
      set srcaddr "wifi_net"
      set dstaddr "all"
      set action accept
      set schedule "always"
      set service "ALL"
      set nat enable
   end
```

<!-- page 171 -->
To configure IPv6 addresses, use `set srcaddr6` and `set dstaddr6`.
