---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "Switch"
title: "VLAN"
pages: [370, 387]
---

# VLAN

<!-- page 370 -->

FortiSwitch ports process tagged and untagged Ethernet frames. Untagged frames do not carry any VLAN information.

Tagged frames include an additional header (the 802.1Q header) after the Source MAC address. This header includes a VLAN ID. This allows the VLAN value to be transmitted between switches.

The FortiSwitch unit provides port parameters to configure and manage VLAN tagging.

This section covers the following topics:

- Native VLAN on page 370

- Allowed VLAN list on page 371

- Untagged VLAN list on page 371

- Frame processing on page 371

- Configuring VLANs on page 372

- Example 1 on page 372

- Example 2 on page 373

- VLAN stacking (QinQ) on page 374

- MAC/IP/protocol-based VLANs on page 380

- Private VLANs on page 384

- Dynamic VLAN pruning on page 386

## Native VLAN

You can configure a native VLAN for each port. The native VLAN is like a default VLAN for untagged incoming frames. Outgoing frames for the native VLAN are sent as untagged frames.

The native VLAN is assigned to any untagged frame arriving at an ingress port.

At an egress port, if the frame tag matches the native VLAN, the frame is sent out without the VLAN header.

<!-- page 371 -->

## Allowed VLAN list

The allowed VLAN list for each port specifies the VLAN tag values for which the port can transmit or receive frames.

For a tagged frame arriving at an ingress port, the tag value must match a VLAN on the allowed VLAN list or the native VLAN.

At an egress port, the frame tag must match the native VLAN or a VLAN on the allowed VLAN list.

## Untagged VLAN list

The untagged VLAN list on a port specifies the VLAN tag values for which the port will transmit frames without the VLAN tag. Any VLAN in the untagged VLAN list must also be a member of the allowed VLAN list.

The untagged VLAN list applies only to egress traffic on a port.

## Frame processing

Ingress processing ensures that the port accepts only frames with allowed VLAN values (untagged frames are assigned the native VLAN, which is implicitly allowed). At this point, all frames are now tagged with a valid VLAN.

The frame is sent to each egress port that can send the frame (because the frame tag value matches the native VLAN or an Allowed VLAN on the port).

### Ingress port

For an untagged frame:

The frame is tagged with the native VLAN and allowed to proceed.

- 

- The Allowed VLAN list is ignored.

For a tagged frame:

- The tag VLAN value must match an Allowed VLAN or the native VLAN.

- The frame retains the VLAN tag and is allowed to proceed.

To control what types of frames are accepted by the port:

```
config switch interface
   edit <interface>
      set discard-mode <all-tagged | all-untagged | none>
   end
```

| Variable | Description |
|---|---|
| all-tagged | Tagged frames are discarded, and untagged frames can enter the switch. |
| all-untagged | Untagged frames are discarded, and tagged frames can enter the switch. |
| none | By default, all frames can enter the switch, and no frames are discarded. |

<!-- page 372 -->

### Egress port

All frames that arrive at an egress port are tagged frames.

If the frame tag value is on the Allowed VLAN list, the frame is sent out with the existing tag.

If the frame tag value is the native VLAN or on the Untagged VLAN list, the tag is stripped, and then the frame is sent out.

Otherwise, the frame is dropped.

## Configuring VLANs

Use the following steps to add VLANs to a physical port interface.

Using the GUI:

1. Go to Switch > Interfaces. 2. Select a port and then click Edit. 3. Give the VLAN an appropriate name. 4. In the Native VLAN field, enter the identifier for the native VLAN of the port. 5. In the Allowed VLANs field, enter one or more identifiers for the allowed VLANs for the port. Separate multiple numbers with commas without any space. For example, `2,4,8-10`. 6. In the Untagged VLANs field, enter one or more identifiers for the untagged VLANs for the port. Separate multiple numbers with commas without any space. For example, `2,4,8-10`. 7. Click Update.

Using the CLI:

```
config switch interface
   edit <port>
      set native-vlan <vlan>
      set allowed-vlans <vlan> [<vlan>] [<vlan> - <vlan>]
      set untagged-vlans <vlan> [<vlan>] [<vlan> - <vlan>]
   end
```

## Example 1

The following example shows the flows for tagged and untagged frames.

<!-- page 373 -->

### Purple (dashed) flow

An untagged frame arriving at port3 is assigned VLAN 100 (the native VLAN) and flows to all egress ports that will send VLAN 100 (port1 and port4).

A tagged frame (VLAN 100) arriving at port4 is allowed (VLAN 100 is allowed). The frame is sent out from port1 and port3. On port3, VLAN 100 is the native VLAN, so the frame is sent without a VLAN tag.

### Blue (dotted) flow

An untagged frame arriving at port4 is assigned VLAN 300 (the native VLAN). Then it flows out all ports that will send VLAN 300 (port3).

A tagged frame (VLAN 300) arriving at port3 is allowed. The frame is sent to egress from port4. VLAN 300 is the native VLAN on port4, so the frame is sent without a VLAN tag.

## Example 2

The following is an example of an invalid tagged VLAN.

<!-- page 374 -->

### Green (dashed) flow

Between port1 and port2, frames are assigned to VLAN 1 at ingress, and then the tag is removed at egress.

### Blue (dotted) flow

Incoming on port3, a tagged frame with VLAN value 100 is allowed because 100 is the port3 native VLAN (the hardware VLAN table accepts a tagged or untagged match to a valid VLAN).

The frame will be sent on port1 and port4 (with frame tag 100).

## VLAN stacking (QinQ)

To see which models support this feature, refer to the FortiSwitch feature matrix.

VLAN stacking allows you to have multiple VLAN headers in an Ethernet frame. The value of the EtherType field specifies where the VLAN header is placed in the Ethernet frame.

Use the VLAN TPID profile to specify the value of the EtherType field. The FortiSwitch unit supports a maximum of four VLAN TPID profiles, including the default (0x8100). The default VLAN TPID profile (0x8100) cannot be deleted or changed.

<!-- page 375 -->

The following features are not supported with VLAN stacking:

- DHCP relay

- DHCP snooping

- IGMP snooping

- IP source guard

- PVLAN

- STP

NOTE: Settings under `config qnq` are for customer VLANs (C-VLANs). Other settings such as `set allowed-vlans`, `set native-vlan`, and `set vlan-tpid` are for service-provider VLANs (S-VLANs).

### Configuring VLAN stacking

Starting in FortiSwitchOS 7.4.3, you can use the CLI to specify the native customer VLAN (`native-c-vlan`) and allowed customer VLAN (`allowed-c-vlan`) when configuring VLAN stacking.

Using the GUI:

1. Go to Switch > Interfaces. 2. Select the interface that you want to configure and click Edit. 3. Select the Enable QinQ checkbox. 4. Select the Drop Packets on VLAN Miss checkbox if you want to drop the frame if the VLAN ID in the frameʼs tag is not defined in the VLAN-mapping configuration. 5. Select the Remove Inner checkbox if you want to remove the inner tag upon egress. 6. By default, the STP QnQ Admin checkbox is selected. You can clear the STP QnQ Admin checkbox if you are not using the options under it. 7. In the Add Inner field, enter the inner tag number for untagged frames upon ingress. 8. Click Follow S-Tag or Follow C-Tag to follow the priority of the S-tag (service tag) or C-tag (customer tag). NOTE: This command is not available on the 224D-FPOE, 248D, 424D, 424D-POE, 424D-FPOE, 448D, 448D-POE, 448D-FPOE, 224E, 224E-POE, 248E-POE and 248E-FPOE models.

9. Click + to add a VLAN mapping. a. In the ID field, enter a mapping entry identifier. b. In the Description field, enter a description of the mapping entry. c. In the C-VLAN field, enter a matching customer (inner) VLAN. d. In the New C-VLAN field, enter a new customer (inner) VLAN. NOTE: The VLAN must be in the portʼs allowed VLAN list.

10. Click Update.

Using the CLI (asterisks indicate the default setting):

```
config switch interface
   edit <interface_name>
      set vlan-tpid <default | string>
      config qnq
         set status {enable | *disable}
         set edge-type customer
         set vlan-mapping-miss-drop {enable | *disable}
         set add-inner <1-4095>
         set remove-inner {enable | *disable}
         set native-c-vlan <1-4094>
         set allowed-c-vlan <list_of_VLANs>
         set priority {follow-c-tag | *follow-s-tag}
         set s-tag-priority <0-7>
         config vlan-mapping
            edit <id>
              set description <string>
              set match-c-vlan <1-4094>
              set new-s-vlan <1-4094>
            end
         end
      next
   end
```

<!-- page 376 -->
| Variable | Description | Default |
|---|---|---|
| <interface_name> | Enter the name of the interface. | No default |
| vlan-tpid <default \| string> | Select which VLAN TPID profile to use. The default VLAN TPID profile has a value of 0x8100 and cannot be deleted or changed. This setting is only for service-provider VLANs (S- VLANs). NOTE: If you are not using the default VLAN TPID profile, you must have already defined the VLAN TPID profile with the `config switch vlan-tpid` command. | default |

> config qnq

| status {enable \| *disable} | Enable this setting to use the VLAN stacking (QinQ) mode. | disable |
|---|---|---|
| edge-type customer | If the QinQ mode is enabled, the edge type is set to customer. | customer |
| vlan-mapping-miss-drop {enable \| *disable} | If the QinQ mode is enabled, enable or disable whether a frame is dropped if the VLAN ID in the frameʼs tag is not defined in the vlan-mapping configuration. This option is available only when `allowed-c-vlan` has not been set. | disable |
| add-inner <1-4095> | If the QinQ mode is enabled, add the inner tag for untagged frames upon ingress. | No default |
| remove-inner {enable \| *disable} | If the QinQ mode is enabled, enable or disable whether the inner tag is removed upon egress. | disable |
| native-c-vlan <1-4094> | Specify the native C VLAN (1-4094) for untagged packets. When you specify a value for `native-c-vlan`, FortiSwitchOS adds the native inner tag to untagged frames upon ingress and removes the native inner tag at egress. | No default |
| Variable | Description | Default |
| allowed-c-vlan <list_of_ VLANs> | Specify single VLANs or ranges of VLANs. Use a comma to separate values without any spaces. The `allowed-c-` `vlan` applies to both ingress and egress. You must use less than 4,096 characters to list the VLANs. This option is available only when `vlan-mapping-miss-drop` is disabled. | No default |
| priority {follow-c-tag \| *follow- s-tag} | If the QinQ mode is enabled, select whether to follow the priority of the S-tag (service tag) or C-tag (customer tag). NOTE: This command is not available on the 224D- FPOE, 248D, 424D, 424D-POE, 424D-FPOE, 448D, 448D-POE, 448D-FPOE, 224E, 224E-POE, 248E-POE and 248E-FPOE models. | follow-s-tag |
| s-tag-priority <0-7> | If frames follow the priority of the S-tag (service tag), enter the priority value. This option is available only when the priority is set to `follow-s-tag`. NOTE: This command is not available on the 224D- FPOE, 248D, 424D, 424D-POE, 424D-FPOE, 448D, 448D-POE, 448D-FPOE, 224E, 224E-POE, 248E-POE and 248E-FPOE models. | 0 |
| <id> | Enter a mapping entry identifier. | No default |
| description <string> | Enter a description of the mapping entry. | No default |
| match-c-vlan <1-4094> | Enter a matching customer (inner) VLAN. | 0 |
| new-s-vlan <1-4094> | Enter a new service (outer) VLAN. NOTE: The VLAN must be in the portʼs allowed VLAN list. This option is only available after you set the value for `match-c-vlan`. | No default |

<!-- page 377 -->

Example configuration

```
config switch interface
   edit "port1"
      set native-vlan 3000
         config qnq
            set status enable
            set native-c-vlan 1
            set allowed-c-vlan 10,20
         end
      next
   end
```

<!-- page 378 -->
### Configuring VLAN mapping on an interface

Starting in FortiSwitchOS 7.0.2, partial VLAN mapping is supported by the FS-148F, FS-148F-POE, and FS-148F-FPOE models. Starting in FortiSwitchOS 7.0.3, partial VLAN mapping is supported by the FS-124F, FS-124F-POE, and FS-124F-FPOE models. Use the following syntax for partial VLAN mapping:

```
config switch interface
   edit <interface>
      config vlan-mapping
         edit <instance>
            set match-s-vlan <segment VLAN>
            set action replace
            set new-s-vlan <primary VLAN>
         next
      end
```

The FS-148F, FS-148F-POE, and FS-148F-FPOE models can map up to 1,024 physical or trunk ports. The FS-124F, FS-124F-POE,and FS-124F-FPOE models can map up to 512 physical or trunk ports. The FSR-216F-POE model can map up to 4,096 entries, but one VLAN can only be mapped to another VLAN; egress VLAN mapping can be enabled or disabled on individual ports.

Using the GUI:

1. Go to Switch > Interfaces. 2. Select the interface that you want to configure and click Edit. 3. In the ID field, enter a mapping entry identifier. 4. In the Description field, enter a description of the mapping entry. 5. In the Direction dropdown list, select Ingress or Egress. 6. If you selected Ingress for the direction: a. In the Action dropdown list, select Add S-VLAN or Replace C-VLAN or S-VLAN. b. In the C-VLAN field, enter a matching customer (inner) VLAN. c. In the New S-VLAN field, enter the new service (outer) VLAN. NOTE: The VLAN must be in the portʼs allowed VLAN list.

7. If you selected Egress for the direction: a. In the Action dropdown list, select Delete S-VLAN or Replace C-VLAN or S-VLAN. b. In the S-VLAN field, enter the matching service (outer) VLAN. 8. Click Update.

Using the CLI (asterisks indicate the default setting):

```
config switch interface
   edit <interface_name>
      set vlan-tpid <default | string>
      set vlan-mapping-miss-drop {enable | *disable}
      config vlan-mapping
         edit <id>
            set description <string>
            set direction ingress // ingress example
            set match-c-vlan <1-4094>
            set action {add | replace}
            set new-s-vlan <1-4094>
         next
         edit <id>
            set description <string>
            set direction egress // egress example
            set match-s-vlan <1-4094>
            set action {delete | replace}
            set new-s-vlan <1-4094>
         next
      end
   next
end
```

<!-- page 379 -->
| Variable | Description | Default |
|---|---|---|
| <interface_name> | Enter the name of the interface. | No default |
| vlan-tpid <default \| string> | Select which VLAN TPID profile to use. The default VLAN TPID profile has a value of 0x8100 and cannot be deleted or changed. This setting is only for service-provider VLANs (S- VLANs). NOTE: If you are not using the default VLAN TPID profile, you must have already defined the VLAN TPID profile with the `config switch vlan-tpid` command. | default |
| vlan-mapping-miss-drop {enable \| *disable} | Enable or disable whether a frame is dropped if the VLAN ID in the frameʼs tag is not defined in the vlan- mapping configuration. | disable |

> config vlan-mapping

| <id> | Enter an identifier for the VLAN mapping entry. | No default |
|---|---|---|
| description <string> | Enter a description of the VLAN mapping entry. | No default |
| direction {egress \| ingress} | Select the ingress or egress direction. | No default |
| match-s-vlan <1-4094> | If the direction is set to egress, enter the service (outer) VLAN to match. | 0 |
| match-c-vlan <1-4094> | If the direction is set to ingress, enter the customer (inner) VLAN to match. | 0 |
| Variable | Description | Default |
| action {add \| delete \| replace} | Select what happens when the frame is matched: • `add`—When the frame is matched, add the service VLAN. You cannot set the `action` to `add` for the egress direction. • `delete`—When the frame is matched, delete the service VLAN. You cannot set the `action` to `delete` for the ingress direction. • - `replace`—When the frame is matched, replace the customer VLAN or service VLAN. This option is only available after you set a value for `match-c-vlan` or `match-s-vlan`. | No default |
| new-s-vlan <1-4094> | Set the new service (outer) VLAN. This option is only available after you set the action to `add` or `replace` for the ingress direction or after you set the `action` to `replace` for the egress direction. | No default |

<!-- page 380 -->

### Configuring the VLAN TPID profile

Use the CLI to specify the value of the EtherType field in the VLAN TPID profile:

```
config switch vlan-tpid
   edit <VLAN_TPID_profile_name>
      set ether-type <0x0001-0xfffe>
   next
end
```

| Variable | Description | Default |
|---|---|---|
| <VLAN_TPID_profile_name> | Enter a name for the VLAN TPID profile name. | No default |
| ether-type <0x0001-0xfffe> | Enter a hexadecimal value for the EtherType field. | 0x8100 |

### Checking the VLAN stacking configuration

Use the CLI to check that VLAN stacking is configured correctly:

```
diagnose switch qnq dtag-cfg
```

## MAC/IP/protocol-based VLANs

The FortiSwitch unit assigns VLANs to packets based on the incoming port or the VLAN tag in the packet. The MAC/IP/protocol-based VLAN feature enables the assignment of VLANs based on specific fields in an ingress packet (MAC address, IP address, or layer-2 protocol).

<!-- page 381 -->

### Overview

When a MAC/IP/protocol-based VLAN is assigned to a port, the default behavior is for egress packets with that VLAN value to include the VLAN tag. Use the `set untagged-vlans <vlan>` configuration command to remove the VLAN tag from egress packets. For an example of the command, see the Example configuration on page 382.

The MAC/IP/protocol-based VLAN feature assigns the VLAN based on MAC address, IP address, or layer-2 protocol.

### MAC based

In MAC-based VLAN assignment, the FortiSwitch unit associates a VLAN with each packet based on the originating MAC address.

### IP based

In IP-based VLAN assignment, the FortiSwitch unit associates a VLAN with each packet based on the originating IP address or IP subnet. IPv4 is supported with prefix masks from 1 to 32. IPv6 is also supported, depending on hardware availability, with prefix lengths from 1 to 64.

### Protocol based

In protocol-based VLAN assignment, the FortiSwitch unit associates a VLAN with each packet based on the Ethernet protocol value and the frame type (ethernet2, 802.3d/SNAP, LLC).

### Configuring MAC/IP/protocol-based VLANs

Note the following prerequisites:

- The VLAN must be created in the FortiSwitch unit

- The VLAN needs to be allowed on the ingress port

Using the GUI:

1. Go to Switch > VLAN. 2. Select Add VLAN for a new VLAN or select Edit for an existing VLAN. 3. To configure a MAC-based VLAN: a. Select Add under Members by MAC Address. b. Enter a description and the MAC address. 4. To configure an IP-based VLAN: a. Select Add under Members by IP Address. b. Enter a description and the IP address. 5. Select Add or Update to save the settings.

Using the CLI:

```
config switch vlan
   edit <vlan-id>
      config member-by-mac
         edit <id>
            set mac xx:xx:xx:xx:xx:xx
            set description <128 byte string>
         next
      end
      config member-by-ipv4
         edit <id>
            set address a.b.c.d/e #subnet mask must 1-32
            set description <128 byte string>
         next
      end
      config member-by-ipv6
         edit <id>
            set prefix xx:xx:xx:xx::/prefix #prefix must 1-64
            set description <128 byte string>
         next
      end
      config member-by-proto
         edit <id>
            set frametypes ethernet2 802.3d llc #default is all
            set protocol 0xXXXX
         next
      end
   next
end
```

<!-- page 382 -->
NOTE: There are hardware limits regarding how many MAC/IP/protocol-based VLANs that you can configure. If you try to add entries beyond the limit, the CLI will reject the configuration:

- Editing an existing VLAN—when you enter `next` or `end` on the `config member-by` command

- Adding a new VLAN— when you enter `next` or `end` on the `edit vlan` command When VLANS are defined by `config member-by-ipv4` or `config member-by-ipv6` on some FortiSwitch

-  platforms (2xx and higher), matching ARP traffic is included in the assigned VLANs. For example, if the ARP target IP address or the ARP sender IP address match the member-by-ipv4 or member-by-ipv6 IP address, those ARP packets are included in the assigned VLANs.

### Example configuration

The following example shows a CLI configuration for MAC-based VLAN where a VOIP phone and a PC share the same switch port.

In this example, a unique VLAN is assigned to the voice traffic, and the PC traffic is on the default VLAN for the port.

<!-- page 383 -->

1. The FortiSwitch Port 10 is connected to PC2 (a VOIP phone), with MAC address 00:21:cc:d2:76:72. 2. The phone also sends traffic from PC3 (MAC= 00:21:cc:d2:76:80). 3. Assign the PC3 traffic to the default VLAN (1) on port 10. 4. Assign the voice traffic to VLAN 100.

Configure the voice VLAN

```
config switch vlan
   edit 100
      config member-by-mac
         edit 1
            set description "pc2"
            set mac 00:21:cc:d2:76:72
         next
      end
   end
end
```

Configure switch port 10

```
config switch interface
   edit "port10"
      # allow vlan=100 on this port
      # treat this as untagged on egress
      set allowed-vlans 100
      set untagged-vlans 100
      set snmp-index 10
   end
end
```

<!-- page 384 -->
### Checking the configuration

To view the MAC-based VLAN assignments, use the following command:

```
diagnose switch vlan assignment mac list sorted-by-mac
      00:21:cc:d2:76:72
                         VLAN: 100 Installed: yes
      Source: Configuration (entry 1)
      Description: pc2
```

## Private VLANs

A private VLAN (PVLAN) divides the original VLAN (termed the primary VLAN) into sub-VLANs (secondary VLANs), while retaining the existing IP subnet and layer-3 configuration. Unlike a regular VLAN, which is a single broadcast domain, a PVLAN partitions one broadcast domain into multiple smaller broadcast subdomains.

After a PVLAN VLAN is configured, the primary VLAN forwards frames downstream to all secondary VLANs.

There are two main types of secondary VLANs:

- Isolated: Any switch ports associated with an isolated VLAN can reach the primary VLAN, but not any other secondary VLAN. In addition, hosts associated with the same isolated VLAN cannot reach each other. Only one isolated VLAN is allowed in one PVLAN domain.

- Community: Any switch ports associated with a common community VLAN can communicate with each other and with the primary VLAN but not with any other secondary VLAN. You might have multiple distinct community VLANs within one PVLAN domain.

There are mainly two types of ports in a PVLAN: promiscuous (P-Port) and host.

- Promiscuous Port (P-Port): The switch port connects to a router, firewall, or other common gateway device. This port can communicate with anything else connected to the primary or any secondary VLAN. In other words, it is a type of a port that is allowed to send and receive frames from any other port on the VLAN.

- Host Ports further divides into two types – isolated port (I-Port) and community port (C-port).

- Isolated Port (I-Port): Connects to the regular host that resides on isolated VLAN. This port communicates only with P-Ports.

- Community Port (C-Port): Connects to the regular host that resides on community VLAN. This port communicates with P-Ports and ports on the same community VLAN.

### Creating and enabling a PVLAN

Using the GUI:

1. Go to Switch > VLAN. 2. Select Add VLAN to create a new PVLAN. 3. Enter the VLAN identifier. 4. Enter a description for the new PVLAN. 5. Select Enabled to enable the new Private VLAN. 6. Enter a single VLAN identifier for the isolated subVLAN. 7. If needed, enter one VLAN identifier or multiple VLAN identifiers for a common community subVLAN. 8. To save your changes, select Add at the bottom of the page.

<!-- page 385 -->

### Configuring the PVLAN ports

Using the GUI:

1. Go to Switch > Interfaces. 2. Select the port to configure. 3. Click Edit. 4. Select if the Private VLAN port is a promiscuous port or part of a sub-VLAN. 5. For a promiscuous port, select the primary VLAN identifier. 6. For a port that is part of a sub-VLAN, select the primary VLAN identifier and the sub-VLAN identifier. 7. Click Update.

### Private VLAN example

1. Enable a PVLAN:

```
config switch vlan
   edit 1000
      set private-vlan enable
      set isolated-vlan 101
      set community-vlans 200-210
   end
end
```

2. Configure the PVLAN ports:

```
config switch interface
   edit "port2"
      set private-vlan promiscuous
      set primary-vlan 1000
   next
   edit "port3"
      set private-vlan sub-vlan
      set primary-vlan 1000
      set sub-vlan 200
   next
   edit "port7"
      set private-vlan sub-vlan
      set primary-vlan 1000
      set sub-vlan 101
   next
   edit "port19"
      set private-vlan promiscuous
      set primary-vlan 1000
   next
   edit "port20"
      set private-vlan sub-vlan
      set primary-vlan 1000
      set sub-vlan 101
   next
   edit "port21"
      set private-vlan sub-vlan
      set primary-vlan 1000
      set sub-vlan 101
   end
end
```

<!-- page 386 -->
## Dynamic VLAN pruning

Starting in FortiSwitchOS 7.6.1, dynamic VLAN pruning is supported. VLAN pruning prevents unnecessary traffic from unused VLANs by only allowing traffic from the VLANs required for the inter-switch link (ISL) trunks. This process makes networks more efficient and preserves bandwidth. In addition, dynamic VLAN pruning eliminates the time spent on manual VLAN pruning and reduces the chance of errors. By default, dynamic VLAN pruning is disabled.

You can configure two timers for VLAN pruning:

- `join-timer`—Set how many milliseconds pass before another Join message is sent. When a port receives a Join message, the port sending the Join message is registered as belonging to an active VLAN. By default, the Join message is sent every 500 milliseconds.

- `leave-timer`—Set how many milliseconds pass after a Leave message is sent. When a port receives a Leave message, the port sending the Leave message is registered as belonging to an inactive VLAN. By default, the Leave message is sent every 1,800 milliseconds.

To enable VLAN pruning:

```
config switch global
   set vlan-pruning enable
end
```

To configure VLAN pruning:

```
config switch vlan-pruning
   set join-timer <20-1000>
   set leave-timer <600-3000>
end
```

To display all VLANs learned using VLAN pruning:

```
diagnose switch vlan-pruning dynamic-vlan list [<interface_name>]
```

For example:

```
diagnose switch vlan-pruning dynamic-vlan list port10
```

To display the received and transmitted counters with Generic VLAN Registration Protocol (GVRP) messages:

```
diagnose switch vlan-pruning protocol-packet stats [<interface_name>]
```

For example:

```
FS1E48T422005187 # diagnose switch vlan-pruning protocol-packet stats
Receive(RX) and transmit(TX) counters for GVRP vlan states
RX: JE JI LE LI LA E
TX: JE JI LE LI LA E
JE: JoinEmpty JI: JoinIn LE: LeaveEmpty
LI: LeaveIn LA: LeaveAll E: Empty
```

<!-- page 387 -->
