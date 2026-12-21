---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "IoT services"
title: "LoRaWAN profiles"
pages: [489, 491]
---

# LoRaWAN profiles

<!-- page 489 -->

You can configure a LoRaWAN profile for supported FortiAP models to enable them to act as a LoRaWAN gateway. Supported APs can receive LoRaWAN sensor data and securely forward it to supported network servers, enabling the AP to operate as both a Wi-Fi and LoRaWAN gateway.

Use the following syntax to configure a LoRaWAN profile. Once you configure the LoRaWAN profile, you must then assign it to a FortiAP profile.

```
config wireless-controller lw-profile
  edit <name>
    set comment {string}
    set lw-protocol [basics-station | packet-forwarder]
    set cups-server {string}
    set cups-server-port {integer}
    set cups-api-key {password}
    set tc-server {string}
    set tc-server-port {integer}
    set tc-api-key {password}
  next
end
```

| `comment` | Comment. |
|---|---|
| `lw-protocol` | Specify the LoRaWAN gateway protocol used by the FortiAP (default is `basics-station`). • `basics-station`: Configure LoRaWAN protocol to Basics Station. • `packet-forwarder`: Configure LoRaWAN protocol to UDP Packet Forwarder. |
| `cups-server` | Define the Configuration and Update Server (CUPS) address used by the FortiAP to obtain configuration, certificates, and firmware updates. IPv4, IPv6, and FQDN formats are accepted. |
| `cups-server-port` | Specify the TCP port used by the FortiAP to connect to the CUPS server (0 to 65535). |
| `cups-api-key` | Authentication key used by the FortiAP to securely register and authenticate with the CUPS server. |
| `tc-server` | Define the Traffic Controller/LoRaWAN Network Server (LNS) address used for sending and receiving LoRaWAN data traffic. IPv4, IPv6, and FQDN formats are accepted. |
| `tc-server-port` | Specify the port used by the FortiAP to connect to the TC/LNS for LoRaWAN data communication (0 to 65535). |
| `tc-api-key` | Authentication key used by the FortiAP to securely connect to the TC/LNS for LoRaWAN traffic exchange. |

<!-- page 490 -->

**To configure a LoRaWAN profile:**

**1.** From the FortiOS CLI, configure the LoRaWAN profile:

```
config wireless-controller lw-profile
  edit "thingpark"
    set cups-server "community.thingpark.io"
    set cups-server-port 443
  next
end
```

**2.** Assign the LoRaWAN profile to a supported FortiAP profile:

```
config wireless-controller wtp-profile
  edit "FAP222KL-default"
    set lw-profile "thingpark"
  next
end
```

**3.** From the FortiAP CLI, verify that the configurations have been successfully pushed to the FortiAP device:

```
FortiAP-222KL # cw_diag -c lw-config
WTP LoRaWAN Configuration:
        EUI 1
                                  : 0016c001f10de099
        EUI 2
                                  : 0016c001f10d1cba
        CUPS Server
                                  : community.thingpark.io
        CUPS Port
                                  : 443
        TC Server
                                  :
        TC Port
                                  : 0
```

<!-- page 491 -->
