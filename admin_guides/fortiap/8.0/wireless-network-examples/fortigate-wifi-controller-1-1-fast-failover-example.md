---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network examples"
title: "FortiGate WiFi controller 1+1 fast failover example"
pages: [440, 442]
---

# FortiGate WiFi controller 1+1 fast failover example

<!-- page 440 -->

You cannot use FortiGate Clustering Protocol and Wireless 1+1 fast failover together. They are two different HA features and cannot be combined.

The wireless controller 1+1 feature only synchronizes wireless-related configurations (such as VAP, WTP, and WTP-profile configurations) from the primary FortiGate to the secondary FortiGate. 1+1 synchronization does not support other configurations such as a VLAN interface based on a VAP, firewall policy, RADIUS server (used by WPA2/WP3-Enterprise VAP), and so on. You must manually add and maintain them on the secondary FortiGate.

<!-- page 441 -->

This example uses a simple network topology to set up 1+1 fast failover between FortiGate wireless controllers. The primary and secondary FortiGates must be routed into subnets and NAT must not be done on the traffic. The FortiAP must be able to reach both the primary and secondary FortiGates.

The following takes place in the event of a failover:

**1.** The primary FortiGate syncs the wireless configuration to the secondary FortiGate. **2.** If the primary FortiGate fails, the secondary FortiGate takes over management of the FortiAP. The client can still connect with the SSID from the FortiAP and pass traffic. **3.** When the primary FortiGate is back online, it returns to managing the FortiAP.

In the following CLI examples, the primary FortiGate has an IP address of 10.43.1.80, and the secondary FortiGate has an IP address of 10.43.1.62.

**To configure the primary FortiGate:**

```
config wireless-controller inter-controller
   set inter-controller mode 1+1
   set inter-controller key 123456
   config inter-controller-peer
      edit 1
         set peer-ip 10.43.1.62
         set peer-priority secondary
      next
   end
```

**To configure the secondary FortiGate:**

```
config wireless-controller inter-controller
   set inter-controller mode 1+1
   set inter-controller key 123456
   set inter-controller-pri secondary
   config inter-controller-peer
      edit 1
         set peer-ip 10.43.1.80
      next
   end
```

<!-- page 442 -->
**To run diagnose commands:**

**1.** On the primary FortiGate, run the `diagnose wireless-controller wlac -c ha` command. The output should resemble the following:

```
WC fast failover info
    cfg iter: 1 (age=115, size=14153, fp=0x7f38613d1890)
    dhcpd_db iter: 1 (age=130, size=0, fp=0x7f38613cd6f0)
    dhcpd_ipmac iter: 1 (age=130, size=0, fp=0x7f38613cc120)
    mode : 1+1-ffo
    l3r : disabled
    pri : primary
    key csum: 0x9c99
    max : 10
    wait : 10
    peer cnt: 1
              FortiGate-900D 10.43.1.62:5246 secondary UP (age=0)
```

**2.** On the secondary FortiGate, run the `diagnose wireless-controller wlac -c ha` command. The output should resemble the following:

```
WC fast failover info
    mode : 1+1-ffo
    l3r : disabled
    status : monitoring
    pri : secondary
    key csum: 0x9c99
    max : 10
    wait : 10
    peer cnt: 1
              FortiGate-500E 10.43.1.80:5246 primary UP (age=0)
                  dfile 0 iter 1 (age=95, size=14153/14153)
                  dfile 1 iter 1 (age=125, size=0/0)
                  dfile 2 iter 1 (age=124, size=0/0)
```
