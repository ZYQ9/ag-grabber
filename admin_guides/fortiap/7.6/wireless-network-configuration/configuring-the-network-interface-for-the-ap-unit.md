---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Configuring the network interface for the AP unit"
pages: [38, 41]
---

# Configuring the network interface for the AP unit

<!-- page 38 -->

The interface to which you connect your wireless access point needs an IP address. No administrative access, DNS Query service or authentication should be enabled.

In this example, the FortiAP units connect to port3 and are controlled through IP addresses on the 10.10.70.0/24 network.

**To configure the interface for the AP unit - GUI:**

**1.** Go to *Network > Interfaces*, and edit the interface to which the AP unit connects (in this example, port3). **2.** In *Addressing mode*, select *Manual.* **3.** In *IP/Network Mask*, enter an IP address and netmask for the interface (in this example, 10.10.70.1/255.255.255.0). **4.** In the Administrative Access section, go to *IPv4* and select the *Security Fabric Connection* checkbox. **5.** When FortiAP units are connected to the interface on FortiGate (directly or through a switch), you can go to the Edit Interface section and set the *Role* to *LAN*. Selecting the LAN role loads the DHCP Server toggle. If you enable *DHCP Server*, the GUI can automatically set the DHCP IP range based on the interface IP address. **6.** Click *OK*.

If you enable DHCP Server, you can also specify the Wireless controller IP address from under the *Advanced* section.

<!-- page 39 -->

**To configure the interface for the AP unit - CLI:**

In the CLI, you must configure the interface IP address and DHCP server separately.

```
config system interface
   edit "port3"
      set mode static
      set ip 10.10.70.1 255.255.255.0
      set allowaccess fabric
   next
end
config system dhcp server
   edit 3
      set interface "port3"
      config ip-range
         edit 1
            set start-ip 10.10.70.2
            set end-ip 10.10.70.254
         next
      end
      set default-gateway 10.10.70.1
      set netmask 255.255.255.0
      set vci-match enable
      set vci-string "FortiAP"
   next
end
```

<!-- page 40 -->
The optional `vci-match` and `vci-string` fields ensure that the DHCP server will provide IP addresses only to FortiAP units.

**To configure IPv6 addresses on FortiGate to manage FortiAP unit - CLI:**

**1.** You can set IPv6 addresses and access options under the IPv6 section of the system interface.

```
config system interface
  edit "port3.66"
    config ipv6
      set ip6-address 2001:18:56:66::1/64
      set ip6-allowaccess ping fabric
      set ip6-send-adv enable
      set ip6-manage-flag enable
      set ip6-other-flag enable
    end
  next
end
```

**2.** You can set the IPv6 multicast address of an AC to enable FortiAP to discover the FortiGate through the multicast method.

```
config wireless-controller global
    set discovery-mc-addr6 FF02::18C
end
```

**3.** You can configure a DHCP6 server to enable FortiAP to discover the FortiGate through the DHCP method. On a third-party IPv6 DHCP server that FortiAP can reach, configure Option 52 for AC IPv6 Address. In the following example, the FortiGate is used as the DHCP server:

```
config system dhcp6 server
  edit 3
    set subnet 2001:18:56:66::/64
    set interface "port3.66"
    config options
      edit 1
        set code 52
        set type ip6
        set ip6 2001:18:56:66::1
      next
    end
    config ip-range
      edit 1
        set start-ip 2001:18:56:66::1000
        set end-ip 2001:18:56:66::1100
      next
    end
  next
end
```

<!-- page 41 -->
## Understanding FortiWiFi aplink1 interface

The `aplink1` interface is a management interface unique to FortiWiFi-8xF-2R models. It is a member of the existing `internal` hardware switch interface.

**To configure the aplink1 interface - CLI:**

```
config system virtual-switch
  edit "internal"
    set physical-switch "sw0"
    config port
        edit "aplink1"
      next
    end
  next
end
```
