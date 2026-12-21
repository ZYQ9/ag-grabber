---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "Switch"
title: "Configuring auto-topology"
pages: [416, 417]
---

# Configuring auto-topology

<!-- page 416 -->

Starting in FortiSwitchOS 7.2.0, auto-network is enabled by default.

After an `execute factoryreset` command is executed on a FortiSwitch unit in standalone mode, the auto-network configuration is enabled by default. If you are not using auto-network, you must manually disable it:

```
config switch auto-network
   set status disable
end
config switch global
   set auto-fortilink-discovery disable
end
```

Use the auto-topology feature to automatically form an inter-switch link (ISL) between two switches. The ISL trunk contains all physical members connected between the same two switches. If a new link is connected between two switches with an existing ISL, the link is automatically added to the existing ISL trunk. The ISL trunk mode is lacp-active.

The ISL switch interface has the following properties:

- The native VLAN is determined by the auto-network mgmt-vlan setting.

- The allowed VLANs are 1 to 4,094.

- DHCP snooping is set to trusted.

- The STP edge port is disabled.

The `mgmt-vlan` is the VLAN to use for the native VLAN on ISL ports and the native VLAN on the internal switch interface.

Starting in FortiSwitchOS 8.0.0, the icon in the Switch > Interfaces page indicates that `auto-network` is enabled on the switch. When the icon is blue, it indicates an active inter-switch link (ISL) trunk.

Do not use the same VLAN for the `mgmt-vlan` and an existing switch virtual interface (SVI).

To configure auto-topology:

```
config switch auto-network
   set mgmt-vlan <1-4094>
   set status {enable | disable}
end
```

The following example shows how to enable auto-topology:

```
config switch auto-network
   set mgmt-vlan 101
   set status enable
end
```

The following example shows the ISL trunk:

```
config switch trunk
   edit "8DVTA18000567-0"
      set mode lacp-active
      set auto-isl 1
      set members "port8"
   next
end
```

<!-- page 417 -->
The following example shows the ISL switch interface:

```
config switch interface
   edit "8DVTA18000567-0"
      set allowed-vlans 1-4094
      set dhcp-snooping trusted
      set edge-port disabled
      set snmp-index 12
   next
end
```

To disable auto-topology for individual ports, assign the `default` LLDP profile (or a user-defined LLDP profile with `auto-isl` disabled). For example:

```
config switch physical-port
   edit "port8"
      set lldp-profile "default"
      set speed auto
   next
end
```
