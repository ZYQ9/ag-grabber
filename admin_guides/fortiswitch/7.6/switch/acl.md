---
product: "FortiSwitchOS"
version: "7.6.7"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9c663509-50a3-11f1-a33a-02356ffb40d9/FortiSwitchOS-7.6.7-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/7.6.7/fortiswitchos-administration-guide"
chapter: "Switch"
title: "ACL"
pages: [293, 313]
---

# ACL

<!-- page 293 -->

You can use access control lists (ACLs) to configure policies for three different stages in the pipeline:

- Ingress stage for incoming traffic

- Prelookup stage for processing traffic

- Egress stage for outgoing traffic

You can use an ACL policy at the ingress or egress stage to mirror packets to another port, interface, or trunk. You can mirror traffic from VLANs as well.

This section covers the following topics:

- ACL policy attributes on page 295

- ACL groups on page 295

- Configuring an ACL policy on page 296

- Configuration examples on page 304

- Selective packet sampling on page 310

- Creating a schedule on page 310

- Maximum number of ACL entries on page 312

NOTES:

- Before FortiSwitchOS 6.0.0, you used the `config switch acl policy` command to configure ACL policies only for the ingress stage. In FortiSwitchOS 6.0.0 and later, the `config switch acl` command has changed to specify which stage is being configured.

- Starting in FortiSwitchOS 6.2.0, you can create groups for multiple ingress ACLs.

- Starting in FortiSwitchOS 7.2.0, you can count ingress and egress packets by color: o Ingress packets are marked green if the traffic rate is within the guaranteed information rate. Ingress packets are marked yellow if they exceed the committed burst size but do not exceed the excess burst size. All other ingress packets are marked red. o Egress packets are marked green if the traffic rate is within the guaranteed information rate. All other egress packets are marked yellow.

The colors are displayed in the Switch > Monitor > ACL Counters page and in the output of the `get switch acl` `counters {all | egress | ingress}` commands. To use this feature, you must configure the ACL policer first.

- The FS-524D-FPOE models do not support all action options on the ingress policy.

- For the FS-448E, FS-448E-FPOE, and FS-448E-POE models, the prelookup stage is limited to 504 ACL entries.

- Starting in FortiOS 7.4.0 with FortiSwitchOS 7.4.0, ACL configuration is supported in FortiLink mode.

<!-- page 294 -->

- There are some limitations for ACL configuration on the FS-124E, FS-124E-POE, FS-124E-FPOE, FS-148E, FS-148E-POE, FS-108F, FS-108F-POE, FS-108F-FPOE, FS-124F, FS-124F-POE, FS-124F-FPOE, FS-148F, FS-148F-POE, and FS-148F-FPOE models: o The layer-4 port range is limited and might not be available in FortiSwitchOS 6.4.0. o Use the `get switch acl usage` command to find out how many counters are available on your switch model. o If a classifier was created with only layer-2 fields, layer-3 fields cannot be added later. If a classifier was created with only layer-3 fields, layer-2 fields cannot be added later. o You cannot use both drop and redirect actions in the same ACL policy. o Only the ingress policy can be configured. There are seven options (`dst-ip-prefix`, `dst-mac`, `ether-type`, `service`, `src-ip-prefix`, `src-mac`, and `vlan-id`) for configuring the classifier and five options (`cos-queue`, `count`, `drop`, `outer-vlan-tag`, and `redirect`) for configuring the action.

- The `set redirect` command works differently for the following switch models: o For the FS-124E, FS-124E-POE, FS-124E-FPOE, FS-148E, and FS-148E-POE models, the egress VLAN membership is not necessary. o For the FS-148F, FS-148F-POE, FS-148F-FPOE, FS-124F, FS-124F-POE, and FS-124F-FPOE models, the egress VLAN membership is necessary. o For the FS-6xxF models, the `set redirect` command only works if the ports are in the same VLAN.

- ACL configuration was enhanced in the CLI in FortiSwitchOS 7.6.1: o You can now define the source and destination mask address to be matched, in addition to the source and destination MAC address, for classifiers for ACL ingress policies. o You can now specify the layer-3 interface name for layer-3 unicast classification for ACL ingress policies. o When you customize an SCTP, TCP, or UDP service for an ACL policy, you can now define a port mask.

- Starting in FortiSwitchOS 7.6.2, the FS-6xxF models now support the following ACL classifiers: o cos o dscp o ether-type o l3-interface o service

- Starting in FortiSwitchOS 7.6.2, the FS-6xxF models now support the following ACL actions: o cos-queue o remark-cos o remark-dscp

- The density mode allows more ACL entries by optimizing resource usage in hardware. Fortinet recommends using the density mode when ACL configuration is not expected to be changed frequently. In density mode, ACL resources allocated in hardware are not removed, so you must restart the FortiSwitch unit or compress the ACL using the `execute acl key-compaction` command, which affects ACL service.

To enable the density mode:

```
config switch acl settings
   set density-mode enable
end
```

Refer to the FortiSwitch feature matrix to see which FortiSwitch models support these features.

<!-- page 295 -->

## ACL policy attributes

Key attributes of a policy include:

- Interface. The interface(s) on which traffic arrives at the switch. The interface can be a port, a trunk, or all interfaces. The policy applies to ingress traffic only (not egress traffic).

- Classifier. The classifier identifies the packets that the policy will act on. Each packet can be classified based on one or more criteria. Criteria include source and destination MAC address, VLAN id, source and destination IP address, or service (layer 4 protocol id and port number).

- Marking involves setting bits in the packet header to indicate the priority of this packet.

- Actions. If a packet matches the classifier criteria for a given ACL, the following types of action might be applied to the packet:

allow or block the packet, redirect the packet, mirror the packet o

o police the traffic o mirror the packet to another port, interface, or trunk o mirror the traffic (you can mirror the traffic from VLANs as well) o CoS queue assignment o outer VLAN tag assignment o egress mask to filter packets o specify a schedule when the ACL policy will be applied o make the ACL policy active or inactive

The switch uses specialized TCAM memory to perform ACL matching.

Each model of the FortiSwitch unit provides different ACL-related capabilities. When you configure the ACL policy, the system will reject the request if the hardware cannot support it.

## ACL groups

Configuring ACL groups allow the same packet to match multiple ACL rules. If the actions do not conflict, the actions from all matches are performed. If the actions do conflict, the action for the group with the lowest number has the highest priority. You can also use different ACL groups to create a multislice ACL.

The default ACL group for the ingress, prelookup, and egress stage is group 1 and contains internal rules, which always have a higher priority than user-configured rules. Group 3 and higher are used for IPv6 ACLs.

Except for ACL group 1, when all ACL rules have been deleted from the ACL group, the ACL group is deleted from the hardware after the switch is restarted.

To check which ACL groups are being used:

```
get switch acl usage
```

For example:

```
S108FNTV21000005 # get switch acl usage
Device RULES COUNTERS POLICERS STAGE GROUP
(total/free) (total/free) (total/free)
______________________________________________________________________
0 640 /640 256 /247 0 /0 ingress 1
```

<!-- page 296 -->
## Configuring an ACL policy

You can configure ACL policies for each stage: ingress, egress, and prelookup.

The order of the classifiers provided during group creation (or during an ACL update in a group when new classifiers are added ) matter. Hardware resources are allocated as best fit at the time of creation, which can cause some fragmentation and segmentation of hardware resources because not all classifiers are available at all times. Because the availability of classifiers is order dependent, some allocations succeed or fail at different times. Rebooting the switch or running the `execute acl key-compaction <acl-stage><group-id>` command can help reduce the classifier resource fragmentation.

This section covers the following topics:

- Creating an ACL ingress policy on page 296

- Creating an ACL egress policy on page 298

- Creating an ACL prelookup policy on page 300

- Creating or customizing a service on page 301

- Creating a policer on page 302

- Viewing counters on page 303

- Clearing counters on page 304

- Clearing unused classifiers on page 304

### Creating an ACL ingress policy

When ping packets reach the switch, if the destination IP addresses are local IP addresses, the hardware redirects them to the CPU before the ingress ACL is processed. At this point, if you want to drop the ping packets, you can use an prelookup ACL or an egress ACL.

Starting in FortiSwitchOS 7.2.3, the CLI supports IPv6 address in ACLs for ingress policies.

You must set `group` to 3 or higher for the `set dst-ip6-prefix` and `set src-ip6-prefix` commands to be available. If you are going to use a dynamic ACL, set `group` to 4 or higher.

Using the GUI:

1. Go to Switch > ACL > Ingress. 2. Select Add Ingress Policy. 3. Required. In the ID field, enter a unique number to identify this policy. 4. By default, Active is selected. If you do not want this policy to be active, clear the Active checkbox. 5. Required. Select which interfaces the policy applies to or select the All Interface checkbox. 6. Select a schedule for when the ACL policy is enforced. To create a schedule, see Example 4 on page 306.

<!-- page 297 -->

7. In the Description field, enter a description or other information about the policy. The description is limited to 63 characters. 8. Configure the classifier. a. Enter the VLAN identifier to be matched. b. Enter the 802.1Q cost of service (CoS) value to match. c. Enter the DSCP value to match. d. Enter the Ethernet type to be matched. e. Select the service type to be matched. f. Enter the source MAC address to be matched. g. Enter the destination MAC address to be matched. h. Enter the source IP address and subnet mask to be matched. i. Enter the destination IP address and subnet mask to be matched. 9. Configure the action. a. Select the Count checkbox if you want to track the number of matching packets. Select black to count all ingress packets; select green to count ingress packets if the traffic rate is within the guaranteed information rate; select yellow to count ingress packets if they exceed the committed burst size but do not exceed the excess burst size; select red to count all other ingress packets. b. Select the Drop checkbox if you want to drop matching packets. c. Select the Redirect Broadcast CPU checkbox if you want to redirect broadcast traffic to all ports including the CPU. d. Select the Redirect Broadcast No CPU checkbox if you want to redirect broadcast traffic to all ports excluding the CPU. e. In the CPU COS Queue field, enter the CPU CoS queue number. This CoS queue is only used if the packets reach the CPU. f. In the COS Queue field, enter the CoS queue number. g. In the Remark COS field, enter the CoS marking value. h. In the Outer VLAN Tag field, enter the outer VLAN tag. i. In the Remark DSCP field, enter the DSCP marking value. j. Select Egress Mask to configure which physical ports are included in the egress mask or select Redirect Physical Port to redirect packets to the selected physical ports. k. Select the physical ports to include in the egress mask or to redirect packets to. l. Select which policer to use from the Policer drop-down list. To create a policer, see Creating a policer on page 302. m. Select which redirect interface to use from the Redirect Interface drop-down list. n. Select the name of the mirror to use collect packets to analyze. 10. Select OK to save the ingress policy.

Using the CLI:

```
config switch acl ingress
edit <policy_ID>
   set description <string>
   set group <group_ID>
   set ingress-interface <port_name>
   set ingress-interface-all {enable | disable}
   set schedule <schedule_name>
   set status {active | inactive}
   config classifier
      set cos <0-7>
      set dscp <0-63.>
      set dst-ip-prefix <IPv4_address> <mask>
      set dst-ip6-prefix <IPv6_address> <prefix>
      set dst-mac <MAC_address_and_mask>
      set ether-type <0-65535>
      set l3-interface <layer-3_interface_name>
      set service <service-id>
      set src-ip-prefix <IPv4_address> <mask>
      set src-ip6-prefix <IPv6_address> <prefix>
      set src-mac <MAC_address_and_mask>
      set vlan-id <1-4094>
   end
   config action
      set cos-queue <0-7>
      set count {enable | disable}
      set count-type {all | green | yellow | red}
      set cpu-cos-queue <integer>
      set drop {enable | disable}
      set egress-mask {<physical_port_name> | internal}
      set mirror <mirror_session>
      set outer-vlan-tag <integer>
      set policer <policer>
      set redirect <interface_name>
      set redirect-bcast-cpu {enable | disable}
      set redirect-bcast-no-cpu {enable | disable}
      set redirect-physical-port <list of physical ports to redirect>
      set remark-cos <0-7>
      set remark-dscp <0-63>
   end
end
```

<!-- page 298 -->
For example:

```
config switch acl ingress
   edit 1
      set group 3
      set ingress-interface "port1"
      config classifier
         set dst-mac 33:44:55:66:77:88
         set l3-interface "vx100"
         set l3-multicast enable
         set src-mac 11:22:33:44:55:66 ff:ff:ff:ff:00:00
      end
   next
end
```

### Creating an ACL egress policy

Using the GUI:

1. Go to Switch > ACL > Egress. 2. Select Add Egress Policy. 3. Required. In the ID field, enter a unique number to identify this policy. 4. By default, Active is selected. If you do not want this policy to be active, clear the Active checkbox. 5. Select which interface the policy applies to.

<!-- page 299 -->

6. Select a schedule for when the ACL policy is enforced. To create a schedule, see Example 4 on page 306. 7. In the Description field, enter a description or other information about the policy. The description is limited to 63 characters. 8. Configure the classifier. a. Enter the VLAN identifier to be matched. b. Enter the 802.1Q cost of service (CoS) value to match. c. Enter the DSCP value to match. d. Enter the Ethernet type to be matched. e. Select the service type to be matched. f. Enter the source MAC address to be matched. g. Enter the destination MAC address to be matched. h. Enter the source IP address and subnet mask to be matched. i. Enter the destination IP address and subnet mask to be matched. 9. Configure the action. a. Select the Count checkbox if you want to track the number of matching packets. Select black to count all egress packets; select green to count egress packets if the traffic rate is within the guaranteed information rate; select yellow to count all other egress packets. b. Select the Drop checkbox if you want to drop matching packets. c. In the Outer VLAN Tag field, enter the outer VLAN tag. d. In the Remark DSCP field, enter the DSCP marking value. e. Select which policer to use from the Policer drop-down list. To create a policer, see Creating a policer on page 302. f. Select which redirect interface to use from the Redirect Interface drop-down list. g. Select the name of the mirror to use collect packets to analyze. 10. Select OK to save the egress policy.

Using the CLI:

```
config switch acl egress
edit <policy_ID>
   set description <string>
   set interface <port_name>
   set schedule <schedule_name>
   set status {active | inactive}
   config classifier
      set src-mac <MAC_address>
      set dst-mac <MAC_address>
      set ether-type <integer>
      set src-ip-prefix <IP_address> <mask>
      set dst-ip-prefix <IP_address> <mask>
      set service <service_ID>
      set vlan-id <VLAN_ID>
      set cos <802.1Q CoS value to match>
      set dscp <DSCP value to match>
   end
   config action
      set count {enable | disable}
      set count-type {all | green | yellow}
      set drop {enable | disable}
      set mirror <mirror_session>
      set outer-vlan-tag <integer>
      set policer <policer>
      set redirect <interface_name>
      set remark-dscp <0-63>
   end
end
```

<!-- page 300 -->
### Creating an ACL prelookup policy

Using the GUI:

1. Go to Switch > ACL > Prelookup. 2. Select Add Prelookup Policy. 3. Required. In the ID field, enter a unique number to identify this policy. 4. By default, Active is selected. If you do not want this policy to be active, clear the Active checkbox. 5. Select which ingress interface the policy applies to. 6. Select a schedule for when the ACL policy is enforced. To create a schedule, see Example 4 on page 306. 7. In the Description field, enter a description or other information about the policy. The description is limited to 63 characters. 8. Configure the classifier. a. Enter the VLAN identifier to be matched. b. Enter the 802.1Q cost of service (CoS) value to match. c. Enter the DSCP value to match. d. Enter the Ethernet type to be matched. e. Select the service type to be matched. f. Enter the source MAC address to be matched. g. Enter the destination MAC address to be matched. h. Enter the source IP address and subnet mask to be matched. i. Enter the destination IP address and subnet mask to be matched. 9. Configure the action. a. Select the Count checkbox if you want to track the number of matching packets. b. Select the Dropcheckbox if you want to drop matching packets. c. In the Outer VLAN Tag field, enter the outer VLAN tag. d. In the COS Queue field, enter the CoS queue number. e. In the Remark COS field, enter the CoS marking value. 10. Select OK to save the prelookup policy.

Using the CLI:

```
config switch acl prelookup
   edit <policy_ID>
      set description <string>
      set interface <port_name>
      set interface-all {enable | disable}
      set schedule <schedule_name>
      set status {active | inactive}
      config classifier
         set src-mac <MAC_address>
         set dst-mac <MAC_address>
         set ether-type <integer>
         set src-ip-prefix <IP_address> <mask>
         set dst-ip-prefix <IP_address> <mask>
         set service <service_ID>
         set vlan-id <VLAN_ID>
         set cos <802.1Q CoS value to match>
         set dscp <DSCP value to match>
      end
      config action
         set cos-queue <0-7>
         set count {enable | disable}
         set drop {enable | disable}
         set outer-vlan-tag <integer>
         set remark-cos <0-7>
      end
   end
```

<!-- page 301 -->
### Creating or customizing a service

Optionally, you can create or customize a service. When you create an ACL policy (ingress, egress, or prelookup), you select the service to use with the `set service <service_ID>` command under `config classifier`.

The FortiSwitch unit provides a set of pre-configured services that you can use. Use the following command to list the services:

```
show switch acl service custom
```

Using the GUI to create a service:

1. Go to Switch > ACL > Service. 2. Click Add Service. 3. Required. In the Name field, enter the name of the service. 4. If you want to change the icon color for the service in the Service page, click Change and then click the new color. 5. Optional. Enter a description of the service. 6. If you do not want the custom service to use TCP, select ICMP, IP, UDP, or SCTP. 7. If you selected TCP, UDP, or SCTP, enter the destination ports and source ports. You can enter a single port or a range of ports in each field. 8. If you selected ICMP or IP, enter the protocol number. 9. If you selected ICMP, enter the ICMP code. 10. Click Add.

Using the GUI to customize a service:

1. Go to Switch > ACL > Service. 2. Click Edit for the service that you want to customize. 3. Make any changes. 4. Click Update.

Using the CLI to create or customize a service:

```
config switch acl service custom
   edit <service_name>
      set comment <string>
      set color <0-32>
      set protocol {ICMP | IP | TCP/UDP/SCTP}
      set icmptype <0-255>
      set icmpcode <0-255>
      set sctp-portmask { <dstport_low>[-<dstport_high>:<srcport_low>-<srcport_high>] | <dstport_
           value>[-<dstport_mask>:<srcport_value>-<srcport_mask>]}
      set sctp-portrange <dstportlow_int>[-<dstporthigh_int>: <srcportlow_int>-<srcporthigh_int>]
      set tcp-portmask { <dstport_low>[-<dstport_high>:<srcport_low>-<srcport_high>] | <dstport_
           value>[-<dstport_mask>:<srcport_value>-<srcport_mask>]}
      set tcp-portrange <dstportlow_int>[-<dstporthigh_int>:<srcportlow_int>-<srcporthigh_int>]
      set udp-portmask { <dstport_low>[-<dstport_high>:<srcport_low>-<srcport_high>] | <dstport_
           value>[-<dstport_mask>:<srcport_value>-<srcport_mask>]}
      set udp-portrange <dstportlow_int>[-<dstporthigh_int>:<srcportlow_int>-<srcporthigh_int>]
   end
```

<!-- page 302 -->
- `srcport_low` and `srcport_high` can be omitted if the value pair is 1-65535.

- `dstport_high` can be omitted if `dstport_low` is equal to `dstport_high`.

- `srcport_low` and `srcport_high` can be omitted if the value pair is 1-65535.

- `dstport_high` can be omitted if `dstport_low` is equal to `dstport_high`.

- `dstport_value`, `dstport_mask`, `srcport_value`, and `sourceport_mask` are hexadecimal values.

For example:

```
config switch acl service custom
   edit "test3"
      set sctp-portmask 0x10-0x1f:0x20-0x2f
   next
end
```

### Creating a policer

The ACL policer uses a single-rate three-color marker (RFC 2697) to mark packets as green, yellow, or red, based on the guaranteed bandwidth, guaranteed burst, and maximum burst settings. Traffic below the guaranteed bandwidth is allowed. Traffic above the guaranteed burst or maximum burst is dropped.

Optionally, you can create a policer if you are defining ACLs to police different types of traffic. When you create an ACL ingress or egress policy, you select the policer to use with it.

Using the GUI:

1. Go to Switch > ACL > Policer. 2. Select Add Policer. 3. Required. In the ID field, enter a unique number to identify this policer. 4. In the Type drop-down list, select whether the policer is for the egress policy or the ingress policy. 5. In the Guaranteed Bandwidth field, enter the amount of bandwidth guaranteed (in Kbits/second) to be available for traffic controlled by the policy. 6. In the Guaranteed Burst field, enter the guaranteed burst size in bytes. 7. In the Maximum Burst field, enter the maximum burst size in bytes 8. In the Description field, enter a description of the policer. 9. Select OK to save the policer.

<!-- page 303 -->

Using the CLI:

```
config switch acl policer
   edit <1-2048>
      set description <string>
      set guaranteed-bandwidth <bandwidth_value>
      set guaranteed-burst <in_bytes>
      set maximum-burst <in_bytes>
      set type {egress | ingress}
   end
```

Each policy is assigned a unique policy ID that is automatically assigned. To view it, use the `get switch acl {egress` `| ingress | prelookup}` command.

### Viewing counters

On the 4xxE, 1xxE, 1xxF, and FS-110G-FPOE platforms, the ACL byte counters are not available (they will always show as 0 on the CLI). The packet counters are available.

You can use the GUI and CLI to view the counters associated with the ingress, egress, and prelookup policies.

Using the GUI:

Go to Switch > Monitor > ACL Counters.

Using the CLI:

```
get switch acl counters {all | egress | ingress | prelookup}
```

For example:

```
FS3E32T419000041 # get switch acl counters all
ingress:
ID
       Group
                Color
                          Packets
                                                Bytes
                                                                description
_____________________________________________________________________________
1
          1
                     all
                           0
                                                0
                                                                    test1
1
          1
                   green
                           0
                                                0
                                                                    test1
1
          1
                  yellow
                           0
                                                0
                                                                    test1
1
          1
                     red
                           0
                                                0
                                                                    test1
egress:
ID
       Group
                Color
                          Packets
                                                Bytes
                                                                description
_____________________________________________________________________________
1
          1
                   green
                           0
                                                0
                                                                    test2
1
          1
                  yellow
                           0
                                                0
                                                                    test2
prelookup:
```

<!-- page 304 -->
### Clearing counters

You can use the GUI or CLI to clear the counters associated with all policies or the counters associated with just ingress, egress, or prelookup policies.

Using the GUI:

1. Go to Switch > Monitor > ACL Counters. 2. Select Ingress, Egress, Prelookup, or All to clear those counters.

Using the CLI:

```
execute acl clear-counter {all | egress | ingress | prelookup}
```

### Clearing unused classifiers

Use the following command to clear the unused classifiers on ASIC hardware associated with ingress, egress, prelookup, or all policies for a particular group:

```
execute acl key-compaction {all | ingress | egress | prelookup} <group_ID>
```

This command currently only works on the ingress policy.

## Configuration examples

### Example 1

In the following example, traffic from VLAN 3 is blocked to a specified destination IP subnet (10.10.0.0/16) but allowed to all other destinations:

```
config switch acl ingress
   edit 1
      config action
         set count enable
         set drop enable
      end
      config classifier
         set dst-ip-prefix 10.10.0.0 255.255.0.0
         set vlan-id 3
      end
      set ingress-interface-all enable
      set status active
   end
```

<!-- page 305 -->
### Example 2

In the following example, Server Message Block (SMB) traffic received on port 1 is mirrored to port 3. SMB protocol uses port 445:

```
config switch acl service custom
   edit "SMB"
      set tcp-portrange 445
   next
end
config switch acl ingress # apply policy to port 1 ingress and send to port 3
   edit 1
      set description "cnt_n_mirror_smb"
      set ingress-interface-all disable
      set ingress-interface "port1"
      set status active
      config action
         set count enable
         set mirror mirror-1
      end
      config classifier
         set service "SMB"
         set src-ip-prefix 20.20.20.100 255.255.255.255
         set dst-ip-prefix 100.100.100.0 255.255.255.0
      end
   next
end
```

### Example 3

The FortiSwitch unit can map different flows (for example, based on source and destination IP addresses) to specific outgoing ports.

In the following example, flows are redirected (based on destination IP) to different outgoing ports, connected to separate FortiDDOS appliances. This allows you to apply different FortiDDOS service profiles to different types of traffic:

```
config switch acl ingress # apply policy to port 1 ingress and send to port 3
   edit 1
      config action
         set count enable
         set redirect "port3“  # use redirect to shift selected traffic to new destination
      end
      config classifier
         set dst-ip-prefix 100.100.100.0 255.255.255.0
      end
      set description "cnt_n_mirror13"
      set ingress-interface "port1"
      set status active
   next
   edit 2
      config action # apply policy to port 3 ingress and send to port 1
         set count enable
         set redirect "port1"
      end
      config classifier
         set src-ip-prefix 100.100.100.0 255.255.255.0
      end
      set description "cnt_n_mirror31"
      set ingress-interface-all disable
      set ingress-interface "port3"
      set status active
   next
end
config switch acl ingress # apply policy to port 1 ingress and send to port 4
   edit 3
      config action
         set count enable
         set redirect "port4“  # use redirect to shift selected traffic to new destination
      end
      config classifier
         set dst-ip-prefix 20.20.20.0 255.255.255.0
      end
      set description "cnt_n_mirror14"
      set ingress-interface "port1"
      set status active
   next
   edit 4
      config action # apply policy to port 4 ingress and send to port 1
         set count enable
         set redirect "port1"
      end
      config classifier
         set src-ip-prefix 20.20.20.0 255.255.255.0
      end
      set description "cnt_n_mirror41"
      set ingress-interface "port4"
      set status active
   next
end
```

<!-- page 306 -->
### Example 4

In the following example, a recurring schedule is created and then used to control when the ACL policy is active:

```
config system schedule recurring
   edit schedule2
      set day monday tuesday wednesday thursday friday saturday sunday
      set start 07:00
      set end 17:00
   end
config switch acl ingress
   edit 1
      config action
         set remark-cos 1
         set remark-dscp 23
      end
      config classifier
         set src-mac 00:21:cc:d2:76:72
         set dst-mac d6:dd:25:be:2c:43
      end
      set ingress-interface-all enable
      set schedule schedule2
      set status active
   next
end
```

<!-- page 307 -->
### Example 5

In the following example, the ACL policy at the ingress stage is used to mirror traffic from VLAN 100:

```
config switch mirror
   edit "m1"
      set status active
      set dst "port4"
   next
end
config switch acl ingress
   edit 1
      config action
         set mirror "m1"
      end
      config classifier
         set vlan-id 100
      end
      set ingress-interface-all enable
   next
end
```

### Example 6

In the following example, both the source and destination MAC addresses contain masks. The matched destination MAC addresses will be xxxxxxxx:xxxxxxxx:xxxxxxxx:xxxxxxxx:1xxx1xxx:xxxxxxxx:xxxxxxxx in binary format with x equal either 0 or 1. The matched source MAC addresses will be 08:5b:0e:c1:xx:xx in hexadecimal format with x equal to any values from 0 to f.

To create the binary mask, use 1 if you want an exact match or use 0 if the match does not need to be exact; then convert the binary mask to hexadecimal format.

```
config switch acl ingress
   edit 1
      set group 3
      set ingress-interface "port23"
      config classifier
         set dst-mac 00:a8:59:d8:f1:f6 00:00:00:8b:00:00
         set l3-interface "vx100"
         set l3-multicast enable
         set src-mac 08:5b:0e:c1:07:65 ff:ff:ff:ff:00:00
      end
   next
end
```

<!-- page 308 -->
### Example 7

In the following example, the TCP destination port and the TCP source port are the same. The port value is 0x14, and the mask is 0x6c. The example matches ports 4-7, 20-23, and higher.

```
config switch acl service custom
   edit "test1"
      set tcp-portmask 0x14-0x6c:0x14-0x6c
   next
end
```

### Example 8

The following example allows traffic from subnet 10.1.1.0/24 (from any port 1023 or greater) to subnet 10.2.2.0/24 (ports 1812-1813):

```
config switch acl ingress
   edit 1
      set group 3
      set ingress-interface "port1"
      config classifier
         set dst-ip-prefix 10.2.2.0 255.255.255.0
         set l3-interface "RVI100"
         set service "test1"
         set src-ip-prefix 10.1.1.0 255.255.255.0
      end
   end
config switch acl service custom
   edit "test1"
      set tcp-portrange 1812-1813:1023-65535
   next
end
```

### Example 9

The following example uses a routed VLAN interface (RVI) for layer-3 unicast classification for ACL ingress policies and shows how to use multiple groups. Entry 1 uses a layer-3 RVI in group 1, and entry 2 uses a layer-3 RVI trunk in group 3.

```
config switch acl ingress
   edit 1
      set ingress-interface "port20"
      config classifier
         set l3-interface "RVI_port20"
      end
      config action
         set count enable
      end
   next
   edit 2
      set group 3
      set ingress-interface "t1"
      config classifier
         set l3-interface "RVI_t1"
      end
      config action
         set count enable
      end
   next
end
```

<!-- page 309 -->
### Example 10

The following example uses a trunk for the RVI for layer-3 unicast classification for ACL ingress policies:

```
config system interface
   edit "mgmt"
      set ip 10.105.5.14 255.255.255.0
      set allowaccess ping https ssh
      set type physical
      set secondary-IP enable
      set snmp-index 65
      config secondaryip
         edit 1
            set ip 192.168.1.99 255.255.255.0
            set allowaccess ping https ssh
         next
      end
   next
   edit "internal"
      set mode dhcp
      set allowaccess ping https ssh
      set type physical
      set snmp-index 64
      set defaultgw enable
   next
   edit "RVI10"
      set ip 200.1.1.1 255.255.255.0
      set allowaccess ping https http ssh telnet
      set type physical
      set l2-interface "trunk1"
      set snmp-index 68
   next
end
config switch trunk
   edit "trunk1"
      set mode lacp-active
      set members "port9" "port10"
   next
end
config switch acl ingress
   edit 1
      set group 3
      set ingress-interface "trunk1"
      config classifier
         set l3-interface "RVI10"
      end
   next
end
```

<!-- page 310 -->
## Selective packet sampling

This feature is not supported on FS-3032.

During debugging, you might want to see whether a particular type of packet was received on an interface on the switch.

1. Set up an access control list (ACL) on the switch with the interface that you want to monitor. See ACL on page 293. This ACL is the ingress interface. 2. Set up a mirror for the “internal” interface.

For example, if you want to monitor interface port17 for any IP packet (ether-type 0x800) with a destination subnet of 10.10.10/24 and a source subnet of 20.20.20/24, use the following commands.

```
# show switch acl ingress
config switch acl ingress
   edit 1
      config action
         set mirror "internal"
      end
      config classifier
         set dst-ip-prefix 10.10.10.0 255.255.255.0
         set ether-type 0x0800
         set src-ip-prefix 20.20.20.0 255.255.255.0
      end
      set ingress-interface "port17"
      set status active
   next
end
```

To examine the packets that have been sampled in the example:

```
# diagnose sniffer packet sp17 none 6
```

## Creating a schedule

Use schedules to control when policies are enforced. For example, you can use a schedule to control when an access control list policy is enforced.

If the status of an ACL policy is inactive, the schedule is ignored.

<!-- page 311 -->

You can create a one-time schedule, a recurring schedule, or a group schedule:

- Use a one-time schedule when you want a policy enforced for a specified period.

- Use a recurring schedule when you want a policy enforced for specified hours and days every week.

- Use a group schedule to combine one-time schedules and recurring schedules.

To create a one-time schedule:

```
config system schedule onetime
   edit <schedule_name>
      set start <time_date>
      set end <time_date>
   end
```

For example:

```
config system schedule onetime
   edit schedule1
      set start 07:00 2019/03/22
      set end 07:00 2019/03/29
   end
```

To create a recurring schedule:

```
config system schedule recurring
   edit <schedule_name>
      set day {monday | tuesday | wednesday | thursday | friday | saturday | sunday}
      set start <time>
      set end <time>
   end
```

For example:

```
config system schedule recurring
   edit schedule2
      set day monday wednesday friday
      set start 07:00
      set end 08:00
   end
```

To create a group schedule:

```
config system schedule group
   edit <schedule_group_name>
      set member <schedule_name1> <schedule_name2> ...
   end
```

For example:

```
config system schedule group
   edit group1
      set member schedule1 schedule2
   end
```

<!-- page 312 -->
## Maximum number of ACL entries

The following table shows the maximum number of ACL entries for the ingress, egress, and prelookup stages supported by each model. The maximum number of entries includes both static ACL entries and DACL entries.

| FortiSwitch models | Maximum number of ACL entries |
|---|---|
| FS-108E | 640 |
| FS-124E, FS-148E | 640 |
| FS-108F | 640 |
| FS-110G-FPOE, FS-124F, FS-148F, FS-124G | 640 |
| FS-2xx | Ingress (IPv4): 349 Ingress (IPv6): 128 |
| FS-M426E-FPOE, FS-424E-FPOE | Ingress (IPv4): 732 Ingress (IPv6): 256 Egress (IPv4): 256 Prelookup (IPv4): 256 |
| FS-424E-Fiber, FS-448E | Ingress (IPv4): 1,244 Ingress (IPv6): 512 Egress (IPv4): 512 Prelookup (IPv4): 512 |
| FS-5xxD | Ingress (IPv4): 1,754 Ingress (IPv6): 768 Egress (IPv4): 512 Prelookup (IPv4): 1,024 |
| FS-1024D | Ingress (IPv4): 986 Ingress (IPv6): 768 Egress (IPv4): 512 Prelookup (IPv4): 512 |
| FS-1024E, FS-T1024E | Ingress (IPv4): 2,520 Ingress (IPv6): 2,048 Egress (IPv4): 512 Prelookup (IPv4): 1,024 |
| FS-1048E | Ingress (IPv4): 3,545 Ingress (IPv6): 2,048 Egress (IPv4): 512 Prelookup (IPv4): 512 |
| FortiSwitch models | Maximum number of ACL entries |
| FS-3032E | Ingress (IPv4): 728 Ingress (IPv6): 512 Egress (IPv4): 512 Prelookup (IPv4): 511 |
| FS-T1024F-FPOE | Ingress (IPv4): 2,520 Ingress (IPv6): 2,048 Egress (IPv4): 512 Prelookup (IPv4): 1,024 |
| FS-2048F | Ingress (IPv4): 2,264 Ingress (IPv6): 1,536 Egress (IPv4): 512 Prelookup (IPv4): 512 |
| FS-6xxF | Ingress (IPv4): 240 Egress (IPv4): 130 |

<!-- page 313 -->
