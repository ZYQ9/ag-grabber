---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Policy and Objects"
title: "Traffic shaping"
pages: [2389, 2460]
---

# Traffic shaping

<!-- page 2389 -->

A FortiGate provides quality of service (QoS) by applying bandwidth limits and prioritization to network traffic. Traffic shaping is one technique used by the FortiGate to provide QoS. A basic approach to traffic shaping is to prioritize higher priority traffic over lower priority traffic during periods of traffic congestion. This provides a stabilizing effect for important traffic while throttling less important traffic.

The FortiGate can be configured to deliver traffic shaping with policing or traffic shaping with queuing. The general difference between the two is as follows:

| **Technique** | **Description** |
|---|---|
| Traffic shaping with policing | When traffic exceeds the configured bandwidth limits, traffic is dropped. |
| Traffic shaping with queuing | When traffic exceeds the configured bandwidth limits, traffic is delayed for transport until bandwidth frees up. Traffic may be dropped if the queues are full. |

Policing and queuing can both prioritize traffic and deliver guaranteed bandwidth and maximum bandwidth by setting bandwidth limits. The implementation differs though, since queuing uses queues, and policing does not. In queuing, before a packet egresses an interface, it is first enqueued to a queue using an algorithm such as RED or FIFO. The kernel dequeues the packet based on the HTB algorithm before sending it out. In policing, traffic simply drops if it is over the allocated bandwidth.

The following topics provide information about configuring traffic shaping:

- Traffic shaping policies on page 2391

- Traffic shaping profiles on page 2401

- Traffic shapers on page 2412

- Global traffic prioritization on page 2429

- DSCP matching and DSCP marking on page 2433

- Examples on page 2440

## Configuration methods

There are different methods to configure traffic shaping on the FortiGate. The following table lists the methods and their capabilities in order of preference. If all three methods are configured, the first will be preferred over the second, which is preferred over the third.

<!-- page 2390 -->

| **Method** | **Policing** | **Queuing** |
|---|---|---|

| **Traffic prioritization** | **Guaranteed and** **maximum bandwidth** **limits** | **Traffic queuing** |
|---|---|---|

| Traffic shaping profile* | Yes | Yes, based on percentage of outbandwidth | Yes |
|---|---|---|---|
| Traffic shaper | Yes | Yes, based on rate | No |
| Global traffic prioritization | Yes | No | No |

* Traffic shaping profiles are configured as either policing or queuing types. Queuing allows for additional options when configuring a shaping class entry.

The features of each method’s implementation are slightly different. The following is a brief summary of the traffic policing features and the approach each method takes.

### Traffic prioritization

The FortiGate can place packets into different priority levels in order to prioritize certain traffic over others.

| **Method** | **Description** |
|---|---|
| Traffic shaping profile | Traffic is placed into classes. A total of 30 classes are available. For each class, traffic can be configured into five priority levels. |
| Traffic shaper | Traffic can be prioritized into the high (2), medium (3), or low (4) levels. When traffic is below the guaranteed bandwidth of the shaper, the traffic is automatically applied the critical level (1). |
| Global traffic prioritization | Traffic is prioritized into high (2), medium (3), or low (4) based on ToS (type of service) or DSCP. |

### Guaranteed and maximum bandwidth limits

The general purpose for configuring guaranteed bandwidth is to allocate a certain proportion of the total outbandwidth to guarantee transport for a certain type of traffic. This is configured and handled differently in each method.

A traffic shaping profile, when applied to an interface’s egress shaping profile, can be configured to use up to 100% of the interface’s configured bandwidth between all the classes. It does not matter what priority is configured in each class. The guaranteed bandwidth is always honored.

Traffic shapers, however, do not have a hard limit on the guaranteed bandwidth. Administrators need to be aware how much guaranteed bandwidth has been allocated to all their traffic shapers, so that they do not exceed the total outbandwidth of an interface. Traffic under the guaranteed bandwidth of a traffic shaper is given a priority of one. If the total traffic with priority one exceeds the total outbandwidth, traffic can be dropped.

<!-- page 2391 -->

The maximum bandwidth limit caps the maximum bandwidth that can be used. This is configured as a percentage of the outbandwidth in a traffic shaping profile. It is configured as a rate for traffic shapers.

### Configuring outbandwidth

Traffic shaping is generally configured for egress traffic leaving the FortiGate. Therefore, it is necessary for the interface outbandwidth to be defined for traffic prioritization to take place in all of the traffic shaping configuration methods. Interface outbandwidth is also needed when defining the guaranteed and maximum bandwidth in a traffic shaping profile. Egress shaping profiles can be applied to IPsec tunnel interfaces as well as physical, VLAN, and LAG interfaces. For guidance on shaping overlay tunnels and the underlay that carries them, see Interface-based traffic shaping on SD-WAN overlays on page 1784.

For traffic shapers, configuring outbandwidth is not necessary to apply maximum bandwidth limits; however, outbandwidth is necessary for guaranteed bandwidth. Traffic under the guaranteed bandwidth limit on a traffic shaper is given priority 1. If outbandwidth is not configured, traffic prioritization does not take place and the priority is meaningless.

## Traffic shaping policy

Traffic shaping profiles and traffic shapers are methods of policing traffic. Traffic shaping policies are used to map traffic to a traffic shaper or assign them to a class.

A traffic shaping policy is a rule that matches traffic based on certain IP header fields and/or upper layer criteria. For example, it can match traffic based on source and destination IP, service, application, and URL category. One common use case is to match traffic based on the ToS or DS (differentiated services) field in the IP header. This allows Type of Service or Differentiated Services (DiffServ) tags to be read from traffic from a downstream device and prioritized accordingly on the FortiGate.

### DSCP matching and DSCP marking

DSCP matching and DSCP marking can be performed on a firewall shaping policy and a regular firewall policy. DSCP matching is used to match DSCP tags from ingress traffic, and DSCP marking is used to change the DSCP tag on egress traffic.

In a firewall shaping policy and regular firewall policy, use the `tos` and `tos-mask` fields to perform DSCP matching. Use the `diffserv-forward` and `diffserv-reverse` fields to perform DSCP marking.

## Traffic shaping policies

As mentioned in Traffic shaping on page 2389, traffic shaping starts with the traffic shaping policy. Traffic shaping policies are used to map traffic to a traffic shaper or assign them to a class. Traffic is then shaped by the shaper or the shaping profile that is applied on an interface.

<!-- page 2392 -->

Traffic can also be shaped by applying traffic shapers directly on a firewall policy. However, this legacy approach can only be configured from the CLI, and is not a preferred method for applying traffic shaping. As the number of firewall policies increases, managing shaping on each individual policy becomes increasingly difficult. For the same reason, it is also not recommended to mix the legacy approach with traffic shaping policies to avoid the added complexity.

### Overview

A traffic shaping policy is a rule that matches traffic based on certain IP header fields and/or upper layer criteria. When traffic hits the firewall, the FortiGate will first look up a firewall policy, and then match a shaping policy. The matching traffic will apply a traffic shaper, class ID, or assign a DSCP DiffServ tag to the outgoing traffic.

<!-- page 2393 -->

The traffic shaping policies must be placed in the correct order in the traffic shaping policy list page to obtain the desired results. Policies are matched from top-down, so the traffic shaping policies should be arranged in a sequence that places the more granular policies above general policies.

The policy can be configured by going to *Policy & Objects > Traffic Shaping* and selecting the *Traffic Shaping* *Policy* tab. If the menu does not display the traffic shaping settings, go to *System > Feature Visibility*. Search for and enable *Traffic Shaping*.

### Configuring traffic shaping policies

A traffic shaping policy can be split into two parts:

- Options used to match the traffic

- Options used to apply actions to the matched traffic

In the GUI, the options are configured in the *If Traffic Matches* and *Then* sections. In the CLI, all options are configured under `config firewall shaping-policy`. Some options can only be configured from the CLI.

The following options can be configured for traffic matching criteria:

| **GUI option** | **CLI option** | **Description** |
|---|---|---|
| *Source* |  |  |

| *Address* | `set srcaddr <address_object>` | Select the address object to match the source IP. |
|---|---|---|
| *User* | `set users <user_object>` | Select the user object to match the user authenticated for the session. |
| *Internet Service* | `set internet-service-src` `enable` `set internet-service-src-` `name <name>` `set internet-service-src-` `group <group>` `set internet-service-src-` `custom <custom>` `set internet-service-src-` `custom-group <custom_` `group>` | Select the internet service to match the source of the incoming traffic. Internet service currently cannot be used with source address. |

> *Destination*

| *Address* | `set dstaddr <address_object>` | Select the address object to match the destination IP. |
|---|---|---|
| *Internet Service* | `set internet-service enable` `set internet-service-name` `<name>` `set internet-service-group` `<group>` `set internet-service-custom` `<custom>` `set internet-service-custom-` `group <custom_group>` | Select the internet service to match the destination of the incoming traffic. Internet service currently cannot be used with destination address and service. |
| **GUI option** | **CLI option** | **Description** |
| *Schedule* | `set schedule <schedule>` | Enable to select a schedule (one-time, recurring, or group). |
| *Service* | `set service <service>` | Select the service or service group for the traffic. |
| *Application* |  | Application control must be enabled in the related firewall policy to learn the application of the traffic. |

| *Application* | `set application` `<application>` | Select the application to match the application of the traffic. |
|---|---|---|
| *Category* | `set app-category <category>` | Select the application category to match the application of the traffic. |
| *Group* | `set app-group <groups>` | Select the application group to match the application of the traffic. |

| *URL Category* | `set url-category <category>` | Select the URL category to match the URL of the traffic. A web filter profile must be enabled in the related firewall policy to know the URL of the traffic (see Web filter on page 2612). |
|---|---|---|
| n/a | `set tos-mask <hexadecimal_` `mask>` `set tos <value>` `set tos-negate {enable \|` `disable}` | Specify the type of service (ToS) and mask to match. These options can only be configured in the CLI. |

<!-- page 2394 -->

The following options can be configured for actions to apply to the matched traffic:

| **GUI option** | **CLI option** | **Description** |
|---|---|---|
| *Outgoing interface* | `set dstintf <interface>` | Select the destination interface that the traffic shaping applies to (required). |
| *Apply shaper* |  |  |

| *Shared shaper* | `set traffic-shaper <shaper>` | Select the shared shaper to be applied to traffic in the ingress-to-egress direction. For example, on traffic that egresses on the wan interface, the shaper is applied to upload or outbound traffic. |
|---|---|---|
| *Reverse shaper* | `set traffic-shaper-reverse` `<shaper>` | Select the reverse shaper to be applied to traffic in the egress-to-ingress direction. For example, on traffic that egresses on the wan interface, the shaper is applied to download or inbound traffic. |
| **GUI option** | **CLI option** | **Description** |

| *Per-IP shaper* | `set per-ip-shaper <shaper>` | Select the per-IP shaper. Per-IP shapers affect downloads and uploads. The allotted bandwidth applies to each individual IP. In a shared shaper, the allotted bandwidth applies to all IPs. |
|---|---|---|

> *Assign shaping class ID*

| *Traffic shaping* *class ID* | `set class-id <class>` | Set the class ID to apply the matching traffic. Class IDs are further prioritized within a traffic shaping profile and applied to an interface. |
|---|---|---|

| n/a | `set diffserv-forward {enable` `\| disable}` `set diffservcode-forward` `<code>` `set diffserv-reverse {enable` `\| disable}` `set diffservcode-reverse` `<code>` | Specify the settings to apply a DSCP tag to the forward or reverse traffic. The DiffServ code is in 6-bit binary format. These options can only be configured in the CLI. |
|---|---|---|

<!-- page 2395 -->

Traffic shapers and class IDs can be applied at the same time when configuring traffic shaping policies. However, to reduce the complexity, it is recommended to use one method over the other.

The following topics include examples with traffic shaping policies:

- Local-in and local-out traffic matching on page 2395

- VLAN CoS matching on a traffic shaping policy on page 2398

- Interface-based traffic shaping profile on page 2440

- Shared traffic shaper on page 2412

- Per-IP traffic shaper on page 2417

### Local-in and local-out traffic matching

A FortiGate can apply shaping policies to local traffic entering or leaving the firewall interface based on source and destination IP addresses, ports, protocols, and applications.

```
config firewall shaping-policy
    edit <id>
        set traffic-type {forwarding | local-in | local-out}
    next
end
```

This topic contains the following examples:

- Example 1: local-in traffic shaping

- Example 2: local-out traffic shaping

<!-- page 2396 -->

### Example 1: local-in traffic shaping

In this example, the traffic shaping policy applies to local-in traffic. The local-in traffic originates from the Linux client and is destined to port1 on the FortiGate.

**To configure the traffic shaping policy:**

```
config firewall shaping-policy
    edit 2
        set traffic-type local-in
        set service "ALL"
        set schedule "always"
        set class-id 3
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

**To verify the configuration:**

**1.** Check the shaping policy information for local-in traffic to verify that the correct class ID (3) is applied:

```
# diagnose firewall iprope list 100018
policy index=2 uuid_idx=1300 action=accept
flag (0):
schedule(always)
cos_fwd=0
           cos_rev=0
group=00100018 av=00000000 au=00000000 split=00000000
host=1 chk_client_info=0x0 app_list=0 ips_view=0
misc=0
zone(1): 0 -> zone(1): 0
source(1): 0.0.0.0-255.255.255.255, uuid_idx=1106,
dest(1): 0.0.0.0-255.255.255.255, uuid_idx=1106,
service(1):
        [0:0x0:0/(0,65535)->(0,65535)] flags:0 helper:auto
class_id: 3
```

**2.** Check the session list to verify that the class ID (3) matches the shaping policy ID (2):

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=1195 expire=3574 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=3 shaping_policy_id=2 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=log local may_dirty
statistic(bytes/packets/allow_err): org=18274/350/1 reply=826037/603/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 1/0
orgin->sink: org pre->in, reply out->post dev=17->34/34->17 gwy=172.16.200.2/0.0.0.0
hook=pre dir=org act=noop 172.16.200.254:55432->172.16.200.2:443(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.2:443->172.16.200.254:55432(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
src_mac=08:5b:0e:7d:42:db
misc=0 policy_id=4294967295 pol_uuid_idx=0 auth_info=0 chk_client_info=0 vd=1
serial=0000009d tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=00000000
no_ofld_reason:
                 local
```

<!-- page 2397 -->
### Example 2: local-out traffic shaping

In this example, the traffic shaping policy applies to local-out traffic. The local-out traffic originates from port2 on the FortiGate and is destined to an external web server.

**To configure the traffic shaping policy:**

```
 config firewall shaping-policy
    edit 3
        set traffic-type local-out
        set service "ALL"
        set schedule "always"
        set class-id 2
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

**To verify the configuration:**

**1.** Check the shaping policy information for local-out traffic to verify that the correct class ID (2) is applied:

```
# diagnose firewall iprope list 100019
policy index=3 uuid_idx=1301 action=accept
flag (0):
schedule(always)
cos_fwd=0
           cos_rev=0
group=00100019 av=00000000 au=00000000 split=00000000
host=1 chk_client_info=0x0 app_list=0 ips_view=0
misc=0
zone(1): 0 -> zone(1): 0
source(1): 0.0.0.0-255.255.255.255, uuid_idx=1106,
dest(1): 0.0.0.0-255.255.255.255, uuid_idx=1106,
service(1):
        [0:0x0:0/(0,65535)->(0,65535)] flags:0 helper:auto
class_id: 2
```

<!-- page 2398 -->
**2.** Check the session list to verify that the class ID (2) matches the shaping policy ID (3):

```
# diagnose sys session list
session info: proto=6 proto_state=05 duration=40 expire=110 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=2 shaping_policy_id=3 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=255/255
state=log local
statistic(bytes/packets/allow_err): org=3676/14/1 reply=3848/11/1 tuples=2
tx speed(Bps/kbps): 90/0 rx speed(Bps/kbps): 94/0
orgin->sink: org out->post, reply pre->in dev=34->17/17->34 gwy=0.0.0.0/172.16.200.2
hook=out dir=org act=noop 172.16.200.2:19178->140.174.22.68:443(0.0.0.0:0)
hook=in dir=reply act=noop 140.174.22.68:443->172.16.200.2:19178(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
dst_mac=08:5b:0e:7d:42:db
misc=0 policy_id=0 pol_uuid_idx=0 auth_info=0 chk_client_info=0 vd=1
serial=00000f1b tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=00000000
no_ofld_reason:
                 local
```

### VLAN CoS matching on a traffic shaping policy

A FortiGate can use the class of service (CoS) value of VLAN packets as a matching criterion for shaping policies. This enables the FortiGate to prioritize traffic based on the CoS value assigned by the switch or router.

```
config firewall shaping-policy
    edit <id>
        set traffic-type {forwarding | local-in | local-out}
        set cos-mask <3-bit_binary>
        set cos <3-bit_binary>
    next
end
```

| `traffic-type {forwarding \|` `local-in \| local-out}` | Set the traffic type. • `forwarding`: use forwarding traffic (default) • `local-in`: local-in traffic • `local-out`: local-out traffic |
|---|---|
| `cos-mask <3-bit_binary>` | Set the VLAN CoS evaluated bits, 3-bit binary (000 - 111). This setting is only available for forwarding traffic. |
| `cos <3-bit_binary>` | Set the VLAN CoS bit pattern, 3-bit binary (000 - 111). This setting is available once `cos-mask` is configured. |

<!-- page 2399 -->

### Example

In this example, FortiGate A forwards traffic to FortiGate B with VLAN CoS 3, which matches firewall policy 6. When FortiGate B receives traffic, it applies the traffic shaping policy and will prioritize based on the CoS value.

The VLAN CoS range is 000 to 111 (0 - 7), which includes the following values: 000, 001, 010, 011, 100, 101, 110, and 111. The `cos` and `cos-mask` settings can be used to match multiple `vlan_cos` values with a single shaping policy. The following matching logic is used: (`vlan_cos` AND  `cos-mask`) == (`cos` AND `cos-mask`).

To match all possible `vlan_cos` values, set the `cos-mask` to `000`.

**To configure VLAN CoS marking with traffic shaping:**

**1.** Configure the firewall policy on FortiGate A with VLAN CoS forwarding:

```
config firewall policy
    edit 6
        set srcintf "port1"
        set dstintf "vlan100"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set vlan-cos-fwd 3
    next
end
```

Traffic marked with CoS 3 will be forwarded to FortiGate B. **2.** On FortiGate A, check the session list to verify that CoS 3 is marked:

```
# diagnose sys session
list
session info: proto=1 proto_state=00 duration=1 expire=59 timeout=0 flags=00000000 socktype=0
sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=3/255
state=log may_dirty npu
f00
statistic(bytes/packets/allow_err): org=168/2/1 reply=168/2/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=19->47/47->19 gwy=20.20.20.2/10.1.100.11
hook=pre dir=org act=noop 10.1.100.11:28489->192.168.4.33:8(0.0.0.0:0)
hook=post dir=reply act=noop 192.168.4.33:28489->10.1.100.11:0(0.0.0.0:0)
src_mac=00:0c:29:57:2a:01
                           dst_mac=70:4c:a5:7d:d4:95
misc=0 policy_id=6 pol_uuid_idx=1128 auth_info=0 chk_client_info=0 vd=2
serial=000717ca tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000c00 ofld-O ofld-R
npu info: flag=0x81/0x81, offload=8/8, ips_offload=0/0, epid=79/78, ipid=78/79,
vlan=0x0000/0x0064
vlifid=78/79, vtag_in=0x0000/0x0064 in_npu=2/2, out_npu=2/2, fwd_en=0/0, qid=0/1
```

<!-- page 2400 -->
**3.** Configure the traffic shaping policy to match VLAN CoS 3:

```
config firewall shaping-policy
    edit 1
        set traffic-type forwarding
        set name "vlan-cos-matching"
        set service "ALL"
        set srcintf "vlan100"
        set dstintf "vlan200"
        set class-id 2
        set cos-mask 111
        set cos 011
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

Based on this shaping policy:

- `vlan_cos` = 3, which corresponds to `011` `cos-mask` = `111` AND both get `011`

- `cos-mask` = `111` `cos` = `011` AND both get `011`

- (`vlan_cos` AND `cos-mask`) == (`cos` AND `cos-mask`), so traffic will pass The shaping policy will match `vlan_cos3`. **4.** Configure the firewall policy on FortiGate B:

```
config firewall policy
    edit 3
        set srcintf "vlan100"
        set dstintf "vlan200"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
end
```

<!-- page 2401 -->
**5.** On FortiGate B, check the session list to verify that the class ID (2) matches the shaping policy ID (1):

```
# diagnose sys session
list
session info: proto=1 proto_state=00 duration=672 expire=59 timeout=0 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=2 shaping_policy_id=1 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=log may_dirty
f00
statistic(bytes/packets/allow_err): org=56532/673/1 reply=56532/673/1 tuples=2
tx speed(Bps/kbps): 82/0 rx speed(Bps/kbps): 82/0
orgin->sink: org pre->post, reply pre->post dev=59->61/61->59 gwy=20.20.200.3/20.20.20.1
hook=pre dir=org act=noop 10.1.100.11:28735->192.168.4.33:8(0.0.0.0:0)
hook=post dir=reply act=noop 192.168.4.33:28735->10.1.100.11:0(0.0.0.0:0)
src_mac=90:6c:ac:fb:bb:97
                           dst_mac=04:d5:90:36:73:3f
misc=0 policy_id=3 pol_uuid_idx=1245 auth_info=0 chk_client_info=0 vd=1
serial=0000160b tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x040000
no_ofld_reason:
                 non-npu-intf
```

If a particular session matches both the `firewall policy` and `firewall shaping-policy`, then anything configured in the `firewall shaping-policy` overrides whatever was configured in the `firewall policy`.

## Traffic shaping profiles

As mentioned in Traffic shaping on page 2389, the three main methods of configuring traffic shaping are:

- Traffic shaping profiles

- Traffic shapers

- Global traffic prioritization

A traffic shaping profile allows traffic shaping to be configured with policing or queuing. Up to 30 classes can be defined, with prioritization and bandwidth limits configured for each class. When queuing is enabled, metrics can be configured for traffic queuing in each class.

<!-- page 2402 -->

### Traffic shaping with policing

At the most basic level, policing involves traffic prioritization and bandwidth limits. Traffic prioritization helps categorize traffic into different priority levels: low, medium, high, critical, and top. When bandwidth is limited, traffic with higher priority levels will take precedence over lower priority traffic. Traffic with lower priority levels that exceeds available bandwidth will be dropped. These levels are only applicable in the context of traffic shaping profiles and should not be confused with global traffic prioritization levels.

Bandwidth limits define the guaranteed and maximum bandwidth allotted to each traffic class. These limits are configured as a percentage of the outbandwidth, which is the outbound bandwidth configured on an interface.

Guaranteed bandwidth limits guarantee the minimum bandwidth that is allotted to a given class of traffic. The sum of all guaranteed bandwidth of all classes within a traffic shaping profile cannot exceed 100%. However, the sum of all guaranteed bandwidth does not need to add up to 100%. The guaranteed bandwidth is always respected, even if one class has lower priority than another.

Maximum bandwidth limits define the maximum percentage of the outbandwidth that a traffic class can use up. This value often will be 100%, given that when there is no other traffic going through other classes, you would want to fully utilize the bandwidth of the outbound link. Traffic throughput exceeding the maximum bandwidth will be dropped.

The following diagram illustrates ingress traffic and how the FortiGate assigns classes and bandwidth to each class.

When comparing traffic shaping profiles and traffic shapers, it is important to remember that guaranteed and maximum bandwidth in a traffic shaping profile is a percentage of the outbandwidth, while guaranteed and maximum bandwidth in a traffic shaper is a rate (Kbps, Mbps, and so on). As long as the outbandwidth is true to its measurement, the bandwidth usage should not exceed the available bandwidth of a link when using a traffic shaping profile.

Congestion occurs when actual traffic surpasses the outbandwidth limit. At this point, traffic prioritization helps determine which traffic will be prioritized over others. First, the guaranteed bandwidth limit is allocated for each class. The left over bandwidth is allocated to traffic classes based on priority. The traffic classes with the highest priority can use as much of the remaining bandwidth as needed. Then, the remaining bandwidth can be allocated to classes at the next priority level, and so forth.

To see examples of applied traffic prioritization and bandwidth limits, see the debugs in Verifying that the traffic is being shaped on page 2406.

### Traffic shaping with queuing

When traffic congestion occurs and if there is no queuing, then the excess packets are dropped. With queuing, when traffic exceeds the configured bandwidth limits, the traffic is delayed for transport until bandwidth frees

<!-- page 2403 -->

up. Traffic may still be dropped if the queues are full.

In queuing, before a packet egresses an interface, it is first enqueued using an algorithm, such as random early detection (RED) or first in, first out (FIFO). The kernel then dequeues the packet based on the HTB algorithm before sending it out. Queuing can be configured per shaping profile, and it can be customized per class.

The following diagram shows how traffic policing differs from traffic queuing by comparing the bandwidth limit, projected bandwidth utilization, and actual bandwidth utilization.

For more information about traffic shaping with queuing, see Traffic shaping with queuing using a traffic shaping profile on page 2408.

### Configuring traffic shaping profiles

The main steps to configure traffic shaping are:

**1.** Configure the traffic shaping policy, and assign matched traffic to a class (see Traffic shaping policies on page 2391). **2.** Configure the traffic shaping profile and apply traffic bandwidth, prioritization and/or queuing per class. **3.** Configure the interface outbandwidth and apply an egress shaping profile to the interface.

### Configuring the traffic shaping profile

A traffic shaping profile consists of the class ID and the settings per class ID. It also defines the type of traffic shaping to apply (policing or queuing) and the default class ID for traffic that does not match any traffic shaping policies.

A class can be configured in the GUI as part of a traffic shaping profile or policy. In the CLI, a traffic class must be defined before it can be assigned within a traffic shaping profile. Class IDs range from 2 - 31, and they can be reused between different traffic shaping profiles.

- When NPU offloading is enabled on FortiGates with NP6, NP6Lite (SoC3), or NP6XLite (SoC4) processors, the class ID limit for egress traffic is 2 - 15.

- When NPU offloading is enabled on FortiGates with NP7 or NP7Lite (SoC5) processors, the class ID limit for egress traffic is 2–11.

- When NPU offloading is disabled, the class ID limit for egress traffic is 2–31. Setting the egress traffic class ID outside of these limits can result in unexpected behavior.

When configuring a traffic shaping profile, the settings can be defined per class.

The following options can be configured for traffic shaping classes:

<!-- page 2404 -->

| **GUI option** | **CLI option** | **Description** |
|---|---|---|
| *Default* | `set default-class-id <class-` `id>` | Set the default class ID. Each profile must have one default class ID. The default class ID can be changed at any time. |
| *Traffic shaping class ID* | `set class-id <integer>` | Set the class ID (2 - 31). |
| *Guaranteed bandwidth* | `set guaranteed-bandwidth-` `percentage <integer>` | Set the percentage of the outbandwidth that will be guaranteed for the class ID. |
| *Maximum bandwidth* | `set maximum-bandwidth-` `percentage <integer>` | Set the percentage of the outbandwidth that will be the maximum bandwidth for the class ID. |
| *Priority* | `set priority {top \| critical` `\| high \| medium \| low}` | Select the priority level for the class ID. |

**To configure a traffic shaping profile in the GUI:**

**1.** Go to *Policy & Objects > Traffic Shaping*, select the *Traffic Shaping Profile* tab, and click *Create New*. **2.** Enter the profile name, and optionally enter a comment. **3.** In the *Traffic Shaping Classes* section, click *Create New*. **4.** Configure the traffic shaping class ID settings (*Traffic shaping class ID*, *Guaranteed bandwidth*, *Maximum* *bandwidth*, and *Priority*). **5.** Click *OK*. **6.** Create more shaping classes as needed (the total guaranteed bandwidth of all classes cannot exceed 100%). **7.** Click *OK*.

**To configure a traffic shaping profile in the CLI:**

**1.** Configure the shaping class:

```
config firewall traffic-class
    edit <integer>
        set class-name <string>
    next
end
```

**2.** Configure the shaping profile:

```
config firewall shaping-profile
    edit <name>
        set type {policing | queuing}
        set default-class-id <class-id>
        config shaping-entries
            edit <id>
                set class-id <integer>
                set priority {top | critical | high | medium | low}
                set guaranteed-bandwidth-percentage <integer>
                set maximum-bandwidth-percentage <integer>
            next
        end
    next
end
```

<!-- page 2405 -->
### Configuring the interface outbandwidth

There are two settings that must be configured on an interface that has traffic shaping applied to egressing traffic: a traffic shaping profile must be assigned, and the outbound bandwidth must be configured. Egress shaping profiles can be applied to IPsec tunnel interfaces as well as physical, VLAN, and LAG interfaces. For guidance on shaping overlay tunnels and the underlay that carries them, see Interface-based traffic shaping on SD-WAN overlays on page 1784.

Since traffic shaping is often configured on the WAN interface for egressing traffic, the outbound bandwidth is effectively the upstream bandwidth allowed by your ISP. On the FortiGate, it is possible to perform a speed test on interfaces are assigned a WAN role assigned (see GUI speed test on page 1421). The speed test performs measurements against public cloud servers, and provides an accurate measurement of the upstream bandwidth. After the test is complete, the results can be used to populate the *Outbound bandwidth* field.

Changes to outbandwidth or egress shaping profiles on a physical or VLAN interface do not take effect for IPsec tunnels or sessions that are already established and offloaded by NP7 or NP7Lite (SoC5) processors. To apply the updated egress shaping settings, you must manually flush or reinstall the affected IPsec SAs and clear any offloaded sessions. Doing this rebuilds the IPsec tunnel and associated sessions using the new interface shaping configuration. You can configure FortiGates with NP7Lite (SoC5) processors to automatically flush or reinstall the affected IPsec SAs and clear any offloaded sessions after changing the configuration of an outbandwidth or egress shaping profile, see Automatic NP7Lite (SOC5) egress shaping profile refresh.

**To configure traffic shaping on an interface:**

**1.** Go to *Network > Interfaces* and double-click an interface to edit it. **2.** For interfaces assigned a *WAN* role, in the right-side of the screen, click *Execute speed test*. **3.** When the test completes, click *OK* in the *Confirm* pane to apply the results to the estimated bandwidth.

The speed test results are populated in the *Estimated bandwidth* fields for *kbps Upstream* and *kbps* *Downstream*.

<!-- page 2406 -->

**4.** In the *Traffic Shaping* section, enable *Outbound shaping profile* and select a profile. **5.** Enable *Outbound bandwidth* and copy the *kbps Upstream* value from the speed test, or enter a custom value. **6.** Click *OK*.

### Verifying that the traffic is being shaped

In this example, three traffic classes are defined in the traffic shaping profile assigned to port1. The outbandwidth configured on port1 is 1000 Kbps. Each class has an `allocated-bandwidth`, `guaranteed-bandwidth`, `max-bandwidth`, and `current-bandwidth` value.

- The `guaranteed-bandwidth` and `max-bandwidth` are rates that are converted from the percentage of outbandwidth configured for each class. For example, `class-id` 2 has 10% `guaranteed-bandwidth`, equivalent to 100 Kbps, and 100% `max-bandwidth` equivalent to 1000 Kbps.

- The `allocated-bandwidth` displays the real-time bandwidth allocation for the traffic class based on all available factors. This value changes as traffic demand changes.

- The `current-bandwidth` displays the real-time bandwidth usage detected for the traffic class.

**To verify that traffic is being shaped by the traffic shaping profile:**

**1.** Enable debug flow to view the live traffic as it matches a traffic shaping policy:

```
# diagnose debug flow show function-name enable
# diagnose debug flow show iprope enable
# diagnose debug flow filter <filters>
# diagnose debug flow trace start <repeat_number>
# diagnose debug enable
```

The `iprope_shaping_check` function outputs the shaping policy matched for any given traffic:

```
...
id=20085 trace_id=21 func=iprope_shaping_check line=934 msg="in-[port3], out-[port1], skb_
flags-02000000, vid-0"
id=20085 trace_id=21 func=__iprope_check line=2277 msg="gnum-100015, check-ffffffffa002a8fe"
id=20085 trace_id=21 func=__iprope_check_one_policy line=2029 msg="checked gnum-100015 policy-
3, ret-matched, act-accept"
id=20085 trace_id=21 func=__iprope_check_one_policy line=2247 msg="policy-3 is matched, act-
accept"
id=20085 trace_id=21 func=__iprope_check line=2294 msg="gnum-100015 check result: ret-matched,
act-accept, flag-00000000, flag2-00000000"
```

<!-- page 2407 -->
**2.** Display the session list:

```
# diagnose sys session filter <filters>
# diagnose sys session list
```

Sessions that match a shaping policy will display `class_id` and `shaping_policy_id` fields:

```
...
session info: proto=6 proto_state=05 duration=32 expire=0 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=4 shaping_policy_id=3 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
```

**3.** Display the interface statistics:

```
# diagnose netlink interface list port1
if=port1 family=00 type=1 index=3 mtu=1500 link=0 master=0
ref=95 state=start present fw_flags=2001b800 flags=up broadcast run allmulti multicast
Qdisc=pfifo_fast hw_addr=52:54:00:7e:af:a6 broadcast_addr=ff:ff:ff:ff:ff:ff
inbandwidth=10000(kbps)
                                total_bytes=2098887K
                                                       drop_bytes=7854K
egress traffic control:
        bandwidth=1000(kbps) lock_hit=241 default_class=3 n_active_class=3
        class-id=2
                        allocated-bandwidth=140(kbps)
                                                       guaranteed-bandwidth=100(kbps)
                        max-bandwidth=1000(kbps)
                                                       current-bandwidth=147(kbps)
                        priority=low
                                        forwarded_bytes=8161K
                        dropped_packets=2032
                                                dropped_bytes=3074K
        class-id=3
                        allocated-bandwidth=30(kbps)
                                                       guaranteed-bandwidth=300(kbps)
                        max-bandwidth=1000(kbps)
                                                       current-bandwidth=10(kbps)
                        priority=medium
                                                forwarded_bytes=501K
                        dropped_packets=1
                                                dropped_bytes=1195
        class-id=4
                        allocated-bandwidth=830(kbps)
                                                       guaranteed-bandwidth=500(kbps)
                        max-bandwidth=1000(kbps)
                                                       current-bandwidth=810(kbps)
                        priority=high
                                        forwarded_bytes=1393K
                        dropped_packets=379
                                                dropped_bytes=572K
stat: rxp=8349728 txp=11101735 rxb=2216101183 txb=1394077978 rxe=0 txe=0 rxd=0 txd=0 mc=0
collision=0 @ time=1654202868
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0
te: txa=0 txc=0 txfi=0 txh=0 txw=0
misc rxc=0 txc=0
input_type=0 state=3 arp_entry=0 refcnt=95
```

<!-- page 2408 -->
If the debug output does not display egress traffic control by class and displays them by priority, it is likely that global traffic prioritization is configured. The global traffic prioritization settings must be disabled to view the preceding debug output (see Global traffic prioritization on page 2429).

### Traffic shaping with queuing using a traffic shaping profile

You can use the weighted random early detection (WRED) queuing function within traffic shaping.

This topic includes two parts:

- Traffic shaping with queuing on page 2408

- Burst control in queuing mode on page 2409

You cannot configure or view WRED in the GUI; you must use the CLI.

WRED is not supported when traffic is offloaded to an NPU.

### Traffic shaping with queuing

Traffic shaping has a queuing option. Use this option to fine-tune the queue by setting the profile queue size or performing random early drop (RED) according to queue usage.

This example shows setting the profile queue size limit to 5 so that the queue can contain a maximum of five packets and more packets are dropped.

**To set the profile queue size limit:**

```
config firewall shaping-profile
    edit "profile"
        set type queuing
        set default-class-id 31
        config shaping-entries
            edit 31
                set class-id 31
                set guaranteed-bandwidth-percentage 5
                set maximum-bandwidth-percentage 10
                set limit 5
                             <range from 5 to 10000; default: 1000>
            next
        end
    next
end
```

This example shows performing RED according to queue usage by setting `red-probability`, `min`, and `max`. Setting `red-probability` to `10` means start to drop packets when queue usage reaches the `min` setting. When queue usage reaches the `max` setting, drop 10% of the packets.

- Level 1: when queue is less than `min` packets, drop 0% of packets.

- Level 2: when queue reaches `min` packets, start to drop packets.

- Level 3: when queue usage is between `min` and `max` packets, drop 0–10% of packets by proportion.

<!-- page 2409 -->

- Level 4: when queue (average queue size) is more than `max` packets, drop 100% of packets.

**To set RED according to queue usage:**

```
config firewall shaping-profile
    edit "profile"
        set type queuing
        set default-class-id 31
        config shaping-entries
            edit 31
                set class-id 31
                set guaranteed-bandwidth-percentage 5
                set maximum-bandwidth-percentage 10
                set red-probability 10 <range from 0 to 20; default: 0 no drop>
                set min 100 <range from 3 to 3000>
                set max 300 <range from 3 to 3000>
            next
        end
    next
end
```

**To troubleshoot this function, use the following diagnose commands:**

```
diagnose netlink intf-class list <intf>
diagnose netlink intf-qdisc list <intf>
```

### Burst control in queuing mode

In a hierarchical token bucket (HTB) algorithm, each traffic class has buckets to allow a burst of traffic. The maximum burst is determined by the bucket size `burst` (for guaranteed bandwidth) and `cburst` (for maximum bandwidth). The shaping profile has `burst-in-msec` and `cburst-in-msec` parameters for each shaping entry (`class id`) to control the bucket size.

This example uses the outbandwidth of the interface as 1 Mbps and the maximum bandwidth of class is 50%.

burst = burst-in-msec * guaranteed bandwidth = 100 ms × 1 Mbps x 50% = 50000 b = 6250 B

cburst = cburst-in-msec * maximum bandwidth = 200 ms × 1 Mbps x 50% = 100000 b = 12500 B

The following example sets `burst-in-msec` to 100 and `cburst-in-msec` to 200.

**To set burst control in queuing mode:**

```
config firewall shaping-profile
    edit "profile"
        set type queuing
        set default-class-id 31
        config shaping-entries
            edit 31
                set class-id 31
                set guaranteed-bandwidth-percentage 5
                set maximum-bandwidth-percentage 50
                set burst-in-msec 100 <range from 0 to 2000>
                set cburst-in-msec 200 <range from 0 to 2000>
            next
        end
    next
end
```

<!-- page 2410 -->
### Example

**Enabling RED for FTP traffic from QA**

This example shows how to enable RED for FTP traffic from QA. This example sets a maximum of 10% of the packets to be dropped when queue usage reaches the maximum value.

**To configure the firewall address:**

```
config firewall address
    edit QA_team
        set subnet 10.1.100.0/24
    next
end
```

**To set the shaping policy to classify traffic into different class IDs:**

```
config firewall shaping-policy
    edit 1
        set service HTTPS HTTP
        set dstintf port1
        set srcaddr QA_team
        set dstaddr all
        set class-id 10
    next
    edit 2
        set service FTP
        set dstintf port1
        set srcaddr QA_team
        set dstaddr all
        set class-id 20
    next
end
```

**To set the shaping policy to define the speed of each class ID:**

```
config firewall shaping-profile
    edit QA_team_profile
       set type queuing
       set default-class-id 30
            config shaping-entries
                edit 1
                    set class-id 10
                    set guaranteed-bandwidth-percentage 50
                    set maximum-bandwidth-percentage 100
                next
                edit 2
                    set class-id 20
                    set guaranteed-bandwidth-percentage 30
                    set maximum-bandwidth-percentage 60
                    set red-probability 10
                next
                edit 3
                    set class-id 30
                    set guaranteed-bandwidth-percentage 20
                    set maximum-bandwidth-percentage 50
                next
            end
    next
end
```

<!-- page 2411 -->
**To apply the shaping policy to the interface:**

```
config sys interface
    edit port1
        set outbandwidth 10000
        set egress-shaping-profile QA_team_profile
    next
end
```

**To use diagnose commands to troubleshoot:**

```
# diagnose netlink intf-class list port1
class htb 1:1 root rate 1250000Bps ceil 1250000Bps burst 1600B/8 mpu 0B overhead 0B cburst 1600B/8
mpu 0B overhead 0B level 7 buffer [00004e20] cbuffer [00004e20]
 Sent 11709 bytes 69 pkt (dropped 0, overlimits 0 requeues 0)
 rate 226Bps 2pps backlog 0B 0p
 lended: 3 borrowed: 0 giants: 0
 tokens: 18500 ctokens: 18500
class htb 1:10 parent 1:1 leaf 10: prio 1 quantum 62500 rate 625000Bps ceil 1250000Bps burst
1600B/8 mpu 0B overhead 0B cburst 1600B/8 mpu 0B overhead 0B level 0 buffer [00009c40] cbuffer
[00004e20]
 Sent 0 bytes 0 pkt (dropped 0, overlimits 0 requeues 0)
 rate 0Bps 0pps backlog 0B 0p
 lended: 0 borrowed: 0 giants: 0
 tokens: 40000 ctokens: 20000
class htb 1:20 parent 1:1 leaf 20: prio 1 quantum 37500 rate 375000Bps ceil 750000Bps burst
1599B/8 mpu 0B overhead 0B cburst 1599B/8 mpu 0B overhead 0B level 0 buffer [0001046a] cbuffer
[00008235]
 Sent 0 bytes 0 pkt (dropped 0, overlimits 0 requeues 0)
 rate 0Bps 0pps backlog 0B 0p
 lended: 0 borrowed: 0 giants: 0
 tokens: 66666 ctokens: 33333
class htb 1:30 parent 1:1 leaf 30: prio 1 quantum 25000 rate 250000Bps ceil 625000Bps burst
1600B/8 mpu 0B overhead 0B cburst 1600B/8 mpu 0B overhead 0B level 0 buffer [000186a0] cbuffer
[00009c40]
 Sent 11709 bytes 69 pkt (dropped 0, overlimits 0 requeues 0)
 rate 226Bps 2pps backlog 0B 0p
 lended: 66 borrowed: 3 giants: 0
 tokens: 92500 ctokens: 37000
class red 20:1 parent 20:0
 # diagnose netlink intf-qdisc list port1
qdisc htb 1: root refcnt 5 r2q 10 default 30 direct_packets_stat 0 ver 3.17
 Sent 18874 bytes 109 pkt (dropped 0, overlimits 5 requeues 0)
 backlog 0B 0p
qdisc pfifo 10: parent 1:10 refcnt 1 limit 1000p
 Sent 0 bytes 0 pkt (dropped 0, overlimits 0 requeues 0)
 backlog 0B 0p
qdisc red 20: parent 1:20 refcnt 1 limit 4000000B min 300000B max 1000000B ewma 9 Plog 23 Scell_
log 20 flags 0
 Sent 0 bytes 0 pkt (dropped 0, overlimits 0 requeues 0)
 backlog 0B 0p
  marked 0 early 0 pdrop 0 other 0
qdisc pfifo 30: parent 1:30 refcnt 1 limit 1000p
 Sent 18874 bytes 109 pkt (dropped 0, overlimits 0 requeues 0)
 backlog 0B 0p
```

<!-- page 2412 -->
## Traffic shapers

The following topics provide more information about traffic shapers:

- Shared traffic shaper on page 2412

- Per-IP traffic shaper on page 2417

- Changing traffic shaper bandwidth unit of measurement on page 2421

- Multi-stage DSCP marking and class ID in traffic shapers on page 2422

- Multi-stage VLAN CoS marking on page 2424

- Adding traffic shapers to multicast policies on page 2428

### Shared traffic shaper

Shared traffic shaper is used in a firewall shaping policy to indicate the priority and guaranteed and maximum bandwidth for a specified type of traffic use.

The maximum bandwidth indicates the largest amount of traffic allowed when using the policy. If your model supports NP-offloading, the maximum bandwidth for units with a NP7 processor should not exceed 8Gbps per shaper as this limit is determined by the TPE module on the NPU. Any larger shaper limits will be restricted to 8Gbps. In total, NP7 supports up to 1,048,576 shaper-IDs per NPU.

The guaranteed bandwidth ensures that there is a consistent reserved bandwidth available. When setting the guaranteed bandwidth, ensure that the value is significantly less than the interface's bandwidth capacity.

<!-- page 2413 -->

Otherwise, the interface will allow very little or no other traffic to pass through, potentially causing unwanted latency.

In a shared traffic shaper, the administrator can prioritize certain traffic as high, medium, or low. FortiOS provides bandwidth to low priority connections only when high priority connections do not need the bandwidth. For example, you should assign a high traffic priority to a policy for connecting a secure web server that needs to support e-commerce traffic. You should assign less important services a low priority.

When you configure a shared traffic shaper, you can apply bandwidth shaping per policy or for all policies. By default, a shared traffic shaper applies traffic shaping evenly to all policies that use the shared traffic shaper.

When configuring a per-policy traffic shaper, FortiOS applies the traffic shaping rules defined for each security policy individually. For example, if a per-policy traffic shaper is configured with a maximum bandwidth of 1000 Kbps, any security policies that have that traffic shaper enabled get 1000 Kbps of bandwidth each.

If a traffic shaper for all policies is configured with a maximum bandwidth of 1000 Kbps, all policies share the 1000 Kbps on a first-come, first-served basis.

The configuration is as follows:

```
config firewall shaper traffic-shaper
    edit "traffic_shaper_name"
        set per-policy enable
    next
end
```

The shared traffic shaper selected in the traffic shaping policy affects traffic in the direction defined in the policy. For example, if the source port is LAN and the destination is WAN1, the traffic shaping affects the flow in this direction only, affecting the outbound traffic's upload speed. You can define the traffic shaper for the policy in the opposite direction (reverse shaper) to affect the inbound traffic's download speed. In this example, that would be from WAN1 to LAN.

Only traffic through forward traffic shapers will be included in FortiView; reverse and per-IP shapers are not included.

Traffic shapers can be added to a multicast policy when multicast routing is enabled.

The following example shows how to apply different speeds to different types of service. The example configures two shared traffic shapers to use in two firewall shaping policies. One policy guarantees a speed of 10 Mbps for VoIP traffic. The other policy guarantees a speed of 1 Mbps for other traffic. In the example, FortiOS communicates with a PC using port10 and the Internet using port9.

**To configure shared traffic shapers in the GUI:**

**1.** Create a firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Set the *Name* to *Internet Access*. **c.** Set the *Incoming Interface* to *port10*. **d.** Set the *Outgoing Interface* to *port9*. **e.** Set the *Source* and *Destination* to *all*. **f.** Set the *Schedule* to *always*. **g.** Set the *Service* to *ALL*. **h.** Click *OK*.

<!-- page 2414 -->

**2.** Create the shared traffic shapers: **a.** Go to *Policy & Objects > Traffic Shaping*, select the *Traffic Shaper* tab, then click *Create New*. **b.** Set the *Name* to *10Mbps*. This shaper is for VoIP traffic. **c.** Set the *Traffic Priority* to *High*. **d.** Enable *Max Bandwidth* and enter *20000*. **e.** Enable *Guaranteed Bandwidth* and enter *10000*.

**f.** Click *OK*. **g.** Repeat the above steps to create another traffic shaper named *1Mbps* with the *Traffic Priority* set to *Low*, the *Max Bandwidth* set to *10000*, and the *Guaranteed Bandwidth* set to *1000*. **3.** Create a firewall shaping policy: **a.** Go to *Policy & Objects > Traffic Shaping*, select the *Traffic Shaping Policy* tab, and click *Create New*. **b.** Set the *Name* to *VoIP_10Mbps_High*. This policy is for VoIP traffic. **c.** Set the *Source* and *Destination* to *all*. **d.** Set the *Service* to all VoIP services. **e.** Set the *Outgoing Interface* to *port9*. **f.** Enable *Shared shaper* and select *10Mbps*. **g.** Enable *Reverse shaper* and select *10Mbps*. **h.** Click *OK*. **i.** Repeat the above steps to create another firewall shaping policy named *Other_1Mbps_Low* for other traffic, with the *Source* and *Destination* set to *all*, *Service* set to *ALL*, *Outgoing Interface* set to *port9*, and *Shared shaper* and *Reverse shaper* set to *1Mbps*.

**To configure shared traffic shapers in the CLI:**

**1.** Create a firewall policy:

```
config firewall policy
    edit 1
        set name "Internet Access"
        set srcintf "port10"
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set fsso disable
        set nat enable
    next
end
```

<!-- page 2415 -->
**2.** Create the shared traffic shapers:

```
config firewall shaper traffic-shaper
    edit "10Mbps"
        set guaranteed-bandwidth 10000
        set maximum-bandwidth 20000
    next
    edit "1Mbps"
        set guaranteed-bandwidth 1000
        set maximum-bandwidth 10000
        set priority low
    next
end
```

**3.** Create a firewall shaping policy:

```
config firewall shaping-policy
    edit 1
        set name "VOIP_10Mbps_High"
        set service "H323" "IRC" "MS-SQL" "MYSQL" "RTSP" "SCCP" "SIP" "SIP-MSNmessenger"
        set dstintf "port9"
        set traffic-shaper "10Mbps"
        set traffic-shaper-reverse "10Mbps"
        set srcaddr "all"
        set dstaddr "all"
    next
    edit 2
        set name "Other_1Mbps_Low"
        set service "ALL"
        set dstintf "port9"
        set traffic-shaper "1Mbps"
        set traffic-shaper-reverse "1Mbps"
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

**To troubleshoot shared traffic shapers:**

**1.** Check if specific traffic is attached to the correct traffic shaper. The example output shows the traffic attached to the 10Mbps and 1Mbps shapers:

```
# diagnose firewall iprope list 100015
policy index=1 uuid_idx=0 action=accept
flag (0):
shapers: orig=10Mbps(2/1280000/2560000)
cos_fwd=0
           cos_rev=0
group=00100015 av=00000000 au=00000000 split=00000000
host=4 chk_client_info=0x0 app_list=0 ips_view=0
misc=0 dd_type=0 dd_mode=0
zone(1): 0 -> zone(1): 38
source(1): 0.0.0.0-255.255.255.255, uuid_idx=0,
dest(1): 0.0.0.0-255.255.255.255, uuid_idx=0,
service(15):
    [6:0x0:0/(1,65535)->(1720,1720)] helper:auto
    [6:0x0:0/(1,65535)->(1503,1503)] helper:auto
    [17:0x0:0/(1,65535)->(1719,1719)] helper:auto
    [6:0x0:0/(1,65535)->(6660,6669)] helper:auto
    [6:0x0:0/(1,65535)->(1433,1433)] helper:auto
    [6:0x0:0/(1,65535)->(1434,1434)] helper:auto
    [6:0x0:0/(1,65535)->(3306,3306)] helper:auto
    [6:0x0:0/(1,65535)->(554,554)] helper:auto
    [6:0x0:0/(1,65535)->(7070,7070)] helper:auto
    [6:0x0:0/(1,65535)->(8554,8554)] helper:auto
    [17:0x0:0/(1,65535)->(554,554)] helper:auto
    [6:0x0:0/(1,65535)->(2000,2000)] helper:auto
    [6:0x0:0/(1,65535)->(5060,5060)] helper:auto
    [17:0x0:0/(1,65535)->(5060,5060)] helper:auto
    [6:0x0:0/(1,65535)->(1863,1863)] helper:auto
policy index=2 uuid_idx=0 action=accept
flag (0):
shapers: orig=1Mbps(4/128000/1280000)
cos_fwd=0
           cos_rev=0
group=00100015 av=00000000 au=00000000 split=00000000
host=4 chk_client_info=0x0 app_list=0 ips_view=0
misc=0 dd_type=0 dd_mode=0
zone(1): 0 -> zone(1): 38
source(1): 0.0.0.0-255.255.255.255, uuid_idx=0,
dest(1): 0.0.0.0-255.255.255.255, uuid_idx=0,
service(1):
    [0:0x0:0/(0,0)->(0,0)] helper:auto
```

<!-- page 2416 -->
**2.** Check if the correct traffic shaper is applied to the session. The example output shows that the 1Mbps shaper is applied to the session:

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=11 expire=3599 timeout=3600 flags=00000000
sockflag=00000000 sockport=0 av_idx=0 use=5
origin-shaper=1Mbps prio=4 guarantee 128000Bps max 1280000Bps traffic 1050Bps drops 0B
reply-shaper=
per_ip_shaper=
class_id=0 shaping_policy_id=2 ha_id=0 policy_dir=0 tunnel=/ helper=ftp vlan_cos=0/255
state=may_dirty npu npd os mif route_preserve
statistic(bytes/packets/allow_err): org=868/15/1 reply=752/10/1 tuples=2
tx speed(Bps/kbps): 76/0 rx speed(Bps/kbps): 66/0
orgin->sink: org pre->post, reply pre->post dev=39->38/38->39 gwy=172.16.200.55/0.0.0.0
hook=post dir=org act=snat 10.1.100.11:58241->172.16.200.55:21(172.16.200.1:58241)
hook=pre dir=reply act=dnat 172.16.200.55:21->172.16.200.1:58241(10.1.100.11:58241)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=4
serial=0003255f tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id = 00000000
dd_type=0 dd_mode=0
npu_state=0x100000
npu info: flag=0x00/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0, vlan=0x0000/0x0000
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0
no_ofld_reason:
                 offload-denied helper
total session 1
```

<!-- page 2417 -->
**3.** Check the statuses of shared traffic shapers:

```
# diagnose firewall shaper traffic-shaper list
name 10Mbps
maximum-bandwidth 2500 KB/sec
guaranteed-bandwidth 1250 KB/sec
current-bandwidth 0 B/sec
priority 2
tos ff
packets dropped 0
bytes dropped 0
name 1Mbps
maximum-bandwidth 1250 KB/sec
guaranteed-bandwidth 125 KB/sec
current-bandwidth 0 B/sec
priority 4
tos ff
packets dropped 0
bytes dropped 0
```

### Per-IP traffic shaper

With per-IP traffic shaping, you can limit each IP address's behavior to avoid a situation where one user uses all of the available bandwidth. In addition to controlling the maximum bandwidth used per IP address, you can also define the maximum number of concurrent sessions for an IP address. For example, if you apply a per-IP shaper of 1 Mbps to your entire network, FortiOS allocates each user/IP address 1 Mbps of bandwidth. Even if the network consists of a single user, FortiOS allocates them 1 Mbps. If there are ten users, each user gets 1 Mbps of bandwidth, totaling 10 Mbps of outgoing traffic.

<!-- page 2418 -->

Similar to a shared shaper, if your model supports NP-offloading, the maximum bandwidth for units with a NP7 processor should not exceed 8Gbps per shaper as this limit is determined by the TPE module on the NPU. Any larger shaper limits will be restricted to 8Gbps. In total, NP7 supports up to 1,048,576 shaper-IDs per NPU.

For shared shapers, all users share the set guaranteed and maximum bandwidths. For example, if you set a shared shaper for all PCs using an FTP service to 10 Mbps, all users uploading to the FTP server share the 10 Mbps.

Shared shapers affect upload speed. If you want to limit the download speed from the FTP server in the example, you must configure the shared shaper as a reverse shaper. Per-IP shapers apply the speed limit on both upload and download operations. Only traffic through forward traffic shapers will be included in FortiView; reverse and per-IP shapers are not included.

The following example shows how to apply a per-IP shaper to a traffic shaping policy. This shaper assigns each user a maximum bandwidth of 1 Mbps and allows each user to have a maximum of ten concurrent connections to the FTP server. In the example, FortiOS communicates with users using port10 and the FTP server using port9.

**To configure a per-IP traffic shaper in the GUI:**

**1.** Create a firewall policy: **a.** Go to *Policy & Objects > IPv4 Policy* and click *Create New*. **b.** Set the *Name* to *FTP Access*. **c.** Set the *Incoming Interface* to *port10*. **d.** Set the *Outgoing Interface* to *port9*. **e.** Set the *Source* to *all*. **f.** Set the *Destination* to *FTP_Server*. **g.** Set the *Schedule* to *always*. **h.** Set the *Service* to *ALL*. **i.** Click *OK*. **2.** Create the per-IP traffic shaper: **a.** Go to *Policy & Objects > Traffic Shaping* and select the *Traffic Shaper* tab. **b.** Select *Per-IP* in the type drop-down, then click *Create new*.

**c.** Enter the *Name* (*FTP_Max_1M*). This shaper is for VoIP traffic. **d.** Enable *Max Bandwidth* and enter *1000*.

<!-- page 2419 -->

**e.** Enable *Max Concurrent Connections* and enter *10*. This means that each user can have up to ten concurrent connections to the FTP server.

**f.** Click *OK*. **3.** Create a firewall shaping policy: **a.** Go to *Policy & Objects > Traffic Shaping*, select the *Traffic Shaping Policy* tab, and click *Create New*. **b.** Enter the *Name* (*FTP speed 1M*). **c.** Set the *Source* to the addresses and users that require access to the FTP server. **d.** Set the *Destination* to *FTP_Server*. **e.** Set the *Service* to *ALL*. **f.** Set the *Outgoing Interface* to *port9*. **g.** Enable *Per-IP shaper* and select *FTP_Max_1M*. **h.** Click *OK*.

**To configure a per-IP traffic shaper in the CLI:**

**1.** Create a firewall policy:

```
config firewall policy
    edit 1
        set name "FTP Access"
        set srcintf "port10"
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "FTP_Server"
        set action accept
        set schedule "always"
        set service "ALL"
        set fsso disable
        set nat enable
    next
end
```

**2.** Create the per-IP traffic shaper:

<!-- page 2420 -->

```
config firewall shaper per-ip-shaper
    edit "FTP_Max_1M"
        set max-bandwidth 1000
        set max-concurrent-session 10
    next
end
```

**3.** Create a firewall shaping policy:

```
config firewall shaping-policy
    edit 1
        set name "FTP speed 1M"
        set service "ALL"
        set dstintf "port9"
        set per-ip-shaper "FTP_Max_1M"
        set srcaddr "PC1" "WinPC" "PC2"
        set dstaddr "FTP_Server"
    next
end
```

**To troubleshoot per-IP traffic shapers:**

**1.** Check if specific traffic is attached to the correct traffic shaper. The example output shows the traffic attached to the FTP_Max_1M shaper:

```
# diagnose firewall iprope list 100015
policy index=3 uuid_idx=0 action=accept
flag (0):
shapers:
          per-ip=FTP_Max_1M
cos_fwd=0
           cos_rev=0
group=00100015 av=00000000 au=00000000 split=00000000
host=2 chk_client_info=0x0 app_list=0 ips_view=0
misc=0 dd_type=0 dd_mode=0
zone(1): 0 -&gt; zone(1): 38
source(3): 10.1.100.11-10.1.100.11, uuid_idx=30, 10.1.100.143-10.1.100.143, uuid_idx=32,
10.1.100.22-10.1.100.22, uuid_idx=31,
dest(1): 172.16.200.55-172.16.200.55, uuid_idx=89,
service(1):
    [0:0x0:0/(0,65535)-&gt;(0,65535)] helper:auto
```

**2.** Check if the correct traffic shaper is applied to the session. The example output shows that the FTP_Max_ 1M shaper is applied to the session:

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=36 expire=3567 timeout=3600 flags=00000000
sockflag=00000000 sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=FTP_Max_1M
class_id=0 shaping_policy_id=3 ha_id=0 policy_dir=0 tunnel=/ helper=ftp vlan_cos=0/255
state=may_dirty per_ip npu npd mif route_preserve
statistic(bytes/packets/allow_err): org=506/9/1 reply=416/6/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin-&gt;sink: org pre-&gt;post, reply pre-&gt;post dev=39-&gt;38/38-&gt;39
gwy=172.16.200.55/0.0.0.0
hook=post dir=org act=snat 10.1.100.11:58275-&gt;172.16.200.55:21(172.16.200.1:58275)
hook=pre dir=reply act=dnat 172.16.200.55:21-&gt;172.16.200.1:58275(10.1.100.11:58275)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=2
serial=0000211a tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id = 00000000
dd_type=0 dd_mode=0
npu_state=0x100000
npu info: flag=0x00/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0, vlan=0x0000/0x0000
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0
no_ofld_reason:
                 offload-denied helper
```

<!-- page 2421 -->
**3.** Check the statuses of per-IP traffic shapers. The output should resemble the following:

```
# diagnose firewall shaper per-ip-shaper list
name FTP_Max_1M
maximum-bandwidth 125 KB/sec
maximum-concurrent-session 10
tos ff/ff
packets dropped 0
bytes dropped 0
addr=10.1.100.11 status: bps=0 ses=3
```

### Changing traffic shaper bandwidth unit of measurement

Bandwidth speeds are measured in kilobits per second (Kbps), and bytes that are sent and received are measured in megabytes (MB). In some cases, this can cause confusion depending on whether your ISP uses kilobits per second (Kbps), kilobytes per second (KBps), megabits per second (Mbps), or gigabits per second (Gbps).

You can change the unit of measurement for traffic shapers in the CLI.

**To change the bandwidth unit of measurement for a shared traffic shaper:**

```
config firewall shaper traffic-shaper
    edit <traffic_shaper_name>
        set bandwidth-unit {kbps | mbps | gbps}
    next
end
```

**To change the bandwidth unit of measurement for a per-IP traffic shaper:**

```
  config firewall shaper per-ip-shaper
     edit <traffic_shaper_name>
         set bandwidth-unit {kbps | mbps | gbps}
    next
end
```

<!-- page 2422 -->
### Multi-stage DSCP marking and class ID in traffic shapers

Traffic shapers have a multi-stage method so that packets are marked with a different differentiated services code point (DSCP) and `class id` at different traffic speeds. Marking packets with a different DSCP code is for the next hop to classify the packets. The FortiGate benefits by marking packets with a different `class id`. Combined with the egress interface shaping profile, the FortiGate can handle the traffic differently according to its `class id`.

| **Rule** | **DSCP code** | **Class ID** |
|---|---|---|
| speed < guarantee bandwidth | `diffservcode` | `class id` in shaping policy |
| guarantee bandwidth < speed < exceed bandwidth | `exceed-dscp` | `exceed-class-id` |
| exceed bandwidth < speed | `maximum-dscp` | `exceed-class-id` |

This example sets the following parameters:

- When the current bandwidth is less than 50 Kbps, mark packets with `diffservcode` 100000 and set `class` `id` to 10.

- When the current bandwidth is between 50 Kbps and 100 Kbps, mark packets with `exceed-dscp` 111000 and set `exceed-class-id` to 20.

- When the current bandwidth is more than 100 Kbps, mark packets with `maximum-dscp` 111111 and set `exceed-class-id` to 20.

**To set multi-stage DSCP marking and class ID in a traffic shaper:**

```
config firewall shaper traffic-shaper
    edit "50k-100k-150k"
        set guaranteed-bandwidth 50
        set maximum-bandwidth 150
        set diffserv enable
        set dscp-marking-method multi-stage
        set exceed-bandwidth 100
        set exceed-dscp 111000
        set exceed-class-id 20
        set maximum-dscp 111111
        set diffservcode 100000
    next
end
config firewall shaping-policy
     edit 1
         set service "ALL"
         set dstintf PORT2
         set srcaddr "all"
         set dstaddr "all"
         set class-id 10
     next
end
```

<!-- page 2423 -->
Traffic shapers also have an `overhead` option that defines the per-packet size overhead used in rate computation.

**To set the traffic shaper overhead option:**

```
config firewall shaper traffic-shaper
    edit "testing"
        set guaranteed-bandwidth 50
        set maximum-bandwidth 150
        set overhead 14 <range from 0 to 100>
    next
end
```

### Example

This example shows how to mark QA traffic with a different DSCP according to real-time traffic speed.

**To configure the firewall address:**

```
config firewall address
    edit QA_team
        set subnet 10.1.100.0/24
    next
end
```

**To configure the firewall shaper traffic shaper:**

```
config firewall shaper traffic-shaper
    edit "500k-1000k-1500k"
        set guaranteed-bandwidth 500
        set maximum-bandwidth 1500
        set diffserv enable
        set dscp-marking-method multi-stage
        set exceed-bandwidth 1000
        set exceed-dscp 111000
        set maximum-dscp 111111
        set diffservcode 100000
    next
end
config firewall shaping-policy
    edit QA_team
        set service "ALL"
        set dstintf port1
        set traffic-shaper "500k-1000k-1500k"
        set traffic-shaper-reverse "500k-1000k-1500k"
        set srcaddr "QA_team"
        set dstaddr "all"
    next
end
```

<!-- page 2424 -->
### Multi-stage VLAN CoS marking

A FortiGate can configure the traffic shaper to dynamically change the CoS value of outgoing VLAN packets based on the shaper profile. This allows the FortiGate to mark traffic with different CoS values at different stages of the shaping process.

```
config firewall shaper traffic-shaper
    edit <name>
        set bandwidth-unit {kbps | mbps | gbps}
        set guaranteed-bandwidth <integer>
        set maximum-bandwidth <integer>
        set cos-marking {enable | disable}
        set cos-marking-method {static | multi-stage}
        set cos <3-bit_binary>
        set exceed-cos <3-bit_binary>
        set maximum-cos <3-bit_binary>
        set exceed-bandwidth <integer>
    next
end
```

| `cos-marking {enable` `\| disable}` | Enable/disable VLAN CoS marking (default = `disable`). |
|---|---|
| `cos-marking-method {static \|` `multi-stage}` | Set the VLAN CoS marking method. • `static`: use static VLAN CoS marking (default) • `multi-stage`: multi-stage VLAN CoS marking |
| `cos <3-bit_binary>` | Set the VLAN CoS mark, 3-bit binary (000 - 111). |
| `exceed-cos <3-bit_binary>` | Set the VLAN CoS mark for traffic in `guaranteed-bandwidth` and `exceed-` `bandwidth`, 3-bit binary (000 - 111). |
| `maximum-cos <3-bit_binary>` | Set the VLAN CoS mark for traffic in `exceed-bandwidth` and `maximum-` `bandwidth`, 3-bit binary (000 - 111). |
| `exceed-bandwidth <integer>` | Set the exceed bandwidth used for DSCP or VLAN CoS multi-stage marking. The integer value range depends on the `bandwidth-unit` setting. This setting is only available for CoS multi-stage marking. |

### Example

In this example, mutli-stage VLAN CoS marking is configured using traffic shapers on FortiGate A and FortiGate B. FortiGate A applies multi-stage CoS marking with the following traffic shaper settings:

- Traffic below the guaranteed bandwidth will apply CoS 6.

- Traffic greater than the guaranteed bandwidth will apply CoS 6 and 5.

<!-- page 2425 -->

- Traffic greater than the exceed bandwidth will apply CoS 6, 5, and 4.

A traffic shaper and shaping policy are configured on FortiGate B. When traffic comes from FortiGate A with CoS 6, the traffic shaping policy will be applied because the CoS matches.

Multi-stage VLAN CoS marking is not supported on NP models. Traffic is not offloaded when it is enabled.

**To configure mutli-stage VLAN CoS marking on FortiGate A:**

**1.** Configure the firewall policy:

```
config firewall policy
    edit 7
        set srcintf "port1"
        set dstintf "vlan100"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set traffic-shaper "multi-stage-cos-fgta"
        set traffic-shaper-reverse "multi-stage-cos-fgta"
    next
end
```

**2.** Configure the traffic shaper:

```
config firewall shaper traffic-shaper
    edit "multi-stage-cos-fgta"
        set guaranteed-bandwidth 1000
        set maximum-bandwidth 4000
        set per-policy enable
        set exceed-bandwidth 2000
        set cos-marking enable
        set cos-marking-method multi-stage
        set cos 110
        set exceed-cos 101
        set maximum-cos 100
    next
end
```

**3.** Check the session list to verify that CoS 6 is marked:

<!-- page 2426 -->

```
# diagnose sys session
list
session info: proto=17 proto_state=00 duration=6 expire=180 timeout=0 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=multi-stage-cos-fgta prio=2 guarantee 125000Bps max 500000Bps traffic 504900Bps
drops 163905268B
reply-shaper=multi-stage-cos-fgta prio=2 guarantee 125000Bps max 500000Bps traffic 504900Bps
drops 0B
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=6/6
state=log may_dirty npu npd os rs
f00
statistic(bytes/packets/allow_err): org=3804176/292/1 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 583462/4667 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=19->47/47->19 gwy=20.20.20.2/0.0.0.0
hook=pre dir=org act=noop 10.1.100.11:37586->192.168.4.33:5001(0.0.0.0:0)
hook=post dir=reply act=noop 192.168.4.33:5001->10.1.100.11:37586(0.0.0.0:0)
src_mac=00:0c:29:57:2a:01
                           dst_mac=70:4c:a5:7d:d4:95
misc=0 policy_id=7 pol_uuid_idx=1129 auth_info=0 chk_client_info=0 vd=2
serial=0006613c tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000000
npu info: flag=0x00/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0, vlan=0x0000/0x0000
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0
no_ofld_reason:
                 offload-denied
```

**To configure mutli-stage VLAN CoS marking on FortiGate B:**

**1.** Configure the firewall policy:

```
config firewall policy
    edit 4
        set srcintf "vlan100"
        set dstintf "vlan200"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
end
```

**2.** Configure the traffic shaper:

```
config firewall shaper traffic-shaper
    edit "multi-stage-cos-fgtb"
        set guaranteed-bandwidth 250
        set maximum-bandwidth 1000
        set per-policy enable
        set cos-marking enable
        set cos-marking-method multi-stage
        set cos 100
        set exceed-cos 101
        set maximum-cos 110
        set exceed-bandwidth 500
    next
end
```

<!-- page 2427 -->
Based on this traffic shaper, the following CoS marking rules will be applied:

- If all traffic is less than the guaranteed bandwidth, then the traffic will be marked with CoS 4.

- If all traffic is greater than the guaranteed bandwidth but less than the exceed bandwidth, then 50% of the traffic will be marked as CoS 4 and 50% as CoS 5.

- If traffic is greater than the guaranteed bandwidth but less than the maximum bandwidth, then 50% of the traffic will be marked as CoS 6; CoS 4 and 5 will have another 50%.

- If traffic is greater than the maximum bandwidth, then 50% of the traffic will be marked as CoS 6, 25% will be marked as CoS 4, and 25% will be marked as CoS 5. Packet drops will be visible in the debug output. **3.** Configure the traffic shaping policy:

```
config firewall shaping-policy
    edit 1
        set service "ALL"
        set srcintf "vlan100"
        set dstintf "vlan200"
        set traffic-shaper "multi-stage-cos-fgtb"
        set traffic-shaper-reverse "multi-stage-cos-fgtb"
        set class-id 2
        set cos-mask 111
        set cos 110
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

**4.** Check the session list to verify that the shaping ID (1) applied and CoS 4 is marked:

```
# diagnose sys session
list
session info: proto=1 proto_state=00 duration=1 expire=59 timeout=0 flags=00000000 socktype=0
sockport=0 av_idx=0 use=3
origin-shaper=multi-stage-cos-fgtb prio=2 guarantee 31250Bps max 125000Bps traffic 236Bps
drops 0B
reply-shaper=multi-stage-cos-fgtb prio=2 guarantee 31250Bps max 125000Bps traffic 236Bps drops
0B
per_ip_shaper=
class_id=2 shaping_policy_id=1 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=4/4
state=log may_dirty os rs
f00
statistic(bytes/packets/allow_err): org=168/2/1 reply=168/2/1 tuples=2
tx speed(Bps/kbps): 120/0 rx speed(Bps/kbps): 120/0
orgin->sink: org pre->post, reply pre->post dev=59->61/61->59 gwy=20.20.200.3/20.20.20.1
hook=pre dir=org act=noop 10.1.100.11:29899->192.168.4.33:8(0.0.0.0:0)
hook=post dir=reply act=noop 192.168.4.33:29899->10.1.100.11:0(0.0.0.0:0)
src_mac=90:6c:ac:fb:bb:97
                           dst_mac=04:d5:90:36:73:3f
misc=0 policy_id=3 pol_uuid_idx=1377 auth_info=0 chk_client_info=0 vd=4
serial=00024329 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x040000
no_ofld_reason:
                 non-npu-intf
total session 1
```

<!-- page 2428 -->
### Adding traffic shapers to multicast policies

When multicast routing is enabled, a traffic shaper can be added to a multicast policy.

Only a shared traffic shaper with the `per-policy` option disabled can be used. This is the default state of the `per-policy` option. The `auto-asic-offload` option must also be disabled on the multicast policy.

This feature is currently not supported on IPv6 multicast policies or on transparent mode VDOMs.

### Example

In this example, a traffic shaper is applied to the multicast policy. A multicast flow sender sends the multicast data stream. The shaper attached to the multicast session is checked, and the shaping of the data stream is confirmed in the multicast session.

**To apply traffic shaping to a multicast policy:**

**1.** Enable multicast routing on the VDOM:

```
config router multicast
    set multicast-routing enable
    config pim-sm-global
        config rp-address
            edit 1
                set ip-address 10.1.100.10
            next
        end
    end
    config interface
        edit "wan2"
            set pim-mode sparse-mode
        next
        edit "wan1"
            set pim-mode sparse-mode
        next
    end
end
```

<!-- page 2429 -->
**2.** Create a traffic shaper:

```
config firewall shaper traffic-shaper
    edit "shaper128kbps-high"
        set guaranteed-bandwidth 128
        set maximum-bandwidth 128
        set per-policy disable
        set diffserv enable
        set diffservcode 010101
    next
end
```

**3.** Apply the traffic shaper to the multicast policy and disable NPU offloading:

```
config firewall multicast-policy
    edit 1
        set name "test_multicast-policy"
        set logtraffic enable
        set srcintf "wan2"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set snat enable
        set auto-asic-offload disable
        set traffic-shaper "shaper128kbps-high"
    next
end
```

**4.** Check the shaper and DSCP in the multicast session:

```
# diagnose sys mcast-session list
    session info: id=26 vf=0 proto=17 10.1.100.41.35537->230.0.0.1.7878
    used=2 path=1 duration=118 expire=179 indev=18 pkts=119 bytes=64260
    state=00000000:
    session-npu-info: ipid/vlifid=0/0 vlanid/vtag_in=0/0 in_npuid=0 tae_index=0 qid=0 fwd_
map=0x00000000
    path: log snat npu-deny nsaddr=172.16.200.10 policy=1, outdev=17, tos=0x15
            origin-shaper=shaper128kbps-high prio=2 tos=0x15 guarantee 16000Bps max 16000Bps
traffic 620Bps drops 0pkt/0B
    Total 1 sessions
```

## Global traffic prioritization

Global traffic prioritization allows your traffic to be prioritized as high (2), medium (3), or low (4) based on ToS (type of service) or DSCP. When using ToS-based priority, integers 0 to 15 can be used, which correspond to the definitions of the ToS field values in RFC 1349. When using DSCP, values 0 to 63 can be used, which correspond to the six bits in the DSCP value.

<!-- page 2430 -->

The outbandwidth must be defined in order for global prioritization to take effect. When the outbandwidth is defined on an interface without an applied `egress-shaping-profile`, the interface has a total of five priority levels:

| **Priority level** | **Description** |
|---|---|
| 0 | Top |
| 1 | Critical |
| 2 | High |
| 3 | Medium |
| 4 | Low |

Priority level 0 is reserved for administrative and local out traffic. Priority level 1 is used for traffic that is below guaranteed bandwidth when using a traffic shaper.

Traffic shaper and traffic shaping profile configurations take precedence over global traffic prioritization.

### CLI commands

The following commands are used to configure the prioritization either by ToS or DSCP.

**To configure the traffic prioritization type and level:**

```
config system global
    set traffic-priority {tos | dscp}
    set traffic-priority-level {high | medium | low}
end
```

**To configure the ToS-based priority table:**

```
config system tos-based-priority
    edit <id>
        set tos <0-15>
        set priority (high | medium | low)
    next
end
```

**To configure the DSCP-based priority table:**

```
  config system dscp-based-priority
     edit <id>
         set ds <0-63>
         set priority (high | medium | low)
    next
end
```

<!-- page 2431 -->
**To configure the interface outbandwidth:**

```
config system interface
    edit <name>
        set outbandwidth <bandwidth in kbps>
    next
end
```

### Example

In the following configuration, packets with DSCP markings of 1 are prioritized as high, and packets with DSCP markings of 2 are prioritized as medium. All the other traffic is prioritized as low. The outbandwidth on interface port3 is set to 1000 kbps.

**To configure DSCP-based traffic prioritization:**

**1.** Configure DSCP-based prioritization in the global settings:

```
config system global
    set traffic-priority dscp
    set traffic-priority-level low
end
```

**2.** Configure the DSCP-based priority table:

```
config system dscp-based-priority
    edit 1
        set ds 1
        set priority high
    next
    edit 2
        set ds 2
        set priority medium
    next
end
```

**3.** Configure the outbandwidth on port3:

```
config system interface
    edit "port3"
        set outbandwidth 1000
    next
end
```

<!-- page 2432 -->
### Verifying the traffic prioritization

When traffic exceeds the outbandwidth of 1000 kbps, traffic prioritization will take effect. Since the form of traffic shaping applied here is policing, excess packets above the outbandwidth are dropped.

In scenario 1, approximately 300 kbps of high priority traffic and 300 kbps of medium priority traffic passes through the FortiGate on port3.

**To debug the bandwidth allocation:**

```
# diagnose netlink interface list port3
if=port3 family=00 type=1 index=5 mtu=1500 link=0 master=0
ref=35 state=start present fw_flags=3800 flags=up broadcast run allmulti multicast
Qdisc=pfifo_fast hw_addr=52:54:00:fb:81:0c broadcast_addr=ff:ff:ff:ff:ff:ff
outbandwidth=1000(kbps)
        priority=0
                        allocated-bandwidth=0(kbps)
                                                       total_bytes=9311K
                                                                               drop_bytes=197K
        priority=1
                        allocated-bandwidth=0(kbps)
                                                       total_bytes=0
                                                                       drop_bytes=0
        priority=2
                        allocated-bandwidth=354(kbps)
                                                       total_bytes=20407K
                                                                               drop_bytes=48K
        priority=3
                        allocated-bandwidth=354(kbps)
                                                       total_bytes=7093K
                                                                               drop_bytes=1262K
        priority=4
                        allocated-bandwidth=290(kbps)
                                                       total_bytes=266018K
                                                                               drop_bytes=7743K
stat: rxp=15450901 txp=25933756 rxb=5456860515 txb=17257309292 rxe=0 txe=0 rxd=0 txd=0 mc=0
collision=0 @ time=1629439926
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0
te: txa=0 txc=0 txfi=0 txh=0 txw=0
misc rxc=0 txc=0
input_type=0 state=3 arp_entry=0 refcnt=35
```

High priority (2) traffic is allocated 354 kbps of bandwidth. Medium priority (3) traffic is also allocated 354 kbps of bandwidth. The remaining bandwidth is allocated to low priority (4) traffic.

In scenario 2, approximately 400 kbps of high priority traffic and 800 kbps of medium priority traffic passes through the FortiGate on port3.

**To debug the bandwidth allocation:**

```
# diagnose netlink interface list port3
if=port3 family=00 type=1 index=5 mtu=1500 link=0 master=0
ref=36 state=start present fw_flags=3800 flags=up broadcast run allmulti multicast
Qdisc=pfifo_fast hw_addr=52:54:00:fb:81:0c broadcast_addr=ff:ff:ff:ff:ff:ff
outbandwidth=1000(kbps)
        priority=0
                        allocated-bandwidth=7(kbps)
                                                       total_bytes=9981K
                                                                               drop_bytes=240K
        priority=1
                        allocated-bandwidth=0(kbps)
                                                       total_bytes=0
                                                                       drop_bytes=0
        priority=2
                        allocated-bandwidth=425(kbps)
                                                       total_bytes=31478K
                                                                               drop_bytes=101K
        priority=3
                        allocated-bandwidth=567(kbps)
                                                       total_bytes=12056K
                                                                               drop_bytes=1984K
        priority=4
                        allocated-bandwidth=0(kbps)
                                                       total_bytes=266795K
                                                                               drop_bytes=7771K
stat: rxp=15461740 txp=25950805 rxb=5459688950 txb=17273940560 rxe=0 txe=0 rxd=0 txd=0 mc=0
collision=0 @ time=1629440553
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0
te: txa=0 txc=0 txfi=0 txh=0 txw=0
misc rxc=0 txc=0
input_type=0 state=3 arp_entry=0 refcnt=36
```

<!-- page 2433 -->
High priority (2) traffic is allocated 425 kbps of bandwidth. Medium priority (3) traffic is allocated 567 kbps of bandwidth. Since the total bandwidth required exceeds 1000 kbps, the remaining medium priority (3) traffic is dropped. In comparing the successive debug outputs, the `drop_bytes` counter for medium priority (3) traffic gets bigger.

## DSCP matching and DSCP marking

This section includes:

- DSCP matching in firewall policies

- DSCP matching in firewall shaping policies

- DSCP marking in firewall shaping policies

- DSCP marking for self-generated traffic on page 2437

### DSCP matching in firewall policies

Traffic is allowed or blocked according to the Differentiated Services Code Point (DSCP) values in the incoming packets.

The following CLI variables are available in the `config firewall policy` command:

| `tos-mask <mask_value>` | Non-zero bit positions are used for comparison. Zero bit positions are ignored (default = 0x00). This variable replaces the `dscp-match` variable. |
|---|---|
| `tos <tos_value>` | Type of Service (ToC) value that is used for comparison (default = 0x00). This variable is only available when `tos-mask` is not zero. This variable replaces the `dscp-value` variable. |
| `tos-negate {enable \|` `disable}` | Enable/disable negated ToS match (default = disable). This variable is only available when `tos-mask` is not zero. This variable replaces the `dscp-negate` variable. |

### DSCP matching in firewall shaping policies

Shaping is applied to the session or not according to the DSCP values in the incoming packets. The same logic and commands as in firewall policies are used.

### DSCP marking in firewall shaping policies

Traffic is allowed or blocked according to the DSCP values in the incoming packets. DSCP marking in firewall shaping policies uses the same logic and commands as in firewall policy and traffic-shaper.

When DSCP marking on `firewall shaper traffic-shaper`, `firewall shaping-policy`, and `firewall policy` all apply to the same session, `shaping-policy` overrides `policy`, and `shaper traffic-shaper` overrides both `shaping-policy` and `policy`.

<!-- page 2434 -->

The following CLI variables in `config firewall policy` are used to mark the packets:

| `diffserv-forward {enable \|` `disable}` | Enable/disable changing a packet's DiffServ values to the value specified in `diffservcode-forward` (default = disable). |
|---|---|
| `diffservcode-forward <dscp_` `value>` | The value that packet's DiffServ is set to (default = 000000). This variable is only available when `diffserv-forward` is enabled. |
| `diffserv-reverse {enable \|` `disable}` | Enable/disable changing a packet's reverse (reply) DiffServ values to the value specified in `diffservcode-rev` (default = disable). |
| `diffservcode-rev <dscp_` `value>` | The value that packet's reverse (reply) DiffServ is set to (default = 000000). This variable is only available when `diffserv-rev` is enabled. |

The following topology is used in the examples:

### Example 1

FortiGate A marks traffic from the sales and QA teams with different DSCP values. FortiGate B does DSCP matching, allowing only the sales team to access the database.

**1.** Configure FortiGate A:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port3"
        set srcaddr "QA"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set diffserv-forward enable
        set diffservcode-forward 110000
        set nat enable
    next
    edit 5
        set srcintf "port2"
        set dstintf "port3"
        set srcaddr "Sales"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set diffserv-forward enable
        set diffservcode-forward 111011
        set nat enable
    next
end
```

<!-- page 2435 -->
**2.** Configure FortiGate B:

```
config firewall policy
    edit 2
        set srcintf "port3"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "Database"
        set action accept
        set schedule "always"
        set service "ALL"
        set tos-mask 0xf0
        set tos 0xe0
        set fsso disable
        set nat enable
    next
end
```

### Example 2

FortiGate A marks traffic from the sales and QA teams with different DSCP values. FortiGate B uses a firewall shaping policy to do the DSCP matching, limiting the connection speed of the sales team to the database to 10MB/s.

**1.** Configure FortiGate A:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port3"
        set srcaddr "QA"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set diffserv-forward enable
        set diffservcode-forward 110000
        set nat enable
    next
    edit 5
        set srcintf "port2"
        set dstintf "port3"
        set srcaddr "Sales"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set diffserv-forward enable
        set diffservcode-forward 111011
        set nat enable
    next
end
```

<!-- page 2436 -->
**2.** Configure FortiGate B:

```
config firewall policy
    edit 2
        set srcintf "port3"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
config firewall shaper traffic-shaper
    edit "10MB/s"
        set guaranteed-bandwidth 60000
        set maximum-bandwidth 80000
    next
end
config firewall shaping-policy
    edit 1
        set service "ALL"
        set dstintf "port1"
        set tos-mask 0xf0
        set tos 0xe0
        set traffic-shaper "10MB/s"
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

### Example 3

FortiGate A has a traffic shaping policy to mark traffic from the QA team with a DSCP value of 100000, while reverse traffic is marked with 000011.

**1.** Configure FortiGate A:

```
config firewall shaping-policy
    edit 1
        set name "QA Team 50MB"
        set service "ALL"
        set dstintf "port3"
        set traffic-shaper "50MB/s"
        set traffic-shaper-reverse "50MB/s"
        set diffserv-forward enable
        set diffserv-reverse enable
        set srcaddr "QA"
        set dstaddr "all"
        set diffservcode-forward 100000
        set diffservcode-rev 000011
    next
end
```

<!-- page 2437 -->
### DSCP marking for self-generated traffic

FortiOS supports DSCP and VLAN CoS marking for both local-in and local-out traffic.

Most network providers often require that both application traffic and FortiGate self-generated traffic must be marked with specific DSCP values to ensure efficient traffic management and quality of service (QoS). FortiOS DSCP marking ensures that self-generated traffic complies with the network's standards. This enables the FortiGate to operate as a fully functional Customer Premises Equipment (CPE) that is capable of directly connecting to the provider's network without a CPE router.

This feature does not apply to self-generated traffic like DHCP requests that do not go through the kernel IP stack and therefore do not generate a kernel session to apply the traffic shaping to.

**To configure DSCP and VLAN CoS for local-in traffic:**

**1.** Configure the traffic shaper with bandwidth settings and the DSCP and VLAN CoS mark:

```
config firewall shaper traffic-shaper
    edit "test-shaper-300kbps"
        set guaranteed-bandwidth 30
        set maximum-bandwidth 300
        set per-policy enable
        set diffserv enable
        set cos-marking enable
        set cos 001
        set diffservcode 000001
    next
end
```

**2.** Configure the shaping policy for local-in traffic:

```
config firewall shaping-policy
    edit 2
        set traffic-type local-in
        set service "ALL"
        set traffic-shaper-reverse "test-shaper-300kbps"
        set class-id 2
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

**3.** Verify that the shaper was successfully applied to the shaping policy:

```
# diagnose firewall iprope list 100018
policy index=2 uuid_idx=926 action=accept
flag (0):
schedule(always)
shapers: reply=test-shaper-300kbps(2/3750/37500)
cos_fwd=255  cos_rev=255
group=00100018 av=00000000 au=00000000 split=00000000
host=2 chk_client_info=0x0 app_list=0 ips_view=0
misc=0
zone(1): 0 -> zone(1): 0
source(1): 0.0.0.0-255.255.255.255, uuid_idx=799,
dest(1): 0.0.0.0-255.255.255.255, uuid_idx=799,
service(1):
        [0:0x0:0/(0,65535)->(0,65535)] flags:0 helper:auto
class_id: 2
```

<!-- page 2438 -->
**4.** Test local-in traffic from the PC to the FortiGate. **a.** Check the session list:

```
# diagnose sys session list
session info: proto=17 proto_state=01 duration=9 expire=179 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=test-shaper-300kbps prio=2 guarantee 3750Bps max 37500Bps traffic 7881Bps
drops 651B
per_ip_shaper=
class_id=2 shaping_policy_id=2 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/1
state=local may_dirty rs
statistic(bytes/packets/allow_err): org=337599/4717/1 reply=342414/4708/1 tuples=2
tx speed(Bps/kbps): 34948/279 rx speed(Bps/kbps): 35446/283
orgin->sink: org pre->in, reply out->post dev=7->48/48->7 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 172.16.200.55:58382->172.16.200.2:161(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.2:161->172.16.200.55:58382(0.0.0.0:0)
src_mac=00:0c:29:d6:12:20
misc=0 policy_id=4294967295 pol_uuid_idx=0 auth_info=0 chk_client_info=0 vd=2
serial=0000249b tos=ff/01 app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=00000000
no_ofld_reason:  local
```

**b.** Check the shaper information to verify the DSCP mark and bandwidth limitation:

```
# diagnose firewall shaper traffic-shaper list | grep test- -A 10
name test-shaper-300kbps
maximum-bandwidth 37 KB/sec
guaranteed-bandwidth 3 KB/sec
current-bandwidth 37 KB/sec
priority 2
policy 2
overhead 0
tos 01
packets dropped 10
bytes dropped 725
```

<!-- page 2439 -->
**To configure DSCP and VLAN CoS for local-out traffic:**

**1.** Configure the traffic shaper with bandwidth settings and the DSCP and VLAN CoS mark:

```
config firewall shaper traffic-shaper
    edit "test-shaper-600kbps"
        set guaranteed-bandwidth 60
        set maximum-bandwidth 600
        set per-policy enable
        set diffserv enable
        set cos-marking enable
        set cos 110
        set diffservcode 110000
    next
end
```

**2.** Configure the shaping policy for local-out traffic:

```
config firewall shaping-policy
    edit 5
        set traffic-type local-out
        set service "ALL"
        set traffic-shaper "test-shaper-600kbps"
        set class-id 5
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

**3.** Verify that the shaper was successfully applied to the shaping policy:

```
# diagnose firewall iprope list 100019
policy index=5 uuid_idx=928 action=accept
flag (0):
schedule()
shapers: orig=test-shaper-600kbps(2/7500/75000)
cos_fwd=255  cos_rev=255
group=00100019 av=00000000 au=00000000 split=00000000
host=2 chk_client_info=0x0 app_list=0 ips_view=0
misc=0
zone(1): 0 -> zone(1): 0
source(1): 0.0.0.0-255.255.255.255, uuid_idx=799,
dest(1): 0.0.0.0-255.255.255.255, uuid_idx=799,
service(1):
        [0:0x0:0/(0,65535)->(0,65535)] flags:0 helper:auto
class_id: 5
```

**4.** Test local-in traffic from the FortiGate to the remote PC. **a.** Check the session list:

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=4 expire=3599 timeout=3600 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=test-shaper-600kbps prio=2 guarantee 7500Bps max 75000Bps traffic 73557Bps
drops 70500B
reply-shaper=
per_ip_shaper=
class_id=5 shaping_policy_id=5 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=6/255
state=log local os
statistic(bytes/packets/allow_err): org=85701/60/1 reply=2140/41/1 tuples=2
tx speed(Bps/kbps): 19172/153 rx speed(Bps/kbps): 478/3
orgin->sink: org out->post, reply pre->in dev=48->7/7->48 gwy=0.0.0.0/0.0.0.0
hook=out dir=org act=noop 172.16.200.2:23964->209.52.38.114:5201(0.0.0.0:0)
hook=in dir=reply act=noop 209.52.38.114:5201->172.16.200.2:23964(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
dst_mac=04:d5:90:5d:ed:fe
misc=0 policy_id=0 pol_uuid_idx=0 auth_info=0 chk_client_info=0 vd=2
serial=000152f5 tos=30/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=00000000
no_ofld_reason:  local
```

<!-- page 2440 -->
**b.** Check the shaper information to verify the DSCP mark and bandwidth limitation:

```
#  diagnose firewall shaper traffic-shaper list | grep test- -A 10
name test-shaper-600kbps
maximum-bandwidth 75 KB/sec
guaranteed-bandwidth 7 KB/sec
current-bandwidth 65 KB/sec
priority 2
policy 5
overhead 0
tos 30
packets dropped 5086
bytes dropped 1148949
```

## Examples

This section includes the following traffic shaping configuration examples:

- Interface-based traffic shaping profile on page 2440

- Interface-based traffic shaping with NP acceleration on page 2450

- QoS assignment and rate limiting for FortiSwitch quarantined VLANs on page 2452

- Ingress traffic shaping profile on page 2453

### Interface-based traffic shaping profile

A traffic shaping policy can be used for interface-based traffic shaping by organizing traffic into 30 class IDs. The shaping profile defines the percentage of the interface bandwidth that is allocated to each class. Each traffic class ID is shaped to the assigned speed according to the outgoing bandwidth limit configured to the interface.

<!-- page 2441 -->

### Traffic classification

A shaping policy classifies traffic and organizes it into different class IDs, based on matching criteria. For traffic matching a criteria, you can choose to put it into 30 different shaping classes, identified by class ID 2 - 31.

- When NPU offloading is enabled on FortiGates with NP6, NP6Lite (SoC3), or NP6XLite (SoC4) processors, the class ID limit for egress traffic is 2 - 15.

- When NPU offloading is enabled on FortiGates with NP7 or NP7Lite (SoC5) processors, the class ID limit for egress traffic is 2–11.

- When NPU offloading is disabled, the class ID limit for egress traffic is 2–31. Setting the egress traffic class ID outside of these limits can result in unexpected behavior.

You must select an outgoing interface for the traffic. The shaping policy is only applied when the traffic goes to one of the selected outgoing interfaces.

| **Criterion** | **Description** |
|---|---|
| **Source** | • Address: match the source address of the traffic to the selected address or address group. • User: use the user credentials of the traffic to match the selected user or user group. At least one address, address group, or internet service must also be selected. • Internet service: match the traffic to the selected internet service. Internet services cannot be used if addresses or address or groups are used. |
| **Destination** | • Address: match the destination address of the traffic to the selected address or address group. • Internet service: match the traffic to the selected internet service. Internet services cannot be used if addresses or address or groups are used. |
| **Schedule** | Match the current date and time to the selected schedule. You can select a one-time schedule, recurring schedule, or schedule group. This setting is optional. |
| **Service** | Match the service of the traffic to the selected service or service group. |
| **Application** | Match the application of the traffic to the selected application, application category, or application group. Application control must be enabled in the related firewall policy to know the application of the traffic. See Application control on page 2755 for more information. |
| **URL category** | Match the URL of the traffic to the selected URL category. Web filter must be enabled in the related firewall policy to know the URL of the traffic. See Web filter on page 2612 for more information. |

<!-- page 2442 -->

When multiple items are selected in one criterion, it is considered a match when traffic matches any one of them.

### Traffic prioritization

Shaping profiles define how different shaping classes of traffic are prioritized. For each class, you can define three prioritization strategies: guaranteed bandwidth, maximum bandwidth, and priority.

For each shaping profile, a default shaping class must be defined. Traffic is prioritized based on the default shaping group in the following two circumstances:

- All traffic to the outgoing interface that does not match to any shaping policy

- Traffic with a shaping group that is not defined in a shaping profile

| **Prioritization strategy** | **Description** |
|---|---|
| **Guaranteed bandwidth** | The percentage of the link speed that is reserved for the shaping group. The total guaranteed bandwidth for all shaping groups cannot exceed 100%. |
| **Maximum bandwidth** | The maximum percentage of the link speed that the shaping group can use. |
| **Priority** | The shaping class priority: top, critical, high, medium, or low. When groups are competing for bandwidth on the interface, the group with the higher priority wins. |

### Applying a shaping profile to an interface

Traffic shaping is accomplished by configuring the outgoing bandwidth and outgoing shaping profile on an interface. The shaping profile uses the outgoing bandwidth of the interface as the maximum link speed, and it only works when the outgoing bandwidth is configured.

This example shows how to apply interface-based traffic shaping to web and file accessing traffic according to a schedule:

- The link speed of the wan1 interface is 10 Mb/s.

- File access can use up to 2 Mb/s from 8:00 AM to 6:00 PM.

- Web access can use 8 Mb/s from 8:00 AM to 6:00 PM.

**Putting the traffic into shaping classes**

**To create a recurring schedule in the GUI:**

**1.** Go to *Policy & Objects > Schedules* and navigate to the *Recurring Schedule* tab. **2.** Click *Create New*.

<!-- page 2443 -->

**3.** Configure a recurring schedule called *Day_Hours* for everyday from 8:00 AM to 6:00 PM. **4.** Click *OK*.

**To create a traffic shaping policy and class ID for the web accessing traffic in the GUI:**

**1.** Go to *Policy & Objects > Traffic Shaping*, select the *Traffic Shaping Policy* tab, and click *Create New*. **2.** Enter a name for the policy, such as *web_access_day_hours*. **3.** Set *Outgoing interface* to *wan1*. **4.** Enable *Schedule* and select the schedule you just created. **5.** Set *Service* to web accessing services, such as *HTTP* and *HTTPS*. **6.** Enable *Assign shaping class ID*. **7.** Click the *Traffic shaping class ID* drop down then click *Create*. **8.** Enter an integer value for the *ID* (*3*) and a description for the *Name*, such as *Web Access*. **9.** Click *OK*. **10.** Select the class ID you just created for *Traffic shaping class ID*.

**11.** Configure the remaining settings as required. **12.** Click *OK*.

<!-- page 2444 -->

**To create a traffic shaping policy and class ID for the file accessing traffic in the GUI:**

**1.** Go to *Policy & Objects > Traffic Shaping*, select the *Traffic Shaping Policy* tab, and click *Create New*. **2.** Enter a name for the policy, such as *file_access_day_hours*. **3.** Set *Outgoing interface* to *wan1*. **4.** Enable *Schedule* and select the schedule you just created. **5.** Set *Service* to file accessing services, such as *ASF3*, *FTP* and *SMB*. **6.** Enable *Assign shaping class ID*. **7.** Click the *Traffic shaping class ID* drop down then click *Create*. **8.** Enter an integer value for the *ID* (*4*) and a description for the *Name*, such as *File Access*. **9.** Click *OK*. **10.** Select the class ID you just created for *Traffic shaping class ID*.

**11.** Configure the remaining settings as required. **12.** Click *OK*.

<!-- page 2445 -->

**To put the traffic into shaping classes in the CLI:**

**1.** Create a recurring schedule:

```
config firewall schedule recurring
    edit "Day_Hours"
        set start 08:00
        set end 18:00
        set day sunday monday tuesday wednesday thursday friday saturday
    next
end
```

**2.** Create the traffic class IDs:

```
config firewall traffic-class
    edit 3
        set class-name "Web Access"
    next
    edit 4
        set class-name "File Access"
    next
end
```

**3.** Create the web and file accessing traffic shaping policies:

```
config firewall shaping-policy
    edit 2
        set name "web_access_day_hours"
        set comment "Limit web accessing traffic to 8Mb/s in day time"
        set service "HTTP" "HTTPS"
        set schedule "Day_Hours"
        set dstintf "wan1"
        set class-id 3
        set srcaddr "all"
        set dstaddr "all"
    next
    edit 3
        set name "file_access_day_hours"
        set comment "Limit file accessing traffic to 2Mb/s during the day"
        set service "AFS3" "FTP" "FTP_GET" "FTP_PUT" "NFS" "SAMBA" "SMB" "TFTP"
        set schedule "Day_Hours"
        set dstintf "wan1"
        set class-id 4
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

**Allocating bandwidth to the shaping classes**

A traffic shaping profile defines the guaranteed and maximum bandwidths each class receives. In this example, file access can use up to 2 Mb/s and web access can use 8 Mb/s from 8:00 AM to 6:00 PM.

<!-- page 2446 -->

**To create a traffic shaping profile using the GUI:**

**1.** Go to *Policy & Objects > Traffic Shaping*, select the *Traffic Shaping Profile* tab, and click *Create New*. **2.** Enter a name for the profile, such as *Day_Hours_Profile*. **3.** Configure a default traffic shaping class: This class has a high priority, meaning that when the other classes have reached their guaranteed bandwidths, this default class will use the rest of the available bandwidth. **a.** In the *Traffic Shaping Classes* table click *Create New*. **b.** Click the *Traffic shaping class ID* drop down then click *Create*. **c.** Enter a name for the class, such as *Default Access*. **d.** Click *OK*. **e.** Select the class ID you just created for *Traffic shaping class ID*. **f.** Configure the following settings, then click *OK*:

| **Guaranteed bandwidth** | 30 |
|---|---|
| **Maximum bandwidth** | 100 |
| **Priority** | High |

**4.** Configure a web accessing traffic shaping class: When other types of traffic are competing for bandwidth, this class is guaranteed to 6 Mb/s, or 60% of the bandwidth. **a.** In the *Traffic Shaping Classes* table click *Create New*. **b.** Configure the following settings, then click *OK*:

| **Traffic shaping class ID** | Web Access |
|---|---|
| **Guaranteed bandwidth** | 60 |
| **Maximum bandwidth** | 80 |
| **Priority** | Medium |

<!-- page 2447 -->

**5.** Configure a file accessing traffic shaping class: When other types of traffic are competing for bandwidth, this group is guaranteed to 1 Mb/s, or 10% of the bandwidth. **a.** In the *Traffic Shaping Classes* table click *Create New*. **b.** Configure the following settings, then click *OK*:

| **Traffic shaping class ID** | File Access |
|---|---|
| **Guaranteed bandwidth** | 10 |
| **Maximum bandwidth** | 20 |
| **Priority** | Medium |

<!-- page 2448 -->

**6.** Click *OK*.

**To create a traffic shaping profile using the CLI:**

```
config firewall shaping-profile
    edit "Day_Hours_Profile"
        set default-class-id 2
        config shaping-entries
            edit 1
                set class-id 2
                set guaranteed-bandwidth-percentage 30
                set maximum-bandwidth-percentage 100
            next
            edit 2
                set class-id 3
                set priority medium
                set guaranteed-bandwidth-percentage 60
                set maximum-bandwidth-percentage 80
            next
            edit 3
                set class-id 4
                set priority medium
                set guaranteed-bandwidth-percentage 10
                set maximum-bandwidth-percentage 20
            next
        end
    next
end
```

<!-- page 2449 -->
**Defining the available bandwidth on an interface**

In this example, the link speed of the wan1 interface is 10 Mb/s.

**To set the bandwidth of the wan1 interface in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Edit the wan1 interface. **3.** Under Traffic Shaping, enable *Outbound shaping profile* and select the profile that you just created, *Day_* *Hours_Profile*. **4.** Enable *Outbound Bandwidth* and set it to *10000* Kbps.

**5.** Click *OK*.

**To set the bandwidth of the wan1 interface in the CLI:**

```
config system interface
    edit "wan1"
        set egress-shaping-profile "Day_Hours_Profile"
        set outbandwidth 10000
    next
end
```

<!-- page 2450 -->
**Diagnose commands**

**To check that the specific traffic is put into the correct shaping group or class ID:**

```
# diagnose firewall iprope list 100015
```

**To check the speed limit for each class ID on an interface:**

```
# diagnose netlink interface list wan1
```

### Interface-based traffic shaping with NP acceleration

Interface-based traffic shaping with NP acceleration is supported on some devices.

An administrator configures the WAN interface's maximum outbound bandwidth and, based on that, creates a traffic shaping profile with a percentage based shaper. This allows for proper QoS and traffic shaping. The supported interface types depend on the NP processor:

- On NP6, NP6XLite, and NP6Lite platforms, the egress shaping profile can be applied to physical and LAG interfaces. VLAN interfaces are not supported.

- On NP7 and NP7Lite (SoC5) platforms, the egress shaping profile can be applied to physical interfaces, LAG interfaces, and VLAN interfaces (over physical or LAG). Traffic shaping profiles applied to interfaces or IPsec VPN tunnels is also called Multiclass shaping (MCS). For details on NP7 and NP7Lite (SoC5) limitations, see NP7 and NP7Lite (SOC5) traffic shaping limitations.

This feature is supported on FortiGate 600E, 500E, 400E, and 300E, and on FortiGate models with NP7 or NP7Lite (SoC5) processors.

**To configure interface-based traffic shaping:**

**1.** Enable NPU offloading when doing interface-based traffic shaping according to the egress-shaping-profile:

```
config system npu
    set intf-shaping-offload enable
end
```

**2.** Configure shaping profiles:

```
config firewall shaping-profile
    edit "sdwan"
        set default-class-id 4
        config shaping-entries
            edit 1
                set class-id 4
                set guaranteed-bandwidth-percentage 3
                set maximum-bandwidth-percentage 5
            next
            edit 2
                set class-id 3
                set priority medium
                set guaranteed-bandwidth-percentage 50
                set maximum-bandwidth-percentage 100
            next
            edit 3
                set class-id 2
                set priority low
                set guaranteed-bandwidth-percentage 1
                set maximum-bandwidth-percentage 5
            next
        end
    next
end
```

<!-- page 2451 -->
The class number is limited to 16. **3.** Configure a traffic shaper and shaping policy:

```
config firewall shaper traffic-shaper
    edit "Transactional"
        set priority medium
    next
end
config firewall shaping-policy
    edit 1
        set service "ALL"
        set dstintf "any"
        set traffic-shaper "Transactional"
        set class-id 3
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

**4.** Apply the egress shaping profile on the interface:

```
config system interface
    edit "port2"
        set vdom "root"
        set ip 10.1.100.23 255.255.255.0
        set allowaccess ping
        set type physical
        set outbandwidth 500
        set egress-shaping-profile "sdwan"
        set snmp-index 4
    next
end
```

**5.** Configure a firewall policy:

<!-- page 2452 -->

```
config firewall policy
    edit 3
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
    next
end
```

### Traffic shaping statistics limitations

When NPU offloading is enabled for interface-based traffic shaping, the NP processors do not update all traffic shaping statistics. The behavior differs by processor:

- On NP6, NP6XLite, and NP6Lite processors, traffic shaping statistics are not updated at all. Traffic shaping logs and the output of diagnose commands (for example, `diagnose firewall shaper`) show traffic shaping counters as 0, including information about packets dropped by traffic shaping. The shaping function still operates.

- On NP7 and NP7Lite (SoC5) processors, `diagnose netlink interface list <interface>` shows updated `current-bandwidth` and `forwarded_bytes` counters for physical, VLAN, and LAG interfaces. However, for IPsec tunnel interfaces and the IPsec underlay interface, the statistics are not updated. The NP7 shapes this traffic by class, but cannot calculate per-class statistics for IPsec tunnel interfaces or the underlay interface carrying IPsec traffic. The shaping function still operates; only the statistics are not reflected.

If accurate statistics are required, you can disable NPU offloading on the shaping profile, which performs shaping in kernel software and updates the statistics:

```
config firewall shaping-profile
    edit "sdwan"
        set npu-offloading disable
    next
end
```

Note that disabling NPU offloading causes the affected sessions to be processed in software rather than being offloaded to the NPU.

For guidance on shaping IPsec overlay tunnels and their underlay, see Interface-based traffic shaping on SD-WAN overlays on page 1784.

### QoS assignment and rate limiting for FortiSwitch quarantined VLANs

When devices are quarantined, they are isolated from the rest of the network. However, they can still impact the network if not controlled beyond isolation. A quarantined host, which offers heavy traffic, could congest the network and create a DOS-style reduction in service to authorized hosts.

<!-- page 2453 -->

Within the quarantined VLAN, two restrictions are available within the network:

- Traffic policing (also known as rate limiting)

- QoS (Quality of Service) assignment (also known as priority assignment)

Each quarantined host's traffic can be subject to rate limiting and priority adjustment. This reduces the impact that any quarantined host can have on authorized traffic on the network.

**To configure QoS assignment and rate limiting for quarantined VLANs:**

**1.** Configure a traffic policy, or use the default "quarantine" policy:

```
config switch-controller traffic-policy
    edit "quarantine"
        set description "Rate control for quarantined traffic"
        set guaranteed-bandwidth 163840
        set guaranteed-burst 8192
        set maximum-burst 163840
        set cos-queue 0
    next
end
```

**2.** Configure an interface:

```
config system interface
    edit "qtn.aggr1"
        set vdom "root"
        set ip 10.254.254.254 255.255.255.0
        set description "Quarantine VLAN"
        set security-mode captive-portal
        set replacemsg-override-group "auth-intf-qtn.aggr1"
        set device-identification enable
        set snmp-index 30
        set switch-controller-access-vlan enable
        set switch-controller-traffic-policy "quarantine"
        set color 6
        set interface "aggr1"
        set vlanid 4093
    next
end
```

By default, `switch-controller-traffic-policy` is empty. You need to apply the necessary traffic policy (not only limited to "quarantine").

### Ingress traffic shaping profile

A traffic shaping profile can be applied to an interface for traffic in the ingress direction. Similar to an egress traffic shaping profile, the guaranteed bandwidth and priority of the profile will be respected when an interface receives inbound traffic. When congestion occurs, any remaining bandwidth will be allotted to classes based on priority.

<!-- page 2454 -->

Ingress traffic shaping profile does not apply to ingress traffic for an IPsec VPN tunnel. The following settings can be configurable, but are not supported:

- set inbandwidth + ingress-shaping-profile to an IPsec tunnel interface

- set inbandwidth + ingress-shaping-profile to the underlay interface for an IPsec tunnel

### Example

In this example, the port2 interface has a total inbound bandwidth of 100 Mbps. Traffic from certain clients to certain servers are assigned different classes.

IPv6 traffic from any client PCs to server PCs is assigned class 5.

For each class, the priority, guaranteed bandwidth, and maximum bandwidth are as follows:

| **Class** | **Priority** | **Guaranteed bandwidth** | **Maximum bandwidth** |
|---|---|---|---|
| 2 | Low | 10% | 60% |
| 3 | High | 20% | 100% |
| 4 | High | 30% | 100% |
| 5 | Medium | 10% | 50% |

Bandwidth will first be allotted to each class according to its guaranteed bandwidth. Then remaining available bandwidth will be allotted to class 3 and 4 first based on their priority. The allocation will be proportional to their guaranteed bandwidth ratio.

**To configure ingress traffic shaping:**

**1.** Configure the client and server addresses:

```
config firewall address
    edit "pc1"
        set subnet 10.1.100.11 255.255.255.255
    next
    edit "pc2"
        set subnet 10.1.100.22 255.255.255.255
    next
    edit "pc4"
        set subnet 172.16.200.44 255.255.255.255
    next
    edit "pc5"
        set subnet 172.16.200.55 255.255.255.255
    next
end
```

<!-- page 2455 -->
**2.** Configure the class IDs:

```
config firewall traffic-class
    edit 2
        set class-name "class2"
    next
    edit 3
        set class-name "class3"
    next
    edit 4
        set class-name "class4"
    next
    edit 4
        set class-name "class5"
    next
end
```

**3.** Configure traffic shaping policies to assign classes to each group of traffic. **a.** Configure a policy to assign traffic from PC1 to PC4 in class 2:

```
config firewall shaping-policy
    edit 1
        set name "shaping policy 1"
        set service "ALL"
        set dstintf "wan1"
        set class-id 2
        set srcaddr "pc1"
        set dstaddr "pc4"
    next
end
```

**b.** Configure a policy to assign traffic from PC2 to PC4 in class 3:

```
config firewall shaping-policy
    edit 2
        set name "shaping policy 2"
        set service "ALL"
        set dstintf "wan1"
        set class-id 3
        set srcaddr "pc2"
        set dstaddr "pc4"
    next
end
```

**c.** Configure a policy to assign traffic from PC2 to PC5 in class 4:

<!-- page 2456 -->

```
config firewall shaping-policy
    edit 3
        set name "shaping policy 3"
        set service "ALL"
        set dstintf "wan1"
        set class-id 4
        set srcaddr "pc2"
        set dstaddr "pc5"
    next
end
```

**d.** Configure a policy to assign all IPv6 traffic to class 5:

```
config firewall shaping-policy
    edit 4
        set name "shaping policy 4"
        set ip-version 6
        set service "ALL"
        set dstintf "wan1"
        set class-id 5
        set srcaddr6 "all"
        set dstaddr6 "all"
    next
end
```

**4.** Configure a shaping profile to set the priority, and the guaranteed and maximum bandwidth percentages for each class:

```
config firewall shaping-profile
    edit "ingShapeProfile"
        set default-class-id 2
        config shaping-entries
            edit 2
                set class-id 2
                set priority low
                set guaranteed-bandwidth-percentage 10
                set maximum-bandwidth-percentage 60
            next
            edit 3
                set class-id 3
                set guaranteed-bandwidth-percentage 20
                set maximum-bandwidth-percentage 100
            next
            edit 4
                set class-id 4
                set guaranteed-bandwidth-percentage 30
                set maximum-bandwidth-percentage 100
            next
            edit 5
                set class-id 5
                set priority medium
                set guaranteed-bandwidth-percentage 10
                set maximum-bandwidth-percentage 50
            next
        end
    next
end
```

<!-- page 2457 -->
**5.** Configure the inbandwidth and apply the ingress shaping profile on port2:

```
config system interface
    edit "port2"
        set ip 10.1.100.1 255.255.255.0
        set inbandwidth 100000
        set ingress-shaping-profile "ingShapeProfile"
        config ipv6
            set ip6-address 2000:10:1:100::1/64
        end
    next
end
```

Inbandwidth must be configured for traffic shaping to take effect. **6.** Configure a firewall policy to allow traffic to go through. Since traffic shaping is for inbound traffic on port2, the policy is defined from port2 to wan1:

```
config firewall policy
    edit 2
        set srcintf "port2"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set auto-asic-offload enable
        set nat enable
    next
end
```

Ingress traffic shaping supports NPU offloading and it is enabled by default. Set `auto-asic-offload` to `disable` to disable it.

**Verifying that the traffic is being shaped**

In each of the following cases, the server PCs (PC4 and PC5) are configured as iPerf servers. The client PCs (PC1 and PC2) are configured as iPerf clients. The client sends traffic to the server from the client to server direction, triggering inbound traffic shaping on the port2 interface. The inbound bandwidth on port2 is 100 Mbps.

<!-- page 2458 -->

**Case 1: single stream, PC1 to PC4**

Traffic is sent from PC1 to PC4. There is no other traffic. Traffic is marked with class ID 2 and allocated the maximum bandwidth 60 Mbps (60%).

```
# diagnose netlink interface list port2
if=port2 family=00 type=1 index=20 mtu=1500 link=0 master=0
ref=25 state=start present fw_flags=3800 flags=up broadcast run multicast
Qdisc=mq hw_addr=70:4c:a5:7d:d4:95 broadcast_addr=ff:ff:ff:ff:ff:ff
ingress traffic control:
        bandwidth=100000(kbps) lock_hit=50 default_class=2 n_active_class=4
        class-id=2
                        allocated-bandwidth=60000(kbps)
                                                               guaranteed-bandwidth=10000(kbps)
                        max-bandwidth=60000(kbps)
                                                       current-bandwidth=60002(kbps)
                        priority=low
                                        forwarded_bytes=58157K
                        dropped_packets=94K
                                                dropped_bytes=125385K
        class-id=5
                        allocated-bandwidth=1000(kbps)
                                                       guaranteed-bandwidth=10000(kbps)
                        max-bandwidth=50000(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=medium
                                                forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=3
                        allocated-bandwidth=15000(kbps)
                                                               guaranteed-bandwidth=20000(kbps)
                        max-bandwidth=100000(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=high
                                        forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=4
                        allocated-bandwidth=24000(kbps)
                                                               guaranteed-bandwidth=30000(kbps)
                        max-bandwidth=100000(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=high
                                        forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
stat: rxp=173465879 txp=2430534 rxb=194665548609 txb=2767375732 rxe=0 txe=0 rxd=0 txd=0 mc=0
collision=0 @ time=1628814469
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0
te: txa=0 txc=0 txfi=0 txh=0 txw=0
misc rxc=0 txc=0
input_type=0 state=3 arp_entry=0 refcnt=25
```

The `diagnose netlink interface list <interface>` command might not show the status of the ingress multi-class shaper on NP7 models due to hardware limitations.

**Case 2: dual stream, PC1 to PC4, PC2 to PC4**

Traffic is sent from both PC1 and PC2 to PC4. PC1 to PC4 traffic is marked with class ID 2 and low priority, and PC2 to PC4 traffic is marked with class ID 3 and high priority. Both class 2 and 3 will be allocated their guaranteed bandwidth first, using up 10% and 20% respectively. The remaining available bandwidth is used by class 3 since it has a higher priority. Class 2 uses around 10 Mbps, and class 3 uses around 90 Mbps.

```
# diagnose netlink interface list port2
if=port2 family=00 type=1 index=20 mtu=1500 link=0 master=0
ref=36 state=start present fw_flags=3800 flags=up broadcast run multicast
Qdisc=mq hw_addr=70:4c:a5:7d:d4:95 broadcast_addr=ff:ff:ff:ff:ff:ff
ingress traffic control:
        bandwidth=100000(kbps) lock_hit=181 default_class=2 n_active_class=4
        class-id=2
                        allocated-bandwidth=10000(kbps)
                                                               guaranteed-bandwidth=10000(kbps)
                        max-bandwidth=60000(kbps)
                                                       current-bandwidth=10001(kbps)
                        priority=low
                                        forwarded_bytes=1799482K
                        dropped_packets=5998K
                                                dropped_bytes=7965553K
        class-id=5
                        allocated-bandwidth=1000(kbps)
                                                       guaranteed-bandwidth=10000(kbps)
                        max-bandwidth=50000(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=medium
                                                forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=3
                        allocated-bandwidth=88000(kbps)
                                                               guaranteed-bandwidth=20000(kbps)
                        max-bandwidth=100000(kbps)
                                                       current-bandwidth=88000(kbps)
                        priority=high
                                        forwarded_bytes=345039K
                        dropped_packets=324K
                                                dropped_bytes=430862K
        class-id=4
                        allocated-bandwidth=1000(kbps)
                                                       guaranteed-bandwidth=30000(kbps)
                        max-bandwidth=100000(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=high
                                        forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
stat: rxp=181269891 txp=2433428 rxb=205136511596 txb=2771214402 rxe=0 txe=0 rxd=0 txd=0 mc=0
collision=0 @ time=1628815849
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0
te: txa=0 txc=0 txfi=0 txh=0 txw=0
misc rxc=0 txc=0
input_type=0 state=3 arp_entry=0 refcnt=36
```

<!-- page 2459 -->
**Case 3: multiple streams**

Multiple streams of traffic are sent at the same time:

- PC1 to PC4 traffic is assigned class 2 with low priority, and a guaranteed bandwidth of 10 Mbps.

- PC2 to PC4 traffic is assigned class 3 with high priority, and a guaranteed bandwidth of 20 Mbps.

- PC2 to PC5 traffic is assigned class 4 with high priority, and a guaranteed bandwidth of 30 Mbps.

All classes will be allocated their guaranteed bandwidth first, using up 10 Mbps, 20 Mbps, and 30 Mbps respectively. The remaining available bandwidth (40 Mbps) is shared by class 3 and class 4 based on their guaranteed bandwidth ratio of 20:30.

- Class 3’s share of the remaining 40 Mbps traffic = 40 × 20/(20 + 30) =16 Mpbs

- Class 4’s share of the remaining 40 Mbps traffic = 40 × 30/(20 + 30) =24 Mpbs

Each class is allocated roughly the following bandwidth:

- Class 2: 10 Mbps

- Class 3: 20 Mbps + 16 Mbps = 36 Mbps

- Class 4: 30 Mbps + 24 Mbps = 54 Mbps

```
# diagnose netlink interface list port2
if=port2 family=00 type=1 index=20 mtu=1500 link=0 master=0
ref=27 state=start present fw_flags=3800 flags=up broadcast run multicast
Qdisc=mq hw_addr=70:4c:a5:7d:d4:95 broadcast_addr=ff:ff:ff:ff:ff:ff
ingress traffic control:
        bandwidth=100000(kbps) lock_hit=148731 default_class=2 n_active_class=4
        class-id=2
                        allocated-bandwidth=10000(kbps)
                                                               guaranteed-bandwidth=10000(kbps)
                        max-bandwidth=60000(kbps)
                                                       current-bandwidth=10004(kbps)
                        priority=low
                                        forwarded_bytes=2267956K
                        dropped_packets=10389K
                                                dropped_bytes=13796469K
        class-id=5
                        allocated-bandwidth=1000(kbps)
                                                       guaranteed-bandwidth=10000(kbps)
                        max-bandwidth=50000(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=medium
                                                forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=3
                        allocated-bandwidth=35000(kbps)
                                                               guaranteed-bandwidth=20000(kbps)
                        max-bandwidth=100000(kbps)
                                                       current-bandwidth=35729(kbps)
                        priority=high
                                        forwarded_bytes=2119502K
                        dropped_packets=6020K
                                                dropped_bytes=7994926K
        class-id=4
                        allocated-bandwidth=54000(kbps)
                                                               guaranteed-bandwidth=30000(kbps)
                        max-bandwidth=100000(kbps)
                                                       current-bandwidth=53907(kbps)
                        priority=high
                                        forwarded_bytes=902415K
                        dropped_packets=4141K
                                                dropped_bytes=5499248K
stat: rxp=197827723 txp=2433885 rxb=227356779526 txb=2771602657 rxe=0 txe=0 rxd=0 txd=0 mc=0
collision=0 @ time=1628816440
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0
te: txa=0 txc=0 txfi=0 txh=0 txw=0
misc rxc=0 txc=0
input_type=0 state=3 arp_entry=0 refcnt=27
```

<!-- page 2460 -->
