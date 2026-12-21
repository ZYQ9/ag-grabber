---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Getting started with FortiAP management"
title: "Discovering, authorizing, and deauthorizing FortiAP units"
pages: [20, 25]
---

# Discovering, authorizing, and deauthorizing FortiAP units

<!-- page 20 -->

In order for FortiGate to manage a FortiAP unit, it must first discover the FortiAP and then authorize it.

For more information about discovery, authorization, and ways to pre-authorize FortiAPs, see Discovery and authorization of APs on page 244

## Discovering a FortiAP unit

For a FortiGate acting as an AP controller (AC) to discover a FortiAP unit, the FortiAP must be able to reach the AC. A FortiAP with the factory default configuration has various ways of acquiring an AC's IP address to reach it.

| **AC discovery** **type** | **Description** |
|---|---|
| Auto | The FortiAP attempts to be discovered in the below ways sequentially within an endless loop. |
| Static | The FortiAP sends discover requests to a preconfigured IP address that an AC owns. |
| **AC discovery** **type** | **Description** |
| DHCP | The FortiAP acquires the IP address of an AC in DHCP option 138 (the factory default) of a DHCP offer, which the FortiAP acquires its own IP address from. |
| DNS | The FortiAP acquires the AC's IP address by resolving a preconfigured FQDN. |
| FortiCloud | FortiGate Cloud discovers the FortiAP. |
| Broadcast | FortiAP is discovered by sending broadcasts in its local subnet. |
| Multicast | FortiAP is discovered by sending discovery requests to a multicast address of 224.0.1.140, which is the factory default. |

<!-- page 21 -->

See Advanced WiFi controller discovery on page 264 for more information on WiFi controller discovery methods.

## AC actions when a FortiAP attempts to get discovered

Enable `ap-discover` on the AC for the interface designed to manage FortiAPs:

```
config system interface
   edit "lan"
      set ap-discover enable
   next
end
```

The `ap-discover` command allows the AC to create an entry in the managed FortiAPs table when it receives the FortiAP's discovery request. The `ap-discover` command is enabled by default. When the FortiAP entry is created automatically, it is marked as *discovered* status, and is pending for an administrator's authorization, unless the following setting is present:

```
config system interface
    edit "lan"
        set auto-auth-extension-device enable
    next
end
```

<!-- page 22 -->
The `auto-auth-extension-device` command will allow AC authorize an new discovered FortiAP automatically without an administrator's manual authorization operation. The `auto-auth-extension-device` command is disabled by default.

## Authorize a discovered FortiAP

Once the FortiAP discovery request is received by AC, a FortiAP entry will be added to the managed FortiAP table and shown in *WiFi and Switch Controller > Managed FortiAPs*.

To authorize the specific AP, select the FortiAP entry, and then right-click and go to *Authorization > Authorize* from the context menu.

<!-- page 23 -->

Authorization can also be granted from the FortiAP details panel under the *Actions* menu.

Authorization can also be granted through the following CLI commands:

```
config wireless-controller wtp
    edit "FP423E3X16000320"
        set admin enable
    next
end
```

When you first authorize a FortiAP unit, FortiGate automatically generates an administrator password for the FortiAP if it does not already have one. The FortiAP also defaults to using the default FortiAP profile (determined by model). The FortiAP profile defines the entire configuration for the AP (see Creating a FortiAP profile on page 41). You can assign a different profile, if needed, by right-clicking the authorized FortiAP and selecting *Assign* *Profile*.

<!-- page 24 -->

## Deauthorize a managed FortiAP

To deauthorize a managed FortiAP, select the FortiAP entry, and then right-click and go to *Authorization >* *Deauthorize* from the context menu.

You can also deauthorize from the FortiAP details panel under the *Action* menu.

You can also deauthorize with the following CLI commands:

```
config wireless-controller wtp
    edit "FP423E3X16000320"
        set admin discovered
    next
end
```

When deauthorizing the FortiAP, you can configure whether the FortiAP password is retained or reset.

```
config wireless-controller
global
  set login-passwd-on-deauth [no-op | reset]
end
```

- `no-op`: Do nothing. The managed FortiAP's login password is not changed upon deauthorization.

- `reset`: Reset the managed FortiAP's login password upon deauthorization.

<!-- page 25 -->
