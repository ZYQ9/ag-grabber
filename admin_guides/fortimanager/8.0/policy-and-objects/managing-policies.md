---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Policy & Objects"
title: "Managing policies"
pages: [445, 546]
---

# Managing policies

<!-- page 445 -->

Policies in policy packages can be created and managed by selecting an ADOM, and then selecting the policy package whose policies you are configuring.

For some policy types, sections can be added to the policy list to help organize your policies, and the policies can be listed in sequence, or by interface pairs. When creating a section, you can optionally assign the section title a color to help better organize your policies. See Policy views on page 529.

<!-- page 446 -->

On the *Policy & Objects > Policy Packages* pane, the tree menu lists the policy packages and the policies in each policy package. The policies that are displayed for each policy package are controlled by the feature visibility settings applied to the ADOM or administrator. See Feature visibility on page 426.

This section contains information on configuring the following policy types:

| • Firewall policy • Proxy policy • Central DNAT policy • DoS policy • Interface policy • Multicast policy • Local-in policy • Traffic shaping policy • Security policy • Security virtual wire pair policy | • Central SNAT policy • Authentication rule • Virtual wire pair SSL inspection and authentication policy • SSL inspection and authentication policy • Firewall virtual wire pair policy • FortiProxy firewall policy • FortiProxy proxy auto-configuration (PAC) policy • Hyperscale policies |
|---|---|

Various options are also available from column specific right-click menus, for more information see Column options on page 529.

For more information about policies, see the *FortiOS/FortiGate Administration Guide* available in the Fortinet Document Library.

If workspace or workflow is enabled, the ADOM must be locked before changes can be made. See Locking an ADOM on page 1207.

Section view will be disabled if one or more policies are using the *Any* interface, or if one or more policies are configured with multiple source or destination interfaces.

<!-- page 447 -->

## Creating policies

**To create a new policy:**

Policy creation varies depending on the type of policy that is being created. See the following section that corresponds to the type of policy you are creating for specific instructions on creating that type of policy.

Policy creation will vary by ADOM version.

**To insert a policy:**

**1.** Select a policy. **2.** From the *Create New* menu or the right-click menu, select *Insert Above*, *Insert Empty Above*, *Insert Below*, or *Insert Empty Below*. By default, new policies will be inserted at the bottom of the list.

- *Insert Above* and *Insert Below* insert a copy of the selected policy.

- *Insert Empty Above* and *Insert Empty Below* insert a new policy with all values set to empty or "none". Not all policy types support these options.

The name of the admin who creates the policy will be displayed in the *Created* field along with the timestamp.

### Creating policies based on logged traffic

When FortiManager has a managed FortiAnalyzer device, administrators can create new policies based on Policy Hit traffic in FortiView using the policy creation wizard. This feature is only available when FortiAnalyzer is added to FortiManager as a managed device; it is not supported on a FortiManager with FortiAnalyzer features enabled.

**To create policies from policy hits:**

**1.** Add a managed FortiAnalyzer to FortiManager. See Add FortiAnalyzer or FortiAnalyzer BigData on page 155 **2.** Go to *FortiView > Traffic > Policy Hits*. **3.** Create a new policy from the *Policy Hits* table or from the *Log View* drilldown view, after which the policy creation wizard opens.

<!-- page 448 -->

**a.** *Policy Hits table*: Right-click on a policy hit in the table, and click *Create Policy*.

**b.** *Log View drilldown*: Double click on a log in the Policy Hits table to drilldown to Log View, and click *Create Policy*.

<!-- page 449 -->

**4.** In the wizard, you can explore policy elements using text filters and *Group By* categorization.

**5.** Select one or more entries in the log table, and click *Create*. **6.** In the *Add Policies & Policy Template* dialog, configure your policy options, and then click *Next*:

| **Add Policies By** | Select one of the following options for adding the policy: • *Create New Policy Block*: Policies are added to a new Policy Block. When this option is selected, you must enter a name for the Policy Block or use the default name provided. • *Add to Existing Policy Block*: Policies are added to an existing Policy Block. Select the existing Policy Block from the *Policy Block* dropdown menu. • *Insert Before Package Policy*: Policies are inserted above the policy that it originated from. |
|---|---|

<!-- page 450 -->

| **Policy Block Visibility** | The Policy Block feature must be enabled in *Policy & Objects > Feature* *Visibility* in order to manage Policy Blocks in the GUI. This field is displayed when the *Add Policies By* setting is configured to *Create New Policy Block* or *Add to Existing Policy Block*, and the Policy Block feature visibility is not enabled in the ADOM. Enable this setting to enable Policy Block feature visibility for the current ADOM. Disable this setting (default) to leave Policy Block visibility disabled. |
|---|---|
| **Policy Type** | Displays the type of policy that will be created. |
| **Use Interface From** | Select where the Incoming Interface and Outgoing Interface are from: • Traffic Log • Policy • Custom |
| **Schedule** | Displays the schedule. |
| **Action** | Displays the policy action. |
| **Update Template** | Manually update the policy template by clicking *Open Edit Page*. |

**7.** In the *Preview Objects* dialog, review the objects that will be used by the policy, and then click *Next*. Objects will be automatically created if FortiManager cannot find a match in the current ADOM.

<!-- page 451 -->

**8.** In the *Preview Policies* dialog, review the policies that will be created, and then click *Next*.

**9.** Click *Next* to generate the policies. The results of the policy creation wizard are displayed.

Once created, policies can be viewed in *Policy & Objects*.

<!-- page 452 -->

**To view policy details from Log View:**

**1.** Go to *Log View*. **2.** Click a policy ID number in the *Policy ID* column.

A new window opens displaying the full policy details.

<!-- page 453 -->

**To view logs filtered by policy UUID:**

**1.** Go to *Policy & Objects > Policy Packages*. **2.** Right-click on a policy UUID in the *UUID* column, and click *View Log* in the context menu.

A new window opens displaying logs filtered by the selected policy UUID.

### Create a new firewall policy

This section describes how to create a new firewall policy.

### What is a firewall policy

The firewall policy is the axis around which most features of the FortiGate firewall revolve. Many settings in the firewall end up relating to or being associated with the firewall policies and the traffic that they govern. Any traffic going through a FortiGate unit has to be associated with a policy. These policies are essentially discrete

<!-- page 454 -->

compartmentalized sets of instructions that control the traffic flow going through the firewall. These instructions control where the traffic goes, how it is processed, if it is processed, and even whether or not it is allowed to pass through the FortiGate.

### Creating a firewall policy

This topic provides information on how to create firewall policies in FortiManager. For more information on the creation of firewall policies, including more information on policy fields, see Firewall policy in the FortiOS Administration Guide.

The firewall policy option is visible only if the *NGFW Mode* is selected as *Profile-based* in the policy package.

**To create a new firewall policy:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package in which you will be creating the new policy, select *Firewall Policy*. **4.** Click *Create New*. **5.** Enter the following information:

| **Option** | **Description** |
|---|---|
| **ID** | Enter a unique number as the policy ID, or use the default (0) to automatically assign a policy ID. Policy IDs can be up to a maximum of 9 digits in length. Once a policy ID has been configured it cannot be changed. |
| **Name** | Enter a unique name for the policy. Each policy must have a unique name. |
| **Schedule** | Select a one-time schedule, recurring schedule, or schedule group. |
| **Action** | Select an action for the policy to take: *DENY*, *ACCEPT*, or *IPSEC*. |
| **Type** | Select a firewall policy type from the following: **Standard** Create a standard firewall policy. See Firewall policy in the FortiGate/FortiOS Administration Guide. **ZTNA** Create a ZTNA policy. See Basic ZTNA configuration in the FortiGate/FortiOS Administration Guide. **Telemetry** Create a telemetry policy. See Telemetry Policy in the FortiGate/FortiOS Administration Guide. |

| **Standard** | Create a standard firewall policy. See Firewall policy in the FortiGate/FortiOS Administration Guide. |
|---|---|
| **ZTNA** | Create a ZTNA policy. See Basic ZTNA configuration in the FortiGate/FortiOS Administration Guide. |
| **Telemetry** | Create a telemetry policy. See Telemetry Policy in the FortiGate/FortiOS Administration Guide. |
| **Option** | **Description** |
| **Incoming Interface** | Click the field then select interfaces. Click the remove icon to remove interfaces. New objects can be created by clicking the *Create New* icon in the *Object Selector* frame. See Creating objects on page 575 for more information. |
| **Outgoing Interface** | Select outgoing interfaces in the same manner as *Incoming* *Interface*. |
| **Source** | Select the source address, address groups, virtual IPs, virtual IP groups, user, user groups, and FSSO groups. |
| **Security posture tag** | Select security posture tags. |
| **Destination** | Select the destination address, address groups, virtual IPs, virtual IP groups, and services. |
| **Service** | Select services and service groups. This option is only available when *Destination Internet* *Service* is off. |

<!-- page 455 -->

> **Deny options**

| **Block Notification** | Turn block notification display on or off. |
|---|---|
| **Customize Messages** | Select or create a message to be displayed when traffic is blocked by this policy. This option is only available when *Block Notification* is on. |
| **Log Violation Traffic** | Turn violation logging on or off. Select whether to generate logs when the session starts. |

> **Accept options**

| **Inspection Mode** | Select *Flow-based* or *Proxy-based* inspection. |
|---|---|
| **Proxy HTTP(S) Traffic** | Select whether to redirect HTTP(S) traffic to matching transparent web proxy policy. This option is only available when the inspection mode is set to *Proxy-* *based*. |
| **NAT** | Select to enable NAT. |
| **IP Pool Configuration** | If *NAT* is selected, select *Use Outgoing Interface Address* or *Use* *Dynamic IP Pool*. |
| **IPv4 Pool Name** | If *NAT64* is selected or *NAT* and *Use Dynamic IP Pool* are selected, select or create an IPv4 pool. |
| **IPv6 Pool Name** | If *NAT46* is selected or *NAT* and *Use Dynamic IP Pool* are selected, select or create an IPv6 pool. |

<!-- page 456 -->

> **Accept options**

| **Source Port Translation** | If *NAT* is on, select source port translation options from *Always*, *When* *Port Conflicts*, or *Never*. |
|---|---|
| **Protocol Options** | Select a protocol options profile. |
| **Display Disclaimer** | Turn the disclaimer display on or off. |
| **Customize Messages** | Select or create a disclaimer message to be displayed when traffic is allowed by this policy. This option is only available when *Display Disclaimer* is on. |
| **Security Profile Status** | Select whether to apply security profiles to this policy, then select the security profiles. |
| **SSL/SSH Inspection** | Select one of the following options for SSL/SSH Inspection: • certificate-inspection • custom-deep-inspection • deep-inspection • no-inspection |
| **Shared Shaper** | Select shared traffic shapers. |
| **Reverse Shaper** | Select reverse traffic shapers. |
| **Per-IP Shaper** | Select per IP traffic shapers. |
| **Log Allowed Traffic** | Select one of the following options: • *No Log* • *Log Security Events* • *Log All Sessions* If logging is on, select whether to capture packets. Select whether to generate logs when the session starts. |

> **IPSEC options**

| **Source Port Translation** | Select source port translation options from *Always*, *When Port Conflicts*, or *Never*. |
|---|---|
| **Protocol Options** | Select a protocol options profile. |
| **VPN Tunnel** | Select or create a VPN tunnel dynamic object. Select whether to allow traffic to be initiated from the remote site. |
| **Security Profiles** | Select whether to apply security profiles to this policy, then select the security profiles. |
| **SSL/SSH Inspection** | Select one of the following options for SSL/SSH Inspection: • certificate-inspection • custom-deep-inspection • deep-inspection • no-inspection |

<!-- page 457 -->

> **IPSEC options**

| **Shared Shaper** | Select shared traffic shapers. |
|---|---|
| **Reverse Shaper** | Select reverse traffic shapers. |
| **Per-IP Shaper** | Select per IP traffic shapers. |
| **Log Allowed Traffic** | Select one of the following options: • *No Log* • *Log Security Events* • *Log All Sessions* If logging is on, select whether to capture packets. Select whether to generate logs when the session starts. |

| **Advanced** |  |
|---|---|
| **WCCP** | Turn Web Cache Communication Protocol (WCCP) web caching on or off. |
| **Exempt from Captive Portal** | Select whether this traffic is exempt from any captive portals. |
| **Comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. |

| **Workflow management** |  |
|---|---|
| **Policy Expiration** | Toggle ON to enable policy expiration, and set an expiration date and time. |
| **Comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. |
| **Enable this Policy** | Toggle ON to enable the policy. |

| **Advanced Options** |  |
|---|---|
| **Advanced Options** | Configure advanced options, see Advanced options below. For more information on advanced option, see the *FortiOS CLI* *Reference*. |

| **Revisions** |  |
|---|---|
| **Change Note** | Add a description of the changes being made to the policy. This field is required. |

**6.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

<!-- page 458 -->

**Advanced options**

| **Option** | **Description** | **Default** |
|---|---|---|
| **anti-replay** | Enable or disable anti-replay checking. | enable |
| **app-monitor** | Enable/disable application TCP metrics in session logs.When enabled, auto-asic-offload is disabled. | disable. |
| **auth-cert** | Select the HTTPS server certificate for policy authentication. | none |
| **auth-path** | Enable or disable authentication-based routing. | disable |
| **auth-redirect-addr** | Select the HTTP-to-HTTPS redirect address for firewall authentication. | none |
| **auto-asic-offload** | Enable or disable policy traffic ASIC offloading. | enable |
| **block-notification** | Enable or disable block notification. | disable |
| **cgn-eif** | Enable or disable CGN endpoint independent filtering. | disable |
| **cgn-eim** | Enable or disable CGN endpoint independent mapping. | disable |
| **cgn-log-server-grp** | Select the NP log server group. | none |
| **cgn-resource-quota** | Set the allowed number of blocks assigned to a source IP address. | 16 |
| **cgn-session-quota** | Set the allowed concurrent sessions available for a source IP address. | 16777215 |
| **custom-log-fields** | Select custom fields to append to log messages for this policy. | none |
| **delay-tcp-npu-** **session** | Enable or disable TCP NPU session delay to guarantee packet order of 3-way handshake. | disable |
| **diffserv-copy** | Enable or disable copying of the DSCP values from the original direction to the reply direction. | disable |
| **diffserv-forward** | Enable or disable application of the differentiated services code point (DSCP) value to the DSCP field of forward (original) traffic. If enabled, also configure `diffservcode-forward`. | disable |
| **diffserv-reverse** | Enable or disable application of the DSCP value to the DSCP field of reverse (reply) traffic. If enabled, also configure `diffservcode-rev`. | disable |
| **diffservcode-forward** | Enter the DSCP value that the FortiGate unit will apply to the field of originating (forward) packets. The value is 6 bits binary. The valid range is 000000-111111. | 000000 |
| **diffservcode-rev** | Enter the DSCP value that the FortiGate unit will apply to the field of reply (reverse) packets. The value is 6 bits binary. The valid range is 000000-111111. | 000000 |
| **dlp-profile** | Select an existing data loss prevention (DLP) profile. | none |
| **Option** | **Description** | **Default** |
| **dsri** | Enable to ignore HTTP server responses. | disable |
| **dstaddr-negate** | Enable to negate the destination IP address. | disable |
| **dstaddr6-negate** | Enable to negate the destination IPv6 address. | disable |
| **dynamic-shaping** | Enable or disable dynamic RADIUS-defined traffic shaping. | disable |
| **email-collect** | Enable or disable email collection. | disable |
| **fec** | Enable or disable forward error correction (FEC) on traffic matching this policy on a FEC device. | disable |
| **firewall-session-dirty** | Select how to handle sessions if the configuration of this firewall policy changes. | check-all |
| **ffsso-agent-for-ntlm** | Select the FSSO agent for NTLM authentication. | none |
| **geoip-anycast** | Enable or disable recognition of anycast IP addresses using the geography IP database. | disable |
| **geoip-match** | Select whether to match the address based on the physical or registered location. | physical-location |
| **identity-based-route** | Select the identity-based routing rule. | none |
| **internet-service-** **negate** | Enable to negate the internet service set in the policy. | disable |
| **internet-service-src-** **negate** | Enable to negate the source internet service set in this policy. | disable |
| **internet-service6** | Enable or disable the use of IPv6 internet services for this policy. If enabled, the destination address and service set in the policy are not used. | disable |
| **internet-service6-** **custom** | Select a custom IPv6 internet service. | none |
| **internet-service6-** **custom-group** | Select a custom IPv6 internet service group. | none |
| **internet-service6-** **group** | Select an IPv6 internet service group. | none |
| **internet-service6-** **name** | Select an IPv6 internet service. | none |
| **internet-service6-** **negate** | Enable to negate the source IPv6 internet service set in this policy. | disable |
| **internet-service6-src** | Enable or disable use of the IPv6 internet services in the source for this policy. If enabled, the source address is not used. | disable |
| **Option** | **Description** | **Default** |
| **internet-service6-src-** **custom** | Select the custom IPv6 internet service source. | none |
| **internet-service6-src-** **custom-group** | Select the custom IPv6 source group. | none |
| **internet-service6-src-** **group** | Select the IPv6 source group. | none |
| **internet-service6-src-** **name** | Select the IPv6 source. | none |
| **internet-service6-src-** **negate** | Enable to negate the value set in `internet-service6-src`. | disable |
| **match-vip** | Enable or disable matching of packets that have had their destination address changed by a VIP. | disable |
| **match-vip-only** | Enable or disable matching only those packets that have had their destination addresses change by a VIP. | disable |
| **natinbound** | Enable or disable applying destination NAT to inbound traffic. | disable |
| **natip** | Set the source NAT IP address for inbound traffic. | 0.0.0.0/0.0.0.0 |
| **natoutbound** | Enable or disable applying destination NAT to outbound traffic. | disable |
| **network-service-** **dynamic** | Select a dynamic network service. | none |
| **network-service-src-** **dynamic** | Select a dynamic network service source. | none |
| **np-acceleration** | Enable or disable UTM network processor acceleration. | disable |
| **ntlm** | Enable or disable NTLM authentication. | disable |
| **ntlm-enabled-** **browsers** | Set the HTTP-User-Agent value of supported browsers. | none |
| **ntlm-guest** | Enable or disable NTLM guest user access. | disable |
| **outbound** | Enable or disable application of the differentiated services code point (DSCP) value to the DSCP field of forward (original) traffic. | disable |
| **passive-wan-health-** **measurement** | Enable or disable passive WAN health measurement. When enabled, `auto-asic-offload` is disabled. | disable. |
| **permit-any-host** | Enable or disable accepting UDP packets from any host. | disable |
| **permit-stun-host** | Enable or disable accepting UDP packets from any session traversal utilities for NAT (STUN) host. | disable |
| **policy-expiry** | Enable or disable policy expiry. | disable |
| **policy-expiry-date** | If policy-expiry is enabled, set the policy expiry date. | 0000-00- |
| **Option** | **Description** | **Default** |
|  |  | 00,00:00:00 |
| **policy-offload** | Enable or disable hardware session setup for CGNAT. | disable |
| **radius-mac-auth-** **bypass** | Enable or disable MAC authentication bypass. The bypassed MAC address must be received from the RADIUS server. | disable |
| **redirect-url** | Set the URL to which users are redirected after seeing and accepting the disclaimer or authenticating. | none |
| **reputation-direction** | Set the destination of the initial traffic for reputation to take effect. | destination |
| **reputation-direction6** | Set the destination of the initial traffic for IPv6 reputation to take effect. | destination |
| **reputation-minimum** | Set the minimum reputation to take action. | 0 |
| **reputation-minimum6** | Set the minimum IPv6 reputation to take action. | 0 |
| **rtp-addr** | If this is an RTP NAT policy, set the address names. | none |
| **rtp-nat** | Enable or disable real time protocol (RTP) NAT. | disable |
| **schedule-timeout** | Enable or disable ending current sessions when the schedule object times out. Disable allows sessions to end from inactivity. | disable |
| **sctp-filter-profile** | Select an existing SCTP filter profile. | none |
| **send-deny-packet** | Enable or disable sending a reply when a session is denied or blocked by a firewall policy. | disable |
| **service-negate** | Enable or disable negation of the service set in the policy. | disable |
| **session-ttl** | Enter a value for the session time-to-live (TTL) from 300 to 604800, or type 0 for no limitation. | 0 |
| **sgt** | Enter security group tags (SGT). | none |
| **sgt-check** | Enable or disable SGT check. | disable |
| **src-vendor-mac** | Select the vendor MAC source. | none |
| **srcaddr-negate** | Enable or disable negation of the source address. | disable |
| **srcaddr6-negate** | Enable or disable negation of the source IPv6 address. | disable |
| **ssh-filter-profile** | Select an SSH filter profile from the drop-down list. | None |
| **ssh-policy-redirect** | Enable or disable SSH policy redirect. | disable |
| **tcp-mss-receiver** | Enter the receiver’s TCP maximum segment size (MSS). | 0 |
| **tcp-mss-sender** | Enter the sender’s TCP MSS. | 0 |
| **Option** | **Description** | **Default** |
| **tcp-session-without-** **syn** | Enable or disable creation of a TCP session without the SYN flag. | disable |
| **tcp-timeout-pid** | Select the TCP timeout profile. | none |
| **timeout-send-rst** | Enable or disable the sending of RST packets when TCP sessions expire | disable |
| **tos** | Enter the type of service (TOS) value used for comparison. | 0 |
| **tos-mask** | Enter the bit mask for TOS. Non-zero bit positions are used for comparison while zero bit positions are ignored. | 0 |
| **tos-negate** | Enable or disable to negate the TOS match. | disable |
| **udp-timeout-pid** | Select the UDP timeout profile. | none |
| **uuid** | Enter the universally unique identifier (UUID). This value is automatically assigned but can be manually reset. | 00000000-0000- 0000-0000- 000000000000 |
| **vlan-cos-fwd** | Select the VLAN forward direction user priority. The available values are: • 255 (passthrough) • 0 (lowest) - 7 (highest) | 255 |
| **vlan-cos-rev** | Select the VLAN reverse direction user priority. The available values are: • 255 (passthrough) • 0 (lowest) - 7 (highest) | 255 |
| **vlan-filter** | Set VLAN filters. | none |
| **wanopt** | Enable or disable WAN optimization (IPv4 only). | disable |
| **wanopt-detection** | Select the WAN optimization as active, passive, or off. | active |
| **wanopt-passive-opt** | Select WAN optimization passive mode options. This option decides what IP address will be used to connect server (IPv4 only). | default |
| **wanopt-peer** | Select a WAN optimization peer (IPv4 only). | none |
| **wanopt-profile** | Select a WAN optimization profile (IPv4 only). | none |
| **webcache** | Enable or disable web cache (IPv4 only). | disable |
| **webcache-https** | Enable or disable the web cache for HTTPS (IPv4 only). | none |
| **webproxy-forward-** **server** | Select the webproxy forward server (IPv4 only). | none |
| **webproxy-profile** | Select the webproxy profile (IPv4 only). | none |

<!-- page 459 -->

<!-- page 460 -->

<!-- page 461 -->

<!-- page 462 -->

<!-- page 463 -->

### Create a new SSL inspection and authentication policy

This section describes how to create a new SSL inspection and authentication policy. This policy type is essentially a firewall policy for policy-based policy packages.

See NGFW policy in the FortiOS Administration Guide for more information.

The *SSL Inspection & Authentication* policy option is visible only if the *NGFW Mode* is selected as *Policy-based* in the policy package.

**To create a new SSL inspection and authentication policy:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package in which you will be creating the new policy, select *SSL Inspection* *& Authentication*. **4.** Click *Create New*. **5.** Enter the following information:

| **Option** | **Description** |
|---|---|
| **ID** | Enter a unique number as the policy ID, or use the default (0) to automatically assign a policy ID. Policy IDs can be up to a maximum of 9 digits in length. Once a policy ID has been configured it cannot be changed. |
| **Name** | Enter a unique name for the policy. Each policy must have a unique name. |
| **Incoming Interface** | Click the field then select interfaces. Click the remove icon to remove interfaces. New objects can be created by clicking the *Create New* icon in the *Object Selector* frame. See Creating objects on page 575 for more information. |
| **Outgoing Interface** | Select outgoing interfaces in the same manner as *Incoming Interface*. |
| **Source** | Select the source address, address groups, virtual IPs, virtual IP groups, user, user groups, and FSSO groups. |
| **Enforce ZTNA** | Enable or disable ZTNA. |
| **EMS Tag** | Select the FortiClient EMS tag to match. This option is only available if Enforce ZTNA is enabled. |
| **Geographic IP Tag** | Select the Geographic IP tag to match. This option is only available if Enforce ZTNA is enabled. |
| **Destination** | Select the destination address, address groups, virtual IPs, virtual IP groups, and services. |
| **Service** | Select services and service groups. |
| **Option** | **Description** |
|  | This option is only available when *Destination Internet Service* is off. |
| **SSL/SSH Inspection** | Select one of the following options for SSL/SSH Inspection:certificate- inspectioncustom-deep-inspectiondeep-inspectionno-inspection |
| **Comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. |
| **Advanced Options** | Configure advanced options, see Advanced options below. For more information on advanced option, see the *FortiOS CLI* *Reference*. |
| **Change Note** | Add a description of the changes being made to the policy. This field is required. |

<!-- page 464 -->

**6.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

**Advanced options**

| **Option** | **Description** | **Default** |
|---|---|---|
| **anti-replay** | Enable or disable anti-replay checking. | enable |
| **auth-cert** | Select the HTTPS server certificate for policy authentication. | none |
| **auth-path** | Enable or disable authentication-based routing. | disable |
| **auth-redirect-addr** | Select the HTTP-to-HTTPS redirect address for firewall authentication. | none |
| **auto-asic-offload** | Enable or disable policy traffic ASIC offloading. | enable |
| **block-notification** | Enable or disable block notification. | disable |
| **cgn-eif** | Enable or disable CGN endpoint independent filtering. | disable |
| **cgn-eim** | Enable or disable CGN endpoint independent mapping. | disable |
| **cgn-log-server-grp** | Select the NP log server group. | none |
| **cgn-resource-quota** | Set the allowed number of blocks assigned to a source IP address. | 16 |
| **cgn-session-quota** | Set the allowed concurrent sessions available for a source IP address. | 16777215 |
| **custom-log-fields** | Select custom fields to append to log messages for this policy. | none |
| **delay-tcp-npu-** **session** | Enable or disable TCP NPU session delay to guarantee packet order of 3-way handshake. | disable |
| **diffserv-copy** | Enable or disable copying of the DSCP values from the original direction to the reply direction. | disable |
| **Option** | **Description** | **Default** |
| **diffserv-forward** | Enable or disable application of the differentiated services code point (DSCP) value to the DSCP field of forward (original) traffic. If enabled, also configure `diffservcode-forward`. | disable |
| **diffserv-reverse** | Enable or disable application of the DSCP value to the DSCP field of reverse (reply) traffic. If enabled, also configure `diffservcode-rev`. | disable |
| **diffservcode-forward** | Enter the DSCP value that the FortiGate unit will apply to the field of originating (forward) packets. The value is 6 bits binary. The valid range is 000000-111111. | 000000 |
| **diffservcode-rev** | Enter the DSCP value that the FortiGate unit will apply to the field of reply (reverse) packets. The value is 6 bits binary. The valid range is 000000-111111. | 000000 |
| **dlp-profile** | Select an existing data loss prevention (DLP) profile. | none |
| **dsri** | Enable to ignore HTTP server responses. | disable |
| **dstaddr-negate** | Enable to negate the destination IP address. | disable |
| **dstaddr6-negate** | Enable to negate the destination IPv6 address. | disable |
| **dynamic-shaping** | Enable or disable dynamic RADIUS-defined traffic shaping. | disable |
| **email-collect** | Enable or disable email collection. | disable |
| **fec** | Enable or disable forward error correction (FEC) on traffic matching this policy on a FEC device. | disable |
| **firewall-session-dirty** | Select how to handle sessions if the configuration of this firewall policy changes. | check-all |
| **ffsso-agent-for-ntlm** | Select the FSSO agent for NTLM authentication. | none |
| **geoip-anycast** | Enable or disable recognition of anycast IP addresses using the geography IP database. | disable |
| **geoip-match** | Select whether to match the address based on the physical or registered location. | physical-location |
| **identity-based-route** | Select the identity-based routing rule. | none |
| **internet-service-** **negate** | Enable to negate the internet service set in the policy. | disable |
| **internet-service-src-** **negate** | Enable to negate the source internet service set in this policy. | disable |
| **internet-service6** | Enable or disable the use of IPv6 internet services for this policy. If enabled, the destination address and service set in the policy are not used. | disable |
| **Option** | **Description** | **Default** |
| **internet-service6-** **custom** | Select a custom IPv6 internet service. | none |
| **internet-service6-** **custom-group** | Select a custom IPv6 internet service group. | none |
| **internet-service6-** **group** | Select an IPv6 internet service group. | none |
| **internet-service6-** **name** | Select an IPv6 internet service. | none |
| **internet-service6-** **negate** | Enable to negate the source IPv6 internet service set in this policy. | disable |
| **internet-service6-src** | Enable or disable use of the IPv6 internet services in the source for this policy. If enabled, the source address is not used. | disable |
| **internet-service6-src-** **custom** | Select the custom IPv6 internet service source. | none |
| **internet-service6-src-** **custom-group** | Select the custom IPv6 source group. | none |
| **internet-service6-src-** **group** | Select the IPv6 source group. | none |
| **internet-service6-src-** **name** | Select the IPv6 source. | none |
| **internet-service6-src-** **negate** | Enable to negate the value set in `internet-service6-src`. | disable |
| **match-vip** | Enable or disable matching of packets that have had their destination address changed by a VIP. | disable |
| **match-vip-only** | Enable or disable matching only those packets that have had their destination addresses change by a VIP. | disable |
| **natinbound** | Enable or disable applying destination NAT to inbound traffic. | disable |
| **natip** | Set the source NAT IP address for inbound traffic. | 0.0.0.0/0.0.0.0 |
| **natoutbound** | Enable or disable applying destination NAT to outbound traffic. | disable |
| **network-service-** **dynamic** | Select a dynamic network service. | none |
| **network-service-src-** **dynamic** | Select a dynamic network service source. | none |
| **np-acceleration** | Enable or disable UTM network processor acceleration. | disable |
| **ntlm** | Enable or disable NTLM authentication. | disable |
| **Option** | **Description** | **Default** |
| **ntlm-enabled-** **browsers** | Set the HTTP-User-Agent value of supported browsers. | none |
| **ntlm-guest** | Enable or disable NTLM guest user access. | disable |
| **outbound** | Enable or disable application of the differentiated services code point (DSCP) value to the DSCP field of forward (original) traffic. | disable |
| **passive-wan-health-** **measurement** | Enable or disable passive WAN health measurement. When enabled, `auto-asic-offload` is disabled. | disable. |
| **permit-any-host** | Enable or disable accepting UDP packets from any host. | disable |
| **permit-stun-host** | Enable or disable accepting UDP packets from any session traversal utilities for NAT (STUN) host. | disable |
| **policy-expiry** | Enable or disable policy expiry. | disable |
| **policy-expiry-date** | If policy-expiry is enabled, set the policy expiry date. | 0000-00- 00,00:00:00 |
| **policy-offload** | Enable or disable hardware session setup for CGNAT. | disable |
| **radius-mac-auth-** **bypass** | Enable or disable MAC authentication bypass. The bypassed MAC address must be received from the RADIUS server. | disable |
| **redirect-url** | Set the URL to which users are redirected after seeing and accepting the disclaimer or authenticating. | none |
| **reputation-direction** | Set the destination of the initial traffic for reputation to take effect. | destination |
| **reputation-direction6** | Set the destination of the initial traffic for IPv6 reputation to take effect. | destination |
| **reputation-minimum** | Set the minimum reputation to take action. | 0 |
| **reputation-minimum6** | Set the minimum IPv6 reputation to take action. | 0 |
| **rtp-addr** | If this is an RTP NAT policy, set the address names. | none |
| **rtp-nat** | Enable or disable real time protocol (RTP) NAT. | disable |
| **schedule-timeout** | Enable or disable ending current sessions when the schedule object times out. Disable allows sessions to end from inactivity. | disable |
| **sctp-filter-profile** | Select an existing SCTP filter profile. | none |
| **send-deny-packet** | Enable or disable sending a reply when a session is denied or blocked by a firewall policy. | disable |
| **service-negate** | Enable or disable negation of the service set in the policy. | disable |
| **Option** | **Description** | **Default** |
| **session-ttl** | Enter a value for the session time-to-live (TTL) from 300 to 604800, or type 0 for no limitation. | 0 |
| **sgt** | Enter security group tags (SGT). | none |
| **sgt-check** | Enable or disable SGT check. | disable |
| **src-vendor-mac** | Select the vendor MAC source. | none |
| **srcaddr-negate** | Enable or disable negation of the source address. | disable |
| **srcaddr6-negate** | Enable or disable negation of the source IPv6 address. | disable |
| **ssh-filter-profile** | Select an SSH filter profile from the drop-down list. | None |
| **ssh-policy-redirect** | Enable or disable SSH policy redirect. | disable |
| **tcp-mss-receiver** | Enter the receiver’s TCP maximum segment size (MSS). | 0 |
| **tcp-mss-sender** | Enter the sender’s TCP MSS. | 0 |
| **tcp-session-without-** **syn** | Enable or disable creation of a TCP session without the SYN flag. | disable |
| **tcp-timeout-pid** | Select the TCP timeout profile. | none |
| **timeout-send-rst** | Enable or disable the sending of RST packets when TCP sessions expire | disable |
| **tos** | Enter the type of service (TOS) value used for comparison. | 0 |
| **tos-mask** | Enter the bit mask for TOS. Non-zero bit positions are used for comparison while zero bit positions are ignored. | 0 |
| **tos-negate** | Enable or disable to negate the TOS match. | disable |
| **udp-timeout-pid** | Select the UDP timeout profile. | none |
| **uuid** | Enter the universally unique identifier (UUID). This value is automatically assigned but can be manually reset. | 00000000-0000- 0000-0000- 000000000000 |
| **vlan-cos-fwd** | Select the VLAN forward direction user priority. The available values are: • 255 (passthrough) • 0 (lowest) - 7 (highest) | 255 |
| **vlan-cos-rev** | Select the VLAN reverse direction user priority. The available values are: • 255 (passthrough) • 0 (lowest) - 7 (highest) | 255 |
| **vlan-filter** | Set VLAN filters. | none |
| **wanopt** | Enable or disable WAN optimization (IPv4 only). | disable |
| **Option** | **Description** | **Default** |
| **wanopt-detection** | Select the WAN optimization as active, passive, or off. | active |
| **wanopt-passive-opt** | Select WAN optimization passive mode options. This option decides what IP address will be used to connect server (IPv4 only). | default |
| **wanopt-peer** | Select a WAN optimization peer (IPv4 only). | none |
| **wanopt-profile** | Select a WAN optimization profile (IPv4 only). | none |
| **webcache** | Enable or disable web cache (IPv4 only). | disable |
| **webcache-https** | Enable or disable the web cache for HTTPS (IPv4 only). | none |
| **webproxy-forward-** **server** | Select the webproxy forward server (IPv4 only). | none |
| **webproxy-profile** | Select the webproxy profile (IPv4 only). | none |

<!-- page 465 -->

<!-- page 466 -->

<!-- page 467 -->

<!-- page 468 -->

<!-- page 469 -->

### Create a new security policy

This section describes how to create a new security policy. A security policy consists of rules related to proxy, antivirus, IPS, email, and DLP sensor.

See NGFW policy in the FortiOS Administration Guide for more information.

The security policy option is visible only if the *NGFW Mode* is selected as *Policy-based* in the policy package.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

**To create a new firewall policy:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package in which you will be creating the new policy, select *Firewall Policy*. **4.** Click *Create New*. **5.** Enter the following information:

| **ID** | Enter a unique number as the policy ID, or use the default (0) to automatically assign a policy ID. Policy IDs can be up to a maximum of 9 digits in length. Once a policy ID has been configured it cannot be changed. |
|---|---|

<!-- page 470 -->

| **Name** | Enter a unique name for the policy. Each policy must have a unique name. |
|---|---|
| **Policy Mode** | Select the mode for this policy: *Standard* or *Learn Mode*. Learn mode allows and logs all traffic between the specified interfaces. Use learn mode with FortiAnalyzer to understand traffic patterns and design policy changes. See *Learn mode in security policies in NGFW mode* in the FortiOS Administration Guide for more information. |
| **Incoming Interface** | Click the field then select interfaces. Click the remove icon to remove interfaces. New interfaces can be created by clicking the *Create New* icon in the *Interfaces* frame. See Creating objects on page 575 for more information. |
| **Outgoing Interface** | Select outgoing interfaces in the same manner as the incoming interfaces. |
| **Source** | Select the source address, address groups, virtual IPs, virtual IP groups, user, user groups, and FSSO groups. |
| **Destination** | Select the destination address, address groups, virtual IPs, virtual IP groups, and services. |
| **Schedule** | Select a one-time schedule, recurring schedule, or schedule group. |
| **Service** | Select the service. Select *App Default* or *Specify*. If *Specify* is selected, select the Service. |
| **Application** | Select applications. |
| **URL Category** | Select URL categories. |
| **Action** | Select an action for the policy to take: *DENY* or *ACCEPT*. |
| **Log Traffic** | When the *Action* is *DENY*, select *Log Violation Traffic* to log violation traffic. When the *Action* is *ACCEPT*, select one of the following options: • *No Log* • *Log Security Events* • *Log All Sessions* Select whether to generate logs when the session starts. |
| **Protocol Options** | Select protocol options profiles for handling protocol-specific traffic. This option is available when the *Action* is *ACCEPT*. |
| **Security Profiles** | Select to add security profiles or profile groups. This option is available when the *Action* is *ACCEPT*. If *Use Standard Security Profiles* is selected, the following standard security profile types can be added: • AntiVirus Profile • Web Filter Profile • IPS Profile • Email Filter |
|  | • File Filter Profile If *Use Security Profile Group* is selected, select the *Profile Group*. |
| **Comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. |
| **Advanced Options** | Configure advanced options, see Advanced options below. For more information on advanced option, see the *FortiOS CLI* *Reference*. |
| **Change Note** | Add a description of the changes being made to the policy. This field is required. |

<!-- page 471 -->

**6.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

**Advanced options**

| **Option** | **Description** | **Default** |
|---|---|---|
| **application-list** | Select …an existing application list. | none |
| **comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. A comment added here will overwrite the comment added in the above *Comments* field. | none |
| **dlp-profile** | Select an existing data loss prevention (DLP) profile. | none |
| **dnsfilter-profile** | Select an existing DNS filter profile. | none |
| **dstaddr-negate** | Enable to negate the values set in *IPv4 Destination Address* and *IPv6 Destination Address*. | disable |
| **global-label** | Set the label for the policy to be displayed when the GUI is in *Global View* mode. | none |
| **icap-profile** | Select an existing Internet Content Adaptation Protocol (ICAP) profile. | none |
| **internet-service-** **negate** | When enabled, Internet services match against any Internet service except the selected Internet service. | disable |
| **internet-service-src-** **negate** | Enables or disables the use of Internet Services in source for this policy. If enabled, `internet-service-src` specifies what the service must NOT be. | disable |
| **internet-service6** | Enable or disable the use of IPv6 internet services for this policy. If enabled, the destination address and service set in the policy are not used. | disable |
| **internet-service6-** **custom** | Select a custom IPv6 internet service. | none |
| **Option** | **Description** | **Default** |
| **internet-service6-** **custom-group** | Select a custom IPv6 internet service group. | none |
| **internet-service6-** **group** | Select an IPv6 internet service group. | none |
| **internet-service6-** **name** | Select an IPv6 internet service. | none |
| **internet-service6-** **negate** | Enable to negate the source IPv6 internet service set in this policy. | disable |
| **internet-service6-src** | Enable or disable use of the IPv6 internet services in the source for this policy. If enabled, the source address is not used. | disable |
| **internet-service6-src-** **custom** | Select the custom IPv6 internet service source. | none |
| **internet-service6-src-** **custom-group** | Select the custom IPv6 source group. | none |
| **internet-service6-src-** **group** | Select the IPv6 source group. | none |
| **internet-service6-src-** **name** | Select the IPv6 source. | none |
| **internet-service6-src-** **negate** | Enable to negate the value set in `internet-service6-src`. | disable |
| **nat46** | Enable or disable NAT46. | disable |
| **nat64** | Enable or disable NAT64. | disable |
| **sctp-filter-profile** | Select an existing stream control transmission protocol (SCTP) filter profile. | none |
| **send-deny-packet** | Enable or disable sending a reply packet when a session is denied or blocked by this policy. | disable |
| **service-negate** | Enable or disable negation of the selected *Service*. | disable |
| **srcaddr-negate** | Enable or disable negation of the *IPv4 Source Address* or *IPv6* *Source Address* address. | disable |
| **ssh-filter-profile** | Select an existing SSH filter profile. | none |
| **ssl-ssh-profile** | Select an existing SSL SSH profile. | no-inspection |
| **utm-status** | Enable or disable the Unified Threat Management status. | disable |
| **uuid** | Enter the universally unique identifier (UUID). This value is automatically assigned but can be manually reset. | 00000000-0000- 0000-0000- 000000000000 |
| **voip-profile** | Select an existing VOIP profile. | None |

<!-- page 472 -->

<!-- page 473 -->

### Create a new firewall virtual wire pair policy

This section describes how to create virtual wire pair policies. Before you can create a policy, you must create a virtual wire pair. See Configuring virtual wire pairs on page 910.

You can create a firewall virtual wire pair policy in a policy package that is set to *Profile-based*. If the policy package is set to *Policy-based*, see Create a new security virtual wire pair policy on page 486.

See Virtual wire pair in the FortiOS Administration Guide for more information about virtual wire pairs and virtual wire pair policies.

VWP policies are also supported in Policy Blocks. See Creating virtual wire pair policies in policy blocks on page 560.

The security virtual wire pair policy is visible only if the *NGFW Mode* is selected as *Policy-based* in the policy package.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

**To create a new firewall policy:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package in which you will be creating the new policy, select *Firewall Policy*. **4.** Click *Create New*. **5.** Enter the following information:

| **Option** | **Description** |
|---|---|
| **ID** | Enter a unique number as the policy ID, or use the default (0) to automatically assign a policy ID. Policy IDs can be up to a maximum of 9 digits in length. Once a policy ID has been configured it cannot be changed. |
| **Name** | Enter a unique name for the policy. Each policy must have a unique name. |
| **IP/MAC Based Access** **Control** | Use security posture tags to allow access based on the IP/MAC address of a device. |
| **Virtual Wire Pair Interface** | Select one or more virtual wire pair interfaces. This field is required. New objects can be created by clicking the *Create New* icon in the *Object Selector* frame. See Creating objects on page 575 for more information. |
| **Virtual Wire Pair** | Select an arrow to indicate the flow of traffic between the ports in the selected *Virtual Wire Pair Interface*. |
| **Option** | **Description** |
| **Source** | Select the source address, address groups, virtual IPs, virtual IP groups, user, user groups, and FSSO groups. |
| **Destination** | Select the destination address, address groups, virtual IPs, virtual IP groups, and services. |
| **Service** | Select services and service groups. This option is only available when *Destination Internet Service* is off. |
| **Schedule** | Select a one-time schedule, recurring schedule, or schedule group. |
| **Action** | Select an action for the policy to take: *DENY* or *ACCEPT*. |

<!-- page 474 -->

> **Deny options**

| **Block Notification** | Turn block notification display on or off. |
|---|---|
| **Log Violation Traffic** | Turn violation logging on or off. Select whether to generate logs when the session starts. |

> **Accept options**

| **NAT** | Select to enable NAT. |
|---|---|
| **IP Pool Configuration** | If *NAT* is selected, select *Use Outgoing Interface Address* or *Use* *Dynamic IP Pool*. *Use Outgoing Interface Address* is disabled in a firewall virtual pair policy. |
| **IPv4 Pool Name** | If *NAT64* is selected or *NAT* and *Use Dynamic IP Pool* are selected, select or create an IPv4 pool. |
| **IPv6 Pool Name** | If *NAT46* is selected or *NAT* and *Use Dynamic IP Pool* are selected, select or create an IPv6 pool. |
| **Source Port Translation** | If *NAT* is on, select source port translation options from *Always*, *When* *Port Conflicts*, or *Never*. |
| **Protocol Options** | Select a protocol options profile. |
| **Display Disclaimer** | Turn the disclaimer display on or off. |
| **SSL/SSH Inspection** | Select one of the following options for SSL/SSH Inspection:certificate- inspectioncustom-deep-inspectiondeep-inspectionno-inspection |
| **Shared Shaper** | Select shared traffic shapers. |
| **Reverse Shaper** | Select reverse traffic shapers. |
| **Per-IP Shaper** | Select per IP traffic shapers. |
| **Log Allowed Traffic** | Select one of the following options:*No LogLog Security EventsLog All* *Sessions*If logging is on, select whether to capture packets.Select whether to generate logs when the session starts. |

<!-- page 475 -->

> **Advanced**

| **WCCP** | Turn Web Cache Communication Protocol (WCCP) web caching on or off. |
|---|---|
| **Exempt from Captive Portal** | Select whether this traffic is exempt from any captive portals. |
| **Comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. |
| **Advanced Options** | Configure advanced options, see Advanced options below. For more information on advanced option, see the *FortiOS CLI* *Reference*. |

> **Revision**

| **Change Note** | Add a description of the changes being made to the policy. This field is required. |
|---|---|

**6.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

**Advanced options**

| **Option** | **Description** | **Default** |
|---|---|---|
| **anti-replay** | Enable or disable anti-replay checking. | enable |
| **auth-cert** | Select the HTTPS server certificate for policy authentication. | none |
| **auth-path** | Enable or disable authentication-based routing. | disable |
| **auth-redirect-addr** | Select the HTTP-to-HTTPS redirect address for firewall authentication. | none |
| **auto-asic-offload** | Enable or disable policy traffic ASIC offloading. | enable |
| **block-notification** | Enable or disable block notification. | disable |
| **cgn-eif** | Enable or disable CGN endpoint independent filtering. | disable |
| **cgn-eim** | Enable or disable CGN endpoint independent mapping. | disable |
| **cgn-log-server-grp** | Select the NP log server group. | none |
| **cgn-resource-quota** | Set the allowed number of blocks assigned to a source IP address. | 16 |
| **cgn-session-quota** | Set the allowed concurrent sessions available for a source IP address. | 16777215 |
| **custom-log-fields** | Select custom fields to append to log messages for this policy. | none |
| **delay-tcp-npu-** **session** | Enable or disable TCP NPU session delay to guarantee packet order of 3-way handshake. | disable |
| **Option** | **Description** | **Default** |
| **diffserv-copy** | Enable or disable copying of the DSCP values from the original direction to the reply direction. | disable |
| **diffserv-forward** | Enable or disable application of the differentiated services code point (DSCP) value to the DSCP field of forward (original) traffic. If enabled, also configure `diffservcode-forward`. | disable |
| **diffserv-reverse** | Enable or disable application of the DSCP value to the DSCP field of reverse (reply) traffic. If enabled, also configure `diffservcode-rev`. | disable |
| **diffservcode-forward** | Enter the DSCP value that the FortiGate unit will apply to the field of originating (forward) packets. The value is 6 bits binary. The valid range is 000000-111111. | 000000 |
| **diffservcode-rev** | Enter the DSCP value that the FortiGate unit will apply to the field of reply (reverse) packets. The value is 6 bits binary. The valid range is 000000-111111. | 000000 |
| **dlp-profile** | Select an existing data loss prevention (DLP) profile. | none |
| **dsri** | Enable to ignore HTTP server responses. | disable |
| **dstaddr-negate** | Enable to negate the destination IP address. | disable |
| **dstaddr6-negate** | Enable to negate the destination IPv6 address. | disable |
| **dynamic-shaping** | Enable or disable dynamic RADIUS-defined traffic shaping. | disable |
| **email-collect** | Enable or disable email collection. | disable |
| **fec** | Enable or disable forward error correction (FEC) on traffic matching this policy on a FEC device. | disable |
| **firewall-session-dirty** | Select how to handle sessions if the configuration of this firewall policy changes. | check-all |
| **ffsso-agent-for-ntlm** | Select the FSSO agent for NTLM authentication. | none |
| **geoip-anycast** | Enable or disable recognition of anycast IP addresses using the geography IP database. | disable |
| **geoip-match** | Select whether to match the address based on the physical or registered location. | physical-location |
| **identity-based-route** | Select the identity-based routing rule. | none |
| **internet-service-** **negate** | Enable to negate the internet service set in the policy. | disable |
| **internet-service-src-** **negate** | Enable to negate the source internet service set in this policy. | disable |
| **Option** | **Description** | **Default** |
| **internet-service6** | Enable or disable the use of IPv6 internet services for this policy. If enabled, the destination address and service set in the policy are not used. | disable |
| **internet-service6-** **custom** | Select a custom IPv6 internet service. | none |
| **internet-service6-** **custom-group** | Select a custom IPv6 internet service group. | none |
| **internet-service6-** **group** | Select an IPv6 internet service group. | none |
| **internet-service6-** **name** | Select an IPv6 internet service. | none |
| **internet-service6-** **negate** | Enable to negate the source IPv6 internet service set in this policy. | disable |
| **internet-service6-src** | Enable or disable use of the IPv6 internet services in the source for this policy. If enabled, the source address is not used. | disable |
| **internet-service6-src-** **custom** | Select the custom IPv6 internet service source. | none |
| **internet-service6-src-** **custom-group** | Select the custom IPv6 source group. | none |
| **internet-service6-src-** **group** | Select the IPv6 source group. | none |
| **internet-service6-src-** **name** | Select the IPv6 source. | none |
| **internet-service6-src-** **negate** | Enable to negate the value set in `internet-service6-src`. | disable |
| **match-vip** | Enable or disable matching of packets that have had their destination address changed by a VIP. | disable |
| **match-vip-only** | Enable or disable matching only those packets that have had their destination addresses change by a VIP. | disable |
| **natinbound** | Enable or disable applying destination NAT to inbound traffic. | disable |
| **natip** | Set the source NAT IP address for inbound traffic. | 0.0.0.0/0.0.0.0 |
| **natoutbound** | Enable or disable applying destination NAT to outbound traffic. | disable |
| **network-service-** **dynamic** | Select a dynamic network service. | none |
| **network-service-src-** **dynamic** | Select a dynamic network service source. | none |
| **Option** | **Description** | **Default** |
| **np-acceleration** | Enable or disable UTM network processor acceleration. | enable |
| **ntlm** | Enable or disable NTLM authentication. | disable |
| **ntlm-enabled-** **browsers** | Set the HTTP-User-Agent value of supported browsers. | none |
| **ntlm-guest** | Enable or disable NTLM guest user access. | disable |
| **outbound** | Enable or disable application of the differentiated services code point (DSCP) value to the DSCP field of forward (original) traffic. | enable |
| **passive-wan-health-** **measurement** | Enable or disable passive WAN health measurement. When enabled, `auto-asic-offload` is disabled. | disable. |
| **permit-any-host** | Enable or disable accepting UDP packets from any host. | disable |
| **permit-stun-host** | Enable or disable accepting UDP packets from any session traversal utilities for NAT (STUN) host. | disable |
| **policy-expiry** | Enable or disable policy expiry. | disable |
| **policy-expiry-date** | If policy-expiry is enabled, set the policy expiry date. | 0000-00- 00,00:00:00 |
| **policy-offload** | Enable or disable hardware session setup for CGNAT. | enable |
| **radius-mac-auth-** **bypass** | Enable or disable MAC authentication bypass. The bypassed MAC address must be received from the RADIUS server. | disable |
| **redirect-url** | Set the URL to which users are redirected after seeing and accepting the disclaimer or authenticating. | none |
| **reputation-direction** | Set the destination of the initial traffic for reputation to take effect. | destination |
| **reputation-direction6** | Set the destination of the initial traffic for IPv6 reputation to take effect. | destination |
| **reputation-minimum** | Set the minimum reputation to take action. | 0 |
| **reputation-minimum6** | Set the minimum IPv6 reputation to take action. | 0 |
| **rtp-addr** | If this is an RTP NAT policy, set the address names. | none |
| **rtp-nat** | Enable or disable real time protocol (RTP) NAT. | disable |
| **schedule-timeout** | Enable or disable ending current sessions when the schedule object times out. Disable allows sessions to end from inactivity. | disable |
| **sctp-filter-profile** | Select an existing SCTP filter profile. | none |
| **send-deny-packet** | Enable or disable sending a reply when a session is denied or blocked by a firewall policy. | disable |
| **Option** | **Description** | **Default** |
| **service-negate** | Enable or disable negation of the service set in the policy. | disable |
| **session-ttl** | Enter a value for the session time-to-live (TTL) from 300 to 604800, or type 0 for no limitation. | 0 |
| **sgt** | Enter security group tags (SGT). | none |
| **sgt-check** | Enable or disable SGT check. | disable |
| **src-vendor-mac** | Select the vendor MAC source. | none |
| **srcaddr-negate** | Enable or disable negation of the source address. | disable |
| **srcaddr6-negate** | Enable or disable negation of the source IPv6 address. | disable |
| **ssh-filter-profile** | Select an SSH filter profile from the drop-down list. | None |
| **ssh-policy-redirect** | Enable or disable SSH policy redirect. | disable |
| **tcp-mss-receiver** | Enter the receiver’s TCP maximum segment size (MSS). | 0 |
| **tcp-mss-sender** | Enter the sender’s TCP MSS. | 0 |
| **tcp-session-without-** **syn** | Enable or disable creation of a TCP session without the SYN flag. | disable |
| **tcp-timeout-pid** | Select the TCP timeout profile. | none |
| **timeout-send-rst** | Enable or disable the sending of RST packets when TCP sessions expire | disable |
| **tos** | Enter the type of service (TOS) value used for comparison. | 0 |
| **tos-mask** | Enter the bit mask for TOS. Non-zero bit positions are used for comparison while zero bit positions are ignored. | 0 |
| **tos-negate** | Enable or disable to negate the TOS match. | disable |
| **udp-timeout-pid** | Select the UDP timeout profile. | none |
| **uuid** | Enter the universally unique identifier (UUID). This value is automatically assigned but can be manually reset. | 00000000-0000- 0000-0000- 000000000000 |
| **vlan-cos-fwd** | Select the VLAN forward direction user priority. The available values are: • 255 (passthrough) • 0 (lowest) - 7 (highest) | 255 |
| **vlan-cos-rev** | Select the VLAN reverse direction user priority. The available values are: • 255 (passthrough) • 0 (lowest) - 7 (highest) | 255 |
| **vlan-filter** | Set VLAN filters. | none |
| **Option** | **Description** | **Default** |
| **wanopt** | Enable or disable WAN optimization (IPv4 only). | disable |
| **wanopt-detection** | Select the WAN optimization as active, passive, or off. | active |
| **wanopt-passive-opt** | Select WAN optimization passive mode options. This option decides what IP address will be used to connect server (IPv4 only). | default |
| **wanopt-peer** | Select a WAN optimization peer (IPv4 only). | none |
| **wanopt-profile** | Select a WAN optimization profile (IPv4 only). | none |
| **webcache** | Enable or disable web cache (IPv4 only). | disable |
| **webcache-https** | Enable or disable the web cache for HTTPS (IPv4 only). | none |
| **webproxy-forward-** **server** | Select the webproxy forward server (IPv4 only). | none |
| **webproxy-profile** | Select the webproxy profile (IPv4 only). | none |

<!-- page 476 -->

<!-- page 477 -->

<!-- page 478 -->

<!-- page 479 -->

<!-- page 480 -->

### Create a new virtual wire pair SSL inspection and authentication policy

This section describes how to create a new virtual wire pair SSL inspection and authentication policy. This policy type is essentially a firewall virtual wire pair policy for policy-based policy packages.

See NGFW policy in the FortiOS Administration Guide for more information.

The *Virtual Wire Pair SSL Inspection & Authentication* policy option is visible only if the *NGFW Mode* is selected as *Policy-based* in the policy package.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

**To create a new virtual wire pair SSL inspection and authentication policy:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package in which you will be creating the new policy, select *Virtual Wire Pair* *SSL Inspection & Authentication*. **4.** Click *Create New*.

<!-- page 481 -->

**5.** Enter the following information:

| **Option** | **Description** |
|---|---|
| **ID** | Enter a unique number as the policy ID, or use the default (0) to automatically assign a policy ID. Policy IDs can be up to a maximum of 9 digits in length. Once a policy ID has been configured it cannot be changed. |
| **Name** | Enter a unique name for the policy. Each policy must have a unique name. |
| **Virtual Wire Pair Interface** | Select one or more virtual wire pair interfaces. This field is required. New objects can be created by clicking the *Create New* icon in the *Object Selector* frame. See Creating objects on page 575 for more information. |
| **Virtual Wire Pair** | Select an arrow to indicate the flow of traffic between the ports in the selected *Virtual Wire Pair Interface*. |
| **Source** | Select the source address, address groups, virtual IPs, virtual IP groups, user, user groups, and FSSO groups. |
| **Enforce ZTNA** | Enable or disable ZTNA. |
| **EMS Tag** | Select the FortiClient EMS tag to match. This option is only available if Enforce ZTNA is enabled. |
| **Geographic IP Tag** | Select the Geographic IP tag to match. This option is only available if Enforce ZTNA is enabled. |
| **Destination** | Select the destination address, address groups, virtual IPs, virtual IP groups, and services. |
| **Service** | Select services and service groups. This option is only available when *Destination Internet Service* is off. |
| **SSL/SSH Inspection** | Select one of the following options for SSL/SSH Inspection:certificate- inspectioncustom-deep-inspectiondeep-inspectionno-inspection |
| **Comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. |
| **Advanced Options** | Configure advanced options, see Advanced options below. For more information on advanced option, see the *FortiOS CLI* *Reference*. |
| **Change Note** | Add a description of the changes being made to the policy. This field is required. |

**6.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

<!-- page 482 -->

**Advanced options**

| **Option** | **Description** | **Default** |
|---|---|---|
| **anti-replay** | Enable or disable anti-replay checking. | enable |
| **auth-cert** | Select the HTTPS server certificate for policy authentication. | none |
| **auth-path** | Enable or disable authentication-based routing. | disable |
| **auth-redirect-addr** | Select the HTTP-to-HTTPS redirect address for firewall authentication. | none |
| **auto-asic-offload** | Enable or disable policy traffic ASIC offloading. | enable |
| **block-notification** | Enable or disable block notification. | disable |
| **cgn-eif** | Enable or disable CGN endpoint independent filtering. | disable |
| **cgn-eim** | Enable or disable CGN endpoint independent mapping. | disable |
| **cgn-log-server-grp** | Select the NP log server group. | none |
| **cgn-resource-quota** | Set the allowed number of blocks assigned to a source IP address. | 16 |
| **cgn-session-quota** | Set the allowed concurrent sessions available for a source IP address. | 16777215 |
| **custom-log-fields** | Select custom fields to append to log messages for this policy. | none |
| **delay-tcp-npu-** **session** | Enable or disable TCP NPU session delay to guarantee packet order of 3-way handshake. | disable |
| **diffserv-copy** | Enable or disable copying of the DSCP values from the original direction to the reply direction. | disable |
| **diffserv-forward** | Enable or disable application of the differentiated services code point (DSCP) value to the DSCP field of forward (original) traffic. If enabled, also configure `diffservcode-forward`. | disable |
| **diffserv-reverse** | Enable or disable application of the DSCP value to the DSCP field of reverse (reply) traffic. If enabled, also configure `diffservcode-rev`. | disable |
| **diffservcode-forward** | Enter the DSCP value that the FortiGate unit will apply to the field of originating (forward) packets. The value is 6 bits binary. The valid range is 000000-111111. | 000000 |
| **diffservcode-rev** | Enter the DSCP value that the FortiGate unit will apply to the field of reply (reverse) packets. The value is 6 bits binary. The valid range is 000000-111111. | 000000 |
| **dlp-profile** | Select an existing data loss prevention (DLP) profile. | none |
| **dsri** | Enable to ignore HTTP server responses. | disable |
| **dstaddr-negate** | Enable to negate the destination IP address. | disable |
| **Option** | **Description** | **Default** |
| **dstaddr6-negate** | Enable to negate the destination IPv6 address. | disable |
| **dynamic-shaping** | Enable or disable dynamic RADIUS-defined traffic shaping. | disable |
| **email-collect** | Enable or disable email collection. | disable |
| **fec** | Enable or disable forward error correction (FEC) on traffic matching this policy on a FEC device. | disable |
| **firewall-session-dirty** | Select how to handle sessions if the configuration of this firewall policy changes. | check-all |
| **ffsso-agent-for-ntlm** | Select the FSSO agent for NTLM authentication. | none |
| **geoip-anycast** | Enable or disable recognition of anycast IP addresses using the geography IP database. | disable |
| **geoip-match** | Select whether to match the address based on the physical or registered location. | physical-location |
| **identity-based-route** | Select the identity-based routing rule. | none |
| **internet-service-** **negate** | Enable to negate the internet service set in the policy. | disable |
| **internet-service-src-** **negate** | Enable to negate the source internet service set in this policy. | disable |
| **internet-service6** | Enable or disable the use of IPv6 internet services for this policy. If enabled, the destination address and service set in the policy are not used. | disable |
| **internet-service6-** **custom** | Select a custom IPv6 internet service. | none |
| **internet-service6-** **custom-group** | Select a custom IPv6 internet service group. | none |
| **internet-service6-** **group** | Select an IPv6 internet service group. | none |
| **internet-service6-** **name** | Select an IPv6 internet service. | none |
| **internet-service6-** **negate** | Enable to negate the source IPv6 internet service set in this policy. | disable |
| **internet-service6-src** | Enable or disable use of the IPv6 internet services in the source for this policy. If enabled, the source address is not used. | disable |
| **internet-service6-src-** **custom** | Select the custom IPv6 internet service source. | none |
| **Option** | **Description** | **Default** |
| **internet-service6-src-** **custom-group** | Select the custom IPv6 source group. | none |
| **internet-service6-src-** **group** | Select the IPv6 source group. | none |
| **internet-service6-src-** **name** | Select the IPv6 source. | none |
| **internet-service6-src-** **negate** | Enable to negate the value set in `internet-service6-src`. | disable |
| **match-vip** | Enable or disable matching of packets that have had their destination address changed by a VIP. | disable |
| **match-vip-only** | Enable or disable matching only those packets that have had their destination addresses change by a VIP. | disable |
| **natinbound** | Enable or disable applying destination NAT to inbound traffic. | disable |
| **natip** | Set the source NAT IP address for inbound traffic. | 0.0.0.0/0.0.0.0 |
| **natoutbound** | Enable or disable applying destination NAT to outbound traffic. | disable |
| **network-service-** **dynamic** | Select a dynamic network service. | none |
| **network-service-src-** **dynamic** | Select a dynamic network service source. | none |
| **np-acceleration** | Enable or disable UTM network processor acceleration. | enable |
| **ntlm** | Enable or disable NTLM authentication. | disable |
| **ntlm-enabled-** **browsers** | Set the HTTP-User-Agent value of supported browsers. | none |
| **ntlm-guest** | Enable or disable NTLM guest user access. | disable |
| **outbound** | Enable or disable application of the differentiated services code point (DSCP) value to the DSCP field of forward (original) traffic. | enable |
| **passive-wan-health-** **measurement** | Enable or disable passive WAN health measurement. When enabled, `auto-asic-offload` is disabled. | disable. |
| **permit-any-host** | Enable or disable accepting UDP packets from any host. | disable |
| **permit-stun-host** | Enable or disable accepting UDP packets from any session traversal utilities for NAT (STUN) host. | disable |
| **policy-expiry** | Enable or disable policy expiry. | disable |
| **policy-expiry-date** | If policy-expiry is enabled, set the policy expiry date. | 0000-00- 00,00:00:00 |
| **Option** | **Description** | **Default** |
| **policy-offload** | Enable or disable hardware session setup for CGNAT. | enable |
| **radius-mac-auth-** **bypass** | Enable or disable MAC authentication bypass. The bypassed MAC address must be received from the RADIUS server. | disable |
| **redirect-url** | Set the URL to which users are redirected after seeing and accepting the disclaimer or authenticating. | none |
| **reputation-direction** | Set the destination of the initial traffic for reputation to take effect. | destination |
| **reputation-direction6** | Set the destination of the initial traffic for IPv6 reputation to take effect. | destination |
| **reputation-minimum** | Set the minimum reputation to take action. | 0 |
| **reputation-minimum6** | Set the minimum IPv6 reputation to take action. | 0 |
| **rtp-addr** | If this is an RTP NAT policy, set the address names. | none |
| **rtp-nat** | Enable or disable real time protocol (RTP) NAT. | disable |
| **schedule-timeout** | Enable or disable ending current sessions when the schedule object times out. Disable allows sessions to end from inactivity. | disable |
| **sctp-filter-profile** | Select an existing SCTP filter profile. | none |
| **send-deny-packet** | Enable or disable sending a reply when a session is denied or blocked by a firewall policy. | disable |
| **service-negate** | Enable or disable negation of the service set in the policy. | disable |
| **session-ttl** | Enter a value for the session time-to-live (TTL) from 300 to 604800, or type 0 for no limitation. | 0 |
| **sgt** | Enter security group tags (SGT). | none |
| **sgt-check** | Enable or disable SGT check. | disable |
| **src-vendor-mac** | Select the vendor MAC source. | none |
| **srcaddr-negate** | Enable or disable negation of the source address. | disable |
| **srcaddr6-negate** | Enable or disable negation of the source IPv6 address. | disable |
| **ssh-filter-profile** | Select an SSH filter profile from the drop-down list. | None |
| **ssh-policy-redirect** | Enable or disable SSH policy redirect. | disable |
| **tcp-mss-receiver** | Enter the receiver’s TCP maximum segment size (MSS). | 0 |
| **tcp-mss-sender** | Enter the sender’s TCP MSS. | 0 |
| **tcp-session-without-** **syn** | Enable or disable creation of a TCP session without the SYN flag. | disable |
| **Option** | **Description** | **Default** |
| **tcp-timeout-pid** | Select the TCP timeout profile. | none |
| **timeout-send-rst** | Enable or disable the sending of RST packets when TCP sessions expire | disable |
| **tos** | Enter the type of service (TOS) value used for comparison. | 0 |
| **tos-mask** | Enter the bit mask for TOS. Non-zero bit positions are used for comparison while zero bit positions are ignored. | 0 |
| **tos-negate** | Enable or disable to negate the TOS match. | disable |
| **udp-timeout-pid** | Select the UDP timeout profile. | none |
| **uuid** | Enter the universally unique identifier (UUID). This value is automatically assigned but can be manually reset. | 00000000-0000- 0000-0000- 000000000000 |
| **vlan-cos-fwd** | Select the VLAN forward direction user priority. The available values are: • 255 (passthrough) • 0 (lowest) - 7 (highest) | 255 |
| **vlan-cos-rev** | Select the VLAN reverse direction user priority. The available values are: • 255 (passthrough) • 0 (lowest) - 7 (highest) | 255 |
| **vlan-filter** | Set VLAN filters. | none |
| **wanopt** | Enable or disable WAN optimization (IPv4 only). | disable |
| **wanopt-detection** | Select the WAN optimization as active, passive, or off. | active |
| **wanopt-passive-opt** | Select WAN optimization passive mode options. This option decides what IP address will be used to connect server (IPv4 only). | default |
| **wanopt-peer** | Select a WAN optimization peer (IPv4 only). | none |
| **wanopt-profile** | Select a WAN optimization profile (IPv4 only). | none |
| **webcache** | Enable or disable web cache (IPv4 only). | disable |
| **webcache-https** | Enable or disable the web cache for HTTPS (IPv4 only). | none |
| **webproxy-forward-** **server** | Select the webproxy forward server (IPv4 only). | none |
| **webproxy-profile** | Select the webproxy profile (IPv4 only). | none |

<!-- page 483 -->

<!-- page 484 -->

<!-- page 485 -->

<!-- page 486 -->

### Create a new security virtual wire pair policy

This section describes how to create virtual wire pair policies. Before you can create a policy, you must create a virtual wire pair. See Configuring virtual wire pairs on page 910.

<!-- page 487 -->

You can create a security virtual wire pair policy in a policy package that is set to *Policy-based*. If the policy package is set to *Profile-based*, see Create a new firewall virtual wire pair policy on page 473.

See Virtual wire pair in the FortiOS Administration Guide for more information about virtual wire pairs and virtual wire pair policies.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

**To create a new security virtual wire pair policy:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package in which you will be creating the new policy, select *Security Virtual* *Wire Pair Policy*. **4.** Click *Create New*. **5.** Enter the following information:

| **Option** | **Description** |
|---|---|
| **ID** | Enter a unique number as the policy ID, or use the default (0) to automatically assign a policy ID. Policy IDs can be up to a maximum of 9 digits in length. Once a policy ID has been configured it cannot be changed. |
| **Name** | Enter a unique name for the policy. Each policy must have a unique name. |
| **Virtual Wire Pair Interface** | Select one or more virtual wire pair interfaces. This field is required.. |
| **Virtual Wire Pair** | Select an arrow to indicate the flow of traffic between the ports in the selected *Virtual Wire Pair Interface*. |
| **Source** | Select the source address, address groups, virtual IPs, virtual IP groups, user, user groups, and FSSO groups. |
| **Destination** | Select the destination address, address groups, virtual IPs, virtual IP groups, and services. |
| **Schedule** | Select a one-time schedule, recurring schedule, or schedule group. |
| **Service** | Select the service. Select *App Default* or *Specify*. If *Specify* is selected, select the Service. |
| **Application** | Select applications. |
| **URL Category** | Select URL categories. |
| **Action** | Select an action for the policy to take: *DENY* or *ACCEPT*. |
| **Log Traffic** | When the *Action* is *DENY*, select *Log Violation Traffic* to log violation traffic. |
| **Option** | **Description** |
|  | When the *Action* is *ACCEPT*, select one of the following options: • *No Log* • *Log Security Events* • *Log All Sessions* Select whether to generate logs when the session starts. |
| **Protocol Options** | Select protocol options profiles for handling protocol-specific traffic. This option is available when the *Action* is *ACCEPT*. |
| **Security Profiles** | Select to add security profiles or profile groups. This option is available when the *Action* is *ACCEPT*. If *Use Standard Security Profiles* is selected, the following standard security profile types can be added: • AntiVirus Profile • Web Filter Profile • IPS Profile • Email Filter • File Filter Profile If *Use Security Profile Group* is selected, select the *Profile Group*. |
| **Comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. |
| **Advanced Options** | Configure advanced options, see Advanced options below. For more information on advanced option, see the *FortiOS CLI* *Reference*. |
| **Change Note** | Add a description of the changes being made to the policy. This field is required. |

<!-- page 488 -->

**6.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

**Advanced options**

| **Option** | **Description** | **Default** |
|---|---|---|
| **application-list** | Select …an existing application list. | none |
| **comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. A comment added here will overwrite the comment added in the above *Comments* field. | none |
| **dlp-profile** | Select an existing data loss prevention (DLP) profile. | none |
| **dnsfilter-profile** | Select an existing DNS filter profile. | none |
| **Option** | **Description** | **Default** |
| **dstaddr-negate** | Enable to negate the values set in *IPv4 Destination Address* and *IPv6 Destination Address*. | disable |
| **global-label** | Set the label for the policy to be displayed when the GUI is in *Global View* mode. | none |
| **icap-profile** | Select an existing Internet Content Adaptation Protocol (ICAP) profile. | none |
| **internet-service-** **negate** | When enabled, Internet services match against any Internet service except the selected Internet service. | disable |
| **internet-service-src-** **negate** | Enables or disables the use of Internet Services in source for this policy. If enabled, `internet-service-src` specifies what the service must NOT be. | disable |
| **internet-service6** | Enable or disable the use of IPv6 internet services for this policy. If enabled, the destination address and service set in the policy are not used. | disable |
| **internet-service6-** **custom** | Select a custom IPv6 internet service. | none |
| **internet-service6-** **custom-group** | Select a custom IPv6 internet service group. | none |
| **internet-service6-** **group** | Select an IPv6 internet service group. | none |
| **internet-service6-** **name** | Select an IPv6 internet service. | none |
| **internet-service6-** **negate** | Enable to negate the source IPv6 internet service set in this policy. | disable |
| **internet-service6-src** | Enable or disable use of the IPv6 internet services in the source for this policy. If enabled, the source address is not used. | disable |
| **internet-service6-src-** **custom** | Select the custom IPv6 internet service source. | none |
| **internet-service6-src-** **custom-group** | Select the custom IPv6 source group. | none |
| **internet-service6-src-** **group** | Select the IPv6 source group. | none |
| **internet-service6-src-** **name** | Select the IPv6 source. | none |
| **internet-service6-src-** **negate** | Enable to negate the value set in `internet-service6-src`. | disable |
| **Option** | **Description** | **Default** |
| **nat46** | Enable or disable NAT46. | disable |
| **nat64** | Enable or disable NAT64. | disable |
| **sctp-filter-profile** | Select an existing stream control transmission protocol (SCTP) filter profile. | none |
| **send-deny-packet** | Enable or disable sending a reply packet when a session is denied or blocked by this policy. | disable |
| **service-negate** | Enable or disable negation of the selected *Service*. | disable |
| **srcaddr-negate** | Enable or disable negation of the *IPv4 Source Address* or *IPv6* *Source Address* address. | disable |
| **ssh-filter-profile** | Select an existing SSH filter profile. | none |
| **ssl-ssh-profile** | Select an existing SSL SSH profile. | no-inspection |
| **utm-status** | Enable or disable the Unified Threat Management status. | disable |
| **uuid** | Enter the universally unique identifier (UUID). This value is automatically assigned but can be manually reset. | 00000000-0000- 0000-0000- 000000000000 |
| **voip-profile** | Select an existing VOIP profile. | None |

<!-- page 489 -->

<!-- page 490 -->

### Create a new proxy policy

This section describes how to create web, FTP, WAN optimization (WANOpt), and ZTNA proxy policies.

Proxy policies are also supported in Policy Blocks. See Creating proxy policies in policy blocks on page 560.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

In earlier versions, ZTNA rules were special proxy policies that controlled access to the ZTNA servers, and they could be configured from the *Policy & Objects > Policy Packages > ZTNA Rules*. However, on this version and above, ZTNA rules are now configured as a proxy policy by selecting the *ZTNA* proxy type in *Policy & Objects > Policy Pagackages > Proxy Policy.*

**To create a new firewall policy:**

**1.** Go to *Policy & Objects > Policy Packages*. **2.** In the tree menu for the policy package in which you will be creating the new policy, select *Firewall Policy*. **3.** Click *Create New*.

<!-- page 491 -->

**4.** Enter the following information:

| **Option** | **Description** |
|---|---|
| **Name** | Enter a unique name for the policy. Each policy must have a unique name. |
| **Explicit Proxy Type** | Select the explicit proxy type: *Explicit Web*, *Transparent Web*, *FTP*, or *WAN Optimize*. |
| **Incoming Interface** | Click the field then select interfaces. Click the remove icon to remove interfaces. This option is only available when the proxy type is set to *Transparent* *Web*. |
| **Outgoing Interface** | Select outgoing interfaces in the same manner as *Incoming Interface*. |
| **Source** | Select source aaddresses, address groups, virtual IPs, and virtual IP groups. |
| **Security Posture Tag** | For ZTNA proxy policies, select the security posture tags and tag groups. See Zero Trust Network Access (ZTNA) objects on page 640. This option is only available when the proxy type is set to *ZTNA*. |
| **Destination** | Select destination addresses, address groups, virtual IPs, and virtual IP groups. |
| **ZTNA Server** | For ZTNA proxy policies, select a ZTNA server. See Configuring a ZTNA server. This option is only available when the proxy type is set to *ZTNA*. |
| **Service** | Select services and service groups from the object selector pane. |
| **Schedule** | Select a one-time schedule, recurring schedule, or schedule group. |
| **Action** | Select an action for the policy to take: *Deny*, *Accept*, or *Redirect*. *Redirect* is only available when the proxy type is set to *Explicit Web* or *Transparent Web*. |
| **Log Allowed Traffic** | Select one of the following options: • *No Log* • *Log Security Events* • *Log All Sessions* If logging is set to *Log All Sessions*, select whether to generate logs when the session starts. This option is available when the *Action* is *Accept*. |
| **Log Violation Traffic** | Select to log violation traffic. This option is available when the *Action* is *Deny*. |
| **Display Disclaimer** | Set the Display Disclaimer: *Disable*, *By Domain*, *By Policy*, or *By User*. Optionally, if enabled, select a custom message in the *Customize* *Messages* field. This option is available when the *Action* is *Accept*. |
| **Option** | **Description** |
| **Security Profiles** | Select to add security profiles or profile groups. If *Use Standard Security Profiles* is selected the following profile types can be added: • Antivirus Profile • Web Filter Profile (not available when the proxy type is set to *FTP*) • Video Profile Filter • Application Control (not available when the proxy type is set to *FTP*) • IPS Profile (not available when the proxy type is set to *FTP*) • File Filter Profile • ICAP (not available when the proxy type is set to *FTP*) • Web Application Firewall (not available when the proxy type is set to *FTP*) In *Protocol Options*, select a protocol options group. If *Use Security Profile Group* is selected, select the *Profile Group*. This option is available when the *Action* is *Accept*. |
| **SSL/SSH Inspection** | Select one of the following options for SSL/SSH Inspection: • certificate-inspection • custom-deep-inspection • deep-inspection • no-inspection This option is not available when the *Security Profiles Profile Type* is set to *Use Security Profile Group*. |
| **Redirect URL** | Enter the redirect URL. This option is only available when the *Action* is *Redirect*. When the *Action* is *Redirect*, this field is required. |
| **Web Proxy Forwarding** **Server** | Select a web proxy forwarding server. This option is not available when the proxy type is set to *FTP*. |
| **Comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. |
| **Advanced Options** | Configure advanced options, see Advanced options below. For more information on advanced option, see the *FortiOS CLI* *Reference*. |
| **Change Note** | Add a description of the changes being made to the policy. This field is required. |

<!-- page 492 -->

**5.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

<!-- page 493 -->

**Advanced options**

| **Option** | **Description** | **Default** |
|---|---|---|
| **access-proxy** | Select an IPv4 access proxy. | none |
| **access-proxy6** | Select an IPv6 access proxy. | none |
| **block-notification** | Enable or disable block notification. | disable |
| **device-ownership** | Enable or disable ownership enforcement at the policy level. | disable |
| **dlp-profile** | Select an existing data loss prevention (DLP) profile. | none |
| **dstaddr-negate** | Enable or disable negation of the values set in *Destination*. | disable |
| **global-label** | Enter the label for the policy to be displayed when the GUI is in *Global View* mode. | none |
| **http-tunnel-auth** | Enable or disable HTTP tunnel authentication | disable |
| **internet-service-** **negate** | Enable or disable negation of the internet service. | disable |
| **label** | Set the label for the policy to be displayed in the VDOM. | none |
| **sctp-filter-profile** | Select an existing stream control transmission protocol (SCTP) filter profile. | none |
| **service-negate** | Enable or disable negation of the service specified in *Service*. | disable |
| **session-ttl** | Session TTL for sessions accepted by this policy (300 - 6040800 seconds, 0 = use system default). | 0 |
| **srcaddr-negate** | Enable or disable negation of the source address. | disable |
| **ssh-filter-profile** | Select an existing SSH filter profile. | none |
| **ssh-policy-redirect** | Enable or disable SSH policy redirect. | disable |
| **transparent** | Enable or disable using the IP address of the client to connect to the server. | disable |
| **uuid** | Enter the universally unique identifier (UUID). This value is automatically assigned but can be manually reset. | 00000000-0000- 0000-0000- 000000000000 |
| **webcache** | Enable or disable web cache. | disable |
| **webcache-https** | Enable or disable web cache for HTTPS. | disable |
| **webproxy-profile** | Select a webproxy profile. | none |
| **ztna-ems-tag** | Select ZTNA EMS tags. | none |
| **ztna-tags-match-** **logic** | Set the logic used for matching security posture tags. The available options are **and** and `or`. | or |

<!-- page 494 -->

### Create a new central SNAT policy

Central SNAT (source NAT) enables you to define and control (with more granularity) the address translation performed by the FortiGate unit. With the NAT table, you can define the rules which dictate the source address or address group and which IP pool the destination address uses.

While similar in functionality to IP pools, where a single address is translated to an alternate address from a range of IP addresses, with IP pools there is no control over the translated port. When using the IP pool for source NAT, you can define a fixed port to guarantee the source port number is unchanged. If no fixed port is defined, the port translation is randomly chosen by the FortiGate unit. With the central NAT table, you have full control over both the IP address and port translation.

The FortiGate unit reads the NAT rules in a top-down methodology, until it hits a matching rule for the incoming address. This enables you to create multiple NAT policies that dictate which IP pool is used based on the source address. The NAT policies can be rearranged within the policy list as well. NAT policies are applied to network traffic after a security policy.

If NGFW mode is policy-based, then it is assumed that central NAT (specifically SNAT) is enabled implicitly.

See Central SNAT in the FortiOS Administration Guide for more information about central SNAT.

Central SNAT does not support *Section View*.

*Central NAT* must be enabled when creating or editing the policy package for this option to be available in the tree menu. See Create new policy packages on page 428. *Central SNAT* must also be enabled in *Feature Visibility* for the option to be visible in the tree menu. On the *Policy & Objects* tab, from the *Tools* menu, select *Feature Visibility*. In the *Policy* section, select the *Central SNAT* check box to display this option.

**To create a new central SNAT policy:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package in which you will be creating the new policy, select *Firewall Policy*. **4.** Click *Create New*. **5.** Enter the following information:

| **Option** | **Description** |
|---|---|
| **Type** | Select whether to perform SNAT on IPv4 or IPv6. |
| **Incoming Interface** | Click the field then select interfaces. Click the remove icon to remove interfaces. New objects can be created by clicking the *Create New* icon in the *Object Selector* frame. See Creating objects on page 575 for more information. |
| **Outgoing Interface** | Select outgoing interfaces in the same manner as *Incoming Interface*. |
| **Option** | **Description** |
| **Source Address** | Select source addresses, address groups, virtual IPs, and virtual IP groups. |
| **Destination Address** | Select destination addresses, address groups, virtual IPs, and virtual IP groups. |
| **NAT** | Select to enable NAT.If enabled, select *NAT*, *NAT46*, or *NAT64*. If *Type* is set to *IPv4*, *NAT64* is not available. If *Type* is set to *IPv6*, *NAT46* is not available. |
| **IP Pool Configuration** | If *NAT* is selected, select *Use Outgoing Interface Address* or *Use* *Dynamic IP Pool*. |
| **Protocol** | Select the protocol: *ANY*, *TCP*, *UDP*, *SCTP*, or *Specify*. If *Specify* is selected, specify the protocol number. This option is only available when *NAT* is selected. |
| **Explicit Port Mapping** | Enable or disable port mapping, then set the *Original Source Port* to match. Choose an original source port from one to 65535. The NAT'd port will be chosen by the FortiGate based on the IP Pool configuration. Explicit port mapping cannot apply to some protocols which do not use ports, such as ICMP. When enabling a NAT policy which uses Explicit port mapping, always consider that ICMP traffic will not match this policy. When using IP Pools, only the Overload type IP Pool allows Explicit port mapping. When Explicit port mapping is applied, you must define an original source port range and a translated sort port range. The source port will map one to one with the translated port. See Dynamic SNAT in the FortiOS Administration Guide for more information about how each IP pool type works. |
| **Comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. |
| **Advanced Options** | Configure advanced options, see Advanced options below.For more information on advanced option, see the *FortiOS CLI Reference*. |
| **Change Note** | Add a description of the changes being made to the policy. This field is required. |

<!-- page 495 -->

**6.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

**Advanced options**

| **Option** | **Description** | **Default** |
|---|---|---|
| **uuid** | Enter the universally unique identifier (UUID). This value is automatically assigned but can be manually reset. | 00000000-0000- 0000-0000- 000000000000 |

<!-- page 496 -->

### Create a new central DNAT or IPv6 central DNAT policy

Destination NAT (DNAT) is typically applied to traffic from the Internet that is going to be directed to a server on a network behind the FortiGate device. The actual address of the internal network is hidden. When a request is received, FortiGate checks the NAT table and determines if the destination IP address for incoming traffic must be changed using DNAT.

DNAT must take place before routing so that the unit can route packets to the correct destination.

DNAT policies can be created, or imported from Virtual IP (VIP) objects. Virtual servers can also be imported from ADOM objects to DNAT policies. DNAT policies are automatically added to the Virtual IP (VIP) object table (*Firewall Objects > Virtual IPs*) when they are created.

VIPs can be edited from either the DNAT or VIP object tables by double-clicking on the VIP, right-clicking on the VIP and selecting *Edit*, or selecting the VIP and clicking *Edit* in the toolbar. The network type cannot be changed. DNAT policies can also be copied, pasted, cloned, and moved using the right-click or *Edit* menus.

Deleting a DNAT policy does not delete the corresponding VIP object, and a VIP object cannot be deleted if it is in the DNAT table.

DNAT policies support overlapping IP address ranges; VIPs do not. DNAT policies do not support VIP groups.

See Destination NAT in the FortiOS Administration Guide for more information.

Central DNAT does not support *Section View*.

*Central NAT* must be enabled when creating or editing the policy package for this option to be available in the tree menu. See Create new policy packages on page 428. *Central DNAT* must be enabled in *Feature Visibility* as well for the option to be visible in the tree menu. On the *Policy & Objects* tab, from the *Tools* menu, select *Feature Visibility*. In the *Policy* section, select the *Central DNAT* check box to display this option.

**To create a new central DNAT policy:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package in which you will be creating the new policy, select *Firewall Policy*. **4.** Click *Create New*. **5.** Enter the following information:

| **Option** | **Description** |
|---|---|
| **Name** | Enter a unique name for the policy. Each policy must have a unique name. |
| **Comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. |
| **Color** | Select a color. This color will be used to indentify this DNAT in the fabric view. |
| **Status** | Enable or disable the policy. |
| **Option** | **Description** |
|  | This option is not available for IPv6 policies. |
| **Interface** | Select an interface. |
| **Configure Default Value** | Enable or disable the default value. |
| **Type** | Select the network type: *Static NAT*, *DNS Translation*, *FQDN*, or *Load* *balance*. This option is only available when *Configure Default Value* is enabled. For IPv6 policies, only *Static NAT* is available. |
| **External IP Address/Range** | Enter the start and end external IP addresses in the fields. If there is only one address, enter it in both fields. This option is only available when *Configure Default Value* is enabled and the network type is not *FQDN*. |
| **Mapped IP [v4/v6]** **Address/Range** | Enter the mapped IP address or address range. These options are only available when *Configure Default Value* is enabled and the network type is not *FQDN*. For IPv6 policies, select Use Embedded to use the lower 32 bits of the external IPv6 address as the mapped IPv4 address. |
| **External IP Address** | Enter the external IP address. This option is only available when *Configure Default Value* is enabled and the network type is *FQDN*. |
| **Mapped Address** | Select the mapped address. This option is only available when *Configure Default Value* is enabled and the network type is *FQDN*. |
| **Source Interface Filter** | Select a source interface filter. This option is only available when *Configure Default Value* is enabled. |
| **Optional Filters** | Enable or disable optional filters. This option is only available when *Configure Default Value* is enabled. |
| **Source Address** | If *Optional Filters* is enabled, add source IP, range, or subnet filters. Multiple filters can be added using the *Add* icon. |
| **Services** | If *Optional Filters* is enabled, enable or disable and then select services. |
| **Port Forwarding** | Enable or disable port forwarding and then configure the ports to map. This option is only available when *Configure Default Value* is enabled. |
| **Protocol** | If *Port Forwarding* is enabled, select the protocol: *TCP*, *UDP*, *SCTP*, or *ICMP*. *ICMP* is not available for IPv6 policies. |
| **External Service Port** | If *Port Forwarding* is enabled, enter the external service port. This option is not available when *Protocol* is *ICMP*. |
| **Map to [IPv4/IPv6] Port** | If *Port Forwarding* is enabled, enter the map to port. This option is not available when *Protocol* is *ICMP*. |
| **Option** | **Description** |
| **Enable ARP Reply** | Select to enable address resolution protocol (ARP) reply. This option is only available when *Configure Default Value* is enabled. |
| **Add To Groups** | Select the groups to which the virtual IP should be added. |
| **Advanced Options** | Configure advanced options, see Advanced options below. For more information on advanced option, see the *FortiOS CLI* *Reference*. |
| **Per-Device Mapping** | Enable or disable per-device mapping. If multiple imported VIP objects have the same name but different details, the object type will become *Dynamic Virtual IP*, and the per- device mappings will be listed here. Mappings can also be manually added, edited, and deleted as needed. |
| **Change Note** | Add a description of the changes being made to the policy. This field is required. |

<!-- page 497 -->

<!-- page 498 -->

**6.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

**To import VIPs from the VIP object table:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy &Objects > Policy Packages*. **3.** In the tree menu for the policy package, click *Central DNAT*. **4.** Click *Import* in the toolbar. The *Import* dialog box will open. **5.** Select the VIP object or objects that need to be imported. If necessary, use the search box to locate specific objects. **6.** Click *OK* to import the VIPs to the *Central DNAT* table.

**Advanced options**

| **Option** | **Description** | **Default** |
|---|---|---|
| **add-nat46-route** | Enable or disable adding NAT46 to a route. This option is not available for IPv6 policies. | enable |
| **add-nat64-route** | Enable or disable adding NAT64 to a route. This option is only available for IPv6 policies. | enable |
| **dns-mapping-ttl** | Enter time-to-live for DNS response, from 0 to 604 800. Set to to 0 to use the DNS server's response time. This option is not available for IPv6 policies. | 0 |
| **extaddr** | Select an external FQDN. This option is not available for IPv6 policies. | None |
| **Option** | **Description** | **Default** |
| **gratuitous-arp-** **interval** | Set the time intervalin seconds between sending of gratuitous address resolution protocol (ARP) packets by a virtual IP. Set to 0 to disable this feature. Set from 5 to 8640000 seconds to enable This option is not available for IPv6 policies. | 0 |
| **http-cookie-age** | Set the time in minutes that client web browsers should keep a cookie. Set to 0 for no time limit. | 60 |
| **http-cookie-domain** | Enter the domain name to which cookie persistence should apply. | none |
| **http-cookie-domain-** **from-host** | Enable or disable use of the HTTP cookie domain from the `host` field in HTTP. | disable |
| **http-cookie-** **generation** | Set the generation of HTTP cookies to be accepted. The exact value is not important, only that it is different from any generation that has already been used. Changing this value invalidates all existing cookies. | 0 |
| **http-cookie-path** | Specify the path to which cookie persistence is limited. | none |
| **http-cookie-share** | Configure to control the sharing of cookies across virtual servers. Using `same-ip` means that any cookie generated by one virtual server can be used by another virtual server in the same virtual domain. Disable stops cookie sharing between virtual servers. | same-ip |
| **http-ip-header** | For HTTP multiplexing, enable or disable to add teh original client IP address in the `X-Forwarded-For` HTTP header. | disable |
| **http-ip-header-name** | For HTTP multiplexing, enter a custom HTTP header name. The original client IP address is added to this header. If empty, `X-Forwarded-For` is used. | none |
| **http-multiplex** | Enable or disable HTTP multiplexing. | disable |
| **http-redirect** | Enable or disable redirection of HTTP to HTTPS. | disable |
| **https-cookie-secure** | Enable or disable verification that HTTPS cookies are secure. | disable |
| **id** | Enter a unique number as the policy ID, or use the default (0) to automatically assign a policy ID. Policy IDs can be up to a maximum of 9 digits in length. Once a policy ID has been configured it cannot be changed. | 0 |
| **ldbd-method** | Select the method used to distribute sessions to real servers. | static |
| **max-embryonic-** **connections** | Set the maximum number of incomplete connections, from 0 to 100000. | 1000 |
| **Option** | **Description** | **Default** |
| **monitor** | Select the health check monitor to use when polling to determine a virtual server's connectivity status. | none |
| **nat-source-vip** | Enable or disable forcing the source NAT mapped IP to the external IP for all traffic. | disable |
| **nat44** | Enable or disable NAT44. This option is not available for IPv6 policies. | enable |
| **nat46** | Enable or disable NAT46. This option is not available for IPv6 policies. | disable |
| **nat64** | Enable or disable NAT64. This option is only available for IPv6 policies. | enable |
| **nat66** | Enable or disable NAT66. This option is only available for IPv6 policies. | disable |
| **outlook-web-access** | Enable to add the `Front-End-Https` header for Microsoft Outlook Web Access. | disable |
| **persistence** | Configure the method used to ensure that clients connect to the same server every time they make a request that is part of the same session. | none |
| **portmapping-type** | Select the port mapping type, either `1-to-1` or `m-to-n` (many to many). This option is not available for IPv6 policies. | 1-to-1 |
| **server-type** | Select the protocol to be load balanced by the virtual server (also called the server load balance virtual IP). | none |
| **ssl-accept-ffdhe-** **groups** | Enable or disable using the FFDHE cipher suite for SSL key exchange. | enable |
| **ssl-algorithm** | Set the permitted encryption algorithms for SSL sessions according to encryption strength: • `high`: permit only high encryption algorithms: AES or 3DES. • `medium`: permit high or medium (RC4) algorithms. • `low`: permit high, medium, or low (DES) algorithms. • `custom`: only allow some preselected cipher suites to be used. | high |
| **ssl-certificate** | Select the certificate to use for SSL handshake. | none |
| **ssl-client-fallback** | Enable or disable support for preventing downgrade attacks on client connections. | enable |
| **ssl-client-rekey-count** | Set the maximum length of data in MB before triggering a client rekey. Set to 0 to disable. | 0 |
| **Option** | **Description** | **Default** |
| **ssl-client-** **renegotiation** | Select the SSL secure renegotiation policy. • `allow`: allow, but do not require secure renegotiation. • `deny`: do not allow renegotiation. • `secure`: require secure renegotiation. | allow |
| **ssl-client-session-** **state-max** | Set the maximum number of SSL session states to keep between the client and FortiGate, from 0 to 100000. | 1000 |
| **ssl-client-session-** **state-timeout** | Set the number of minutes to keep the SSL session states between the client and FortiGate, from 1 to 14400. | 30 |
| **ssl-client-session-** **state-type** | Select the method to use to expire SSL sessions between the client and FortiGate. • `both`: expire SSL session states when either `ssl-client-` `session-state-max` or `ssl-client-session-state-` `timeout` is exceeded, regardless of which occurs first. • `count`: expire SSL session states when `ssl-client-` `session-state-max` is exceeded. • `disable`: expire all SSL session states. • `time`: expire SSL session states when `ssl-client-` `session-state-timeout` is exceeded. | both |
| **ssl-dh-bits** | Select the number of bits used in the Diffie-Hellman exchange for RSA encryption of the SSL connection: `768`, `1024`, `1536`, `2048`, `3072`, or `4096`. | 2048 |
| **ssl-hpkp** | Enable or disable including HPKP header in the response. | disable |
| **ssl-hpkp-age** | Set the number of seconds that the client should honor the HPKP setting (60 - 157680000). | 5184000 |
| **ssl-hpkp-backup** | Select the certificate used to generate the backup HPKP pin from. | none |
| **ssl-hpkp-include-** **subdomains** | Enable or disable indicating that the HPKP header applies to all subdomains. | disable |
| **ssl-hpkp-primary** | Select the certificate used to generate the primary HPKP pin from. | none |
| **ssl-hpkp-report-uri** | Set the URL to report HPKP violations to (maximum size = 255). | none |
| **ssl-hsts** | Enable or disable including HSTS header in response. | disable |
| **ssl-hsts-age** | Set the number of seconds that the client should honour the HSTS setting (60 - 157680000). | 5184000 |
| **ssl-hsts-include-** **subdomains** | Enable or disable indicating that the HSTS header applies to all subdomains. | disable |
| **Option** | **Description** | **Default** |
| **ssl-http-location-** **conversion** | Enable to replace HTTP with HTTPS in the reply’s `Location` HTTP header field. | disable |
| **ssl-http-match-host** | Enable or disable HTTP host matching for location conversion. | disable |
| **ssl-max-version** | Select the highest version of SSL/TLS to allow in SSL sessions: `ssl-3.0`, `tls-1.0`, `tls-1.1`, `tls-1.2`, or `tls-1.3`. | tls-1.3 |
| **ssl-min-version** | Select the lowest version of SSL/TLS to allow in SSL sessions: `ssl-3.0`, `tls-1.0`, `tls-1.1`, `tls-1.2`, or `tls-1.3`. | tls-1.1 |
| **ssl-mode** | Select the method to use for SSL offloading between the client and FortiGate (`half`) or from the client to FortiGate and from FortiGate to the server (`full`). | half |
| **ssl-pfs** | Select the cipher suites that can be used for SSL perfect forward secrecy (PFS): • `allow`: allow use of any cipher suite so PFS may or may not be used depending on the cipher suite selected. • `deny`: allow only non-Diffie-Hellman cipher suites, so PFS is not applied. • `require`: allow only Diffie-Hellman cipher suites, so PFS is applied. This setting applies to both client and server sessions. | require |
| **ssl-send-empty-frags** | Enable or disable sending empty fragments to avoid CBC IV attacks (SSL 3.0 and TLS 1.0 only). This setting may need to be disabled for compatibility with older systems. | enable |
| **ssl-server-algorithm** | Set the permitted encryption algorithms for SSL server sessions according to encryption strength: • `high`: permit only high encryption algorithms: AES or 3DES. • `medium`: permit high or medium (RC4) algorithms. • `low`: permit high, medium, or low (DES) algorithms. • `custom`: only allow some preselected cipher suites to be used. • `client`: Use the same encruption algorithms for both client and server sessions. | client |
| **ssl-server-max-** **version** | Select the highest version of SSL/TLS to allow in SSL server sessions: `client`, `ssl-3.0`, `tls-1.0`, `tls-1.1`, `tls-1.2`, or `tls-1.3`. | client |
| **ssl-server-min-** **version** | Select the lowest version of SSL/TLS to allow in SSL server sessions: `client`, `ssl-3.0`, `tls-1.0`, `tls-1.1`, `tls-1.2`, or `tls-1.3`. | client |
| **Option** | **Description** | **Default** |
| **ssl-server-session-** **state-max** | Set the maximum number of FortiGate to server SSL session states to keep, from 0 to 100000. | 100 |
| **ssl-server-session-** **state-timeout** | Set the number of minutes to keep FortiGate to server SSL session states, from 1 to 14400. | 60 |
| **ssl-server-session-** **state-type** | Select the method to use to expire FortiGate to server SSL sessions: • `both`: expire SSL session states when either `ssl-client-` `session-state-max` or `ssl-client-session-state-` `timeout` is exceeded, regardless of which occurs first. • `count`: expire SSL session states when `ssl-client-` `session-state-max` is exceeded. • `disable`: expire all SSL session states. • `time`: expire SSL session states when `ssl-client-` `session-state-timeout` is exceeded. | both |
| **uuid** | Enter the universally unique identifier (UUID). This value is automatically assigned but can be manually reset. | 00000000-0000- 0000-0000- 000000000000 |
| **weblogic-server** | Enable or disable adding an HTTP header to indicate SSL offloading for a WebLogic server. | disable |
| **websphere-server** | Enable or disable adding an HTTP header to indicate SSL offloading for a WebSphere server. | disable |

<!-- page 499 -->

<!-- page 500 -->

<!-- page 501 -->

<!-- page 502 -->

<!-- page 503 -->

### Create a new DoS policy

This section describes how to create denial of service (DoS) policies.

See DoS policy in the FortiOS Administration Guide for more information.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

**To create a new DoS policy:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package, click *IPv4 DoS Policy* or *IPv6 DoS Policy*. **4.** Click *Create New*.

<!-- page 504 -->

**5.** Enter the following information:

| **Option** | **Description** |
|---|---|
| **Name** | Enter a unique name for the policy. Each policy must have a unique name. |
| **Interface** | Click the field then select interfaces. Click the remove icon to remove interfaces. |
| **Source** | Select source addresses, address groups, virtual IPs, and virtual IP groups. |
| **Destination** | Select the destination address or address group. This is the address that the traffic is addressed to. It must be an address that is associated with the firewall instance. For example, it could be an interface address, a secondary IP address, or the address assigned to a VIP address. |
| **Service** | Select services and service groups. |
| **L3/L4 Anomalies** | Configure the anomalies: *Logging* Enable or disable logging for the anomaly. Anomalous traffic will be logged when the action is Block or Monitor. *Action* Select the action to take when the threshold is reached: • *Disable*: Do not scan for the anomaly. • *Block*: Block the anomalous traffic. • *Monitor*: Allow the anomalous traffic but record a log message if logging is enabled. *Threshold* Set the number of detected instances per minute that triggers the anomaly action. *Quarantine* Select which system quarantine to use for blocked anomalous traffic. This setting is set to *None* by default. Click *None* in the Quarantine column to configure quarantine settings: • *None*: Disable quarantine. • *Attacker*: Block all traffic from the attacker's IP address, and add the attacker's IP address to the banned user list. • *Expiry*: Set the duration of the quarantine, in days, hours, and minutes. • *Log*: Enable/disable quarantine logging. See below for descriptions of each anomaly type. |

| *Logging* | Enable or disable logging for the anomaly. Anomalous traffic will be logged when the action is Block or Monitor. |
|---|---|
| *Action* | Select the action to take when the threshold is reached: • *Disable*: Do not scan for the anomaly. • *Block*: Block the anomalous traffic. • *Monitor*: Allow the anomalous traffic but record a log message if logging is enabled. |
| *Threshold* | Set the number of detected instances per minute that triggers the anomaly action. |
| *Quarantine* | Select which system quarantine to use for blocked anomalous traffic. This setting is set to *None* by default. Click *None* in the Quarantine column to configure quarantine settings: • *None*: Disable quarantine. • *Attacker*: Block all traffic from the attacker's IP address, and add the attacker's IP address to the banned user list. • *Expiry*: Set the duration of the quarantine, in days, hours, and minutes. • *Log*: Enable/disable quarantine logging. |

| **Comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. A comment added here will overwrite the comment added in the above *Comments* field. |
|---|---|

<!-- page 505 -->

| **Option** | **Description** |
|---|---|
| **Change Note** | Add a description of the changes being made to the policy. This field is required. |

> **L3 Anomalies**

| **Anomaly** | **Description** | **Default Threshold** |
|---|---|---|
| **ip_src_session** | If the number of concurrent IP connections from one source IP address exceeds the configured threshold value, the action is executed. | 5000 concurrent sessions. |
| **ip_dst_session** | If the number of concurrent IP connections to one destination IP address exceeds the configured threshold value, the action is executed. | 5000 concurrent sessions. |

> **L4 Anomalies**

| **Anomaly** | **Description** | **Default Threshold** |
|---|---|---|
| **tcp_syn_flood** | If the SYN packet rate of new TCP connections, including retransmission, to one destination IP address exceeds the configured threshold value, the action is executed. An additional *Proxy* action is available for this anomaly type. The anomalous traffic will be buffered and scanned when the complete file is downloaded. The *Proxy* action is only available on these platforms: FGC_3000D, FGC_3100D, FGC_3200D, FGC3700D, FGC3700DX, FGC_5001D, FGT_1500D, FGT_3000D, FGT_3100D, FGT_3200D, FGT3700D, FGT3700DX, and FGT_5001D. | 2000 packets per second. |
| **tcp_port_scan** | If the SYN packet rate of new TCP connections, including retransmission, from one source IP address exceeds the configured threshold value, the action is executed. | 1000 packets per second. |
| **tcp_src_session** | If the number of concurrent TCP connections from one source IP address exceeds the configured threshold value, the action is executed. | 5000 concurrent sessions. |
| **tcp_dst_session** | If the number of concurrent TCP connections to one destination IP address exceeds the configured threshold value, the action is executed. | 5000 concurrent sessions. |
| **udp_flood** | If the UDP traffic to one destination IP address exceeds the configured threshold value, the action is executed. | 2000 packets per second. |

<!-- page 506 -->

> **L4 Anomalies**

| **Anomaly** | **Description** | **Default Threshold** |
|---|---|---|
| **udp_scan** | If the UDP sessions setup rate originating from one source IP address exceeds the configured threshold value, the action is executed. | 2000 sessions per second. |
| **udp_src_session** | If the number of concurrent UDP connections from one source IP address exceeds the configured threshold value, the action is executed. | 5000 concurrent sessions. |
| **udp_dst_session** | If the number of concurrent UDP connections to one destination IP address exceeds the configured threshold value, the action is executed. | 5000 concurrent sessions. |
| **icmp_flood** | If the number of ICMP packets sent to one destination IP address exceeds the configured threshold value, the action is executed. | 250 packets per second. |
| **icmp_sweep** | If the ICMP sessions setup rate originating from one source IP address exceeds the configured threshold value, the action is executed. | 100 sessions per second. |
| **icmp_src_** **session** | If the number of concurrent ICMP connections from one source IP address exceeds the configured threshold value, the action is executed. | 300 concurrent sessions. |
| **icmp_dst_** **session** | If the number of concurrent ICMP connections to one destination IP address exceeds the configured threshold value, the action is executed. | 1000 concurrent sessions. |
| **sctp_flood** | If the number of SCTP packets sent to one destination IP address exceeds the configured threshold value, the action is executed. | 2000 packets per second. |
| **sctp_scan** | If the number of SCTP sessions originating from one source IP address exceeds the configured threshold value, the action is executed. | 1000 packets per second. |
| **sctp_src_** **session** | If the number of concurrent SCTP connections from one source IP address exceeds the configured threshold value, the action is executed. | 5000 concurrent sessions. |
| **sctp_dst_** **session** | If the number of concurrent SCTP connections to one destination IP address exceeds the configured threshold value, the action is executed. | 5000 concurrent sessions. |

**6.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

### Create a new interface policy

The section describes how to create new IPv4 and IPv6 interface policies.

<!-- page 507 -->

See Interface policies in the FortiOS Administration Guide for more information.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

**To create a new interface policy:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package, click *IPv4 Interface Policy* or *IPv6 Interface Policy*. **4.** Click *Create New*. **5.** Enter the following information:

| **Option** | **Description** |
|---|---|
| **Source > Interface** | Select the source interface. |
| **Source > Address** | Select source addresses, address groups, virtual IPs, and virtual IP groups. |
| **Destination > Address** | Select destination addresses, address groups, virtual IPs, and virtual IP groups. |
| **Service** | Select services and service groups. |
| **Log Traffic** | Select the traffic to log: *No Log*, *Log Security Events*, or *Log All Sessions*. |
| **AntiVirus Profile** | Enable or disable, and then select, the antivirus profile. |
| **Web Filter Profile** | Enable or disable, and then select, the web filter profile. |
| **Application Control** | Enable or disable, and then select, the application control profile. |
| **IPS Profile** | Enable or disable, and then select the IPS profile. |
| **Email Filter Profile** | Enable or disable, and then select, the email filter profile. |
| **Advanced Options** | Configure advanced options, see Advanced options below. For more information on advanced option, see the *FortiOS CLI* *Reference*. |
| **Change Note** | Add a description of the changes being made to the policy. This field is required. |

**6.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

<!-- page 508 -->

**Advanced options**

| **Option** | **Description** | **Default** |
|---|---|---|
| **address-type** | Select | none |
| **comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. | none |
| **dlp-profile** | Select an existing data loss prevention (DLP) profile. | none |
| **dlp-profile-status** | Enable or disable DLP. | disable |
| **dsri** | Enable or disable DSRI. | disable |

### Create a new multicast policy

This section describes how to create a new multicast policy.

Multicasting consists of using a single source to send data to many receivers simultaneously, while conserving bandwidth and reducing network traffic.

See Multicast in the FortiOS Administration Guide for more information about multicasting.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

Starting in FortiManager 7.2.0, up to a maximum of 2560 multicast policies can be created.

**To create a new firewall policy:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package in which you will be creating the new policy, select either *IPv4* *Multicast Policy* or *IPv6 Multicast Policy*. **4.** Click *Create New*. **5.** Enter the following information:

| **Option** | **Description** |
|---|---|
| **Name** | Enter a unique name for the policy. Each policy must have a unique name. |
| **Incoming Interface** | Click the field then select interfaces. Click the remove icon to remove interfaces. New objects can be created by clicking the *Create New* icon in the *Object Selector* frame. See Creating objects on page 575 for more information. |
| **Option** | **Description** |
| **Outgoing Interface** | Select outgoing interfaces in the same manner as *Incoming Interface*. |
| **Source Address** | Select the source firewall address. |
| **Destination Address** | Select the destination multicast addresses. |
| **Action** | Select an action for the policy to take: *ACCEPT* or *DENY*. |
| **Source NAT** | Enable or disable source NAT, then enter the source NAT IP Address. This option is only available when *Action* is *Accept*. |
| **Destination NAT** | Enter the destination NAT IP address. |
| **Protocol Option** | Select a protocol option: *ANY*, *ICMP*, *IGMP*, *TCP*, *UDP*, *OSFP*, or *Others*. |
| **Port Range** | Set the port range. This option is only available when *Protocol Option* is *TCP* or *UDP*. |
| **Protocol Number** | Enter the protocol number, from 1 to 256. This option is only available when *Protocol Option* is *Others*. |
| **Log Traffic** | Enable or disable traffic logging. |
| **Advanced Options** | Configure advanced options, see Advanced options below. For more information on advanced option, see the *FortiOS CLI* *Reference*. |
| **Change Note** | Add a description of the changes being made to the policy. This field is required. |

<!-- page 509 -->

**6.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

**Advanced options**

| **Option** | **Description** | **Default** |
|---|---|---|
| **auto-asic-offload** | Enable or disable policy traffic ASIC offloading. | enable |
| **comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. A comment added here will overwrite the comment added in the above *Comments* field. | none |
| **uuid** | Enter the universally unique identifier (UUID). This value is automatically assigned but can be manually reset. | 00000000-0000- 0000-0000- 000000000000 |
| **traffic-shaper** | Select the traffic shaper to apply to traffic forwarded by the multicast policy. This option is only available in an IPv4 multicast policy. | none |

<!-- page 510 -->

### Create a local-in policy

The section describes how to create new IPv4 and IPv6 local-in policies to control inbound traffic that is going to a FortiGate interface.

Local-in policies can be created in the following ways:

- As policies created in a local policy package.

- As policies added to policy blocks which can be appended to multiple policy packages within the local ADOM.

- As header/footer policies in *Global Database* ADOM policy packages so that they can be applied across multiple ADOMs.

- As header/footer policies added to policy block in the *Global Database* ADOM and applied to multiple Global Database ADOM policy packages.

See Local-in policy in the FortiOS Administration Guide for more information.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

**To create a new local-in policy:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package in which you will be creating the new policy, select *IPv4 Local In* *Policy* or *IPv6 Local In Policy*. **4.** Click *Create New*. **5.** Enter the following information:

| **Option** | **Description** |
|---|---|
| **Interface** | Select the interface. |
| **Source** **Address** | Select source addresses, address groups, virtual IPs, and virtual IP groups. |
| **Destination** **Address** | Select destination addresses, address groups, virtual IPs, and virtual IP groups. |
| **Service** | Select services and service groups. |
| **Schedule** | Select a one-time schedule, recurring schedule, or schedule group. |
| **Action** | Select an action for the policy to take: *DENY* or *ACCEPT*. |
| **HA** **Management** **Interface Only** | Enable to dedicate the interface as an HA management interface. This option is only available for IPv4 policies. |
| **Change Note** | Add a description of the changes being made to the policy. This field is required. |

<!-- page 511 -->

**6.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

### Create a new traffic shaping policy

The section describes how to create new traffic shaping policies.

See Traffic shaping in the FortiOS Administration Guide for more information.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

**To create a new traffic shaping policy:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package in which you will be creating the new policy, select *Traffic Shaping* *Policy*. If you are in the Global Database ADOM, select *Traffic Shaping Header Policy* or *Traffic Shaping* *Footer Policy*. **4.** Click *Create New*. **5.** Enter the following information:

| **Option** | **Description** |
|---|---|
| **IP Version** | Select the IP address version: *IPv4* or *IPv6*. |

| **Name** | Enter a unique name for the policy. Each policy must have a unique name. |
|---|---|

| **Status** | *Enable* or *Disable* this policy. |
|---|---|
| **Comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. |

> **If Traffic Matches:**

| **Source Internet Service** | *Enable or disable source internet service, then select services.* This option is only available when the *IP Version* is *IPv4*. |
|---|---|
| **Source Address** | Select source addresses, address groups, virtual IPs, and virtual IP groups. This option is only available when *Source Internet Service* is off. |
| **Source User** | Select source users. This option is only available when *Source Internet Service* is off. |
| **Source User Group** | Select source user groups. |
| **Option** | **Description** |
|  | This option is only available when *Source Internet Service* is off. |
| **Destination Internet** **Service** | Turn destination internet service on or off, then select services. |
| **Destination Address** | Select destination addresses, address groups, virtual IPs, and virtual IP groups. This option is only available when *Destination Internet Service* is off. |
| **Schedule** | Select a one-time schedule, recurring schedule, or schedule group. |
| **Service** | Select services and service groups. This option is only available when *Destination Internet Service* is off. |
| **Application** | Select applications. |
| **Application Category** | Select application categories. |
| **Application Group** | Select application groups. |
| **URL Category** | Select URL categories. |
| **Type of Service** | Specify the type of service (ToS) hexidecimal value. |
| **Type of Service Mask** | Specify the hexidecimal mask to be matched against the ToS. |

> **Then:**

| **Action** | Select the action to take if traffic matches: *Apply Shaper* or *Assign* *Group*. |
|---|---|
| **Outgoing Interface** | Select outgoing interfaces. |
| **Shared Shaper** | Select a shared traffic shaper. This option is only available when *Action* is set to *Apply Shaper*. |
| **Reverse Shaper** | Select a reverse traffic shaper. This option is only available when *Action* is set to *Apply Shaper*. |
| **Per-IP Shaper** | Select s per-IP traffic shaper. This option is only available when *Action* is set to *Apply Shaper*. |

| **Traffic Shaping Class ID** | Select the shaping class to which this traffic should be assigned. This option is only available when *Action* is set to *Assign Group*. |
|---|---|

| **Differentiated Services** | Enable or disable application of a differentiated services tag to a packet's DiffServ value, then enter the tag. |
|---|---|
| **Differentiated Services** **Reverse** | Enable or disable application of a differentiated services tag to a packet's reverse DiffServ value, then enter the tag. |
| **Advanced Options** | Configure advanced options, see Advanced options below. For more information on advanced option, see the *FortiOS CLI* *Reference*. |
| **Change Note** | Add a description of the changes being made to the policy. This field is required. |

<!-- page 512 -->

<!-- page 513 -->

**6.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

**Advanced options**

| **Option** | **Description** | **Default** |
|---|---|---|
| **srcintf** | Select one or more incoming interfaces. | none |
| **tos-negate** | Enable or disable negation of the ToS value. | disable |
| **uuid** | Enter the universally unique identifier (UUID). This value is automatically assigned but can be manually reset. | 00000000-0000- 0000-0000- 000000000000 |

### Create a new authentication rule

The authentication rule defines the sources and destination that require authentication and what authentication

scheme is applied.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

**To configure an authentication rule:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package in which you will be creating the new policy, select *Authentication* *Rules*. **4.** Click *Create New*. **5.** Enter the following information:

| **Option** | **Description** |
|---|---|
| **Name** | Enter a unique name for the policy. Each policy must have a unique name. |
| **Source Address** | Select source addresses, address groups, virtual IPs, and virtual IP groups. |
| **Protocol** | Select the protocol this rule applies to. |
| **Authentication Scheme** | Select or create a new authentication scheme. For more information on authentication schemes, see the FortiOS Administration Guide. |
| **Option** | **Description** |
| **IP-based Authentication** | Enable or disable IP-based authentication. |
| **SSO Authentication Scheme** | Select or create a new authentication scheme for single sign-on. |
| **Comments** | Add a description of the policy, such as its purpose, or the changes that have been made to it. |
| **Advanced Options** | Configure advanced options, see Advanced options below. For more information on advanced option, see the *FortiOS CLI* *Reference*. |
| **Change Note** | Add a description of the changes being made to the policy. This field is required. |

<!-- page 514 -->

**6.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

**Advanced options**

| **Option** | **Description** | **Default** |
|---|---|---|
| **dstaddr** | Select an IPv4 destination address. Required for web proxy authentication. | none |
| **dstaddr6** | Select an IPv6 destination address. Required for web proxy authentication. | none |
| **srcintf** | Select the incoming (ingress) interface. | none |
| **transaction-based** | Enable or disable transaction-based authentication. | disable |
| **transaction-based** | Enable or disable web authentication cookies. | disable |
| **web-portal** | Enable or disable the web portal for proxy transparent policy | disable |

### Create a new hyperscale policy

In FortiManager, you can create hyperscale policies by configuring the policy package's policy offload level to *Full Offload*. For more information on hyperscale firewalls, see the FortiGate Administration Guide.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

**To use hyperscale policies in a policy package:**

**1.** Go to *Policy & Objects* in supported a ADOM version on FortiManager. **2.** Create a new policy package, or right click an existing policy package from the tree menu, and select *Edit*.

<!-- page 515 -->

**3.** Under the *Policy Offload Level* option, select *Full Offload*, and click *OK*. Hyperscale policy types enabled in *Feature Visibility* are now available in the policy package.

**To configure a hyperscale policy:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package, click the selected hyperscale policy. **4.** Click *Create New*. The *Create New Policy* pane opens. **5.** Configure the hyperscale policy settings:

| **Name** | Enter a name for the policy. |
|---|---|
| **Incoming Interface** | Select the incoming interface. |
| **Outgoing Interface** | Select the outgoing interface. |
| **Source Address** | Select the source address. |
| **Destination Address** | Select the destination address. |
| **Service** | Select services and service groups. |
| **Action** | Select an action for the policy to take: *ACCEPT* or *DENY*. |
| **Comments** | Optionally, enter comments about the policy. |
| **Advanced Options** | Expand to view advanced options for the policy. |

When configuring a *Hyperscale Policy*, there are fields to define IPv4 and IPv6 source addresses and destination addresses.

**6.** Click *OK* to create the policy. By default, policies will be added to the bottom of the list.

### Create a new NAC policy

This section describes how to create a new FortiSwitch network access control (NAC) policy.

You can create a NAC policy that matches devices with the specified criteria, devices belonging to a specified user group, or devices with a specified FortiClient EMS tag. Devices that match the policy are assigned to a specific VLAN or have port-specific settings applied to them.

For more information about NAC, see FortiSwitch network access control in the FortiSwitch Administration Guide.

NAC policies can be created whether the FortiSwitch is in central management mode or per-device management mode, and the changes are saved to the FortiGate database.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

<!-- page 516 -->

**To create a NAC policy:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package in which you will be creating the new policy, select *NAC Policy*. **4.** Click *Create New*. **5.** Enter the following information:

| **Option** | **Description** |
|---|---|
| **Name** | Enter a unique name for the policy. Each policy must have a unique name. This field is required. |
| **Status** | Set the policy to *Enabled* or *Disabled*. |
| **FortiLink Interface** | Use the search field to find and select the FortiLink interface. |
| **FortiSwitch Groups** | Select *All* or *Specify* the FortiSwitch groups. |
| **Description** | Add a description of the policy, such as its purpose, or the changes that have been made to it. |

> **Device Patterns**

| **Category** | Select *Device*, *User*, *EMS Tag* or *Vulnerability*. *Vulnerability* is only available in 7.4 and later ADOMs. For *Device* pattern fields, you can use the wildcard * character when entering the value to be matched. |
|---|---|
| **MAC Address** | Enable or disable matching a MAC address, then enter a MAC address. Only available if *Category* is *Device*. |
| **Hardware Vendor** | Enable or disable matching a hardware vendor, then enter a hardware vendor name. Only available if *Category* is *Device*. |
| **Device Family** | Enable or disable matching a device family, then enter a device family name. Only available if *Category* is *Device*. |
| **Type** | Enable or disable matching a device type, then enter a device type. Only available if *Category* is *Device*. |
| **Operating System** | Enable or disable matching an operating system, then enter an operating system. Only available if *Category* is *Device*. |
| **User group** | Select a user group. Only available if *Category* is *User*. |
| **FortiClient EMS Tag** | Select a FortiClient EMS tag. Only available if *Category* is *EMS Tag*. |
| **Option** | **Description** |
| **Severity** | Configure the severity number (0 = Info, 1 = Low, 2 = Medium, 3 = High, 4 = Critical). Only available if *Category* is *Vulnerability*. |

> **Switch Controller Action**

| **Assign VLAN** | Enable to select a VLAN interface for the switch controller action. |
|---|---|
| **Bounce Port** | Enable or disable the bounce port. |
| **Assign device to dynamic** **address** | Enable to use a dynamic firewall address for matching a device, then select the address. For more information, see To create a dynamic firewall address for the NAC policy. |
| **Wireless Controller Action** |  |
| **Assign VLAN** | Enable to select a VLAN interface for the wireless controller action. |

> **Revision**

| **Change Note** | Add a description of the changes being made to the policy. This field is required. |
|---|---|

<!-- page 517 -->

**6.**  Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

**To create a dynamic firewall address for the NAC policy:**

**1.** Go to *Policy & Objects > Firewall Objects > Addresses*. **2.** Click *Create New*. **3.** From the *Type* dropdown, select *Dynamic*. **4.** For the *Sub Type* field, select *Switch Controller NAC Policy Tag*. **5.** From the *Interface* dropdown, select the FortiLink interface. **6.** Configure the other options, as needed. **7.** Click *OK* to save the dynamic firewall address. You can now use the dynamic firewall address in a NAC policy through the *Assign device to dynamic* *address option*. The dynamic firewall address will be included when the NAC policy is deployed.

### Create a new FortiProxy firewall policy

FortiProxy firewall policies are only available in FortiProxy ADOMs. See FortiProxy ADOMs on page 1191. For more information on configuring a FortiProxy firewall policy, see the FortiProxy Administration Guide on the Fortinet Document Library.

In FortiManager, you can create FortiProxy policies while in a FortiProxy ADOM.

<!-- page 518 -->

**To create a new FortiProxy policy:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for the policy package in which you will be creating the new policy, select *Firewall Policy*. **4.** Click *Create New*.

**5.** Enter the following information:

| **Type** | Select the policy type from *Explicit*, *Transparent*, *FTP*, *SSH Tunnel*, *SSH Proxy*, and *Wanopt*. |
|---|---|
| **Name** | Enter a name for the policy. |
| **Incoming Interface** | Select the incoming interface(s) from the object selector pane. |
| **Outgoing Interface** | Select the outgoing interface(s) from the object selector pane. |
| **Source** | Select the source. |
| **Destination** | Select the destination. |
| **Schedule** | Select the schedule. |
| **Service** | Click the plus icon to add services to the policy, and then add services from the service selector pane. |
| **Action** | Select a policy action. Available actions include *Accept*, *Deny*, *Redirect*, and *Isolate*. Depending on which option is selected, additional settings are available. For more information, see the FortiProxy Administration Guide on the Fortinet Document Library. |
| **Enable Policy Matching** **Pass Through** | Check the box to enable policy matching pass through. |

<!-- page 519 -->

**6.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

### Create a new FortiProxy proxy auto-configuration (PAC) policy

Proxy auto-configuration (PAC) policies are only available in FortiProxy ADOMs. See FortiProxy ADOMs on page 1191. For more information on configuring a PAC policy, see the FortiProxy Administration Guide on the Fortinet Document Library.

**Enable feature visibility**

You must enable the visibility of this feature in *Policy & Objects* before it can be configured. To toggle feature visibility, go to *Policy & Objects > Tools > Feature Visibility*, and add or remove a checkmark for the corresponding feature.

**To create a PAC policy:**

**1.** Ensure that you are in a FortiProxy ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** Select *Firmware Visibility* from the *Tools* dropdown, and add a check mark next to the *PAC Policy* type. **4.** In the tree menu for the policy package in which you will be creating the new policy, select *Firewall Policy*. **5.** Click *Create New*.

**6.** Enter the following information:

| **ID** | Enter a policy ID or leave the field as the default to automatically assign a policy ID. |
|---|---|

<!-- page 520 -->

| **Status** | *Enable* or *Disable* the policy. |
|---|---|
| **Original Address** | Select the original address. |
| **Source Address IPv6** | Optionally, provide the source IPv6 address. |
| **Destination Address** | Select the destination address. |
| **PAC File Name** | The name of the PAC file. |
| **Comments** | Optionally, provide comments. |
| **PAC File Content** | Enter the PAC file content. For more information, see the FortiProxy Administration Guide on the Fortinet Document Library. |

**7.** Click *OK* to create the policy. You can select to enable or disable the policy in the right-click menu. When disabled, a disabled icon will be displayed in the *Seq.#* column to the left of the number. By default, policies will be added to the bottom of the list, but above the implicit policy.

## Editing policies

Policies can be edited in a variety of different way, often directly on the policy list.

**Last modified**

The name of the admin who last modified the policy will be displayed in the *Last Modified* field along with the timestamp.

**To edit a policy:**

Select a policy and select *Edit* from the *Edit* menu, or double-click on a policy, to open the *Edit Policy* pane.

You can also edit a policy inline using the object pane (either the *Object Selector* frame or the *Object* *Configurations* pane when dual pane is enabled), the right-click menu, and by dragging and dropping objects. See Using the object selector on page 521 and Drag and dropping objects on page 522.

The right-click menu changes based on the cell or object that is clicked on. When available, selecting *Add* *Object(s)* opens the *Add Object(s)* dialog box, where one or more objects can be selected to add to the policy, or new objects can be created and then added. Selecting *Remove Object(s)* removes the object from the policy.

**To clone a policy:**

Select a policy, and from the *Edit* menu, select *Clone*. The *Clone Policy* dialog box opens with all of the settings of the original policy. Edit the settings as required and select *OK* to create the clone.

**To reverse clone a policy:**

Select a policy, and from the *Edit* menu, select *Clone Reverse*. Alternatively, you can also select *Clone Reverse* from the right-click context menu.

<!-- page 521 -->

The policy is cloned with the *Incoming Interface* and *Outgoing Interface* switched with each other. The *Source* and *Destination* are also switched with each other.

The policy is cloned without a name. Click the *Name* for the policy and specify a name.

A policy cloned using the Clone Reverse option is disabled for security. The administrator can enable the policy after reviewing the settings. When NAT is enabled for a policy, Clone Reverse is disabled.

**To copy, cut, or paste a policy or object:**

You can copy, cut, and paste policies. Select a policy, and from the *Edit* menu, select *Cut* or *Copy*. When pasting a copied or cut policy, you can insert it above or below the currently selected policy.

You can also copy, cut, and paste objects within a policy. Select an object in a cell, or select multiple objects using the control key, then right-click and select *Copy* or *Cut*. Copied or cut objects can only be pasted into appropriate cells; an address cannot be pasted into a service cell for example.

A copied or cut policy or object can be pasted multiple times without having to be recopied.

**To delete a policy:**

You can delete a policy. Select a policy, and select *Delete*. When deleting a policy, you will see the *Confirm* *Deletion* pane which displays information about the selected policies to be deleted. Click *OK* to confirm the deletion.

**To add a section:**

You can use sections to help organize your policy list. Policies can also be appended to sections.

Select a policy, and from the *Section* menu, click *Add*. Type a section name, and click *OK* to add a section to the currently selected policy.

### Using the object selector

The *Object Selector* frame opens when clicking the edit button in a cell in the policy table.

<!-- page 522 -->

| **Create** | Click a new object. See Creating objects on page 575. |
|---|---|
| **Collapse / Expand All** | Expand or collapse all of the object groups shown in the pane. |
| **Close** | Close the *Object Selector* frame. |
| **Search** | Enter a search term to search the object list. |
| **Refresh** | Refresh the list. |
| **Select All** | Select all objects in the list. |
| **Deselect All** | Deselect all objects in the list. |
| **Sort in** **descending/ascending order** | Sort the object list in descending or ascending order. |

Objects can be added or removed from the selected cell by clicking on them, and then selecting OK to apply the change and close the *Object Selection* pane.

Objects can also be dragged and dropped from the pane to applicable, highlighted cells in the policy list.

Right-click on an object in the pane to *Edit* or *Clone* the object, and to see where it is used. See Edit an object on page 579 and Clone an object on page 580.

### Drag and dropping objects

On the *Policy & Objects > Policy Packages* pane, objects can be dragged and dropped from the object pane, and can also be dragged from one cell to another, without removing the object from the original cell.

One or more objects can be dragged at the same time. When dragging a single object, a box beside the pointer will display the name of the object being dragged. When dragging multiple objects, the box beside the pointer

<!-- page 523 -->

will show a count of the number of objects that are being dragged. To select multiple objects, click them while holding the control key on your keyboard.

The cells or columns that the object or objects can be dropped into will be highlighted in the policy package pane. After dropping the object or objects into a cell or column, the object will immediately appear in the cell as part of the policy, or in all the cells of that column.

### Installing policies to specific devices

Policies can be configured to install only to specific installation targets within the policy package. This allows a single policy package to be applied to multiple different types of devices. For example, FortiGate and FortiWiFi devices can share the same policy, even though FortiGate devices do not have WiFi interfaces.

**To install a policy only to specific devices:**

**1.** Ensure you are in the ADOM that contains the policy package. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu, select the policy package **4.** Select *Column Settings > Install On* from the content pane toolbar. **5.** Edit the *Installation Targets* in the *Install On* column of the policy that will be applied to specific devices. **6.** In the *Object Selector* frame, select the devices that the policy will be installed on (see Policy package installation targets on page 439), then click *OK*. The policy will now be installed only on the selected installation targets, and not the other devices to which the policy package is assigned.

### Configuring policy details

Various policy details can be configured directly from the policy tables, such as the policy schedule, service, action, security profiles, and logging.

**To edit a policy schedule:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for a policy package, select a policy type. The policies are displayed in the content pane. **4.** In the *Schedule* column, click the cell in the policy that you want to edit. The *Object Selector* frame is displayed. **5.** In the *Object Selector* frame, locate the schedule object, then drag and drop the object onto the cell in the *Schedule* column for the policy that you want to change. **6.** Click *OK* to close the *Object Selector* frame.

**To edit a policy schedule with dual pane enabled:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects*. **3.** In the tree menu for a policy package, select a policy type. The policies are displayed in the content pane.

<!-- page 524 -->

**4.** In the object pane, go to *Firewall Objects > Schedules*. **5.** Locate the schedule object, then drag and drop the object onto the cell in the *Schedule* column for the policy that you want to change.

**To edit a policy service:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for a policy package, select a policy type. The policies are displayed in the content pane. **4.** In the *Service* column, click the cell in the policy that you want to edit. The *Object Selector* frame opens. **5.** In the *Object Selector* frame, locate the service object, and then drag and drop the object onto the cell in the *Service* column for the policy that you want to change. **6.** Click *OK* to close the *Object Selector* frame.

**To edit a policy service with dual pane enabled:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects*. **3.** In the tree menu for a policy package, select a policy type. The policies are displayed in the content pane. **4.** In the object pane, go to *Firewall Objects > Services*. The services objects are displayed in the content pane. **5.** Locate the service object, then drag and drop the object onto the cell in the *Service* column for the policy that you want to change.

**To edit a services object:**

**1.** Go to *Policy & Objects > Firewall Objects > Services*. **2.** Select a services object, and click *Edit*. The *Edit Service* dialog box is displayed. **3.** Configure the following settings, then click *OK* to save the service. The custom service will be added to the available services.

| **Name** | Edit the service name as required. |
|---|---|
| **Comments** | Type an optional comment. |
| **Service Type** | Select *Firewall* or *Explicit Proxy*. |
| **Color** | Optionally, apply a color to the object icon for easier identification. |
| **Category** | Optionally, select a category for the service. |
| **Add to Groups** | Optionally, add the service to a group. |
| **Protocol Type** | Select the protocol from the dropdown list. Select one of the following: *TCP/UDP/SCTP*, *ICMP*, *ICMP6*, or *IP*. |
| **IP Range/FQDN** | Type the IP address or FQDN. This menu item is available when *Protocol* is set to *TCP/UDP/SCTP*. You can then define the protocol, source port, and destination port in the table. |
| **Type** | Type the service type in the text field. This menu item is available when *Protocol* is set to *ICMP* or *ICMP6*. |
| **Code** | Type the code in the text field. This menu item is available when *Protocol* is set to *ICMP* or *ICMP6*. |
| **Protocol Number** | Type the protocol number in the text field. This menu item is available when *Protocol Type* is set to *IP.* |
| **Advanced Options** | For more information on advanced option, see the *FortiOS CLI* *Reference*. |

| **check-reset-** **range** | Configure ICMP error message verification. • `disable`: The FortiGate unit does not validate ICMP error messages. • `strict`: If the FortiGate unit receives an ICMP error packet that contains an embedded IP(A,B) \| TCP(C,D) header, then if FortiManager can locate the A:C`->`B:D session it checks to make sure that the sequence number in the TCP header is within the range recorded in the session. If the sequence number is not in range then the ICMP packet is dropped. If it is enabled, the FortiGate unit logs that the ICMP packet was dropped. Strict checking also affects how the `anti-replay` option checks packets. • `default`: Use the global setting defined in `system global`. This field is available when *Protocol* is *TCP/UDP/SCTP*. This field is not available if *explicit-proxy* is enabled. |
|---|---|
| **fabric-object** | Security fabric global object setting. |
| **helper** | Helper name. |
| **session-ttl** | Type the default session timeout in seconds. The valid range is from 300 - 604 800 seconds. Type `0` to use either the `per-policy session-ttl` or `per-VDOM session-ttl`, as applicable. This is available when *Protocol* is *TCP/UDP/SCTP*. |
| **tcp-halfclose-** **timer** | Type how many seconds the FortiGate unit should wait to close a session after one peer has sent a FIN packet but the other has not responded.The valid range is from 1 to 86400 seconds. Type `0` to use the global setting defined in `system global`. This is available when *Protocol* is *TCP/UDP/SCTP*. |
| **tcp-halfopen-** **timer** | Type how many seconds the FortiGate unit should wait to close a session after one peer has sent an open session packet but the other has not responded. The valid range is from 1 to 86400 seconds. Type `0` to use the global setting defined in `system global`. This is available when *Protocol* is *TCP/UDP/SCTP*. |
| **tcp-rst-timer** | Set the length of the TCP CLOSE state in seconds (5 - 300 seconds). |
| **tcp-timewait-** **timer** | Set the length of the TCP TIME-WAIT state in seconds.As described in RFC 793, the “...TIME-WAIT state represents waiting for enough time to pass to be sure the remote TCP received the acknowledgment of its connection termination request.” Reducing the length of the TIME-WAIT state means the FortiGate unit can close terminated sessions faster, which means that more new sessions can be opened before the session limit is reached. The valid range is 0 to 300 seconds. A value of 0 sets the TCP TIME- WAIT to 0 seconds. Type `0` to use the global setting defined in `system` `global`. This is available when *Protocol* is *TCP/UDP/SCTP*. |
| **udp-idle-timer** | Type the number of seconds before an idle UDP connection times out.The valid range is from 1 to 86400 seconds. Type `0` to use the global setting defined in `system global`. This is available when *Protocol* is *TCP/UDP/SCTP*. |

<!-- page 525 -->

<!-- page 526 -->

**To edit a policy action:**

**1.** Select desired policy type in the tree menu. **2.** Select the policy, and from the *Edit* menu, select *Edit*. **3.** Set the *Action* option, and click *OK*.

**To edit policy logging:**

**1.** Select desired policy type in the tree menu. **2.** Right-click the *Log* column, and select options from the menu.

**To edit policy security profiles:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for a policy package, select a policy type. The policies are displayed in the content pane. **4.** In the *Security Profiles* column, click the cell in the policy that you want to edit. The *Object Selector* frame is displayed. **5.** In the *Object Selector* frame, locate the profiles, then drag and drop the object onto the cell in the *Security* *Profiles* column for the policy that you want to change. **6.** Click *OK* to close the *Object Selector* frame.

**To edit policy security profiles:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects*. **3.** In the tree menu for a policy package, select a policy type. The policies are displayed in the content pane. **4.** In the object pane, go to *Security Profiles*. **5.** Locate the profile object, then drag and drop the object onto the cell in the *Security Profiles* column for the policy that you want to change.

<!-- page 527 -->

The policy action must be *Accept* to add security profiles to the policy.

### Reverting a policy to a previous version

When a policy is created or edited, the history of the change is saved as a revision. You can view a policy's revisions in the *Revision History* table when editing the policy.

Select a revision from the table and then click *Revert* to revert the policy to the selected revision.

The example below demonstrates how you can revert a policy to a previous version.

**To revert a policy to a previous version:**

**1.** Create a new policy. In this example, a firewall policy is created with the action set to *Deny*.

**2.** Edit the policy, and save the changes. The *Action* is changed to *Accept*, and the *Service* to *GTP*.

<!-- page 528 -->

**3.** Edit the policy again, and review the *Revision History* log. You can see that revisions were added when the policy was created and edited.

**4.** Select a revision, click *Revert*, and click *OK*.

The policy is reverted to the previous state. In this example, the policy is reverted to use the Deny action and the GTP service is removed.

A new revision is added to the table to log the change with the note "Reverted to revision #".

<!-- page 529 -->

## Viewing policies

You can view policies in the following ways:

- Column options on page 529

- Policy views on page 529

- Policy search and filter on page 531

- Viewing unused policies on page 534

- Policy Lookup on page 536

- Taking policy screenshots on page 538

- Preview the JSON request or CLI script for a policy on page 539

### Column options

The visible columns can be adjusted, where applicable, using the *Column Settings* menu in the content pane toolbar. The columns and columns filters available are dependent on the policy and the ADOM firmware version.

Click and drag an applicable column to move it to another location in the table.

### Policy views

FortiManager supports the following policy view modes:

<!-- page 530 -->

- By Sequence on page 530

- Interface Pair View on page 530

You can toggle between the policy view modes by selecting the *By Sequence* or *Interface Pair View* option from the dropdown in the toolbar when viewing the Policy Packages pane.

### By Sequence

*By Sequence* displays policies in the order that they are checked for matching traffic without any grouping.

Policies can then be moved by their policy ID before or after another specified policy ID.

### Interface Pair View

*Interface Pair View* displays the policies in the order that they are checked for matching traffic, grouped by the pairs of incoming and outgoing interfaces in collapsible sections.

The section names match the *Incoming Interface* and *Outgoing Interface* of the policy.

<!-- page 531 -->

The *Interface Pair View* can be used when a policy is configured with multiple interfaces. Policies with multiple *Incoming Interfaces* and/or *Outgoing Interfaces* are split into separate entries in the table so that each entry is displayed in a section with only one incoming interface and one outgoing interface. When editing an entry from *Interface Pair View*, all applicable incoming and outgoing interfaces are displayed as per normal.

For example, if a policy is created with the *Incoming Interface* of *port1* and *port2*, and the *Outgoing Interface* of *port3* and *port4*, the policy will be displayed in the table under four section names:

- *port1->port3*

- *port2->port3*

- *port1->port4*

- *port2->port4*

### Policy search and filter

In *Policy & Objects > Policy Packages* you can use the search box or column filters to find matching rules or objects.

The Policy Packages search bar supports the following search modes:

- Regular search on page 532

- Exact IP Match on page 532

You can swap between these search methods by clicking the dropdown arrow in the search box and selecting *Regular Search* or *Exact IP Match*.

<!-- page 532 -->

You can use column filters to filter results displayed in the table. See Column Filters on page 534.

### Regular search

The default *Regular Search* will highlight text that matches the string entered in the search field.

When searching for an IP address, matches will be highlighted along with any address objects like subnets and IP ranges that contain the IP, including the *all* address object.

For example, when searching for an IP address `10.2.0.0`, regular search shows results for policies that contain the exact match (`10.2.0.0`) as well as those that contain *all* and *RFC1918-10* address objects because those objects are subnets whose CIDR range includes `10.2.0.0`.

### Exact IP Match

*Exact IP Match* displays only results that match the exact search string entered.

When searching for an IP address, address objects such as IP ranges or subnets that contain the IP (including *all*) will not be highlighted unless the search matches the exact starting or ending IP address defined in the object.

For example, searching for the address `10.0.0.0` highlights results containing the address object RFC1918-10 because that object is a *Subnet* of `10.0.0.0`.

<!-- page 533 -->

Searching for `10.2.0.0` will not highlight *RFC1918-10* or *all* even though those address objects include subnet ranges that include that IP address. It will only highlight a result that exactly matches `10.2.0.0`.

When searching for a VIP object defined as an IP range by the first or last IP in that range, search results will return the VIP object in the search results using either *Regular Search* and *Exact IP Match* search.

<!-- page 534 -->

### Column Filters

**To add column filters:**

**1.** Hover your mouse over a column header and select the filter icon . For example, in the *From* header. The *Filter* dialog appears.

**2.** In the *Filter* dialog, you can use the *Contains*, *Exact Match* and *NOT* options along with filter values to configure your filter. Suggested filter values appear in the *Suggestions* field. Multiple values can be OR'd together using ",". **3.** Click *Apply* to apply the filter. Multiple column filters can be configured and applied simultaneously. When a column filter is applied, the filter icon appears in green . Select the filter icon and click *Remove* to remove a filter.

**Searching for objects from Policy Packages**

The Policy Packages pane also supports object search which allows administrators to quickly search for objects without leaving the pane. This setting must be enabled before it can be used. For more information, see Search for objects while viewing a policy on page 583.

### Viewing unused policies

Use the Unused polices report to view and delete unused policies.

You may filter the unused policies report by date range to find policies that have not been used within a particular date range.

**To view the report:**

**1.** If using ADOMs, ensure that you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** From the *Tools* dropdown menu in the toolbar, select *Find Unused Policies*.

<!-- page 535 -->

. The *Unused Policies* window opens. **4.** If needed, click the *Refresh* button to retrieve the hitcount data from the FortiGate. Wait for the process to finish.

**To enable or disable unused policies from the Unused Policies window:**

**1.** In the Unused Policies window, select a Policy from the Policy table. **2.** Click *Enable*/*Disable* in the toolbar. **3.** Enter a Change Note, and click *OK*. The selected Policy will be enabled/disabled. Disabled policies are indicated with an icon in the Unused Policies window and the Policy table after the page has been refreshed.

<!-- page 536 -->

**To filter the report by timestamp:**

**1.** In the *Show Unused Policy* dropdown menu, select the date range within which the report should be

filtered. Any policies that have not been used within this date range are displayed. For example, to find policies that have not been used in the last 60 days, select "in Last 60 Days" from the dropdown menu.

### Policy Lookup

Policy Lookup allows you to search for policies on a FortiGate device or a VDOM based on certain parameters.

<!-- page 537 -->

**To perform a Policy Lookup:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for a policy package. **4.** In the toolbar, click *More > Policy Lookup*. The *Policy lookup from remote device* dialog is displayed.

**5.** Select or specify the values for the following fields and click *OK* to search for a policy.

| **Device/VDOM** | Select the FortiGate device or the VDOM from the drop-down. |
|---|---|
| **Source Interface** | Select the source interface from the drop-down. |
| **IP Version** | Select IPv4 or IPv6. |
| **Protocol** | Select the protocol from the drop-down. |
| **Protocol Number** | Specify a number between 1 to 255. |
| **Source** | Specify the source IP address. |
| **Source Port** | Specify the source port. |
| **User** | Select the user type as *Any*, *User*, or *Group*. |
| **LDAP Server** | When Group is selected, you can select an LDAP server. |
| **Destination** | Specify the destination IP address or a Fully Qualified Domain Name (FQDN). |
| **Destination** | Specify the destination port. |

The Policy Lookup feature is available only for IPv4 and IPv6 policies.

FortiManager must be in sync with the FortiGate devices or VDOMs either by installing or importing the policy. If FortiManager is not in sync with the FortiGate devices, a message will be shown that the device is out of sync. You can still perform the policy lookup, but the results may not be accurate.

<!-- page 538 -->

### Taking policy screenshots

The policy screenshot function allows you to copy a selection of policies within the Policy Package as an image.

**To copy policies in a Policy Package as an image:**

**1.** Go to *Policy & Objects > Policy Packages*. **2.** Select one or more policies in the Policy Package. **3.** Right-click on a selected policy, and click *Policy Screenshot*.

The selected policies are saved as an image and *Copied to Clipboard*.

- A maximum of 400 entries can be selected for the policy screenshot.

- The conversion time required to create the policy screenshot increases based on the number of selected entries.

- If the browser loses focus during the conversion process, the image will not be copied to the clipboard. This is a due to security considerations from the browser. **4.** You can paste the image from your clipboard, for example into Microsoft Paint.

To use this function in a Firefox browser, you must update the Firefox configuration by toggling the `dom.events.asyncClipboard.clipboardItem` to *true*.

<!-- page 539 -->

**To enable the policy copy as image function in Firefox browsers:**

**1.** Enter the Firefox `about:config` page. **2.** On the search page, search for `dom.events.asyncClipboard.clipboardItem`. **3.** Click the toggle on the right side to configure the setting as *true*.

### Preview the JSON request or CLI script for a policy

You can preview and copy the JSON API requests or CLI script changes for a policy.

**To preview the JSON request or CLI script when editing a policy:**

**1.** At the bottom of the editor window, click *Preview*. **2.** In the *Preview* page, you can view the JSON API request or requests.

- Click *Show modified changes only* to toggle between viewing the full JSON API request or modified changes only.

- Click *Copy to clipboard* to copy the JSON API request to your clipboard. **3.** Click the *CLI Script*tab to view the CLI script.

- Click *Copy to clipboard* to copy the CLI script to your clipboard.

## Policy hit count

You can use FortiManager to view policy hit counts for managed FortiGate devices. Policy hit counts are critical for understanding how firewall policies are being used over time. In FortiManager, the policy hit counts are aggregated across all managed FortiGate units for the policy.

The hit count information is excluded from the FortiManager event log, but it's included in the debug log for troubleshooting purposes.

**Finding policies with zero hit count**

When you run a policy check on a policy package or select the *Find Unused Policies* option from the *Tools* dropdown for a policy package, FortiManager shows hit count information for unused policies with zero hit count.

This section includes the following:

- Viewing policy hit counts in the policy table on page 540

- Viewing policy hit counts in the Unused Policies report on page 540

- Viewing policy hit counts in the Policy Check report on page 541

- Automated hit count retrieval and hit count monitor on page 542

- Retaining the last used timestamp value on page 544

<!-- page 540 -->

### Viewing policy hit counts in the policy table

You can add policy hit count information to the *Policy Package* table by enabling *Hit Count* in the *Column* *Settings* dropdown.

Hit count information is collected from managed FortiGate units when either the *Refresh Now* icon in the *Hit* *Counts* column header or *Refresh Hit Counts* in the *Tools* dropdown is clicked.

To refresh hit count information, you can do one of the following actions:

- In the policy table, click the *Refresh Now* icon in the *Hit Counts* column header.

- In the toolbar, click *Tools > Refresh Hit Counts*.

**To view policy hit counts:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu for a policy package, select a policy. The content pane for the policy is displayed. **4.** In the toolbar, click *Column Settings*, and enable the *Hit Count* column. Hit count information for each policy is displayed within the *Hit Count* column.

**5.** In the toolbar, click *Tools > Refresh Hit Counts* to fetch an updated hit count report, or click on the icon in the *Hit Count* column header and click *Refresh Now*.

### Viewing policy hit counts in the Unused Policies report

**To view the hit count information for unused policies:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the toolbar, from the *Tools* dropdown, select *Find Unused Policies*. The *Unused Policies* window opens. **4.** In the tree menu, select the policy package, and expand the policy table of your choice in the content pane to see the hit count information for the unused policies only. **5.** To view all the policies and their hit count information, select *No Filter* from the *Show Unused Policy* field.

<!-- page 541 -->

### Viewing policy hit counts in the Policy Check report

**To view hit count information for unused policies in the Policy Check report:**

**1.** Ensure you are in the correct ADOM. **2.** Go to *Policy & Objects > Policy Packages*. **3.** In the tree menu, right-click the policy package and select *Policy Check*. The *Policy Check* dialog opens. **4.** In the *Policy Check* dialog, click *Perform Policy Check*, and then click *OK*. Once the policy check finishes, the results are displayed in the *Policy Check* window. The *Policy Check* window displays the hit count information for all the policies in a policy package.

<!-- page 542 -->

### Automated hit count retrieval and hit count monitor

The hit count monitor can be enabled for the FortiManager CLI. Once enabled, it gives access in the GUI to configure automatic hit count retrieval and view the Policy Health & Optimization report.

**To enable the hit count monitor:**

Enable hit count monitoring from the FortiManager CLI:

```
 config system admin setting
    set hitcount-monitor enable
end
```

### Automatic hit count retrieval

This feature allows administrators to configure FortiManager to automatically retrieve policy hit count data from managed FortiGate devices.

Administrators can configure an automatic retrieval interval for each policy package. Based on the configured interval, FortiManager sends requests to the FortiGate devices to collect hit count statistics and periodically saves the results in the database (status.db).

This feature does not maintain hit count history. The retrieved hit count data is updated automatically at each scheduled interval, and previously collected values are overwritten by the latest results.

**To configure automatic hit count retrieval:**

**1.** Go to *Policy & Objects > Policy Package*. **2.** Select a policy package. **3.** In the toolbar, click *More > Policy Health & Optimization*. **4.** On the *Auto Retrieval* tab, enable *Automatic Retrieve Hit Counts*. **5.** In the *Run Every* field, configure the retrieval interval (for example, 2 Hours).

<!-- page 543 -->

**6.** Click *Apply*. The FortiManager automatically retrieves policy hit count data from the managed FortiGate devices based on the retrieval interval.

### Viewing the Policy Health & Optimization report

The Policy Health & Optimization report is available when the hit count monitor is enabled in the FortiManager CLI.

For more information on enabling the hit count monitor, see Automated hit count retrieval and hit count monitor on page 542.

The Policy Health & Optimization summary report uses the results of a Policy Consistency Check performed against the ADOM database. It does not validate the configuration on the remote FortiGate or the FortiGate's device database. As a result, reported shadowed policies might not exist on the FortiGate, and the report might not accurately reflect the device's actual configuration.

**To view policy hit count information in the Policy Health & Optimization report:**

**1.** Go to *Policy & Objects > Policy Package*. **2.** Select a policy package. **3.** In the toolbar, click *More > Policy Health & Optimization*. **4.** On the *Summary Report* tab, the summary report becomes available after the policy check operation has been completed. The report provides a summary based on the collected hit count data and policy check results.

<!-- page 544 -->

### Viewing and clearing policy hit counts from the CLI

You can view policy hit count information in the CLI using the following command:

```
diagnose dvm psirt hitcount-data
                                  list <adom> <package name>
```

You can clear policy hit count status information from the CLI using the following command:

```
diagnose dvm psirt hitcount-data
                                  clear <adom> <package name>
```

### Retaining the last used timestamp value

FortiManager can be configured to save the *Last Used* timestamp value which allows it to retain the timestamp if the hit count is reset on the managed device. This feature is disabled by default.

When enabled, FortiManager discards any *Last Used* values that it receives from managed devices that are blank or older than the currently stored value. Non-blank values that are more recent than the stored value will be updated and displayed.

**To enable saved last used values:**

**1.** In the FortiManager CLI, enter the following command to enable `save-last-hit-in-adomdb`.

```
config system global
    set save-last-hit-in-adomdb enable
end
```

<!-- page 545 -->
**To view the last hit timestamp for a policy:**

**1.** Enter the following command to view the last hit timestamp value in the CLI.

```
execute fmpolicy print-adom-package <adom> 1 <package_name> <category_name> <object_name>
```

For example:

```
execute fmpolicy print-adom-package 197 1 6313 181 all
Dump all objects for category [firewall policy] in adom [76ADOM] package [6313]:
---------------
config firewall policy
edit "1"
set name "Out Underlay Traffic"
set uuid *********
set action accept
set srcintf "any"
set dstintf "Underlay"
set nat enable
set srcaddr "AD-Server"
set dstaddr "all"
set schedule "always"
set service "ALL"
set utm-status enable
set logtraffic all
set ssl-ssh-profile "certificate-inspection"
set application-list "default"
set _last_hit 1777047292
set _global-label-color 0
next
edit "3"
set name "Out Overlay Traffic"
set uuid *********
set action accept
set srcintf "any"
set dstintf "virtual-wan-link"
set srcaddr "AD-Server"
set dstaddr "all"
set schedule "always"
set service "ALL"
set utm-status enable
set logtraffic all
set ssl-ssh-profile "certificate-inspection"
set application-list "default"
set _last_hit 1777047276
set _global-label-color 0
next
```

The last hit information shown in the CLI is displayed as a Unix timestamp.

<!-- page 546 -->
