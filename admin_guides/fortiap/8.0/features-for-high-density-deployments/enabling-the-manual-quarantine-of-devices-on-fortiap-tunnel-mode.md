---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Features for high-density deployments"
title: "Enabling the manual quarantine of devices on FortiAP (tunnel mode)"
pages: [357, 359]
---

# Enabling the manual quarantine of devices on FortiAP (tunnel mode)

<!-- page 357 -->

Quarantine is disabled by default and must be manually enabled. You can only quarantine tunnel mode SSIDs.

Quarantined MAC addresses are blocked on the connected FortiAP from the network and the LAN. When a tunnel VAP is created, a sub-interface named *wqtn* is automatically created under tunnel interface. This sub-interface is added under a software switch. When a host is put into quarantine VLAN, it will get its IP from the quarantine VLAN's DHCP server, and become part of the quarantined network.

**To enable quarantine - GUI:**

**1.** Go to WiFi and Switch Controller > SSIDs and select the SSID. **2.** Enable *Quarantine Host*. **3.** Click *OK*.

<!-- page 358 -->

**To quarantine a wireless client - GUI:**

**1.** You can quarantine a client from multiple locations:

- Go to *Dashboard > WiFi > Clients by FortiAP*.

- Go to *WiFi and Switch Controller > WiFi Clients*. **2.** Select the wireless client and then click *Quarantine*.

**To enable quarantine - CLI:**

**1.** Under virtual access point (VAP) settings, enable quarantine:

```
config wireless-controller vap
   edit wifi-vap
      set quarantine enable
   next
end
```

**2.** Quarantine a wireless client. The example client has the MAC address b4:ae:2b:cb:d1:72:

```
config user quarantine
   config targets
      edit "DESKTOP-Surface"
         config macs
            edit b4:ae:2b:cb:d1:72
              set description "Surface"
            next
         end
      next
   end
end
```

Host endpoints can be entered in a single place and the host will be quarantined throughout the access layer devices on the Fortinet Security Fabric.

**Syntax - Software Switch, DHCP, and User Quarantine**

```
config system switch-interface
   edit "wqt.root"
      set vdom "root"
      set member "wqtn.26.AV-Qtn"
   next
end
config system dhcp server
   edit <id>
      set interface "AV-Qtn"
      config ip-range
         edit <id>
            set start-ip 10.111.0.2
            set end-ip 10.111.0.254
         next
      ...
config user quarantine
   set quarantine {enable | disable}
end
```

To list stations in quarantine, use the following diagnose command:

```
diagnose wireless-controller wlac -c sta-qtn
```

<!-- page 359 -->
