---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "Switch"
title: "Precision Time Protocol"
pages: [423, 436]
---

# Precision Time Protocol

<!-- page 423 -->

This section covers the following topics:

- PTP node types on page 424

- PTP message types on page 425

- Packet flow in end-to-end mode on page 426

- Packet flow in peer-to-peer mode on page 427

- PTP profiles on page 427

- PTP settings on page 429

- PTP policies on page 429

- Applying PTP to an interface on page 430

- Topology examples on page 431

- Configuring PTP on page 431

- Troubleshooting PTP on page 433

- Configuration example on page 434

- PTP operation details and limitations on page 435

The Precision Time Protocol (PTP) defines packet-based time synchronization, which is described in IEEE 1588v2. You can use PTP to synchronize clocks across networks for high clock accuracy within the submicrosecond to nanosecond

<!-- page 424 -->

range. PTP is required in time-sensitive applications such as telecommunications, audiovisual, and electric power generation, transmission, and distribution.

FortiSwitchOS supports only PTP version 2.

There are two PTP modes:

- End-to-end mode

The link delay is measured from end to end between the master node and slave node. The sum of the switch residence time along the path is reported to the slave node. The Correction Field (CF) of the PTP Sync messages is then updated with the residence time.

- Peer-to-peer mode

All link delays are measured on a peer-to-peer basis. The sum of the switch residence time and link delay along the path is reported to the slave node. The CF of the PTP Sync messages is then updated with the link delay added to the residence time

The following table describes FortiSwitchOS support for PTP.

| Supported platforms | Supported software releases | Supported PTP modes |
|---|---|---|
| FS-424E-Fiber, FS-448E, FS-448E-POE, and FS-448E-FPOE | • FortiSwitchOS 7.4.3 or later • FortiSwitchOS 7.2.7 or later | End-to-end and peer-to- peer modes |
| FSR-424F-POE | FortiSwitchOS 7.4.0 or later | End-to-end and peer-to- peer modes |
| FS-224D, FS-224E, FS-4xxE, FS-1024E, FS-1048E, FS-T1024E, FS-T1024F- FPOE, FS-3032E | FortiSwitchOS 6.4.0 or later | End-to-end mode |

## PTP node types

FortiSwitchOS supports both the transparent clock and boundary clock.

| PTP node | Description |
|---|---|
| Transparent clock | This PTP node has more than one port. It does not participate in the Best Master Clock Algorithm and does not pass the VLAN boundary. PTP messages (except peer-to-peer PDelay messages) are forwarded through the FortiSwitch unit. The transparent clock updates the CF in the Sync messages based on the PTP mode. |
| Boundary clock | Starting in FortiSwitchOS 7.4.3, the FSR-424F-POE, FS-424E-Fiber, FS-448E, FS-448E-POE, and FS-448E-FPOE models support the boundary clock. The boundary clock is a PTP node with more than one port. It connects to multiple networks across VLANs. The boundary clock participates in the Best Master Clock Algorithm. It synchronizes itself to a master clock and then distributes the time. |

<!-- page 425 -->

## PTP message types

The following table describes the types of PTP messages.

| PTP message | Description | PTP mode | PTP node |
|---|---|---|---|
| Announce | The Announce message establishes the synchronization hierarchy and announces who is the grandmaster clock (GM). | Both | Boundary and transparent clocks |
| Sync | The Sync message provides the value of the GM’s time to the slave clock. | Both | Boundary and transparent clocks |
| Follow_Up | The Follow_Up message provides the value of the synchronized time, which is used in the two-step mode. | Both | Boundary and transparent clocks |
| Delay_Req | The Delay_Req message provides the slave clock time to the GM. | End-to-end mode | Boundary and transparent clocks |
| Delay_Resp | The Delay_Resp message provides the GM time to the slave clock. | End-to-end mode | Boundary and transparent clocks |
| PDelay_Req | The PDelay_Req message measures the PTP link delay between two PTP ports. | Peer-to-peer mode | Boundary and transparent clocks in peer-to-peer mode |
| PDelay_Resp | The PDelay_Resp message measures the PTP link delay between two PTP ports. | Peer-to-peer mode | Boundary and transparent clocks in peer-to-peer mode |
| PDelay_Resp_ Follow_Up (peer to peer) | The PDelay_Resp_Follow_Up message measures the PTP link delay between two PTP ports, which is used in the two-step mode. | Peer-to-peer mode | Boundary and transparent clocks in peer-to-peer mode |

<!-- page 426 -->

## Packet flow in end-to-end mode

The following figure shows the end-to-end Sync message (two-step mode):

The following figure shows the end-to-end Delay_Req and Delay_Resp messages (two-step mode):

<!-- page 427 -->

## Packet flow in peer-to-peer mode

The following figure shows the Sync and Delay messages in the peer-to-peer transparent clock:

## PTP profiles

If you are not using one of the defined profiles, configure a custom PTP profile.

Starting in FortiSwitchOS 8.0.0, layer-3 PTP is supported. To use layer-3 PTP, set the `mode` to `transparent-p2p`, `boundary-e2e`, or `boundary-p2p` and set `transport` to `ipv4-UDP-mcast`.

| Parameter | Description | Default value in end- to-end mode | Default value in peer-to-peer mode |
|---|---|---|---|
| {default \| name_ of_PTP_profile} | Name of the PTP profile. | No default | No default |
| announce- interval {0.25sec \| 0.5sec \| 1sec \| 2sec \| 4sec} | Select the number of seconds between Announce messages. This option is available only when `mode` is set to `boundary-e2e` or `boundary-p2p`. | 1sec | 1sec |
| Parameter | Description | Default value in end- to-end mode | Default value in peer-to-peer mode |
| announce- timeout <2-10> | Select how many seconds before the PTP Announce message expires. This option is available only when `mode` is set to `boundary-e2e` or `boundary-p2p`. | 3 | 3 |
| description <description_ of_PTP_ profile> | Description of the PTP profile. | No default | No default |
| domain <0- 255> | PTP domain number. The range of values is 0-255. This option is available only when `mode` is set to `transparent-p2p`, `boundary-e2e`, or `boundary-` `p2p`. | 1 | For the transparent clock, the default value is 1 if using the `default` PTP profile or 254 if using the `power` PTP profile. |
| min-delay-req- interval {0.25sec \| 0.5sec \| 1sec \| 2sec \| 4sec} | Select the number of seconds between Delay_Req messages. This option is available only when `mode` is set to `boundary-e2e`. | 1sec | Not applicable |
| mode {boundary-e2e \| boundary-p2p \| transparent-e2e \| transparent- p2p} | PTP mode. You can select from the following modes: • `boundary-e2e`—Boundary clock using the end- to-end mode. • `boundary-p2p`—Boundary clock using the peer-to-peer mode. • `transparent-e2e`—Transparent clock using the end-to-end mode. • `transparent-p2p`—Transparent clock using the peer-to-peer mode. | transparent-e2e | Not applicable. You need to create a profile and set the mode to `boundary-p2p` or `tranparent-` `p2p`. |
| pdelay-req- interval {0.25sec \| 0.5sec \| 1sec \| 2sec \| 4sec} | The time between PDelay_Req messages. You can select 0.25, 0.5, 1, 2, or 4 seconds. The default value is 1 second. This option is available only when `mode` is set to `transparent-p2p` or `boundary-p2p`. | Not applicable | 1sec |
| priority1 <0- 255> | Set the PTP priority 1. Use a smaller number for a higher priority. | 128 | 128 |
| Parameter | Description | Default value in end- to-end mode | Default value in peer-to-peer mode |
|  | This option is available only when `mode` is set to `boundary-e2e` or `boundary-p2p`. |  |  |
| priority2 <0- 255> | Set the PTP priority 2. Use a smaller number for a higher priority. This option is available only when `mode` is set to `boundary-e2e` or `boundary-p2p`. | 128 | 128 |
| ptp-profile {default \| C37.238-2017} | PTP profile. Select `default` for the IEEE 1588 default profile or `C37.238-2017` for the power profile. `C37.238-2017` is available only when `mode` is set to `transparent-p2p`. | default | default |
| sync-interval {0.25sec \| 0.5sec \| 1sec \| 2sec \| 4sec} | Select how many seconds between clock synchronization. | 1sec | 1sec |
| transport {ipv4- UDP-mcast \| l2- mcast} | Select the PTP message transmission: • `ipv4-UDP-mcast`—Layer-3 IPv4 multicast • `l2-mcast`—Layer-2 multicast This option is available only when `mode` is set to `transparent-p2p`, `boundary-e2e`, or `boundary-` `p2p`. | Layer-2 multicast | Layer-2 multicast |

<!-- page 428 -->

<!-- page 429 -->

## PTP settings

Enable or disable PTP and select which PTP profile will use these PTP settings.

| Parameter | Description | Default value |
|---|---|---|
| status | Enable or disable PTP. | disable |
| profile | The `default` profile is automatically selected. NOTE: On some legacy platforms, the `default` profile must be manually selected. | `default` |

## PTP policies

You can configure a custom PTP policy or use the default PTP policy.

<!-- page 430 -->

| Parameter | Description | Default value |
|---|---|---|
| name | Name of the PTP policy. | `default` |
| bmc-selection {0 \| 1 \| 2} | When the boundary clock is being used, set the role for the port: • 0—FortiSwitch automatically assigns the role for the port. • 1—Master-only role • 2—Slave-only role | 0 |
| description | Description of the PTP policy. | No default |
| vlan | The VLAN that will use the PTP policy. The range of values is 0-4094. Setting `vlan` to 0 means that the native VLAN is used for PDelayXXX messages. NOTE: The VLAN must be a valid VLAN that the interface belongs to. Selecting an invalid VLAN can affect the performance. | 0 |
| vlan-pri | The priority of the PTP VLAN; it corresponds to the 802.1p priority. The VLAN priority is used only when there is traffic congestion. The range of values is 0-7. Set `vlan-pri` to 7 for the highest priority. | 4 |

## Applying PTP to an interface

If you are using layer-2 PTP and you are not using the default PTP policy, you can apply your custom PTP policy to a port:

```
config switch interface
   edit <interface_name>
      set ptp-status {enable | disable}
      set ptp-policy <PTP_policy_name>
   next
end
```

If you are using layer-3 PTP, you can enable or disable PTP on the switch virtual interface (SVI) or routed VLAN interface (RVI):

- If you are using PTP on an SVI, the layer-3 address used for PTP by a switch interface (port or trunk) is obtained from the virtual interface configured on the PTP VLAN of the interface, which is obtained from the interface policy. Because there is only one PTP VLAN for a switch interface, the layer-3 address is unique. You must use the `boundary-e2e`, `boundary-p2p`, or `transparent-p2p` mode in the PTP profile.

- If you are using PTP on an RVI, the layer-3 address used for PTP is obtained from the address configured on the RVI because an RVI corresponds to a single switch interface. PTP on RVIs is supported by the `boundary-e2e` and `boundary-p2p` modes. There is no layer-2 PTP support on RVI interfaces.

If a layer-3 address is not configured on a virtual interfacr, the corresponding switch interface is excluded from being considered for layer-3 PTP.

For example:

```
config system interface
   edit "VLAN101"
      set ip 100.1.0.3 255.255.255.0
      set snmp-index 33
      set ptp-status enable
      set vlanid 101
      set interface "internal"
   next
end
```

<!-- page 431 -->
## Topology examples

The following are three examples of supported topologies.

## Configuring PTP

Follow these steps to configure PTP:

1. Configure a PTP profile or use the `default` profile. 2. Configure the PTP settings.

Enable or disable PTP and select which PTP profile will use these PTP settings. The `default` profile is automatically selected.

3. Configure the default PTP policy or create a custom PTP policy.

Select which VLAN will use the PTP policy and the priority of the VLAN. The default PTP policy is applied to all ports. If you want to select which ports to apply the PTP policy to, you need to create a custom PTP policy.

4. If you are not using the default PTP policy, select which port to apply your custom PTP policy to.

By default, the PTP status is enabled.

<!-- page 432 -->

To configure PTP:

1. If you are not using the `default` profile, configure a PTP profile:

```
config system ptp profile
   edit {default | name_of_PTP_profile}
      set announce-interval {0.25sec | 0.5sec | 1sec | 2sec | 4sec}
      set announce-timeout <2-10>
      set description <description_of_PTP_profile>
      set domain <0-255>
      set min-delay-req-interval {0.25sec | 0.5sec | 1sec | 2sec | 4sec}
      set mode {boundary-e2e | boundary-p2p | transparent-e2e | transparent-p2p}
      set pdelay-req-interval {0.25sec | 0.5sec | 1sec | 2sec | 4sec}
      set priority1 <0-255>
      set priority2 <0-255>
      set ptp-profile {default | C37.238-2017}
      set sync-interval {0.25sec | 0.5sec | 1sec | 2sec | 4sec}
      set transport l2-mcast
   next
end
```

For example:

```
config system ptp profile
   edit newprofile
      set description "New PTP profile"
      set domain 1
   next
end
```

2. Enable or disable PTP and select which PTP profile will use these PTP settings:

```
config switch ptp settings
   set status {enable | disable}
   set profile {default | name_of_PTP_profile}
end
```

For example:

```
config switch ptp settings
   set status enable
   set profile newprofile
end
```

3. Configure the default PTP policy or create a custom PTP policy:

```
config system ptp interface-policy
   edit {default | PTP_policy_name}
      set bmc-selection {0 | 1 | 2}
      set description <description_of_PTP_policy>
      set vlan <0-4094>
      set vlan-pri <0-7>
   next
end
```

For example:

```
config system ptp interface-policy
   edit newPTPpolicy
      set bmc-selection 0
      set description "PTP policy for VLAN 100"
      set vlan 100
      set vlan-pri 3
   next
end
```

<!-- page 433 -->
4. If you are not using the default PTP policy, apply your custom PTP policy to a port:

```
config switch interface
   edit <interface_name>
      set ptp-status {enable | disable}
      set ptp-policy <PTP_policy_name>
   next
end
```

For example:

```
config switch interface
   edit port5
      set ptp-status enable
      set ptp-policy newPTPpolicy
   next
end
```

## Troubleshooting PTP

Use the following command to troubleshoot your PTP configuration:

```
diagnose switch ptp port get-link-delay
```

For example:

```
SR24FPTF21000005 # diagnose switch
                                    ptp port get-link-delay
Portname
             Speed
                    Link-Delay
__________
             _____
                    ___________
port1
             1G
                     -
port2
             1G
                     -
port3
             2.5G
                     2286ns
port4
             2.5G
                     2300ns
port5
             1G
                     628ns
port6
             1G
                     628ns
port7
             2.5G
                     2294ns
port8
             1G
                     -
port9
             2.5G
                     4718ns
port10
             2.5G
                     -
port11
             2.5G
                     4600ns
port12
             2.5G
                     4614ns
port13
             1G
                     679ns
port14
             1G
                     669ns
port15
             1G
                     675ns
port16
             1G
                     681ns
port17
             1G
                     688ns
port18
             2.5G
                     -
port19
             2.5G
                     -
port20
             2.5G
                     -
port21
             2.5G
                     -
port22
             1G
                     670ns
port23
             2.5G
                     -
port24
             2.5G
                     -
port25
             10G
                     -
port26
             10G
                     -
port27
             10G
                     -
port28
             10G
                     -
port29
             40G
                     -
port30
             40G
                     32ns
```

<!-- page 434 -->
## Configuration example

```
config system ptp profile
   edit "default"
      set mode transparent-e2e
   next
   edit "power"
      set domain 254
      set mode transparent-p2p
      set ptp-profile C37.238-2017
   next
   edit "1588-e2e"
      set mode transparent-e2e
   next
end
config switch ptp settings
   set status enable
   set profile "power"
end
config system ptp interface-policy
   edit "default"
   next
   edit "policy1"
      set vlan 100
      set vlan-pri 4
   next
   edit "policy2"
      set vlan 200
      set vlan-pri 7
   next
end
config switch interface
   edit "port3"
      set allowed-vlans 100
      set snmp-index 51
      set ptp-policy "policy1"
   next
end
```

<!-- page 435 -->
## PTP operation details and limitations

Review the following limitations before configuring PTP:

- When using the peer-to-peer mode, interoperability with IGMP snooping is not supported.

- When using the peer-to-peer mode, using the `diagnose switch ptp port add-link-delay` command does not work.

- When using the peer-to-peer mode, Fortinet recommends setting `pdelay-req-interval` to `1sec` because the power profile limits it to 1 second.

- When using the peer-to-peer mode, PTP events are not logged in syslog.

- Setting `ptp-policy` on a switch interface is valid only in peer-to-peer mode.

- When using the end-to-end mode, if PTP is over IPv4 multicast and IGMP snooping is enabled on the VLAN that forwards PTP, you must add an IGMP static group entry to facilitate the forwarding of the PTP packets.

- The STP blocking port does not block PTP Announce, Sync, and FollowUp messages.

- Ports send out PDelayXXX messages intermittently when other ports do not allow the PTP VLAN. To work around this issue, make sure that the configured PTP VLAN in the interface policy is allowed (or native) in all ports in the switch.

- In the HSR and PRP modes, the PDelayXXX messages are always untagged, and the policy on the interface is ignored; this limitation applies only to HSR and PRP ports.

- Under the HSR/PRP mode, the interlink ports can only send untagged PDelayXXX messages. The PTP VLAN used by the interlink ports must be the same as the native VLAN, which matches `hsr-internal-vlan` or `prp-internal-vlan`.

- The link delay for the HSR/PRP trunk ports is not computed after the FortiSwitch unit is restarted. To work around this issue, use an automation stitch to restart PTP. For example:

```
config system automation-action
   edit "restart-ptp"
      set action-type cli-script
      set script "config switch ptp setting
      set status disable
      end
      config switch ptp setting
      set status enable
      end"
      set accprofile "super_admin"
   next
end
config system automation-trigger
   edit "restart-ptp"
      set event-type reboot
   next
end
config system automation-stitch
   edit "1"
      set trigger "restart-ptp"
      set action "restart-ptp"
   next
end
```

<!-- page 436 -->
