---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "IPsec VPN"
title: "Fabric Overlay Orchestrator"
pages: [3097, 3122]
---

# Fabric Overlay Orchestrator

<!-- page 3097 -->

The Fabric Overlay Orchestrator feature is an easy-to-use GUI wizard that simplifies the process of configuring a self-orchestrated SD-WAN overlay within a single Security Fabric. This feature is self-orchestrated since no additional tool or device, aside from the FortiGates themselves, is required to orchestrate this configuration. An SD-WAN overlay configuration consists of IPsec and BGP configuration settings.

Currently, the Fabric Overlay Orchestrator supports a single hub architecture and builds upon an existing Security Fabric configuration. This feature configures the root FortiGate as the SD-WAN overlay hub and the downstream first-level FortiGates as the spokes.

After configuring the Fabric Overlay, you can complete the SD-WAN deployment by configuring SD-WAN rules.

If you cannot view the *VPN > Fabric Overlay Orchestrator* tree menu, configure the FortiGate as a root or a downstream device in the Security Fabric. See Configuring the root FortiGate and downstream FortiGates on page 4155 for more details.

<!-- page 3098 -->

The Fabric Overlay Orchestrator does not work when VDOM mode is enabled.

This section contains the following topics:

- Prerequisites on page 3098

- Network topology on page 3098

- Using the Fabric Overlay Orchestrator on page 3099

- SPA easy configuration key for FortiSASE on page 3117

- Fabric Overlay Orchestrator Topology dashboard widget for hub FortiGates on page 3119

## Prerequisites

Create a single Fortinet Security Fabric with the following components:

- A root FortiGate and one or more downstream FortiGates all running FortiOS 7.2.4 or later

- A FortiAnalyzer, or cloud logging using FortiAnalyzer Cloud or FortiGate Cloud

- For FortiGate Cloud, all downstream devices must belong to the same FortiCloud account For more information about configuring these components, see Configuring the root FortiGate and downstream FortiGates on page 4155, Configuring FortiAnalyzer on page 4164, and Configuring cloud logging on page 4167 in the Security Fabric chapter.

The Fabric Overlay Orchestrator does not work when VDOM mode is enabled.

## Network topology

The Fabric Overlay Orchestrator supports configuring an overlay for the following example hub and spoke topology using ADVPN and a single hub.

<!-- page 3099 -->

This topology corresponds to the single datacenter (active-passive gateway) design using the IPsec overlay design of one-to-one overlay mapping per underlay. For more details on these topics, see the SD-WAN Architectures for Enterprise guide.

In this topology, the datacenter FortiGate (Security Fabric root FortiGate) is the hub, and the branch FortiGates (Security Fabric downstream FortiGates) are the spokes. Each FortiGate has a distinctly defined LAN subnet and loopback interface (lb1) with an IP address within the 10.20.1.0/24 subnet.

The Fabric Overlay Orchestrator creates loopbacks to act as health check servers that are always up, and they can be accessed by adjacent Fabric devices. When configuring the policy creation option of either automatic or health check on the hub, the Fabric Overlay Orchestrator configures performance SLAs from the hub to the health check servers on 10.20.1.2 and 10.20.1.3 corresponding to the spoke 1 and spoke 2 FortiGates respectively. Likewise, when the Fabric Overlay Orchestrator runs on each spoke, it creates a performance SLA to the hub using its loopback address of 10.20.1.1.

Instead of using loopbacks, any business-critical applications and resources connected to the LAN of each device can be used as health check servers for performance SLAs.

## Using the Fabric Overlay Orchestrator

If you cannot view the *VPN > Fabric Overlay Orchestrator* tree menu, configure the FortiGate as a root or a downstream device in the Security Fabric. See Configuring the root FortiGate and downstream FortiGates on page 4155 for more details.

The Fabric Overlay Orchestrator does not work when VDOM mode is enabled.

<!-- page 3100 -->

The following steps should be used to configure a self-orchestrated SD-WAN overlay within a single Security Fabric. These steps must be followed in order, and assume that the prerequisites and network topology are in place.

**1.** Configure the root FortiGate using the Fabric Overlay Orchestrator. **2.** Configure one or more downstream FortiGates using the Fabric Overlay Orchestrator. **3.** Configure an overlay on the spoke for an additional incoming interface on the hub (if applicable). **4.** Verify the firewall policies on the hub FortiGate. **5.** Verify the Fabric Overlay created by the Fabric Overlay Orchestrator: **a.** Verify the IPsec VPN tunnels on the hub FortiGate. **b.** Verify BGP routing on the hub FortiGate. **c.** Verify the performance SLAs on the hub FortiGate. **d.** Verify the firewall policies on a spoke FortiGate. **e.** Verify the IPsec VPN tunnels on a spoke FortiGate. **f.** Verify BGP routing on a spoke FortiGate. **g.** Verify the performance SLAs on a spoke FortiGate. **h.** Verify the spoke-to-spoke ADVPN communication. **6.** Configure SD-WAN rules on the hub FortiGate. **7.** Configure SD-WAN rules on the spoke FortiGates.

When configuring the root and downstream FortiGates, the Fabric Overlay Orchestrator configures the following settings in the background:

- IPsec overlay configuration (hub and spoke ADVPN tunnels)

- BGP configuration

- Policy routing

- SD-WAN zones

- SD-WAN performance SLAs

The FortiGate’s role in the SD-WAN overlay is automatically determined by its role in the Security Fabric. The Fabric root will be the hub, and any first-level downstream devices from the Fabric root will be spokes.

After using the Fabric Overlay Orchestrator on all FortiGates and verifying the overlay settings, complete the SD-WAN deployment configuration using steps 3 (if applicable), and steps 6 and 7. See SD-WAN rules on page 1056 for more information.

### Creating firewall policies

The Fabric Overlay Orchestrator can create firewall policies to allow all traffic through the SD-WAN overlay, or firewall policies to just allow health check traffic through it instead. When the Fabric Overlay Orchestrator is enabled on the root FortiGate, there are three *Policy creation* options:

- *Automatic*: automatically create policies for the loopback interface and tunnel overlays.

- *Health check*: automatically create a policy for the loopback interface so the SD-WAN health checks are functional.

- *Manual*: no policies are automatically created.

<!-- page 3101 -->

The *Automatic* policy creation option creates wildcard allow policies for the tunnel overlays. For some cases, these policies do not provide the necessary granularity to restrict overlay traffic to specific subnets or hosts.

When the Fabric Overlay Orchestrator is configured on a device, changing the policy creation rule will create new policies based on the rule, but it will not delete existing policies. Deleting existing policies must be performed manually.

### Configuring the root FortiGate using the Fabric Overlay Orchestrator

**To configure the root FortiGate using the Fabric Overlay Orchestrator:**

**1.** Go to *VPN > Fabric Overlay Orchestrator*. **2.** Set the *Status* to *Enabled*. The *Role* is automatically selected based on the FortiGate's role in the Security Fabric. Ensure that *Hub* is selected. The Fabric root must always be the hub. **3.** Set *Policy creation* to *Automatic*.

**4.** Click *Next*. The *Overlay* settings appear. **5.** Select one or more interfaces as the *Incoming interface* or the underlay link over which the VPN overlay will be built (two incoming interfaces are selected in this example). **6.** Enter the *Pre-shared key*.

<!-- page 3102 -->

**7.** Click *Next*. The *Local Network* settings appear. **8.** Configure routing and local subnets to share the following with the VPN network:

| *BGP AS* | Optional setting to configure the BGP AS number. By default, this is set to *65400*. |
|---|---|
| *Loopback address block* | Optional setting to configure the loopback IP address. By default, this is set to *10.20.1.1/255.255.255.0*. |
| *Shared interfaces* | Select the interface of the local network to share with the VPN network. |

**9.** Click *Next*. The *Summary* page appears. **10.** Review the settings, then click *Apply*.

<!-- page 3103 -->

An updated *Summary* page appears with all the settings.

Note the following settings in this example:

<!-- page 3104 -->

| SD-WAN zone | Located in the *Status* section: *fabric_vpn_sdwan*. |
|---|---|
| VPN tunnels | Located in the *Overlay* section in the *Incoming interface* table under the *Phase 1 Interface* column: *fabric_vpn1* and *fabric_vpn2*. |
| BGP | Located in the *Local Network* section. The *BGP AS* is *65400*. The *Shared* *subnets* are *10.20.1.1/32* and *172.16.1.0/30*. |
| Loopback interface | Located in the *Local Network* section: *F_Hub_loop*. |
| Firewall policies | Located in two sections: • *Overlay* section in the *Incoming interface* table under the *Policy* column: *Fabric_overlay_0* and *Fabric_overlay_1* • *Local Network* section in the *Shared subnets* table under the *Policies* column: *fabric_vpn_1_in*, *fabric_vpn_0_out*, and *fabric_vpn_0_in* |

### Configuring a downstream FortiGate using the Fabric Overlay Orchestrator

**To configure a downstream FortiGate using the Fabric Overlay Orchestrator:**

**1.** Go to *VPN > Fabric Overlay Orchestrator*. **2.** Set the *Status* to *Enabled*. The *Role* is automatically selected based on the FortiGate's role in the Security Fabric. Ensure that *Spoke* is selected. Only downstream first-level FortiGates can be spokes.

**3.** Click *Next*. The *Local Network* settings appear. **4.** Configure the routing and local subnets to share with the VPN network in the following fields:

| *Shared interfaces* | Select the interface of the local network to share with the VPN network. |
|---|---|

<!-- page 3105 -->

**5.** Click *Next*. As the downstream FortiGate updates, a *Configuring spoke Fabric VPN from root FortiGate* message appears The *Summary* page appears once the update is complete.

**6.** Review the settings, then click *Apply*. An updated *Summary* page appears with all the settings.

<!-- page 3106 -->

Note the following settings in this example:

| SD-WAN zone | Located in the *Status* section: *fabric_vpn_sdwan*. |
|---|---|
| VPN tunnels | Located in the *Overlay* section in the *Incoming interface* table under the *Phase 1 Interface* column: *fabric_vpn1*. |
| BGP | Located in the *Local Network* section. The *BGP AS* is *65400*. The *Shared* *subnets* are *10.1.1.0/24* and *10.20.1.2/32*. |
| Loopback interface | Located in the *Local Network* section: *F_Hub_loop*. |
| Firewall policies | Located in the *Local Network* section in the *Shared subnets* table under the *Policies* column: *fabric_vpn_0_out*, *fabric_vpn_0_in*, and *fabric_vpn_1_* *in*. |

The loopback IP addresses for the branches are generated based on the index number of the trusted device in the root FortiGate's Security Fabric (HUB) configuration.

```
config system csf
    set status enable
    set group-name "fabric"
    config trusted-list
        edit "FGVM02TM22000001"
            set serial "FGVM02TM22000001"
            set index 1
        next
        edit "FGVM02TM22000002"
            set serial "FGVM02TM22000002"
            set index 2
        next
    end
end
```

<!-- page 3107 -->
For example, if Branch1 (index 1) is the first FortiGate and Branch2 (index 2) is the second FortiGate authorized on the root FortiGate, the loopback addresses are generated as follows:

- Branch1 loopback IP: 10.20.1.2

- Branch2 loopback IP: 10.20.1.3

### Configuring an overlay on the spoke for an additional incoming interface on the hub

A hub typically includes two incoming interfaces, but additional interfaces can be configured if needed. On downstream devices, the following warning is displayed on the *Fabric Overlay Orchestrator* page that *The hub* *has multiple overlays configured but only one of the overlays on this device have been configured. Please* *manually select which interface to use for the other overlays.*

**To configure an additional incoming interface on a spoke:**

**1.** Go to *VPN > Fabric Overlay Orchestrator*. **2.** Click *Configure Overlays* in the warning box. **3.** Navigate to the *Overlay* section, click the *+* in the *Incoming interface* field, and select *WAN2 (port2)* to add it to the overlay.

<!-- page 3108 -->

**4.** Click *Next*, then complete the remaining steps in the GUI wizard. On the *Summary* page, the additional interface *WAN2 (port2)* appears in the *Incoming interfaces* table.

<!-- page 3109 -->

### Verifying the firewall policies on the hub FortiGate

Different policies are created on the hub FortiGate based on the *Policy creation* setting in the Fabric Overlay Orchestrator configuration (*Automatic*, *Health check*, or *Manual*).

### Automatic

Go to *Policy & Objects > Firewall Policy* to verify that wildcard firewall policies have been configured on the hub FortiGate. This Fabric Overlay Orchestrator configuration example uses automatic policy creation, and the following firewall policies are configured:

The *Automatic* policy creation option creates wildcard allow policies for the tunnel overlays. For some cases, these policies do not provide the necessary granularity to restrict overlay traffic to specific subnets or hosts.

### Health check

Go to *Policy & Objects > Firewall Policy* to verify that a single firewall policy allowing health check traffic to the hub’s loopback has been configured on the hub FortiGate. For example:

### Manual

Go to *Policy & Objects > Firewall Policy* to verify that no firewall policies have been created by the Fabric Overlay Orchestrator. If desired, firewall policies must be manually configured on the hub FortiGate to allow traffic to the loopback interface for health checks and the overlays.

<!-- page 3110 -->

### Verifying the Fabric Overlay created by the Fabric Overlay Orchestrator

**To verify the IPsec VPN tunnels on the hub:**

**1.** Go to *Dashboard > Network* and click the *IPsec* widget to expand it. **2.** Verify that there are two tunnels established for each phase 1 interface.

The naming convention <tunnel_name>_<number> indicates the relative order in which the tunnels were established:

| *fabric_vpn_1_0* | VPN tunnel listening on the hub’s WAN1 incoming interface; established with spoke 1 using its WAN1 interface |
|---|---|
| *fabric_vpn_1_1* | VPN tunnel listening on the hub’s WAN1 incoming interface; established with spoke 2 using its WAN1 interface |
| *fabric_vpn_2_0* | VPN tunnel listening on the hub’s WAN2 incoming interface; established with spoke 1 using its WAN2 interface |
| *fabric_vpn_2_1* | VPN tunnel listening on the hub’s WAN2 incoming interface; established with spoke 2 using its WAN2 interface |

**Verify the BGP routing on the hub:**

**1.** In the CLI, check the BGP peering status:

```
  HUB # get router info bgp summary
  VRF 0 BGP router identifier 10.20.1.1, local AS number 65400
  BGP table version is 11
  1 BGP AS-PATH entries
  0 BGP community entries
  Next peer check timer due in 43 seconds
  Neighbor
            V
                      AS MsgRcvd MsgSent
                                           TblVer
                                                   InQ OutQ Up/Down
                                                                     State/PfxRcd
  10.10.10.1 4
                   65400
                              23
                                      27
                                               11
                                                     0
                                                          0 00:09:28
                                                                            2
  10.10.10.2 4
                   65400
                              16
                                      16
                                               11
                                                     0
                                                          0 00:06:36
                                                                            2
  10.10.11.1 4
                   65400
                              14
                                      20
                                               11
                                                     0
                                                          0 00:09:22
                                                                            2
  10.10.11.2 4
                   65400
                               7
                                      11
                                               11
                                                     0
                                                          0 00:03:22
                                                                            2
Total number of neighbors 4
```

<!-- page 3111 -->
**2.** Check the BGP advertised routes:

```
HUB # get router info bgp neighbors 10.10.10.1 advertised-routes
VRF 0 BGP table version is 11, local router ID is 10.20.1.1
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
*>i10.1.1.0/24
                    10.10.11.1
                                                 100
                                                          0
                                                                   0 i <-/2>
*>i10.1.2.0/24
                    10.10.11.2
                                                 100
                                                          0
                                                                   0 i <-/2>
*>i10.1.2.0/24
                    10.10.10.2
                                                 100
                                                          0
                                                                   0 i <-/1>
*>i10.10.10.0/24
                    10.10.10.253
                                                 100
                                                      32768
                                                                   0 i <-/1>
*>i10.10.11.0/24
                    10.10.10.253
                                                 100
                                                      32768
                                                                   0 i <-/1>
*>i10.20.1.1/32
                    10.10.10.253
                                                 100
                                                      32768
                                                                   0 i <-/1>
*>i10.20.1.2/32
                    10.10.11.1
                                                 100
                                                          0
                                                                   0 i <-/2>
*>i10.20.1.3/32
                    10.10.11.2
                                                 100
                                                          0
                                                                   0 i <-/2>
*>i10.20.1.3/32
                    10.10.10.2
                                                 100
                                                          0
                                                                   0 i <-/1>
*>i172.16.1.0/30
                    10.10.10.253
                                                 100
                                                      32768
                                                                   0 i <-/1>
Total number of prefixes 10
```

**3.** In the GUI, go to *Dashboard > Network* and click the *Routing* widget to expand it. **4.** In the dropdown, select *BGP Neighbors*.

**To verify the performance SLAs on the hub:**

**1.** Go to *Network > SD-WAN* and select the *Performance SLAs* tab. **2.** Verify that the performance SLAs are automatically created for each spoke. The performance SLA naming uses the serial number of the spoke FortiGate. There are two new entries.

<!-- page 3112 -->

**To verify the firewall policies on a spoke FortiGate:**

Different policies are created on the spoke FortiGates based on the hub's *Policy creation* setting in the Fabric Overlay Orchestrator configuration (*Automatic*, *Health check*, or *Manual*). The *Automatic* setting is used in this example.

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Verify that wildcard firewall policies have been configured.

The *Automatic* policy creation option creates wildcard allow policies for the tunnel overlays. For some cases, these policies do not provide the necessary granularity to restrict overlay traffic to specific subnets or hosts.

If the hub's *Policy creation*setting is *Health Check*, a single firewall policy that allows health check traffic to the spoke’s loopback should be configured on the spoke FortiGates:

<!-- page 3113 -->

If the hub's *Policy creation*setting is *Manual*, there should be no new policies created by the Fabric Overlay Orchestrator. If desired, firewall policies must be manually configured on the spoke FortiGates to allow traffic to the loopback interface for health checks and the overlays.

**To verify the IPsec VPN tunnels on a spoke:**

**1.** Go to *Dashboard > Network* and click the *IPsec* widget to expand it. **2.** Verify the IPsec tunnels that go back to the hub.

**To verify BGP routing on a spoke:**

**1.** In the CLI, check the BGP peering status:

```
Branch1 # get router info bgp summary
VRF 0 BGP router identifier 10.20.1.2, local AS number 65400
BGP table version is 5
1 BGP AS-PATH entries
0 BGP community entries
Neighbor
             V
                       AS MsgRcvd MsgSent
                                            TblVer
                                                   InQ OutQ Up/Down
                                                                     State/PfxRcd
10.10.10.253 4
                    65400
                               41
                                       37
                                                4
                                                     0
                                                          0 00:23:39
                                                                            8
10.10.11.253 4
                    65400
                               38
                                       34
                                                4
                                                     0
                                                          0 00:23:33
                                                                            8
Total number of neighbors 2
```

**2.** Check the BGP advertised routes:

```
Branch1 # get router info bgp neighbors 10.10.10.253 advertised-routes
VRF 0 BGP table version is 5, local router ID is 10.20.1.2
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
*>i10.1.1.0/24
                    10.10.10.1
                                                 100
                                                      32768
                                                                   0 i <0/->
*>i10.20.1.2/32
                    10.10.10.1
                                                 100
                                                      32768
                                                                   0 i <0/->
Total number of prefixes 2
```

<!-- page 3114 -->
**3.** In the GUI, go to *Dashboard > Network* and click the *Routing* widget to expand it. **4.** In the dropdown, select *BGP Neighbors*.

**To verify the performance SLAs on a spoke:**

**1.** Go to *Network > SD-WAN* and select the *Performance SLAs* tab. **2.** Verify that the performance SLA is automatically created for the hub FortiGate. There is a new entry (*FABRIC_VPN_HUB*).

**To verify the spoke-to-spoke ADVPN communication:**

**1.** From Branch1, ping Branch2 (10.20.1.3):

```
Branch1 # exec ping-options source 10.20.1.2
Branch1 # exec ping 10.20.1.3
PING 10.20.1.3 (10.20.1.3): 56 data bytes
64 bytes from 10.20.1.3: icmp_seq=0 ttl=254 time=27.7 ms
64 bytes from 10.20.1.3: icmp_seq=2 ttl=255 time=17.4 ms
64 bytes from 10.20.1.3: icmp_seq=3 ttl=255 time=17.5 ms
64 bytes from 10.20.1.3: icmp_seq=4 ttl=255 time=17.4 ms
--- 10.20.1.3 ping statistics ---
5 packets transmitted, 4 packets received, 20% packet loss
round-trip min/avg/max = 17.4/20.0/27.7 ms
```

<!-- page 3115 -->
**2.** Verify the IPsec tunnel summary.

- In the CLI, enter the following:

```
Branch1 # get vpn ipsec tunnel summary
'fabric_vpn_1_0' 10.198.3.2:0
                               selectors(total,up): 1/1
                                                        rx(pkt,err): 25/0
                                                                           tx(pkt,err):
26/2
'fabric_vpn_1' 10.198.5.2:0
                             selectors(total,up): 1/1
                                                      rx(pkt,err): 8032/0
                                                                           tx(pkt,err):
8022/2
'fabric_vpn_2' 10.198.6.2:0
                             selectors(total,up): 1/1
                                                      rx(pkt,err): 7462/0
                                                                           tx(pkt,err):
7478/1
```

The `fabric_vpn_1_0` tunnel was created for spoke 1-to-spoke 2 communication.

- In the GUI, go to *Dashboard > Network* and click the *IPsec* widget to expand it.

**3.** Verify that the performance SLA was updated. Go to *Network > SD-WAN* and select the *Performance SLAs* tab.

<!-- page 3116 -->

The first performance SLA, *fabric_vpn_1*, that corresponds to the spoke-to-hub VPN tunnel is shown as up. The second one, *fabric_vpn_1* that corresponds to the spoke-to-spoke VPN tunnel (*fabric_vpn_1_0*) is shown as down since 10.20.1.1 is the IP address corresponding to the hub’s loopback interface that is not present on another spoke.

### Configuring SD-WAN rules on the hub FortiGate

On the hub, the Fabric Overlay Orchestrator automatically creates a performance SLA that corresponds to each spoke FortiGate using the serial number as the name of the performance SLA. SD-WAN rules must be configured on the hub FortiGate to direct traffic to each of the spokes using these performance SLAs.

**To configure SD-WAN rules on the hub FortiGate:**

**1.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **2.** Enter a name (such as *Hub-To-Br1*). **3.** In the *Source* section, set the *Address* to the local subnet of the hub. **4.** Configure the following in the *Destination* section: **a.** Set the *Address* to the local subnet of the spoke. If an address object does not exist yet, click *Create* in the slide-out pane and configure the address. **b.** Set the *Protocol number* as needed (default = *ANY*). **5.** Configure the following in the *Outgoing Interfaces* section: **a.** Set the *Interface selection strategy* to *Lowest cost (SLA)*. **b.** Set the *Interface preference* to the SD-WAN members. **c.** Set *Required SLA target* to the corresponding performance SLA created by the Fabric Overlay Orchestrator for this the spoke. The name is based on the spoke FortiGate's serial number (*FGVM0XXX00000000 #1*).

<!-- page 3117 -->

**6.** Click *OK*. **7.** Repeat these steps for the other spoke. Ensure the *Name* is unique, and that the *Destination* address corresponds to the local subnet behind the spoke.

If you need to disable the Fabric Overlay Orchestrator on the hub FortiGate by setting the *Status* to *Disabled*, you must first delete any SD-WAN rules on the hub FortiGate created using this procedure to ensure the added configuration does not block the clean-up process.

### Configuring SD-WAN rules on the spoke FortiGates

On each spoke, the Fabric Overlay Orchestrator automatically creates a performance SLA that corresponds to the hub FortiGate. An SD-WAN rule must be configured on the spoke FortiGates to direct traffic to the hub FortiGate using this performance SLA.

**To configure an SD-WAN rule on a spoke FortiGate:**

**1.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **2.** Enter a name (such as *LAN-to-HUB*). **3.** In the *Source* section, set the *Address* to the local subnet of the spoke. **4.** Configure the following in the *Destination* section: **a.** Set the *Address* to the local subnet of the hub. If an address object does not exist yet, click *Create* in the slide-out pane and configure the address. **b.** Set the *Protocol number* as needed (default = *ANY*). **5.** Configure the following in the *Outgoing Interfaces* section: **a.** Set the *Interface selection strategy* to *Lowest cost (SLA)*. **b.** Set the *Interface preference* to the SD-WAN members. **c.** Set *Required SLA target* to the corresponding performance SLA created by the Fabric Overlay Orchestrator, which is named *FABRIC_VPN_HUB#1* by default. **6.** Click *OK*.

If you need to disable the Fabric Overlay Orchestrator on a spoke FortiGate by setting the *Status* to *Disabled*, you must first delete any SD-WAN rules on the spoke FortiGate created using this procedure to ensure the added configuration does not block the clean-up process.

## SPA easy configuration key for FortiSASE

A gutter section is available in the *Fabric Overlay Orchestrator* page if the FortiSASE SPA license is active. From this section, the user can open a pane that will generate a FortiSASE SPA easy configuration key based on the current Fabric Overlay Orchestrator configuration which can be used in the SPA setup of FortiSASE.

The easy configuration key is an encode of Base64 of a JSON object. It includes the FortiOS version, gateway, peer IP address, BGP Autonomous Systems (AS), BGP method, and the FortiSASE BGP router subnet.

<!-- page 3118 -->

**To access the easy configuration key:**

**1.** Prepare the two FortiGates: **a.** Go to *System > FortiGuard* and confirm that the FortiGates have a FortiSASE SPA license.

**b.** Configure the Security Fabric in both FortiGates. **c.** Go to *VPN > Fabric Overlay Orchestrator* and enable it on both FortiGates. See Using the Fabric Overlay Orchestrator on page 3099. The *FortiSASE Secure Private Access* section will be included in the gutter.

**2.** Access the easy configuration key:

<!-- page 3119 -->

**a.** In *VPN > Fabric Overlay Orchestrator*, click *View easy configuration keys* in the gutter. The *View easy configuration keys* pane is displayed.

**b.** Select the *Incoming interface*. **c.** Enter the *Gateway*.

Shared subnets cannot conflict with FortiSASE's internal subnets.

**d.** Click *Copy* beside the *Configuration key*. This easy configuration key can be pasted into FortiSASE when setting up SPA.

If the FortiOS administrator makes any changes to BGP or to their IPsec, the configuration key is auto-updated on FortiOS. However, the FortiSASE administrator needs to know to re-copy and paste the configuration into FortiSASE. Currently, there is no way to detect the above and throw a warning on either FortiSASE nor FortiOS GUI.

## Fabric Overlay Orchestrator Topology dashboard widget for hub FortiGates

The *Fabric Overlay Orchestrator Topology* dashboard widget provides an interactive view of hub and spoke devices previously configured using the Fabric Overlay Orchestrator feature. It can display health-check status, multiple tunnels, resource usage, shortcuts, and so on.

This dashboard widget is only available on the hub or root FortiGate device.

<!-- page 3120 -->

**To enable the Fabric Overlay Orchestrator Topology widget:**

**1.** Go to *Dashboard > Status*.

**2.** Click *Add widget*. **3.** Select *Fabric Overlay Orchestrator Topology* under *Security Fabric*.

**4.** Enter the *Auto-play speed*.

**5.** Click *OK*. **6.** Click *Close*.

**To review hub and spoke details in the Fabric Overlay Orchestrator Topology widget:**

**1.** Go to *Dashboard > Status*.

**2.** Click the *Fabric Overlay Orchestrator Topology* widget to expand it.

<!-- page 3121 -->

**3.** Review the topology:

- Select a hub or spoke in the topology to view *Details*, such as *Latency*, *Jitter*, and usage information.

- Hover over a hub or spoke in the topology to view device information, such as *Serial Number*, *Model*, and *Version* information.

- Toggle the display options to define what is displayed.

<!-- page 3122 -->

- Use the *+* and *-* to zoom in and out of the topology.
