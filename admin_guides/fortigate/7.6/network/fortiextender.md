---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Network"
title: "FortiExtender"
pages: [709, 712]
---

# FortiExtender

<!-- page 709 -->

Two configuration modes are available on FortiGate for FortiExtender integration: WAN extension mode and LAN extension mode.

For information about configuring FortiExtender, see the FortiExtender Admin Guide (FGT-Managed) and Admin Guide (Standalone).

## WAN extension mode

In WAN extension mode, the FortiExtender works as an extended WAN interface in IP pass-through mode. The FortiGate manages FortiExtender over the CAPWAP protocol in IP pass-through mode, and is integrated into

<!-- page 710 -->

FortiOS as a manageable interface.

Sample configurations in WAN extension mode could include connecting a FortiExtender to two FortiGates in HA active-passive mode, or connecting two FortiExtenders to two FortiGates in HA active-active mode to provide dual active redundancy for wireless WAN access.

For more information, see FortiExtender and FortiGate integration in the FortiExtender (Managed) Administration Guide.

## LAN extension mode

The LAN extension configuration mode allows FortiExtender to provide remote thin edge connectivity back to the FortiGate over a backhaul connection. A FortiExtender deployed at a remote location will discover the FortiGate access controller (AC) and form an IPsec tunnel (or multiple tunnels when multiple links exist on the FortiExtender) back to the FortiGate. A VXLAN is established over the IPsec tunnels to create an L2 network between the FortiGate and the network behind the remote FortiExtender.

For more information, see FortiExtender as FortiGate LAN extension in the FortiExtender (Managed) Administration Guide.

## Maximum FortiExtender devices supported per mode

FortiOS supports a maximum number of FortiExtender devices in WAN or LAN extension mode; see FortiExtender and FortiGate integration for details.

## Adding a FortiExtender

To add a FortiExtender to the FortiGate, create a virtual FortiExtender interface, then add a FortiExtender and assign the interface to the modem. Like other interface types, the FortiExtender interface can be used in static routes, SD-WAN (see Manage dual FortiExtender devices), policies, and other functions.

<!-- page 711 -->

**To create a virtual FortiExtender interface in the GUI:**

**1.** Go to *Network > Interfaces* and click *Create New > FortiExtender*. **2.** Enter a name for the interface. **3.** Configure the remaining settings as needed. See Interface settings on page 205 for more details.

**4.** Click *OK*.

**To add a FortiExtender in the GUI:**

**1.** Go to *Network > FortiExtender* and click *Create New > Extenders*. **2.** Enter your FortiExtender's serial number in the *Serial number* field. **3.** Optionally, set an *Alias* for the FortiExtender. **4.** In the *State* section, enable *Authorized*. **5.** Set *Interface* to the FortiExtender interface. **6.** Configure the remaining setting as required. See the FortiExtender Administration Guide (FGT-Managed) for more information.

**7.** Click *OK*. **8.** In the extenders list, right-click on the FortiExtender and select *Diagnostics and Tools* to review the modem and SIM status, and other details about the FortiExtender.

**To create a virtual FortiExtender interface in the CLI:**

```
config system interface
    edit "fext"
        set vdom "root"
        set mode dhcp
        set allowaccess ping https speed-test
        set type fext-wan
        set role wan
        set snmp-index 18
        set estimated-upstream-bandwidth 1000
        set estimated-downstream-bandwidth 500
    next
end
```

<!-- page 712 -->
**To configure the FortiExtender in the CLI:**

```
config extension-controller extender
    edit "FX211E"
        set authorized enable
        set extension-type wan-extension
        set profile <profile>
        config wan-extension
            set modem1-extension "fext"
        end
    next
end
```

The `device-id` is automatically configured by the FortiGate.

**To verify the modem settings in the CLI:**

```
get extender modem-status FX211E0000000000 1
Modem 0:
    physical_port:
                         2-1.2
    manufacture:
                         Sierra Wireless, Incorporated
    product:
                         Sierra Wireless, Incorporated
    ....
```
