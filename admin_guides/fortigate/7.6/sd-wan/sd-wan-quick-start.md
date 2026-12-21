---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "SD-WAN"
title: "SD-WAN quick start"
pages: [986, 997]
---

# SD-WAN quick start

<!-- page 986 -->

This section provides an example of how to start using SD-WAN for load balancing and redundancy.

In this example, two ISP internet connections, wan1 (DHCP) and wan2 (static), use SD-WAN to balance traffic between them at 50% each.

<!-- page 987 -->

**1.** Underlay on page 987 **2.** Overlay on page 988 **3.** Routing on page 988 **4.** Security on page 989 **5.** SD-WAN on page 989 **6.** Results on page 992 **7.** Configuring SD-WAN in the CLI on page 994

## Underlay

First, SD-WAN must be enabled and member interfaces must be selected and added to a zone. The selected FortiGate interfaces can be of any type (physical, aggregate, VLAN, IPsec, and others), but must be removed from any other configurations on the FortiGate.

In this step, two interfaces are configured and added to the default SD-WAN zone (virtual-wan-link) as SD-WAN member interfaces. This example uses a mix of static and dynamic IP addresses; your deployment could also use only one or the other.

Once the SD-WAN members are created and added to a zone, the zone can be used in firewall policies, and the whole SD-WAN can be used in static routes.

**To configure SD-WAN members:**

**1.** Configure the wan1 and wan2 interfaces. See Interface settings on page 205 for details. **a.** Set the wan1 interface *Addressing mode* to *DHCP* and *Distance* to *10*.

By default, *Retrieve default gateway from server* (`defaultgw` in the CLI) is enabled for DHCP interfaces. This enables using the default gateway information that is retrieved from the DHCP server to create a default route through the DHCP interface with the default administrative distance. The default administrative distance for DHCP interfaces is *5*, and for static routes it is *10*. It is important to account for this when configuring your SD-WAN for 50/50 load balancing by setting the DHCP interface's distance to *10*.

**b.** Set the wan2 interface *IP/Netmask* to *10.100.20.1 255.255.255.0*. **2.** Go to *Network > SD-WAN*, select the *SD-WAN Zones* tab, and click *Create New > SD-WAN Member*.

<!-- page 988 -->

## Overlay

VPN overlays are utilized when traffic must travel securely between company sites, such as between a datacenter and a remote branch. In this example, the single site is concerned with only internet-destined traffic. Therefore there is no use for any VPN overlays.

See SD-WAN cloud on-ramp on page 1562 for an example of adding an overlay to a single site SD-WAN implementation

## Routing

You must configure a default route for the SD-WAN. The default gateways for each SD-WAN member interface do not need to be defined in the static routes table. FortiGate will decide what route or routes are preferred using Equal Cost Multi-Path (ECMP) based on distance and priority.

**To create a static route for SD-WAN:**

**1.** Go to *Network > Static Routes*. **2.** Click *Create New*. The *New Static Route* page opens. **3.** Set *Destination* to *Subnet*, and leave the IP address and subnet mask as *0.0.0.0/0.0.0.0*. **4.** In the *Interface* field select an SD-WAN zone.

**5.** Ensure that *Status* is *Enabled*. **6.** Click *OK*.

By default, a static route or the default route outgoing through an SD-WAN zone have an administrative distance of *1*.

**To change the default distance in the CLI:**

```
config router static
    edit <static-route-entry>
        set distance <AD>
    next
end
```

<!-- page 989 -->
## Security

SD-WAN zones can be used in policies as source and destination interfaces. Individual SD-WAN members cannot be used in policies.

You must configure a policy that allows traffic from your organization's internal network to the SD-WAN zone. Policies configured with the SD-WAN zone apply to all SD-WAN interface members in that zone.

**To create a firewall policy for SD-WAN:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. The *New Policy* page opens. **3.** Configure the following:

| **Name** | Enter a name for the policy. |
|---|---|
| **Incoming Interface** | *internal* |
| **Outgoing Interface** | *virtual-wan-link* |
| **Source** | *all* |
| **Destination** | *all* |
| **Schedule** | *always* |
| **Service** | *ALL* |
| **Action** | *ACCEPT* |
| **Firewall / Network Options** | Enable *NAT* and set *IP Pool Configuration* to *Use Outgoing Interface* *Address*. |
| **Security Profiles** | Apply profiles as required. |
| **Logging Options** | Enable *Log Allowed Traffic* and select *All Sessions*. This allows you to verify results later. |

**4.** Enable the policy, then click *OK*.

## SD-WAN

This section includes the following topics:

- Members and zones on page 989

- Performance SLAs on page 990

- SD-WAN rules on page 991

### Members and zones

First, SD-WAN must be enabled and member interfaces must be selected and added to a zone. The selected FortiGate interfaces can be of any type (physical, aggregate, VLAN, IPsec, and others), but must be removed

<!-- page 990 -->

from any other configurations on the FortiGate.

In this step, two interfaces are configured and added to the default SD-WAN zone (virtual-wan-link) as SD-WAN member interfaces. This example uses a mix of static and dynamic IP addresses; your deployment could also use only one or the other.

Once the SD-WAN members are created and added to a zone, the zone can be used in firewall policies, and the whole SD-WAN can be used in static routes.

**To configure SD-WAN members:**

**1.** Set the *Interface* to *wan1*. **2.** Leave *SD-WAN Zone* as *virtual-wan-link*. **3.** As wan1 uses DHCP, leave *Gateway* set to *0.0.0.0*. If IPv6 visibility is enabled in the GUI, an IPv6 gateway can also be added for each member. See Feature visibility on page 4017 for details. **4.** Leave *Cost* as *0*. The *Cost* field is used by the Lowest Cost (SLA) strategy. The link with the lowest cost is chosen to pass traffic. The lowest possible *Cost* is *0*.

**5.** Set *Status* to *Enable*, and click *OK*. **6.** Repeat the above steps for wan2, setting *Gateway* to the ISP's gateway: *10.100.20.2*.

### Performance SLAs

Performance SLA link monitoring measures the health of links that are connected to SD-WAN member interfaces by sending probing signals through each link to a server, and then measuring the link quality based on latency, jitter, and packet loss. If a link is broken, the routes on that link are removed and traffic is routed through other links. When the link is working again, the routes are re-enabled. This prevents traffic being sent to a broken link and lost.

<!-- page 991 -->

In this example, the detection server IP address is 208.91.112.53. A performance SLA is created so that, if ping fails per the metrics defined, the routes to that interface are removed and traffic is detoured to the other interface. The ping protocol is used, but other protocols could also be selected as required.

**To configure a performance SLA:**

**1.** Go to *Network > SD-WAN*, select the *Performance SLAs* tab, and click *Create New*. **2.** Enter a name for the SLA and set *Protocol* to *Ping*. **3.** In the *Server* field, enter the detection server IP address (208.91.112.53 in this example). **4.** In the *Participants* field, select *Specify* and add wan1 and wan2.

SLA targets are not required for link monitoring. **5.** Configure the required metrics in *Link Status*. **6.** Ensure that *Update static route* is enabled. This disables static routes for the inactive interface and restores routes on recovery. **7.** Click *OK*.

### SD-WAN rules

SD-WAN rules define specific routing options to route traffic to an SD-WAN member.

If no routing rules are defined, the default *Implicit* rule is used. It can be configured to use one of five different load balancing algorithms. See Implicit rule on page 1071 for more details and examples.

<!-- page 992 -->

This example shows four methods to equally balance traffic between the two WAN connections. Go to *Network* *> SD-WAN*, select the *SD-WAN Rules* tab, and edit the *sd-wan* rule to select the method that is appropriate for your requirements.

- *Source IP* (CLI command: `source-ip-based`): Select this option to balance traffic equally between the SD-WAN members according to a hash algorithm based on the source IP addresses.

- *Session* (`weight-based`): Select this option to balance traffic equally between the SD-WAN members by the session numbers ratio among its members. Use weight 50 for each of the 2 members.

- *Source-Destination IP* (`source-dest-ip-based`): Select this option to balance traffic equally between the SD-WAN members according to a hash algorithm based on the source and destination IP addresses.

- *Volume* (`measured-volume-based`): Select this option to balance traffic equally between the SD-WAN members according to the bandwidth ratio among its members.

## Results

The following GUI pages show the function of the SD-WAN and can be used to confirm that it is setup and running correctly:

- Performance SLA on page 992

- Routing table on page 994

- Firewall policy on page 994

### Performance SLA

Go to *Network > SD-WAN*, select the *Performance SLAs* tab, and select the SLA from the table (*server* in this example) to view the packet loss, latency, and jitter on each SD-WAN member in the health check server.

### Packet loss

Select *Packet Loss* to see the percentage of packets lost for each member.

<!-- page 993 -->

### Latency

Select *Latency* to see the current latency, in milliseconds, for each member.

### Jitter

Select *Jitter* to see the jitter, in milliseconds, for each member.

<!-- page 994 -->

### Routing table

Go to *Dashboard > Network* and expand the *Static & Dynamic* widget to review all static and dynamic routes. For more information about the widget, see Static & Dynamic Routing monitor on page 146.

### Firewall policy

Go to *Policy & Objects > Firewall Policy* to review the SD-WAN policy.

## Configuring SD-WAN in the CLI

This example can be entirely configured using the CLI.

**To configure SD-WAN in the CLI:**

**1.** Configure the wan1 and wan2 interfaces:

```
config system interface
    edit "wan1"
        set alias to_ISP1
        set mode dhcp
        set distance 10
    next
    edit "wan2"
        set alias to_ISP2
        set ip 10.100.20.1 255.255.255.0
    next
end
```

<!-- page 995 -->
**2.** Enable SD-WAN and add the interfaces as members:

```
config system sdwan
    set status enable
    config members
        edit 1
            set interface "wan1"
        next
        edit 2
            set interface "wan2"
            set gateway 10.100.20.2
        next
    end
end
```

If no SD-WAN zone is specified, members are added to the default *virtual-wan-link* zone.

**3.** Create a static route for SD-WAN:

```
config router static
    edit 1
        set sdwan-zone "virtual-wan-link"
    next
end
```

**4.** Select the implicit SD-WAN algorithm:

```
config system sdwan
    set load-balance-mode {source-ip-based | weight-based | source-dest-ip-based | measured-
volume-based}
end
```

**5.** Create a firewall policy for SD-WAN:

```
config firewall policy
    edit <policy_id>
        set name <policy_name>
        set srcintf "internal"
        set dstintf "virtual-wan-link"
        set srcaddr all
        set dstaddr all
        set action accept
        set schedule always
        set service ALL
        set utm-status enable
        set ssl-ssh-profile <profile_name>
        set av-profile <profile_name>
        set webfilter-profile <profile_name>
        set dnsfilter-profile <profile_name>
        set emailfilter-profile <profile_name>
        set ips_sensor <sensor_name>
        set application-list <app_list>
        set voip-profile <profile_name>
        set logtraffic all
        set nat enable
        set status enable
    next
end
```

<!-- page 996 -->
**6.** Configure a performance SLA:

```
config system sdwan
    config health-check
        edit "server"
            set server "208.91.112.53"
            set update-static-route enable
            set members 1 2
        next
    end
end
```

### Results

**To view the routing table:**

```
# get router info routing-table all
Routing table for VRF=0
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default
S*
        0.0.0.0/0 [1/0] via 172.16.20.2, wan1
                  [1/0] via 10.100.20.2, wan2
C
        10.100.20.0/24 is directly connected, wan2
C
        172.16.20.2/24 is directly connected, wan1
C
        192.168.0.0/24 is directly connected, internal
```

**To diagnose the Performance SLA status:**

```
FGT # diagnose sys sdwan health-check
Health Check(server):
Seq(1): state(alive), packet-loss(0.000%) latency(15.247), jitter(5.231) sla_map=0x0
Seq(2): state(alive), packet-loss(0.000%) latency(13.621), jitter(6.905) sla_map=0x0
```

<!-- page 997 -->
