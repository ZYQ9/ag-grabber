---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Policy and Objects"
title: "Policies"
pages: [2108, 2312]
---

# Policies

<!-- page 2108 -->

The firewall policy is the axis around which most features of the FortiGate revolve. Many firewall settings end up relating to or being associated with the firewall policies and the traffic they govern. Any traffic going through a FortiGate has to be associated with a policy. These policies are essentially discrete compartmentalized sets of instructions that control the traffic flow going through the firewall. These instructions control where the traffic goes, how it is processed, if it is processed, and whether or not it is allowed to pass through the FortiGate.

When the firewall receives a connection packet, it analyzes the source address, destination address, and service (by port number). It also registers the incoming interface, the outgoing interface it needs to use, and the time of day. Using this information, the FortiGate firewall attempts to locate a security policy that matches the packet. If a policy matches the parameters, then the FortiGate takes the required action for that policy. If it is *Accept*, the traffic is allowed to proceed to the next step. If the action is *Deny* or a match cannot be found, the traffic is not allowed to proceed.

The two basic actions at the initial connection are either *Accept* or *Deny*:

- If the action is *Accept*, the policy permits communication sessions. There may be other packet processing instructions, such as requiring authentication to use the policy or restrictions on the source and destination of the traffic.

- If the action is *Deny*, the policy blocks communication sessions, and you can optionally log the denied traffic. If no security policy matches the traffic, the packets are dropped. A *Deny* security policy is needed when it is required to log the denied traffic, also called *violation traffic*.

One other action can be associated with the policy:

- *IPsec*: this is an *Accept* action that is specifically for IPsec VPNs.

Each field in a firewall policy that accepts multiple inputs, such as srcaddr and dstaddr, can accept as many inputs as there are unique objects created. The maximum number of objects depends on the model. See the Maximum Values Table for more details.

The following topics provide information on the available types of policies and configuration instructions:

<!-- page 2109 -->

- Firewall policy on page 2109

- NGFW policy on page 2135

- Local-in policy on page 2153

- DoS policy on page 2168

- Telemetry policy on page 2176

- Access control lists on page 2178

- Interface policies on page 2179

The following topics provide instructions on configuring policies:

- Source NAT on page 2180

- Destination NAT on page 2206

- Examples and policy actions on page 2232

## Firewall policy

The firewall policy is the axis around which most of the other features of the FortiGate firewall revolve. A large portion of the settings in the firewall at some point will end up relating to or being associated with the firewall policies and the traffic that they govern. Any traffic going through a FortiGate unit has to be associated with a policy. These policies are essentially discrete compartmentalized sets of instructions that control the traffic flow going through the firewall. These instructions control where the traffic goes, how it’s processed, if it’s processed, and even whether or not it’s allowed to pass through the FortiGate.

The following topics provide information on the firewall policy and configuration:

- Firewall policy parameters on page 2109

- Configurations in the GUI on page 2110

- Configurations in the CLI on page 2120

- Policy views on page 2125

- Policy match on page 2130

- Services on page 2130

### Firewall policy parameters

For traffic to flow through the FortiGate firewall, there must be a policy that matches its parameters:

- Incoming interface(s)

- Outgoing interface(s)

- Source address(es)

- Destination address(es)

- User(s) identity

- Service(s)

- Schedule

Traffic parameters are checked against the configured policies for a match. If the parameters do not match any configured policies, the traffic is denied.

<!-- page 2110 -->

Traffic flow initiated from each direction requires a policy, that is, if sessions can be initiated from both directions, each direction requires a policy.

Just because packets can go from point A to point B on port X does not mean that the traffic can flow from point B to point A on port X. A policy must be configured for each direction.

When designing a policy, there is often reference to the traffic flow, but most communication is two-way so trying to determine the direction of the flow might be confusing. If traffic is HTTP web traffic, the user sends a request to the website, but most of the traffic flow will be coming from the website to the user or in both directions? For the purposes of determining the direction for a policy, the important factor is the direction of the initiating communication. The user is sending a request to the website, so this is the initial communication; the website is responding so the traffic is from the user's network to the Internet.

FortiOS does not perform a reverse-path check on reply traffic that matches an allowed session based on the IP tuple. The request traffic can be sent on one interface and the reply traffic could return on another interface.

### Configurations in the GUI

Firewall policies can be created in the GUI by configuring the necessary parameters.

| **Schedule** | The time frame that is applied to the policy. This can be something as simple as a time range that the sessions are allowed to start, such as between 8:00 AM and 5:00 PM. Something more complex like business hours that include a break for lunch and time of the session’s initiation may need a schedule group because it will require multiple time ranges to make up the schedule. |
|---|---|
| **Incoming interface** **(s)** | This is the interface or interfaces by which the traffic is first connected to the FortiGate unit. The exception being traffic that the FortiGate generates itself. This is not limited to the physical Ethernet ports found on the device. The incoming interface can also be a logical or virtual interface such as a VPN tunnel, a Virtual WAN link, or a wireless interface. The FortiLink interface cannot be added into a firewall policy in the GUI. Instead, when you need to apply the FortiLink interface as a source, such as when you want to allow access to a syslog or SNMP server, create the firewall policy from the CLI. |
| **Outgoing interface** **(s)** | This is the interface or interfaces used by traffic leaving a port once it has been processed by the firewall. Similar to incoming interfaces, it is not limited to only physical interfaces. |
| **Source address** **(es)** | The addresses that a policy can receive traffic from can be wide open or tightly controlled. For a public web server that the world at large should be able to access, the best choice will be *all*. If the destination is a private web server that only the branch offices of a company should be able to access, or a list of internal computers that are the only ones allowed to access an external resource, then a group of preconfigured addresses is the better strategy |
| **User/group** | This parameter is based on a user identity that can be from a number of authentication authorities. It will be an account or group that has been set up in advance that can be selected from the drop down menu. The exception to this is the feature that allows the importing of LDAP Users. When the feature is used, a small wizard window will appear to guide the user through the setup. The caveat is that the LDAP server object in the *User & Authentication > LDAP Servers* section has to be already configured to allow the use of this import feature. |
| **Destination** **address(es)** | In the same way that the source address may need to be limited, the destination address can be used as a traffic filter. When the traffic is destined for internal resources, the specific address of the resource can be defined to better protect the other resources on the network. One of the specialized destination address options is to use a Virtual IP address. If the destination address doesn’t need to be internal, you can define policies that are only for connecting to specific addresses on the Internet. |
| **Internet service(s)** | In this context, an Internet service is a combination of one or more addresses and one or more services associated with a service found on the Internet such as an update service for software. |
| **Service** | The services chosen represent the TCP/IP suite port numbers that will most commonly be used to transport the named protocols or groups of protocols. This is different than *Application Control* which looks more closely at the packets to determine the actual protocol used to create them. A case where either side can initiate the communication, like between two internal interfaces on the FortiGate unit, would be a more likely situation to require a policy for each direction. |

<!-- page 2111 -->

### Displaying logic between firewall policy objects in the GUI

The FortiOS GUI can display the logical AND relationship in firewall policies between source and destination objects, including security posture tags when enabled, to help you configure firewall policies.

**To display the logic in firewall policies in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. The *Create New Policy* pane opens. **2.** In the *Source & Destination* section, click *Show Logic*.

- The labels *Any of* and *And any of* appear to clarify how the objects are used to match traffic. The *And* *any of* label indicates a logical AND relationship between the objects.

<!-- page 2112 -->

**3.** Enable *Security posture tag*:

- The labels *And any of* appear, indicating a logical AND relationship between the two security posture tag objects.

- The first security posture tag group is required when *Security posture tag* is enabled and is considered the primary tag group.

- A second security posture tag group is optional when *Security posture tag* is enabled and is considered the secondary tag group.

- Within each of the tag groups, there is a logical OR relationship between the tags when multiple tags are used.

<!-- page 2113 -->

**4.** In the *Destination* list, select one or more destinations to display *And any of* between the *Destination* and *Service* fields.

Following is the logic of using the mandatory and optional fields in the *Source & Destination* section, based on the following configurations:

<!-- page 2114 -->

Traffic must match all criteria below:

- Any *Source*: either *Windows-Client* OR *Mac-Clients*

- Any *User/group*: either *LDAP-Administrator*, *LDAP-Finance*, OR *LDAP-Sales*

- The primary *Security posture tag*: *Non-Critical*

- Any secondary security posture tags: either *all_registered_clients* OR *Domain-Users*

- Any *Destination*: either *Webserver1* OR *Webserver2*

- Any *Service*: Either *DNS*, *HTTP*, OR *HTTPS*

### Enabling advanced policy options in the GUI

Advanced policy options can be enabled so that you can configure the options in the GUI.

<!-- page 2115 -->

**To enable advanced policy options:**

```
config system settings
    set gui-advanced-policy enable
end
```

Advanced policy options are now available when creating or editing a policy in the GUI:

**To enable configuring TCP sessions without SYN:**

```
config system settings
    set tcp-session-without-syn enable
end
```

TCP sessions without SYN can now be configured when creating or editing a policy in the GUI:

### Inspection mode per policy

When configuring a firewall policy, you can select a *Flow-based* or *Proxy-basedInspection Mode*. The default setting is *Flow-based*.

**To configure inspection mode in a policy:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Create a new policy, or edit an existing policy.

<!-- page 2116 -->

**3.** Configure the policy as needed. **a.** If you change the *Inspection Mode* to *Proxy-based*, the *Proxy HTTP(S) traffic* option displays.

**b.** In the *Security Profiles* section, if no security profiles are enabled, the default *SSL Inspection* is *no-* *inspection*. If you enable any security profile, the *SSL Inspection* should be changed *certificate-* *inspection*, *deep-inspection*, or a custom inspection profile.

**To see the inspection mode changes using the CLI:**

```
config firewall policy
    edit 1
        set srcintf "wan2"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set inspection-mode proxy
        set nat enable
    next
end
```

<!-- page 2117 -->
**To see the HTTP and SSH policy redirect settings when inspection mode is set to proxy using the CLI:**

```
config firewall policy
    edit 1
        set srcintf "wan2"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set inspection-mode proxy
        set http-policy-redirect enable
        set ssh-policy-redirect enable
        set nat enable
    next
end
```

**To see the default SSL-SSH policy set to no inspection using the CLI:**

```
config firewall policy
    edit 1
       show fu | grep ssl-ssh-profile
        set ssl-ssh-profile "no-inspection"
    next
end
```

### Add Policy change summary and Policy expiration to Workflow Management

Two options, *Policy change summary* and *Policy expiration*, are included in *Workflow Management*. *Policy* *change summary* enforces an audit trail for changes to firewall policies. *Policy expiration* allows administrators to set a date for the firewall policy to be disabled.

There are three states for the *Policy change summary*:

- *Disable*: users will not be prompted to add a summary when editing a policy.

- *Required*: the *Policy change summary* will be enabled and will require users to add a summary when editing or creating a firewall policy.

- *Optional*: the *Policy change summary* will be enabled but users can leave the summary empty, if preferred, when editing or creating a firewall policy.

There are three states for *Policy expiration*:

<!-- page 2118 -->

- *Disable*: the firewall policy will not expire. This is the default setting for *Policy expiration*.

- *Default*: the firewall policy will expire after the default number of days.

- *Specify*: the firewall policy will expire at a set date and time.

The default value for *Policy expiration* is 30 days. This number can be changed in the CLI or in *System > Settings > Preference* in the GUI to any value between zero and 365 days. If the default value is set to zero, the *Default* state will disable the *Policy expiration*.

**To configure the firewall policy change summary and default expiration in the GUI:**

**1.** Go to *System > Feature Visibility*. **2.** Search for and enable *Workflow Management*. **3.** Click *Apply*. **4.** Go to *System > Settings > Preference*. **5.** In the *Workflow Management* section, set *Policy change summary* to *Required*. *Policies expire by default* is enabled by default with an *Expire after* value of *30*.

**6.** Click *Apply*.

**To configure firewall policy expiration in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Name the policy and configure the necessary parameters. **3.** Set *Policy expiration* to *Specify*.

**4.** Select the date and time for the policy to expire from the *Expiration date* fields. **5.** Click *OK*. The *Workflow Management - Summarize Changes* pane opens.

<!-- page 2119 -->

**6.** In the *Change summary* field, enter details about the changes made to the policy. These details can be referred to later for auditing purposes. **7.** Click *OK*.

**To configure the firewall policy change summary in the CLI:**

```
config system settings
    set gui-enforce-change-summary {disable | require | optional}
end
```

**To configure the policy expiration default value in the CLI:**

```
config system settings
    set default-policy-expiry-days <integer>
end
```

**To configure firewall policy expiration in the CLI:**

```
config firewall policy
    edit <id>
        set policy-expiry {enable | disable}
        set policy-expiry-date <YYYY-MM-DD HH:MM:SS>
    next
end
```

Policy change summaries are used to track changes made to a firewall policy. The *Audit Trail* allow users to review the policy change summaries, including the date and time of the change and which user made the change.

The *Audit Trail* is only supported by FortiGate models with disk logging.

**To review the audit trail in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Select the policy you want to review and click *Edit*.

<!-- page 2120 -->

**3.** In the right-side banner (or on the *Info* tab if shown), click *Audit Trail*. The *Audit trail for Firewall Policy* pane opens and displays the policy change summaries for the selected policy.

**4.** Select an entry to review the details of the change made. **5.** When you are done reviewing the *Audit Trail*, click *Close*. **6.** Click *Cancel* to exit the *Edit Policy* page.

### Configurations in the CLI

Firewall policies can be created in the CLI by configuring the necessary parameters. See Configurations in the GUI on page 2110 for more information on the various parameters.

| **Parameter** | **Definition** |
|---|---|
| srcintf | Incoming (ingress) interface. |
| dstintf | Outgoing (egress) interface. |
| srcaddr | Source IPv4 address and address group names. |
| dstaddr | Destination IPv4 address and address group names. |
| internet-service | Enable/disable use of Internet Services for this policy. If enabled, destination address and service are not used. |
| schedule | Schedule name. |
| service | Service and service group names. |
| anti-replay | Enable/disable checking of TCP flags per policy. |
| match-vip | Enable/disable matching of VIPs when used in a policy with a deny action. |
| auto-asic-offload | Enable/disable hardware acceleration. Available on select FortiGate models with Secure Processing Unit (SPU) hardware only. |
| tcp-mss-sender | Sender TCP maximum segment size (MSS). |
| tcp-mss-receiver | Receiver TCP maximum segment size (MSS). |
| session-ttl | Time-to-live (TTL) in seconds for session accepted by this policy. |

<!-- page 2121 -->

### Firewall anti-replay option per policy

When the global anti-replay option is disabled, the FortiGate does not check TCP flags in packets. The per policy anti-replay option overrides the global setting. This allows you to control whether or not TCP flags are checked per policy.

**To enable the anti-replay option so TCP flags are checked using the CLI:**

```
config firewall policy
    edit 1
        set name "policyid-1"
        set srcintf "wan2"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set anti-replay enable
        set logtraffic all
        set nat enable
    next
end
```

If the source IP address is either on the same network as or on a different subnet from the firewall's interface that will do the traffic redirection:

- If `allow-traffic-redirect` is enabled, then the traffic will be redirected without the need for a policy, based only on the routing decision.

- If `allow-traffic-redirect` is disabled, then the traffic must be matched by an IPv4 policy before being forwarded over the same interface that it entered on. If no IPv4 policy matches the traffic, then it will match the implicit deny policy and will be dropped.

```
config system global
    set allow-traffic-redirect {enable | disable}
end
```

When an IPv4 policy is needed to forward the traffic over the same interface that it came from, then `anti-replay` must be disabled for TCP traffic so that the traffic will not be dropped as replayed traffic. Starting in FortiOS 7.6.5, `allow-traffic-redirect` is disabled by default. After upgrading, the setting will be disabled, even if it was enabled before the upgrade.

### Deny matching with a policy with a virtual IP applied

Preventing hosts with specific source addresses from accessing a server behind the FortiGate may be required in some cases. For this scenario, you should have previously configured a firewall policy with a virtual IP (VIP) object applied to it to allow such access. See Destination NAT on page 2206 for details.

When denying traffic destined for a typical firewall policy without a VIP applied, you would simply configure a new firewall policy with an action of `deny` and with specific source addresses above the firewall policy that you

<!-- page 2122 -->

want to prevent these hosts from accessing. However, the FortiGate matches firewall policies with VIPs applied differently than typical firewall policies. Policies with VIPs applied have priority over typical firewall policies.

Therefore, to block specific source traffic destined for a firewall policy specified with an action of `accept` and with a VIP applied, you should configure `set match-vip enable` on the firewall policy with a `deny` action that has been configured to match traffic before the firewall policy with the VIP applied. By default, new `deny` action firewall policies have `match-vip` enabled.

If the policy action is set to `accept`, `match-vip` cannot be enabled.

**To block VIP traffic in a deny policy:**

```
config firewall policy
    edit 1
        set name "deny-policy-1"
        set srcintf "wan1"
        set dstintf "lan1"
        set srcaddr "src-hosts-to-deny-access"
        set dstaddr "all"
        set action "deny"
        set schedule "always"
        set service "all"
        set match-vip enable
    next
    edit 2
        set name "vip-policy-1"
        set srcintf "wan1"
        set dstintf "lan1"
        set srcaddr "all"
        set dstaddr "vip-object-1"
        set action "accept"
        set schedule "always"
        set service "ALL"
    next
end
```

Alternatively, to block access to a firewall policy with a VIP applied, you can configure a new VIP object configured with `set src-filter <range>`. Configure a new firewall policy with a `deny` action and with this new VIP applied, and then configure this policy to match traffic before the firewall policy with the same VIP applied with an action of `accept`. In this case, the firewall policy can simply have `set match-vip disable`.

**To specify a VIP with source addresses specified with a deny policy:**

```
config firewall vip
    edit “vip-with-srcaddr-to-deny”
        set extip "10.1.100.199"
        set extintf "wan1"
        set mappedip "172.16.200.55"
        set src-filter "1.1.1.1/24"
    next
end
config firewall policy
    edit 3
        set name "deny-policy-3"
        set srcintf "wan1"
        set dstintf "lan1"
        set srcaddr "all"
        set dstaddr "vip-with-srcaddr-to-deny"
        set action "deny"
        set match-vip disable
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set name "vip-policy-1"
        set srcintf "wan1"
        set dstintf "lan1"
        set srcaddr "all"
        set dstaddr "vip-object-1"
        set action "accept"
        set match-vip disable
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 2123 -->
### Hardware acceleration

Hardware acceleration is supported on select FortiGate devices and is enabled by default on all firewall policies to ensure optimal performance when processing network traffic traversing the FortiGate. See the Hardware Acceleration Reference Manual for details.

Typically, hardware acceleration on a specific firewall policy is disabled for one of two purposes:

- To allow CLI commands such as the packet sniffer and debug flow to display all traffic matching the policy since traffic offloaded by SPU hardware on a FortiGate device is not visible by those CLI tools.

- To troubleshoot any possible issues arising by using hardware acceleration.

**To disable hardware acceleration in an IPv4 firewall policy:**

```
config firewall policy
    edit 1
        set auto-asic-offload disable
    next
end
```

**To disable hardware acceleration in an IPv6 firewall policy:**

```
  config firewall policy6
     edit 1
         set auto-asic-offload disable
    next
end
```

<!-- page 2124 -->
**To disable hardware acceleration in a multicast firewall policy:**

```
config firewall multicast-policy
    edit 1
        set auto-asic-offload disable
    next
end
```

### TCP Maximum Segment Size (MSS)

The TCP maximum segment size (MSS) is the maximum amount of data that can be sent in a TCP segment. The MSS is the MTU size of the interface minus the 20 byte IP header and 20 byte TCP header. By reducing the TCP MSS, you can effectively reduce the MTU size of the packet.

The TCP MSS can be configured in a firewall policy, or directly on an interface. See Interface MTU packet size on page 246 for details on configuring TCP MSS directly on an interface.

**To configure TCP MSS in a firewall policy:**

```
config firewall policy
    edit <policy ID>
        set srcintf "internal"
        set dstintf "wan1"
        set srcaddr "10.10.10.6"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set tcp-mss-sender 1448
        set tcp-mss-receiver 1448
    next
end
```

### Adjusting session time-to-live (TTL)

A session is a communication channel between two devices or applications across the network. Sessions allow FortiOS to inspect and act on a sequential group of packets in a session all at once instead of inspecting each packet individually. Each session has an entry in the session table that includes important information about the session.

The session time-to-live (TTL) parameter determines how long a session of a particular protocol such as TCP, UDP, or ICMP remains in the session table. To ensure proper operation of some devices or applications, the session TTL parameter may need to be increased or decreased to allow sessions to remain active in the session table for a longer or shorter duration, respectively.

<!-- page 2125 -->

**To configure a modified session TTL in a firewall policy:**

```
config firewall policy
    edit <policy ID>
        set srcintf "internal"
        set dstintf "wan1"
        set srcaddr "10.10.10.6"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set session-ttl 1800
    next
end
```

The session TTL can be set to zero or `never` to ensure a session never times out. See No session timeout on page 2259 for details.

Session TTL should only be set to zero or `never` after careful consideration of:

The connected device’s or application’s requirements for sessions to always stay alive

- 

- The expectation that a connected device or application will use the same session determined by traffic using a fixed source port, fixed destination port, fixed source IP address, and fixed destination IP address.

When session TTL is set to zero or `never`, then sessions will not be cleared from the session table or expire after a specified time unless the CLI commands `diagnose system session filter <filter>` and `diagnose system session clear` are used. If this setting is used in the case when traffic through a firewall policy can generate numerous unique sessions, then this may have unintended consequences to the FortiGate’s memory usage and performance due to the session table constantly growing and not clearing out idle sessions.

**To disable session TTL in a firewall policy:**

```
config firewall policy
    edit <policy ID>
        set srcintf "internal"
        set dstintf "wan1"
        set srcaddr "10.10.10.6"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set session-ttl never
    next
end
```

### Policy views

In *Policy & Objects* policy list pages, there are three policy views: *Interface Pair View*, *Sequence Grouping View*, and *By Sequence*. For large policy tables (thousands of policies), the *By Sequence* view will load the fastest.

<!-- page 2126 -->

*Interface Pair View* displays the policies in the order that they are checked for matching traffic, grouped by the pairs of incoming and outgoing interfaces in collapsible sections. The *Interface Pair View* can be used when a policy is configured with multiple interfaces. Right-click on any pair name and click *Expand All* or *Collapse All* to expand or collapse all of the pairs.

When a policy is inserted, the Incoming and Outgoing interfaces are automatically filled in, and you can confirm the location of the new policy in the right-side gutter before clicking *OK* to insert the policy.

When a single policy is selected, an inline menu opens below the row. The *More* dropdown menu includes the same expanded list of options that are available in the right-click menu. When multiple policies are selected, the top menu bar changes to show buttons that are applicable to the multiple selections and you can click View selected to show only the selected policies on the page.

*By Sequence* displays policies in the order that they are checked for matching traffic without any grouping.

Policies can then be moved by their policy ID before or after another specified policy ID.

Moving policies by ID is only available when viewing the *Firewall Policy* page in *By Sequence* or *Sequence Grouping View*.

<!-- page 2127 -->

**To move a policy by policy ID:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Select the policy you want to move. **3.** Select *More > Move by ID*.

The *Move by ID* pane is displayed. **4.** Define the new location of the policy: **a.** Select whether the policy should be moved *Above* or *Below* the policy ID you will define in the next step. **b.** In the *Destination policy ID* field, enter the ID of the destination policy or select it from the dropdown menu.

**5.** If you do not want to automatically view the new location of the policy, disable *Jump to policy after move*. This feature is enabled by default. **6.** Click *OK*.

If *Workflow Management* is enabled in *System > Feature Visibility*, the *Workflow Management -* *Summarize Changes* pane is displayed. Enter a *Change summary* then click *OK* to continue.

The policy will be moved to the new location.

<!-- page 2128 -->

### Filtering on policy list statistics

Statistics filtering on mutable policy lists allows users to refine policies based on key metrics such as *Bytes*, *Packets*, *Hit Count*, and *Last Used*. Statistics filters have been implemented in the *Firewall Policy*, *SSL* *Inspection & Authentication Policy*, and *Security Policy* pages. However, the available filters differ depending on the page.

This provides more precise control for identifying high-impact or frequently used policies, improving efficiency in policy management and troubleshooting.

The following example demonstrates filtering the firewall policies table so that only policies with traffic greater than or equal to 40 MB are displayed.

**To filter the policy list based on policy statistics:**

**1.** Go to *Policy & Objects > Firewall Policy*.

**2.** In the *Search* field, select the *+*. The *Filterable Columns* list is displayed.

<!-- page 2129 -->

**3.** Select *Bytes*. A filter definitions dialog is displayed.

**4.** Define the filter parameters: **a.** Select *>=* to define the parameter range. **b.** Enter `40` into the value field. **c.** Select the unit dropdown list and select *MB*.

**5.** Click *Apply*. The filter parameters will be applied to the table.

<!-- page 2130 -->

### Policy match

Firewall policy match is based on the `Source_interfaces/Protocol/Source_Address/Destination_Address` that matches the `source-port` and `dst-port` of the protocol. Use this tool to find out which policy matches specific traffic from a number of policies. After completing the match, the matching firewall policy is highlighted on the policy list page.

The *Policy match* tool has the following requirements:

- Transparent mode does not support policy match function.

- When executing the policy match, you need to confirm whether the relevant route required for the policy work already exists.

### Sample configuration

This example uses the TCP protocol to show how policy match works:

**1.** On a *Policy & Objects* policy list page, click *Policy match* and enter the traffic parameters.

**2.** Click *Find matching policy* to display the policy match results.

### Services

Services represent typical traffic types and application packets that pass through the FortiGate. Services include the service protocol type (TCP, UDP, ICMP, and so on), address, category, and logical destination port. Services can then be applied in a firewall policy to represent the TCP/IP suite port numbers that will most commonly be used to transport the named protocols or groups of protocols. Likewise, security profiles use service definitions to match session types.

The following services are available:

<!-- page 2131 -->

- Predefined services on page 2131

- Custom services on page 2133

- Service groups on page 2134

### Predefined services

Firewall policies can be configured with default, predefined services that have been created for common traffic types. Predefined services can be edited, cloned, and deleted from the *Policy & Objects > Services* list. Cloning a services allows you to create a copy of the service parameters and edit it to create a similar service while still maintaining the existing service.

**To clone a service:**

**1.** Go to *Policy & Objects > Services*. **2.** Go to the *Services* tab.

**3.** Select the service you want to clone. **4.** Click *Clone*. The *New Service* page is displayed.

<!-- page 2132 -->

**5.** Edit the service details as needed. **6.** Click *OK*.

**To edit a service:**

**1.** Go to *Policy & Objects > Services*. **2.** Go to the *Services* tab and select the service that you need to edit.

**3.** Click *Edit*. The *Edit Service* page is displayed.

<!-- page 2133 -->

**4.** Edit the service details as needed. **5.** Click *OK*.

### Custom services

You can create new, customized services in the *Policy & Objects > Services* page and the CLI. When creating a custom service, the ports, IP addresses, and protocols must be known for proper configuration. Once a service has been created, it must be applied to a firewall policy to take effect.

Custom services can also be created while configuring a new firewall policy.

**To configure a custom service in the GUI:**

**1.** Go to *Policy & Objects > Services*. **2.** Go to the *Services* tab and click *Create new*. **3.** Configure the service parameters as needed.

<!-- page 2134 -->

**4.** Click *OK*.

Custom services can be configured in the CLI for `TCP/UDP/UDP-Lite/SCTP`, `ICMP`, `ICMP6`, and `IP` protocols. Service parameters are dependent on the protocol type. See config firewall service custom in the CLI Reference guide for more information.

**To configure a custom service in the CLI:**

```
config firewall service custom
    edit <name>
        set protocol TCP/UDP/UDP-Lite/SCTP
        set tcp-portrange <destination port range>
        set udp-portrange <destination port range>
        set udplite-portrange <destination port range>
        set sctp-portrange <destination port range>
    next
end
```

### Service groups

Service groups are a collection of services and other service groups, allowing multiple services to be applied in a firewall policy at once.

Service groups can be cloned and edited in the *Service Groups* tab using the same process as services. See Predefined services on page 2131.

You can enable the logging of specific service names instead of general service group names. When a firewall policy uses a service group, this setting ensures that logs display the exact service triggered (for example, `HTTPS`) rather than the group name (for example, `Web Access`).

<!-- page 2135 -->

**To configure a service group in the GUI:**

**1.** Go to *Policy & Objects > Services*. **2.** Go to the *Service Groups* tab and click *Create new*. The *New Service Group* page is displayed.

**3.** Enter the *Name* of the group. **4.** (Optional) Enter a comment and select a color for the service group. **5.** Select the group type. **6.** Click the *Members* field and select the services and service groups to include in the group. **7.** Click *OK*.

**To configure a service group in the CLI:**

```
config firewall service group
    edit <name>
        set fabric-object {enable | disable}
        set member <service name1>, <service name2>
        set proxy {enable | disable}
    next
end
```

**To log the detailed service name:**

```
config log setting
    set detailed-svc-name {enable | disable}
end
```

## NGFW policy

Profile-based next-generation firewall (NGFW) mode is the traditional mode where you create a profile (antivirus, web filter, and so on) and then apply the profile to a policy.

In policy-based NGFW mode, you allow applications and URL categories to be used directly in security policies, without requiring web filter or application control profiles. However, it is possible to select and apply web filter URL categories and groups.

In policy-based mode:

<!-- page 2136 -->

- Central NAT is always enabled. If no Central SNAT policy exists, you must create one. See Central SNAT on page 2191 for more information.

- Pre-match rules are defined separately from security policies, and define broader rules, such as SSL inspection and user authentication.

- The IPsec wizard is not supported.

- Only flow mode security profiles are supported; no proxy-based inspection.

- These profiles can be configured in the GUI:

- AntiVirus

- Web Filter

- DNS Filter

- Intrusion Prevention

- File Filter

- Email Filter

- Virtual Patching

- These profiles can only be configured in the CLI:

- DLP

If your FortiGate operates in NAT mode, rather than enabling source NAT in individual NGFW policies, go to *Policy & Objects > Central SNAT* and add source NAT policies that apply to all matching traffic. In many cases, you may only need one SNAT policy for each interface pair.

The NGFW mode is set per VDOM, and it is only available when the VDOM inspection mode is flow-based. You can operate your entire FortiGate or individual VDOMs in NGFW policy mode. The application default port can be set as a service port in the NGFW mode using the `default-app-port-as-service` option.

Inspection mode is configured on a per-policy basis in NGFW mode. This gives you more flexibility when setting up different policies.

In NGFW mode, administrators can configure a security policy in learn mode to monitor traffic. See Learn mode in security policies in NGFW mode on page 2148 for more information.

### Other limitations

- When a change is made to a policy, existing sessions are not re-evaluated; only new sessions are re-evaluated.

- In the *Security Policy* view, there is no *Policy match* option.

- No *Application signature* page.

- Some application signatures requiring large scan-range are not supported.

- Webfilter FortiGuard Category based configurations are configured directly in the Security Policy. There are no options to configure the actions *Warning* or *Allow user to override block categories*.

- No *Web Profile* overrides.

- No *Workflow* mode.

- No support for HA session pickup upon HA failover.

- No support for configuring a static URL filter directly within the security policy.

<!-- page 2137 -->

### Enabling policy-based NGFW mode

**To enable policy-based NGFW mode without VDOMs in the GUI:**

**1.** Go to *System > Settings > General*. **2.** In *NGFW Mode*, select *Policy-based*. **3.** Click *Apply*.

**To enable policy-based NGFW mode with VDOMs in the GUI:**

**1.** Go to *System > VDOM* . **2.** Double-click a VDOM to edit the settings. **3.** In *NGFW Mode*, select *Policy-based*. **4.** Click *OK*.

**To enable policy-based NGFW mode without VDOMs in the CLI:**

```
config system settings
    set ngfw-mode policy-based
end
```

**To enable policy-based NGFW mode with VDOMs in the CLI:**

```
config vdom
    edit <vdom>
        config system settings
            set ngfw-mode policy-based
        end
    next
end
```

### Hit count

When you edit a security policy, you can view the hit count for the last seven days. The hit count offers a rolling tally of how many times over the previous seven days a policy has been triggered, providing comprehensive, dynamic insight into policy usage patterns.

**To view the hit count in the GUI:**

**1.** Go to *Policy & Objects > Security Policy*. **2.** Select a security policy, and click *Edit*. The *Last 7 Days* chart displays the hit count for the policy.

<!-- page 2138 -->

**To view the hit count in the CLI:**

**1.** Check the hit counter for a policy. The following example checks the hit count for the security policy with ID `1`:

```
# diagnose ips pme policy stats
[  357] vdom:2 policy:1 ""
  first hit: 2024-06-26 10:22:56
  last hit:
             2024-07-03 10:28:38
  hit count: 6 (1 0 0 1 1 1 1 1)
...
```

### Security and SSL Inspection & Authentication policies

Security policies work with SSL Inspection & Authentication policies to inspect traffic. To allow traffic from a specific user or user group, both Security and SSL Inspection & Authentication policies must be configured. A default SSL Inspection & Authentication policy with the certificate-inspection SSL Inspection profile is preconfigured. Traffic will match the SSL Inspection & Authentication policy first. If the traffic is allowed, packets are sent to the IPS engine for application, URL category, user, and user group match, and then, if enabled, UTM inspection (antivirus, IPS, DLP, and email filter) is performed.

SSL Inspection & Authentication policies are used to pre-match traffic before sending the packets to the IPS engine:

- There are no schedule or action options; traffic matching the policy is always redirected to the IPS engine.

- SSL inspection, formerly configured in the VDOM settings, is configured in an SSL Inspection & Authentication policy.

- Users and user groups that require authentication must be configured in an SSL Inspection & Authentication policy.

<!-- page 2139 -->

Security policies work with SSL Inspection & Authentication policies to inspect traffic:

- Applications and URL categories can be configured directly in the policy.

- Users and user groups that require authentication must also be configured in a security policy.

- The available actions are *Accept* or *Deny*.

- The *Service* option can be used to enforce the standard port for the selected applications.

- UTM inspection is configured in a security policy.

<!-- page 2140 -->

**To configure policies for Facebook and Gmail access in the CLI:**

**1.** Configure an SSL Inspection & Authentication policy:

```
config firewall policy
    edit 1
        set name "Policy-1"
        set srcintf "port18"
        set dstintf "port17"
        set srcaddr "all"
        set dstaddr "all"
        set service "ALL"
        set ssl-ssh-profile "new-deep-inspection"
        set groups "Dev" "HR" "QA" "SYS"
    next
end
```

**2.** Configure security policies:

```
config firewall security-policy
    edit 2
        set name "allow-QA-Facebook"
        set srcintf "port18"
        set dstintf "port17"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set application 15832
        set groups "Dev" "QA"
    next
    edit 4
        set name "allow-QA-Email"
        set srcintf "port18"
        set dstintf "port17"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set url-category 23
        set groups "QA"
    next
end
```

<!-- page 2141 -->
**Logs**

In the application control and web filter logs, `securityid` maps to the security policy ID.

Application control log:

```
date=2024-06-17 time=16:35:47 logid="1059028704" type="utm" subtype="app-ctrl"
eventtype="signature" level="information" vd="vd1" eventtime=1560814547702405829 tz="-0700"
appid=15832 user="Jack" group="QA" srcip=10.1.100.102 dstip=157.240.3.29 srcport=56572 dstport=443
srcintf="port18" srcintfrole="undefined" dstintf="port17" dstintfrole="undefined" proto=6
service="P2P" direction="incoming" policyid=1 sessionid=42445 appcat="Social.Media" app="Facebook"
action="pass" hostname="external-sea1-1.xx.fbcdn.net" incidentserialno=1419629662 url="/"
securityid=2 msg="Social.Media: Facebook," apprisk="medium" scertcname="*.facebook.com"
scertissuer="DigiCert SHA2 High Assurance Server CA"
```

Web filter log:

```
date=2024-06-17 time=16:42:41 logid="0317013312" type="utm" subtype="webfilter" eventtype="ftgd_
allow" level="notice" vd="vd1" eventtime=1560814961418114836 tz="-0700" policyid=4 sessionid=43201
user="Jack" group="QA" srcip=10.1.100.102 srcport=56668 srcintf="port18" srcintfrole="undefined"
dstip=172.217.3.165 dstport=443 dstintf="port17" dstintfrole="undefined" proto=6 service="HTTPS"
hostname="mail.google.com" action="passthrough" reqtype="direct" url="/" sentbyte=709 rcvdbyte=0
direction="outgoing" msg="URL belongs to an allowed category in policy" method="domain" cat=23
catdesc="Web-based Email" securityid=4
```

Traffic logs:

```
date=2024-06-17 time=16:35:53 logid="0000000013" type="traffic" subtype="forward" level="notice"
vd="vd1" eventtime=1560814553778525154 tz="-0700" srcip=10.1.100.102 srcport=56572
srcintf="port18" srcintfrole="undefined" dstip=157.240.3.29 dstport=443 dstintf="port17"
dstintfrole="undefined" poluuid="b740d418-8ed3-51e9-5a7b-114e99ab6370" sessionid=42445 proto=6
action="server-rst" user="Jack" group="QA" policyid=1 policytype="consolidated" centralnatid=1
service="HTTPS" dstcountry="United States" srccountry="Reserved" trandisp="snat"
transip=172.16.200.2 transport=56572 duration=6 sentbyte=276 rcvdbyte=745 sentpkt=5 rcvdpkt=11
appid=15832 app="Facebook" appcat="Social.Media" apprisk="medium" utmaction="allow" countapp=1
utmref=65531-294
2: date=2024-06-17 time=16:47:45 logid="0000000013" type="traffic" subtype="forward"
level="notice" vd="vd1" eventtime=1560815265058557636 tz="-0700" srcip=10.1.100.102 srcport=56668
srcintf="port18" srcintfrole="undefined" dstip=172.217.3.165 dstport=443 dstintf="port17"
dstintfrole="undefined" poluuid="b740d418-8ed3-51e9-5a7b-114e99ab6370" sessionid=43201 proto=6
action="timeout" user="Jack" group="QA" policyid=1 policytype="consolidated" centralnatid=1
service="HTTPS" dstcountry="United States" srccountry="Reserved" trandisp="snat"
transip=172.16.200.2 transport=56668 duration=303 sentbyte=406 rcvdbyte=384 sentpkt=4 rcvdpkt=4
appcat="unscanned" utmaction="allow" countweb=1 utmref=65531-3486
```

<!-- page 2142 -->
### Other NGFW policy-based mode options

You can combine *Application Control* and *Web Filter* in the same NGFW mode policy.

The following security profiles can be used in NGFW policy-based mode:

- AntiVirus

- Web Filter

- DNS Filter

- Intrusion Prevention

- File Filter

- Email Filter

- Virtual Patching

- DLP (CLI only)

Logging can also be enabled in security policies.

### NGFW policy mode application default service

In NGFW policy-based mode, the application default service enforces applications running only on their default service port. The applications specified in the policy are monitored, and if traffic is detected from a nonstandard port, it is blocked, and a log entry is recorded with a *port-violation* event type.

If you are not using the default ports, and need to pick specific services, select *Specify* to select the required services.

### Example

In this example, the standard port is enforced for HTTPS traffic using the HTTP.Audio application.

First, an SSL Inspection & Authentication policy is created do to traffic pre-match, and then a security policy is created to allow the HTTP.Audio application when using the default port. Fetching an MP3 file from an HTTP server using port 443 is allowed, but is blocked when using a nonstandard port, such as 8443.

<!-- page 2143 -->

**To enforce the HTTP.Audio application using the default port in the GUI:**

**1.** Create a new SSL Inspection & Authentication policy, or use the default policy. **2.** Go to *Policy & Objects > Security Policy*, and click *Create New*. **3.** Enter a name for the policy, such as *allow_HTTP.Audio*. **4.** Configure the ports as needed. **5.** Set *Service* to *App Default*. **6.** In the *Application* field, select *HTTP.Audio*. **7.** Set the *Action* to *Accept*.

**8.** Click *OK*.

**To enforce the HTTP.Audio application using the default port in the CLI:**

**1.** Create a firewall policy:

```
config firewall policy
    edit 1
        set name "consolidated_all"
        set srcintf "port13"
        set dstintf "port14"
        set srcaddr "all"
        set dstaddr "all"
        set service "ALL"
        set ssl-ssh-profile "new-deep-inspection"
    next
end
```

**2.** Create a security policy:

<!-- page 2144 -->

```
config firewall security-policy
    edit 1
        set name "allow_HTTP.Audio"
        set srcintf "port13"
        set dstintf "port14"
        set srcaddr "all"
        set dstaddr "all"
        set enforce-default-app-port enable
        set action accept
        set schedule "always"
        set logtraffic all
        set application 15879
    next
end
```

**Logs**

The application logs show logs with an event type of `port-violation` for traffic on port 8443 that is blocked, and an event type of `signature` for traffic on port 443 that is allowed.

Blocked:

```
2: date=2024-06-18 time=16:15:40 logid="1060028736" type="utm" subtype="app-ctrl" eventtype="port-
violation" level="warning" vd="vd1" eventtime=1560899740218875746 tz="-0700" appid=15879
srcip=10.1.100.22 dstip=172.16.200.216 srcport=52680 dstport=8443 srcintf="port13"
srcintfrole="undefined" dstintf="port14" dstintfrole="undefined" proto=6 service="HTTPS"
direction="incoming" policyid=1 sessionid=5041 appcat="Video/Audio" app="HTTP.Audio"
action="block" hostname="172.16.200.216" incidentserialno=1906780850 url="/app_data/story.mp3"
securityid=2 msg="Video/Audio: HTTP.Audio," apprisk="elevated"
```

Allowed:

```
1: date=2024-06-18 time=16:15:49 logid="1059028704" type="utm" subtype="app-ctrl"
eventtype="signature" level="information" vd="vd1" eventtime=1560899749258579372 tz="-0700"
appid=15879 srcip=10.1.100.22 dstip=172.16.200.216 srcport=54527 dstport=443 srcintf="port13"
srcintfrole="undefined" dstintf="port14" dstintfrole="undefined" proto=6 service="HTTPS"
direction="incoming" policyid=1 sessionid=5064 appcat="Video/Audio" app="HTTP.Audio" action="pass"
hostname="172.16.200.216" incidentserialno=1139663486 url="/app_data/story.mp3" securityid=2
msg="Video/Audio: HTTP.Audio," apprisk="elevated"
```

### Add option to set application default port as a service port

The `default-app-port-as-service` option can be used in NGFW mode to set the application default port as a service port. This allows applications to match the policy and be blocked immediately the first time that traffic hits the firewall. When this option is enabled, the NGFW policy aggregates the ports used by the applications in the policy and performs a pre-match on the traffic.

```
config system settings
    set default-app-port-as-service {enable | disable}
end
```

<!-- page 2145 -->
This option can be configured on a per-VDOM level.

This setting is enabled by default on new installations. When upgrading, the setting is disabled to retain the previous behavior.

**To configure the application default port as service port:**

**1.** Configure the VDOM settings:

```
config system settings
    set vdom-type traffic
    set opmode nat
    set ngfw-mode policy-based
    set block-land-attack disable
    set default-app-port-as-service enable
end
```

**2.** Configure the NGFW policy:

```
config firewall security-policy
    edit 1
        set name "test"
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set internet-service-src disable
        set enforce-default-app-port enable
        set action accept
    next
end
```

### Sample logs

The following logging behavior occurs in NGFW mode with `default-app-port-as-service`:

- When `default-app-port-as-service` and `enforce-default-app-port` are enabled, traffic that does not match the default port is blocked immediately. Only a traffic log is generated.

**Log with SSH and FTP traffic:**

```
1: date=2024-06-24 time=11:16:36 eventtime=1645730197145603994 tz="-0800" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="vd1" srcip=10.1.100.12 srcport=40402
srcintf="port2" srcintfrole="undefined" dstip=172.16.200.55 dstport=21 dstintf="port1"
dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=6811 proto=6
action="deny" policyid=0 policytype="security-policy" poluuid="7ed35582-95a2-51ec-0d21-
4093cb91e67b" policyname="Default" centralnatid=1 service="FTP" trandisp="snat"
transip=172.16.200.4 transport=40402 duration=10 sentbyte=0 rcvdbyte=0 sentpkt=0 rcvdpkt=0
appcat="unscanned"
```

<!-- page 2146 -->
**Log with SSH and FTP traffic with port 2121:**

```
1: date=2024-06-24 time=11:19:20 eventtime=1645730360685614031 tz="-0800" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="vd1" srcip=10.1.100.12 srcport=41362
srcintf="port2" srcintfrole="undefined" dstip=172.16.200.55 dstport=2121 dstintf="port1"
dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=7213 proto=6
action="deny" policyid=0 policytype="security-policy" poluuid="7ed35582-95a2-51ec-0d21-
4093cb91e67b" policyname="Default" centralnatid=1 service="tcp/2121" trandisp="snat"
transip=172.16.200.4 transport=41362 duration=9 sentbyte=60 rcvdbyte=0 sentpkt=1 rcvdpkt=0
appcat="unscanned"
```

- When `default-app-port-as-service` is disabled and `enforce-default-app-port` is enabled, traffic that does not match the default port is not blocked immediately. Application and traffic logs are generated.

**Traffic log with SSH and FTP traffic:**

```
1: date=2024-06-24 time=11:21:51 eventtime=1645730511325606916 tz="-0800" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="vd1" srcip=10.1.100.12 srcport=40408
srcintf="port2" srcintfrole="undefined" dstip=172.16.200.55 dstport=21 dstintf="port1"
dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=7522 proto=6
action="deny" policyid=0 policytype="security-policy" poluuid="7ed35582-95a2-51ec-0d21-
4093cb91e67b" policyname="Default" centralnatid=1 service="FTP" trandisp="snat"
transip=172.16.200.4 transport=40408 duration=14 sentbyte=164 rcvdbyte=171 sentpkt=3 rcvdpkt=2
appid=15896 app="FTP" appcat="Network.Service" apprisk="elevated" utmaction="block" countapp=1
utmref=65501-0
```

**Application log with SSH and FTP traffic:**

```
2: date=2024-02-24 time=11:21:39 eventtime=1645730499338228209 tz="-0800" logid="1059028705"
type="utm" subtype="app-ctrl" eventtype="signature" level="warning" vd="vd1" appid=15896
srcip=10.1.100.12 srccountry="Reserved" dstip=172.16.200.55 dstcountry="Reserved"
srcport=40408 dstport=21 srcintf="port2" srcintfrole="undefined" dstintf="port1"
dstintfrole="undefined" proto=6 service="FTP" direction="outgoing" policyid=0 sessionid=7522
action="block" appcat="Network.Service" app="FTP" incidentserialno=188744239
msg="Network.Service: FTP" apprisk="elevated"
```

**Traffic log with SSH and FTP traffic with port 2121:**

```
1: date=2024-06-24 time=11:24:25 eventtime=1645730665235613912 tz="-0800" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="vd1" srcip=10.1.100.12 srcport=41366
srcintf="port2" srcintfrole="undefined" dstip=172.16.200.55 dstport=2121 dstintf="port1"
dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=7876 proto=6
action="deny" policyid=0 policytype="security-policy" poluuid="7ed35582-95a2-51ec-0d21-
4093cb91e67b" policyname="Default" centralnatid=1 service="tcp/2121" trandisp="snat"
transip=172.16.200.4 transport=41366 duration=11 sentbyte=112 rcvdbyte=171 sentpkt=2 rcvdpkt=2
appid=15896 app="FTP" appcat="Network.Service" apprisk="elevated" utmaction="block" countapp=1
utmref=65500-0
```

<!-- page 2147 -->
**Application log with SSH and FTP traffic with port 2121:**

```
2: date=2024-06-24 time=11:24:16 eventtime=1645730656426052412 tz="-0800" logid="1060028736"
type="utm" subtype="app-ctrl" eventtype="port-violation" level="warning" vd="vd1" appid=15896
srcip=10.1.100.12 srccountry="Reserved" dstip=172.16.200.55 dstcountry="Reserved"
srcport=41366 dstport=2121 srcintf="port2" srcintfrole="undefined" dstintf="port1"
dstintfrole="undefined" proto=6 service="FTP" direction="outgoing" policyid=0 sessionid=7876
action="block" appcat="Network.Service" app="FTP" incidentserialno=188744241
msg="Network.Service: FTP, non-default port used: 2121" apprisk="elevated"
```

### Application logging in NGFW policy mode

In NGFW policy mode, if an application, application category, or application group is selected on a security policy, and traffic logging is set to *UTM* or *All*, then application control logs will be generated. In addition, when a signature is set to the *ACCEPT* action under a security policy, all corresponding child signatures will be assessed and logged as well.

Under NGFW, with `default-app-port-as-service` enabled, enable APP Default. The traffic which doesn't match the default port will be blocked immediately, and there is only traffic log generated.

Under NGFW, with `default-app-port-as-service` disabled, enable APP Default. The traffic which doesn't match the default port will not be blocked immediately, and there is app and traffic logs generated.

**To verify application logging:**

**1.** Go to *Policy & Objects > Security Policy* and configure a new policy for YouTube. **2.** Set *Application* to *YouTube*. **3.** Set *Action* to *ACCEPT* and *Log Allowed Traffic* to *Security Events*.

<!-- page 2148 -->

**4.** Configure the remaining settings as required, then click *OK*. **5.** On a client system, play some YouTube videos. **6.** On FortiOS, go to *Log & Report > Security Events* and view the *Application Control* logs. There are logs not only for *YouTube*, but also for *YouTube_Video.Play*, *YouTube_Video.Access*, and so on, as verified from the *Application Name* column.

### Learn mode in security policies in NGFW mode

In NGFW mode, administrators can configure a security policy in learn mode to monitor traffic that passes through the source and destination interfaces. The learn mode uses a special prefix in the `policymode` and `profile` fields in traffic and UTM logs for use by FortiAnalyzer and the Policy Analyzer Management Extension Application (MEA) that is available with FortiManager.

When enabled on FortiManager, Policy Analyzer MEA works with security policies in learning mode to analyze logs sent from a managed FortiGate to FortiAnalyzer. Based on the analyzed traffic, FortiManager administrators can choose to automatically create a policy in FortiManager for the managed FortiGate. For more information about Policy Analyzer MEA, see the Policy Analyzer Administration Guide.

The following limitations apply when learn mode is enabled in a security policy:

- Only interfaces with `device-identification enable` can be used as source interfaces in a security policy with learning mode enabled.

- Incoming and outgoing interfaces do not support `any`.

- Internet service is not supported.

- NAT46 and NAT64 are not supported.

- Users and groups are not supported.

- Some negate options are not supported.

**To enable learn mode in the GUI:**

**1.** Enable policy-based NGFW mode: **a.** Go to *System > Settings > General*. **b.** Set the *NGFW Mode* to *Policy-based* and click *Apply*. **2.** Go to *Policy & Objects > Security Policy*, and open a security policy for editing. **3.** Set the *Policy Mode* to *Learn Mode*.

<!-- page 2149 -->

**4.** Select an *Incoming Interface*. **5.** Select an *Outgoing Interface*. **6.** (Optional) Type a comment in the *Comments* box. **7.** Toggle on *Enable this policy*. **8.** Click *OK* to save the security policy.

**To enable learn mode in the CLI:**

**1.** Enable policy-based NGFW mode:

```
config system settings
    set ngfw-mode policy-based
end
```

**2.** Enable learn mode in a security policy:

```
config firewall security-policy
    edit <id>
        set learning-mode enable
    next
end
```

**To view learn mode fields in logs in the CLI:**

**1.** Filter and view fields in traffic logs:

```
# execute log filter category 0
# execute log display
1 logs found.
1 logs returned.
1: date=2022-03-21 time=10:21:11 eventtime=1647883271150012188 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.1.100.41 srcport=43296
srcintf="port24" srcintfrole="undefined" dstip=172.16.200.55 dstport=80 dstintf="port17"
dstintfrole="wan" srccountry="Reserved" dstcountry="Reserved" sessionid=33934 proto=6
policymode="learn" action="accept" policyid=99 policytype="security-policy" poluuid="6e3f7f54-
a932-51ec-73ba-8282cfd0b73c" policyname="Security-policy-99" centralnatid=3 service="HTTP"
trandisp="snat" transip=172.16.200.9 transport=43296 duration=1 sentbyte=412 rcvdbyte=529
sentpkt=6 rcvdpkt=4 appid=15893 app="HTTP.BROWSER" appcat="Web.Client" apprisk="medium"
utmaction="allow" countweb=1 countav=1 countips=3 countapp=1 crscore=50 craction=2
srchwvendor="VMware" devtype="Computer" osname="Debian" mastersrcmac="00:0c:29:b5:92:8d"
srcmac="00:0c:29:b5:92:8d" srcserver=0 utmref=65534-0
```

<!-- page 2150 -->
**2.** Filter and view fields in UTM logs:

```
# execute log filter category 2
# execute log display
1 logs found.
1 logs returned.
1: date=2022-03-21 time=10:21:09 eventtime=1647883270101403283 tz="-0700" logid="0211008193"
type="utm" subtype="virus" eventtype="infected" level="notice" vd="root" policyid=99
poluuid="6e3f7f54-a932-51ec-73ba-8282cfd0b73c" policytype="security-policy" policymode="learn"
msg="File is infected." action="monitored" service="HTTP" sessionid=33934 srcip=10.1.100.41
dstip=172.16.200.55 srcport=43296 dstport=80 srccountry="Reserved" dstcountry="Reserved"
srcintf="port24" srcintfrole="undefined" dstintf="port17" dstintfrole="wan" proto=6
direction="incoming" filename="eicar.com" quarskip="Quarantine-disabled" virus="EICAR_TEST_
FILE" viruscat="Virus" dtype="av-engine" ref="http://www.fortinet.com/ve?vn=EICAR_TEST_FILE"
virusid=2172 url="http://172.16.200.55/virus/eicar.com" profile="learn-av" agent="curl/7.35.0"
httpmethod="GET"
analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical" rawdata="Response-Content-
Type=application/x-msdos-program"
```

**3.** Filter and view fields in UTM-IPS logs:

```
# execute log filter category 4
# execute log display
3 logs found.
3 logs returned.
1: date=2022-03-21 time=10:21:09 eventtime=1647883270101485354 tz="-0700" logid="0419016384"
type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="info"
srcip=10.1.100.41 srccountry="Reserved" dstip=172.16.200.55 dstcountry="Reserved"
srcintf="port24" srcintfrole="undefined" dstintf="port17" dstintfrole="wan" sessionid=33934
action="detected" proto=6 service="HTTP" policyid=99 poluuid="6e3f7f54-a932-51ec-73ba-
8282cfd0b73c" policytype="security-policy" policymode="learn" attack="Eicar.Virus.Test.File"
srcport=43296 dstport=80 agent="curl/7.35.0" httpmethod="GET" direction="incoming"
attackid=29844 profile="learn-ips" ref="http://www.fortinet.com/ids/VID29844"
incidentserialno=158335134 attackcontextid="2/2"
attackcontext="YW0NCg0KWDVPIVAlQEFQWzRcUFpYNTQoUF4pN0NDKTd9JEVJQ0FSLVNUQU5EQVJELUFOVElWSVJVUy1
URVNULUZJTEUhJEgrSCo8L1BBQ0tFVD4="
2: date=2022-03-21 time=10:21:09 eventtime=1647883270101484791 tz="-0700" logid="0419016384"
type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="info"
srcip=10.1.100.41 srccountry="Reserved" dstip=172.16.200.55 dstcountry="Reserved"
srcintf="port24" srcintfrole="undefined" dstintf="port17" dstintfrole="wan" sessionid=33934
action="detected" proto=6 service="HTTP" policyid=99 poluuid="6e3f7f54-a932-51ec-73ba-
8282cfd0b73c" policytype="security-policy" policymode="learn" attack="Eicar.Virus.Test.File"
srcport=43296 dstport=80 agent="curl/7.35.0" httpmethod="GET" direction="incoming"
attackid=29844 profile="learn-ips" ref="http://www.fortinet.com/ids/VID29844"
incidentserialno=158335134 attackcontextid="1/2"
attackcontext="PFBBVFRFUk5TPiBYNU8hUCVAQVBbNFxQWlg1NChQXik3Q0MpN30kRUlDQVItU1RBTkRBUkQtQU5USVZ
JUlVTLVRFU1QtRklMRSEkSCtIKjtYNU8hUCVAQVBbNFxQWlg1NChQXik3Q0MpN30kRUlDQVItU1RBTkRBUkQtQU5USVZJU
lVTLVRFU1QtRklMRSEkSCtIKjwvUEFUVEVSTlM+CjxVUkk+IDwvVVJJPgo8SEVBREVSPiBIVFRQLzEuMSAyMDAgT0sNCkR
hdGU6IE1vbiwgMjEgTWFyIDIwMjIgMTc6MjE6MTAgR01UDQpTZXJ2ZXI6IEFwYWNoZS8yLjQuMTggKFVidW50dSkNCkxhc
3QtTW9kaWZpZWQ6IFRodSwgMDEgRGVjIDIwMTYgMDE6MjY6MzUgR01UDQpFVGFnOiAiNDQtNTQyOGViNjU4MDk3YSINCkF
jY2VwdC1SYW5nZXM6IGJ5dGVzDQpDb250ZW50LUxlbmd0aDogNjgNCkNvbnRlbnQtVHlwZTogYXBwbGljYXRpb24veC1tc
2Rvcy1wcm9ncmFtDQoNCjwvSEVBREVSPgo8Qk9EWT4gWDVPIVAlQEFQWzRcUFpYNTQoUF4pN0NDKTd9JEVJQ0FSLVNUQU5
EQVJELUFOVElWSVJVUy1URVNULUZJTEUhJEgrSCo8L0JPRFk+CjxQQUNLRVQ+IEhUVFAvMS4xIDIwMCBPSw0KRGF0ZTogT
W9uLCAyMSBNYXIgMjAyMiAxNzoyMToxMCBHTVQNClNlcnZlcjogQXBhY2hlLzIuNC4xOCAoVWJ1bnR1KQ0KTGFzdC1Nb2R
pZmllZDogVGh1LCAwMSBEZWMgMjAxNiAwMToyNjozNSBHTVQNCkVUYWc6ICI0NC01NDI4ZWI2NTgwOTdhIg0KQWNjZXB0L
VJhbmdlczogYnl0ZXMNCkNvbnRlbnQtTGVuZ3RoOiA2OA0KQ29udGVudC1UeXBlOiBhcHBsaWNhdGlvbi94LW1zZG9zLXB
yb2dy"
3: date=2022-03-21 time=10:21:09 eventtime=1647883270101483279 tz="-0700" logid="0419016384"
type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="info"
srcip=10.1.100.41 srccountry="Reserved" dstip=172.16.200.55 dstcountry="Reserved"
srcintf="port24" srcintfrole="undefined" dstintf="port17" dstintfrole="wan" sessionid=33934
action="detected" proto=6 service="HTTP" policyid=99 poluuid="6e3f7f54-a932-51ec-73ba-
8282cfd0b73c" policytype="security-policy" policymode="learn" attack="Eicar.Virus.Test.File"
srcport=43296 dstport=80 hostname="172.16.200.55" url="/virus/eicar.com" agent="curl/7.35.0"
httpmethod="GET" direction="incoming" attackid=29844 profile="learn-ips"
ref="http://www.fortinet.com/ids/VID29844" incidentserialno=158335134 msg="file_transfer:
Eicar.Virus.Test.File" attackcontextid="0/2" rawdataid="1/1" rawdata="Response-Content-
Type=application/x-msdos-program"
```

<!-- page 2151 -->
Filter and view fields in UTM-webfilter logs:

```
# execute log filter category 3
# execute log display
2 logs found.
2 logs returned.
2: date=2022-03-21 time=10:21:09 eventtime=1647883270100329681 tz="-0700" logid="0319013317"
type="utm" subtype="webfilter" eventtype="urlmonitor" level="notice" vd="root" policyid=99
poluuid="6e3f7f54-a932-51ec-73ba-8282cfd0b73c" policytype="security-policy" policymode="learn"
sessionid=33934 srcip=10.1.100.41 srcport=43296 srccountry="Reserved" srcintf="port24"
srcintfrole="undefined" dstip=172.16.200.55 dstport=80 dstcountry="Reserved" dstintf="port17"
dstintfrole="wan" proto=6 httpmethod="GET" service="HTTP" hostname="172.16.200.55"
agent="curl/7.35.0" profile="learn-webf" action="passthrough" reqtype="direct"
url="http://172.16.200.55/virus/eicar.com" sentbyte=92 rcvdbyte=0 direction="outgoing" msg="URL
has been visited" ratemethod="domain" cat=255 catdesc="Unknown"
```

<!-- page 2152 -->
### Dynamic address tags

Tags for dynamic addresses, including EMS (normal and local EMS tags), FortiVoice, and FortiNAC can be used as the source or destination address in security policies. Once these tags are used in security policies, run `diagnose ips pme dynamic-address list` to show the addresses that are used in the policy. The following example uses an EMS tag.

**To apply an EMS tag object to a security policy in the GUI:**

**1.** Go to *Policy & Objects > Security Policy*. **2.** Click *Create new* or edit an existing policy. **3.** In the *Source* field, click the *+* and select *EMS1_ZTNA_ZT_OS_WIN*. **4.** Configure the other settings as needed. **5.** Click *OK*.

**To apply an EMS tag object to a security policy in the CLI:**

**1.** Configure the policy:

```
config firewall security-policy
    edit 1
        set name "ddd"
        set srcintf "port8"
        set dstintf "port7"
        set srcaddr "EMS1_ZTNA_ZT_OS_WIN"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set logtraffic all
    next
end
```

**2.** Verify which IP addresses are used in the policy:

```
# diagnose ips pme dynamic-address list
EMS1_ZTNA_ZT_OS_WIN [vdom=0 type=IP]:
```

<!-- page 2153 -->
## Local-in policy

While security profiles control traffic flowing through the FortiGate, local-in policies control inbound traffic that is going to a FortiGate interface.

Administrative access traffic (HTTPS, PING, SSH, and others) can be controlled by allowing or denying the service in the interface settings. Trusted hosts can be configured under an administrator to restrict the hosts that can access the administrative service.

Local-in policies allow administrators to granularly define the source and destination addresses, interface, and services. Traffic destined for the FortiGate interface specified in the policy that meets the other criteria is subject to the policies action.

Local-in policies can be used to restrict administrative access or other services, such as VPN, that can be specified as services. You can define source addresses or address groups to restrict access from. For example, by using a geographic type address you can restrict a certain geographic set of IP addresses from accessing the FortiGate. An IP Address external feed can also be used as either a source or destination address; see Applying an IP address external feed in a local-in policy on page 5319 for more information.

Local-in policies can also use virtual patching to mitigate known vulnerabilities targeted at the FortiGate. Vulnerability rules are scanned on local-in traffic on the specified interface, and all matched local-in traffic is dropped accordingly. See Virtual patching on the local-in management interface on page 2276 for more information.

This topic includes the following sections:

- Default local-in policy on page 2153

- Configuring the local-in policy on page 2154

- Implicit deny rule on page 2159

- Additional options on page 2160

- Logging local traffic per local-in policy on page 2162

### Default local-in policy

The default local-in policy has internet service source enabled for Malicious-Malicious.Server, Tor-Exit.Node, and Tor-Relay.Node ISDB sources. This policy is designed to utilize these three sources to identify known malicious threat actors and prevent them from accessing any interface on the FortiGate on any service and port.

The default local-in policy is automatically added when a FortiGate is in factory default setting, or a new VDOM is created. Resetting your device to factory default settings is not recommended, so you can manually add the policy on FortiOS versions that support ISDB as a local-in policy source (7.4.4 and higher).

**To manually add the policy:**

```
config firewall local-in-policy
    edit 1
        set intf "any"
        set dstaddr "all"
        set internet-service-src enable
        set internet-service-src-name "Malicious-Malicious.Server" "Tor-Exit.Node" "Tor-
Relay.Node"
        set service "ALL"
        set schedule "always"
    next
end
```

<!-- page 2154 -->
**To view the malicious sources that are blocked:**

**1.** Go to *Policy & Objects > Internet Service Database* and select the *Internet Service* tab. **2.** Search for *Malicious-Malicious.Server*, *Tor-Exit.Node*, or *Tor-Relay.Node*. **3.** Hover over the entry and, in the pop-up, click *View/Edit Entries*. The listed addresses are the sources that will be blocked.

### Configuring the local-in policy

Local-in policies can be configured in the GUI and CLI.

**To create an IPv4 local-in policy in the GUI:**

**1.** Go to *Policy & Objects > Local-In Policy*. **2.** Go to the *Local-In Policy* tab.

**3.** Click *Create new*. The *Create New Local-In Policy* pane is displayed.

**4.** Configure the policy parameters.

<!-- page 2155 -->

**5.** Click *OK*.

**To create an IPv6 local-in policy in the GUI:**

**1.** Go to *Policy & Objects > Local-In Policy*. **2.** Go to the *IPv6 Local-In Policy* tab.

**3.** Click *Create new*. The *Create New IPv6 Local-In Policy* pane is displayed.

**4.** Configure the policy parameters. **5.** Click *OK*.

**To configure a local-in policy using the CLI:**

```
  config firewall {local-in-policy | local-in-policy6}
     edit <policy_number>
         set intf <interface>
         set srcaddr <source_address> [source_address] ...
         set dstaddr <destination_address> [destination_address] ...
         set action {accept | deny}
         set service <service_name> [service_name] ...
         set schedule <schedule_name>
         set virtual-patch {enable | disable}
         set comments <string>
    next
end
```

<!-- page 2156 -->
### Example 1

In this example, a local-in policy will be configured to prevent the source subnet 10.10.10.0/24 from pinging port1, but allow administrative access for PING on port1.

**To configure the local-in policy for admin access in the CLI:**

```
config firewall address
    edit "10.10.10.0"
        set subnet 10.10.10.0 255.255.255.0
    next
end
config firewall local-in-policy
    edit 1
        set intf "port1"
        set srcaddr "10.10.10.0"
        set dstaddr "all"
        set service "PING"
        set schedule "always"
    next
end
```

**To configure the local-in policy for admin access:**

**1.** Configure the firewall address: **a.** Go to *Policy & Objects > Addresses*. **b.** Click *Create new*. **c.** Enter a name for the address. **d.** Set *Type* to *Subnet*. **e.** Set *IP/Netmask* to *10.10.10.0/24*. **f.** Click *OK*.

**2.** Configure the local-in policy:

<!-- page 2157 -->

**a.** Go to *Policy & Objects > Local-In Policy*. **b.** Click *Create new*. **c.** Configure the following: **i.** Set *Interface* to *port1*. **ii.** Set *Source* to the address created previously. **iii.** Set *Destination* to *all*. **iv.** Set *Schedule* to *always*. **v.** Set *Service* to *PING*. **vi.** Set *Action* to *DENY*.

**d.** Click *OK*.

**To test the configuration:**

**1.** From the PC at 10.10.10.12, start a continuous ping to port1:

```
ping 192.168.2.5 –t
```

**2.** On the FortiGate, enable debug flow:

```
# diagnose debug flow filter addr 10.10.10.12
# diagnose debug flow filter proto 1
# diagnose debug enable
# diagnose debug flow trace start 10
```

**3.** The output of the debug flow shows that traffic is dropped by local-in policy 1:

```
# id=20085 trace_id=1 func=print_pkt_detail line=5746 msg="vd-root:0 received a packet
(proto=1, 10.10.10.12:1->192.168.2.5:2048) from port1. type=8, code=0, id=1, seq=128."
id=20085 trace_id=1 func=init_ip_session_common line=5918 msg="allocate a new session-
0017c5ad"
id=20085 trace_id=1 func=vf_ip_route_input_common line=2615 msg="find a route: flag=80000000
gw-192.168.2.5 via root"
id=20085 trace_id=1 func=fw_local_in_handler line=474 msg="iprope_in_check() check failed on
policy 1, drop"
```

<!-- page 2158 -->
### Example 2

The following example demonstrates how to enable virtual patching on the port2 interface using a local-in policy. For information on enabling virtual patching in the CLI and observing the outcomes, see Virtual patching on the local-in management interface on page 2276.

**To enable virtual patching:**

**1.** Go to *Policy & Objects > Local-In Policy*. **2.** Click *Create new*. **3.** Configure the following: **a.** Set *Interface* to *port2*. **b.** Set *Source* to *all*. **c.** Set *Destination* to *all*. **d.** Set *Schedule* to *always*. **e.** Set *Service* to *ALL*. **f.** Set *Action* to *ACCEPT*. **g.** Enable *Virtual patching*.

**4.** Click *OK*.

<!-- page 2159 -->

### Implicit deny rule

If a local-in-policy is not functioning correctly and traffic that should be blocked is being allowed through, the issue may be that the implicit deny local-in-policy has not been created. Unlike IPv4 policies, there is no default implicit deny policy. The implicit deny policy should be placed at the bottom of the list of local-in-policies. Local-in-policies are created for each interface, but if you want to create a general implicit deny rule for all interfaces for a specific service, source, address, or destination address, use the `any` interface.

When you define a local-in policy, if no action is set manually, then the action will default to `deny`. The Admin-In (0010000f) and Implicit-In (0010000e) policy groups are automatically populated based on configured administrative access settings and enabled FortiGate services. Because these groups are evaluated through local-in policies, adding a deny-all local-in policy can cause these policy groups to be skipped, potentially blocking management access and disrupting services on all open incoming ports unless explicit allow policies are configured first.

For example, to allow only the source subnet 172.16.200.0/24 to ping port1:

```
config firewall address
    edit "172.16.200.0"
        set subnet 172.16.200.0 255.255.255.0
    next
end
config firewall local-in-policy
    edit 2
        set intf "port1"
        set srcaddr "172.16.200.0"
        set dstaddr "all"
        set action accept
        set service "PING"
        set schedule "always"
    next
    edit 3
        set intf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set service "PING"
        set schedule "always"
    next
end
```

**To test the configuration:**

**1.** From the PC at 172.16.200.2, start a continuous ping to port1:

```
ping 172.16.200.1 –t
```

**2.** On the FortiGate, enable debug flow:

<!-- page 2160 -->

```
# diagnose debug flow filter proto 1
# diagnose debug enable
# diagnose debug flow trace start 10
```

**3.** The output of the debug flow shows that ping traffic coming from the 172.16.200.0 subnet is allowed:

```
# id=65308 trace_id=25 func=print_pkt_detail line=5939 msg="vd-root:0 received a packet
(proto=1, 172.16.200.2:5->172.16.200.1:2048) tun_id=0.0.0.0 from port1. type=8, code=0, id=5,
seq=0."
id=65308 trace_id=25 func=init_ip_session_common line=6121 msg="allocate a new session-
00029409, tun_id=0.0.0.0"
id=65308 trace_id=25 func=__vf_ip_route_input_rcu line=2012 msg="find a route: flag=80000000
gw-0.0.0.0 via root"
id=65308 trace_id=25 func=ip_session_confirm_final line=3189 msg="npu_state=0x0, hook=1"
id=65308 trace_id=26 func=print_pkt_detail line=5939 msg="vd-root:0 received a packet(proto=1,
172.16.200.1:5->172.16.200.2:0) tun_id=0.0.0.0 from local. type=0, code=0, id=5, seq=0."
id=65308 trace_id=26 func=resolve_ip_tuple_fast line=6027 msg="Find an existing session, id-
00029409, reply direction"
id=65308 trace_id=27 func=print_pkt_detail line=5939 msg="vd-root:0 received a packet(proto=1,
172.16.200.2:5->172.16.200.1:2048) tun_id=0.0.0.0 from port1. type=8, code=0, id=5, seq=1."
id=65308 trace_id=27 func=resolve_ip_tuple_fast line=6027 msg="Find an existing session, id-
00029409, original direction"
id=65308 trace_id=28 func=print_pkt_detail line=5939 msg="vd-root:0 received a packet(proto=1,
172.16.200.1:5->172.16.200.2:0) tun_id=0.0.0.0 from local. type=0, code=0, id=5, seq=1."
```

**4.** From the PC at 172.20.120.13, start a continuous ping to port1:

```
ping 172.16.200.1 -t
```

**5.** The output of the debug flow shows that ping traffic coming from subnets other than 172.16.200.0 is dropped by local-in policy 3:

```
# id=65308 trace_id=21 func=print_pkt_detail line=5939 msg="vd-root:0 received a packet
(proto=1, 172.20.120.13:1->172.16.200.1:2048) tun_id=0.0.0.0 from port2. type=8, code=0, id=1,
seq=8."
id=65308 trace_id=21 func=init_ip_session_common line=6121 msg="allocate a new session-
0002929d, tun_id=0.0.0.0"
id=65308 trace_id=21 func=__vf_ip_route_input_rcu line=2012 msg="find a route: flag=80000000
gw-0.0.0.0 via root"
id=65308 trace_id=21 func=__iprope_tree_check line=520 msg="gnum-100004, use int hash,
slot=51, len=2"
id=65308 trace_id=21 func=fw_local_in_handler line=545 msg="iprope_in_check() check failed on
policy 3, drop"
```

### Additional options

To disable or re-enable the local-in policy, use the `set status {enable | disable}` command.

To dedicate the interface as an HA management interface, use the `set ha-mgmt-intf-only enable` command.

<!-- page 2161 -->

**Example:**

```
config firewall local-in-policy
    edit 1
        set ha-mgmt-intf-only enable
        set intf port4
        set srcaddr all
        set dstaddr all
        set service ALL
        set schedule always
        set action accept
        set status enable
    next
end
```

If a user tries to set the HA reserved management interface during the local-in policy an error is generated. Use the `set ha-mgmt-intf-only enable` command to avoid the error.

### TTL policies

You can configure a time-to-live (TTL) policy to block attack traffic with high TTLs. This feature only applies to local-in traffic and does not apply to traffic passing through the FortiGate. You can use `srcintf` to set the interface that the local-in traffic hits. See config firewall ttl-policy.

**To configure a TTL policy using the CLI:**

```
config firewall ttl-policy
    edit <id>
        set status {enable | disable}
        set action {accept | deny}
        set srcintf <interface>
        set srcaddr <source_address> [source_address] ...
        set service <service_name> [service_name] ...
        set schedule <schedule_name>
        set ttl <value/range>
    next
end
```

### Internet service as source addresses

An internet service can be used as the source address in a local-in policy. This allows for more flexibility and control when managing local traffic, enhancing network security and efficiency.

```
config firewall local-in-policy
    edit <id>
        set internet-service-src {enable | disable}
        set internet-service-src-name <string>
        set internet-service-src-group <string>
        set internet-service-src-custom <string>
        set internet-service-src-custom-group <string>
        set internet-service-src-negate {enable | disable}
    next
end
```

<!-- page 2162 -->
| internet-service-src {enable \| disable} | Enable/disable use of Internet Services in source for this local-in policy. If enabled, the source address is not used. |
|---|---|
| internet-service-src-name <string> | Internet Service source name. |
| internet-service-src-group <string> | Internet Service source group name. |
| internet-service-src-custom <string> | Custom Internet Service source name. |
| internet-service-src-custom- group <string> | Custom Internet Service source group name. |
| internet-service-src-negate {enable \| disable} | When enabled, `internet-service-src` specifies what the service must NOT be. |

### Logging local traffic per local-in policy

Local traffic logging can be configured for each local-in policy. This enables more precise and targeted logging by focusing on specific local-in policies that are most relevant to your needs.

Logging can be configured per local-in policy in the *Log & Report > Log Settings* page or by using the following commands:

```
config log setting
    set local-in-policy-log {enable | disable}
end
config firewall local-in-policy
    edit <id>
        set logtraffic {enable | disable}
    next
end
config firewall local-in-policy6
    edit <id>
        set logtraffic {enable | disable}
    next
end
```

If per policy local-in traffic logging is enabled, the allowed traffic, denied unicast traffic, and denied broadcast traffic logging does not need to be configured for the log settings. When traffic logging is enabled for the local-in policy, the denied unicast traffic and denied broadcast traffic logs will be included.

<!-- page 2163 -->

**To log local traffic per local-in policy in the GUI:**

**1.** Enable local-in traffic logging per policy: **a.** Go to *Log & Report > Log Settings*. **b.** Go to the *Global Settings* tab. **c.** Set *Local traffic logging* to *Specify*. **d.** Enable *Log local-in traffic* and set it to *Per policy*.

**2.** Log traffic in a local-in policy: **a.** Go to *Policy & Objects > Local-In Policy*. **b.** Select whether you want to configure a *Local-In Policy* or *IPv6 Local-In Policy*. **c.** Create a new policy or edit an existing policy. **d.** Enable traffic logging:

<!-- page 2164 -->

- For policies with the *Action* set to *ACCEPT*, enable *Log allowed traffic*.

- For policies with the *Action* set to *DENY*, enable *Log violation traffic*.

<!-- page 2165 -->

If traffic logging is enabled in the local-in policy, log denied unicast traffic and log denied broadcast traffic logs will display in *Log & Report > Local Traffic*.

**To log local traffic per local-in policy in the CLI:**

**1.** Enable logging local-in traffic per policy:

```
config log setting
    set local-in-policy-log enable
end
```

**2.** Enable local traffic logging in the policy:

```
config firewall local-in-policy
    edit 1
        set logtraffic enable
    next
end
config firewall local-in-policy6
    edit 2
        set logtraffic enable
    next
end
```

**3.** Review local logs. Traffic is logged for the local-in policies and denied unicast traffic and denied broadcast traffic logs are included.

<!-- page 2166 -->

```
date=2024-04-17 time=12:32:02 eventtime=1713382322595245756 tz="-0700" logid="0001000014"
type="traffic" subtype="local" level="notice" vd="vdom1" srcip=2000:10:1:100::11
identifier=28808 srcintf="port1" srcintfrole="undefined" dstip=2000:172:16:200::5
dstintf="vdom1" dstintfrole="undefined" sessionid=317 proto=58 action="deny" policyid=1
policytype="local-in-policy6" poluuid="a07ee45a-fcf0-51ee-7740-806252a3d358"
srccountry="Reserved" dstcountry="Reserved" service="PING6" trandisp="noop" app="PING6"
duration=0 sentbyte=0 rcvdbyte=0 sentpkt=0 rcvdpkt=0 appcat="unscanned" crscore=5
craction=262144 crlevel="low" msg="Connection Failed"
date=2024-04-17 time=14:32:15 eventtime=1713389535257923782 tz="-0700" logid="0001000014"
type="traffic" subtype="local" level="notice" vd="vdom1" srcip=10.1.100.11 identifier=5747
srcintf="port1" srcintfrole="undefined" dstip=172.16.200.5 dstintf="vdom1"
dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=11134 proto=1
action="deny" policyid=1 policytype="local-in-policy" poluuid="c9b22eda-fc51-51ee-c116-
1f07e0898ea3" service="TIMESTAMP" trandisp="noop" app="TIMESTAMP" duration=0 sentbyte=0
rcvdbyte=0 sentpkt=0 rcvdpkt=0 appcat="unscanned" crscore=5 craction=262144 crlevel="low"
msg="Connection Failed"
date=2024-04-17 time=14:35:29 eventtime=1713389729517452423 tz="-0700" logid="0001000014"
type="traffic" subtype="local" level="notice" vd="vdom1" srcip=10.1.100.11 identifier=29479
srcintf="port1" srcintfrole="undefined" dstip=10.1.100.255 dstintf="unknown-0"
dstintfrole="undefined" replysrcintf="vdom1" srccountry="Reserved" dstcountry="Reserved"
sessionid=11180 proto=1 action="deny" policyid=1 policytype="local-in-policy"
poluuid="c9b22eda-fc51-51ee-c116-1f07e0898ea3" service="PING" trandisp="noop" app="PING"
duration=0 sentbyte=0 rcvdbyte=0 sentpkt=0 rcvdpkt=0 appcat="unscanned" msg="Connection
Failed"
```

### Global logging

Local-in traffic can also continue to be logged globally instead of per policy. To configure global local-in traffic logging in the CLI, disable `local-in-policy-log`.

**To configure global local traffic logging in the GUI:**

**1.** Enable local-in traffic logging per policy: **a.** Go to *Log & Report > Log Settings*. **b.** Go to the *Global Settings* tab. **c.** Set *Local traffic logging* to *Specify*. **d.** Enable *Log local-in traffic* and set it to *Global*.

<!-- page 2167 -->

**e.** Enable the log events that should be globally logged. **2.** Review logging in a local-in policy: **a.** Go to *Policy & Objects > Local-In Policy*. **b.** Select whether you want to configure a *Local-In Policy* or *IPv6 Local-In Policy*. **c.** Create a new policy or edit an existing policy.

<!-- page 2168 -->

*Log allowed traffic* and *Log violation traffic* will be set to *Custom* and cannot be changed in the policy.

## DoS policy

A Denial of Service (DoS) policy examines network traffic arriving at a FortiGate interface for anomalous patterns, which usually indicates an attack.

A denial of service occurs when an attacking system starts an abnormally large number of sessions with a target system. The large number of sessions slows down or disables the target system, preventing legitimate users from using it.

DoS policies are checked before security policies, preventing attacks from triggering more resource intensive security protection and slowing down the FortiGate.

### DoS anomalies

Predefined sensors are setup for specific anomalous traffic patterns. New DoS anomalies cannot be added by the user.

The predefined anomalies that can be used in DoS policies are:

<!-- page 2169 -->

| **Anomaly** | **Description** | **Recommended** **Threshold** |
|---|---|---|
| tcp_syn_flood | If the SYN packet rate of new TCP connections, including retransmission, to one destination IP address exceeds the configured threshold value, the action is executed. * | 2000 packets per second. |
| tcp_port_scan | If the SYN packet rate of new TCP connections, including retransmission, from one source IP address exceeds the configured threshold value, the action is executed. | 1000 packets per second. |
| tcp_src_session | If the number of concurrent TCP connections from one source IP address exceeds the configured threshold value, the action is executed. | 5000 concurrent sessions. |
| tcp_dst_session | If the number of concurrent TCP connections to one destination IP address exceeds the configured threshold value, the action is executed. | 5000 concurrent sessions. |
| udp_flood | If the UDP traffic to one destination IP address exceeds the configured threshold value, the action is executed. | 2000 packets per second. |
| udp_scan | If the UDP sessions setup rate originating from one source IP address exceeds the configured threshold value, the action is executed. | 2000 sessions per second. |
| udp_src_session | If the number of concurrent UDP connections from one source IP address exceeds the configured threshold value, the action is executed. | 5000 concurrent sessions. |
| udp_dst_session | If the number of concurrent UDP connections to one destination IP address exceeds the configured threshold value, the action is executed. | 5000 concurrent sessions. |
| icmp_flood | If the number of ICMP packets sent to one destination IP address exceeds the configured threshold value, the action is executed. | 250 packets per second. |
| icmp_sweep | If the ICMP sessions setup rate originating from one source IP address exceeds the configured threshold value, the action is executed. | 100 sessions per second. |
| icmp_src_session | If the number of concurrent ICMP connections from one source IP address exceeds the configured threshold value, the action is executed. | 300 concurrent sessions |
| icmp_dst_session | If the number of concurrent ICMP connections to one destination IP address exceeds the configured threshold value, the action is executed. | 1000 concurrent sessions |
| ip_src_session | If the number of concurrent IP connections from one source IP address exceeds the configured threshold value, the action is executed. | 5000 concurrent sessions. |
| **Anomaly** | **Description** | **Recommended** **Threshold** |
| ip_dst_session | If the number of concurrent IP connections to one destination IP address exceeds the configured threshold value, the action is executed. | 5000 concurrent sessions. |
| sctp_flood | If the number of SCTP packets sent to one destination IP address exceeds the configured threshold value, the action is executed. | 2000 packets per second |
| sctp_scan | If the number of SCTP sessions originating from one source IP address exceeds the configured threshold value, the action is executed. | 1000 packets per second |
| sctp_src_session | If the number of concurrent SCTP connections from one source IP address exceeds the configured threshold value, the action is executed. | 5000 concurrent sessions |
| sctp_dst_session | If the number of concurrent SCTP connections to one destination IP address exceeds the configured threshold value, the action is executed. | 5000 concurrent sessions |

<!-- page 2170 -->

* The NP7 and NP6XLite have hardware modules that can provide tcp_syn-flood protection using the SYN cookies mechanism. The modules activate the mechanism by sending a reply in the hardware only after the tcp_ syn_flood threshold is exceeded. DoS-offloading is required; see DoS policy hardware acceleration for more information.

For thresholds based on the number of concurrent sessions, blocking the anomaly will not allow more than the number of concurrent sessions to be set as the threshold.

For example, if the period for a particular anomaly is 60 seconds, such as those where the threshold is measured in concurrent sessions, after the 60 second timer has expired the number of allowed sessions that match the anomaly criteria is reset to zero. This means that, if you allow 10 sessions through before blocking, after the 60 seconds has elapsed, another 10 sessions will be allowed. The attrition of sessions from expiration should keep the allowed sessions from reaching the maximum.

For rate based thresholds, where the threshold is measured in packets per second, the *Block* action prevents anomalous traffic from overwhelming the firewall in two ways:

- continuous: Block packets once an anomaly is detected, and continue to block packets while the rate is above the threshold. This is the default setting.

- periodical: After an anomaly is detected, allow the configured number of packets per second.

For example, if a DoS policy is configured to block icmp_flood with a threshold of 10pps, and a continuous ping is started at a rate of 20pps for 1000 packets:

- In continuous mode, the first 10 packets are passed before the DoS sensor if triggered, and then the remaining 990 packets are blocked.

- In periodical mode, 10 packets are allowed to pass per second, so 500 packets are blocked in the 50 seconds during which the ping is occuring.

<!-- page 2171 -->

The actual numbers of passed and blocked packets may not be exact, as fluctuations in the rates can occur, but the numbers should be close to the defined threshold.

**To configure the block action for rate based anomaly sensors:**

```
config ips global
    set anomaly-mode {continuous | periodical}
end
```

### DoS policies

A DoS policy can be configured to use one or more anomalies.

**To configure a DoS policy in the GUI:**

**1.** Go to *Policy & Objects > IPv4 DoS Policy* or *Policy & Objects > IPv6 DoS Policy* and click *Create New*. If the option is not visible, search for and enable *DoS Policy* in *Feature Visibility*. See Feature visibility on page 4435 for details. **2.** Configure the following:

| **Name** | Enter a name for the policy. |
|---|---|
| **Incoming Interface** | Enter the interface that the policy applies to. |
| **Source Address** | Enter the source address. |
| **Destination Address** | Enter the destination address. This is the address that the traffic is addressed to. In this case, it must be an address that is associated with the firewall interface. For example, it could be an interface address, a secondary IP address, or the address assigned to a VIP address. |
| **Service** | Select the services or service groups. The ALL service can used or, to optimize the firewall resources, only the services that will be answered on an interface can be used. |
| **L3 Anomalies** **L4 Anomalies** | Configure the anomalies: • *Logging*: Enable/disable logging for specific anomalies or all of them. Anomalous traffic will be logged when the action is *Block* or *Monitor*. • *Action*: Select the action to take when the threshold is reached: • *Disable*: Do not scan for the anomaly. • *Block*: Block the anomalous traffic. • *Monitor*: Allow the anomalous traffic, but record a log message if logging is enabled. • *Threshold*: The number of detected instances that triggers the anomaly action. |
| **Comments** | Optionally, enter a comment. |

<!-- page 2172 -->

**3.** Enable the policy, then click *OK*.

The quarantine option is only available in the CLI. See Quarantine on page 2173 for information.

**To configure a DoS policy in the GUI:**

```
config firewall DoS-policy
    edit 1
        set name "Flood"
        set interface "port1"
        set srcaddr "all"
        set dstaddr "all"
        set service "ALL"
        config anomaly
            edit "icmp_flood"
                set status enable
                set log enable
                set action block
                set quarantine attacker
                set quarantine-expiry 1d1h1m
                set quarantine-log enable
                set threshold 100
            next
        end
    next
end
```

| `name <string>` | Enter a name for the policy. |
|---|---|
| `interface <string>` | Enter the interface that the policy applies to. |
| `srcaddr <string>` | Enter the source address. |
| `dstaddr <string>` | Enter the destination address. This is the address that the traffic is addressed to. In this case, it must be an address that is associated with the firewall interface. For example, it could be an interface address, a secondary IP address, or the address assigned to a VIP address. |
| `service <string>` | Enter the services or service groups. The `ALL` service can used or, to optimize the firewall resources, only the services that will be answered on an interface can be used. |
| `status {enable \| disable}` | Enable/disable this anomaly. |
| `log {enable \| disable}` | Enable/disable anomaly logging. When enabled, a log is generated whenever the anomaly action is triggered, regardless of which action is configured. |
| `action {pass \| block}` | Set the action to take when the threshold is reached: • `pass`: Allow traffic, but record a log message if logging is enabled. • `block`: Block traffic if this anomaly is found. |
| `quarantine {none \| attacker}` | Set the quarantine method (see Quarantine on page 2173): • `none`: Disable quarantine. • `attacker`: Block all traffic from the attacker's IP address, and add the attacker's IP address to the banned user list. |
| `quarantine-expiry` `<###d##h##m>` | Set the duration of the quarantine, in days, hours, and minutes (###d##h##m) (1m - 364d23h59m, default = 5m). This option is available if `quarantine` is set `attacker`. |
| `quarantine-log {enable \|` `disable}` | Enable/disable quarantine logging (default = disable). This option is available if `quarantine` is set `attacker`. |
| `threshold <integer>` | The number of detected instances - packets per second or concurrent session number - that triggers the anomaly action. |

<!-- page 2173 -->

### Quarantine

Quarantine is used to block any further traffic from a source IP address that is considered a malicious actor or a source of traffic that is dangerous to the network. Traffic from the source IP address is blocked for the duration of the quarantine, and the source IP address is added to the banned user list.

The banned user list is kept in the kernel, and used by Antivirus, Data Loss Prevention (DLP), DoS, and Intrusion Prevention System (IPS). Any policies that use any of these features will block traffic from the attacker's IP address.

**To view the quarantined user list:**

```
# diagnose user banned-ip list
src-ip-addr
                  created
                                           expires
                                                                   cause
192.168.2.205
                  Wed Nov 25 12:47:54 2020 Wed Nov 25 12:57:54 2020 DOS
```

### Troubleshooting DoS attacks

The best way to troubleshoot DoS attacks is with Anomaly logs and IPS anomaly debug messages.

**To test an icmp_flood attack:**

**1.** From the Attacker, launch an icmp_flood with 50pps lasting for 3000 packets. **2.** On the FortiGate, configure continuous mode and create a DoS policy with an icmp_flood threshold of 30pps:

```
config firewall DoS-policy
    edit 1
        set name icmpFlood
        set interface "port1"
        set srcaddr "all"
        set dstaddr "all"
        set service "ALL"
        config anomaly
            edit "icmp_flood"
                set status enable
                set log enable
                set action block
                set threshold 30
            next
        end
    next
end
```

<!-- page 2174 -->
**3.** Configure the debugging filter:

```
# diagnose ips anomaly config
DoS sensors in kernel vd 0:
DoS id 1 proxy 0
  0 tcp_syn_flood status 0 log 0 nac 0 action 0 threshold 2000
  ...
  7 udp_dst_session status 0 log 0 nac 0 action 0 threshold 5000
  8 icmp_flood status 1 log 1 nac 0 action 7 threshold 30
  9 icmp_sweep status 0 log 0 nac 0 action 0 threshold 100
  ...
total # DoS sensors: 1.
# diagnose ips anomaly filter id 8
```

**4.** Launch the icmp_flood from a Linux machine. This example uses Nmap:

```
$ sudo nping --icmp --rate 50 -c 3000 192.168.2.50
SENT (0.0522s) ICMP [192.168.2.205 > 192.168.2.50 Echo request (type=8/code=0) id=8597 seq=1]
IP [ttl=64 id=47459 iplen=28 ]
...
Max rtt: 11.096ms | Min rtt: 0.028ms | Avg rtt: 1.665ms
Raw packets sent: 3000 (84.000KB) | Rcvd: 30 (840B) | Lost: 2970 (99.00%)
Nping done: 1 IP address pinged in 60.35 seconds
```

**5.** During the attack, check the anomaly list on the FortiGate:

```
# diagnose ips anomaly list
list nids meter:
id=icmp_flood
                      ip=192.168.2.50 dos_id=1 exp=998 pps=46 freq=50
total # of nids meters: 1.
```

| **id=icmp_flood** | The anomaly name. |
|---|---|
| **ip=192.168.2.50** | The IP address of the host that triggered the anomaly. It can be either the client or the server. |
|  | For icmp_flood, the IP address is the destination IP address. For icmp_ sweep, it would be the source IP address. |
| **dos_id=1** | The DoS policy ID. |
| **exp=998** | The time to be expired, in jiffies (one jiffy = 0.01 seconds). |
| **pps=46** | The number of packets that had been received when the diagnose command was executed. |
| **freq=50** | For session based anomalies, freq is the number of sessions. For packet rate based anomalies (flood, scan): • In continuous mode: freq is the greater of pps, or the number of packets received in the last second. • In periodic mode: freq is the pps. |

<!-- page 2175 -->

**6.** Go to *Log & Report > Security Events* and download the *Anomaly* logs:

```
date=2020-11-20 time=14:38:39 eventtime=1605911919824184594 tz="-0800" logid="0720018433"
type="utm" subtype="anomaly" eventtype="anomaly" level="alert" vd="root" severity="critical"
srcip=192.168.2.205 srccountry="Reserved" dstip=192.168.2.50 srcintf="port1"
srcintfrole="undefined" sessionid=0 action="clear_session" proto=1 service="PING" count=1307
attack="icmp_flood" icmpid="0x2195" icmptype="0x08" icmpcode="0x00" attackid=16777316
policyid=1 policytype="DoS-policy" ref="http://www.fortinet.com/ids/VID16777316" msg="anomaly:
icmp_flood, 31 > threshold 30, repeats 28 times" crscore=50 craction=4096 crlevel="critical"
date=2020-11-20 time=14:39:09 eventtime=1605911949826224056 tz="-0800" logid="0720018433"
type="utm" subtype="anomaly" eventtype="anomaly" level="alert" vd="root" severity="critical"
srcip=192.168.2.205 srccountry="Reserved" dstip=192.168.2.50 srcintf="port1"
srcintfrole="undefined" sessionid=0 action="clear_session" proto=1 service="PING" count=1497
attack="icmp_flood" icmpid="0x2195" icmptype="0x08" icmpcode="0x00" attackid=16777316
policyid=1 policytype="DoS-policy" ref="http://www.fortinet.com/ids/VID16777316" msg="anomaly:
icmp_flood, 50 > threshold 30, repeats 1497 times" crscore=50 craction=4096 crlevel="critical"
```

**Analysis**

In the first log message:

| **msg="anomaly: icmp_flood,** **31 > threshold 30** | At the beginning of the attack, a log is recorded when the threshold of 30pps is broken. |
|---|---|
| **repeats 28 times** | The number of packets that has exceeded the threshold since the last time a log was recorded. |
| **srcip=192.168.2.205** **dstip=192.168.2.50** | The source and destination IP addresses of the attack. |
| **action="clear_session"** | Equivalent to block. If `action` was set to `monitor` and logging was enabled, this would be `action="detected"`. |

In the second log message:

<!-- page 2176 -->

- Because it is an ongoing attack, the FortiGate generates one log message for multiple packets every 30 seconds..

- It will not generate a log message if:

- The same attack ID happened more than once in a five second period, or The same attack ID happened more than once in a 30 second period and the actions are the same

-  and have the same source and destination IP addresses.

| **msg="anomaly: icmp_flood,** **50 > threshold 30** | In the second before the log was recorded, 50 packets were detected, exceeding the configured threshold. |
|---|---|
| **repeats 1497 times** | The number of packets that has exceeded the threshold since the last time a log was recorded |

## Telemetry policy

This topic applies only to a FortiGate acting as a FortiTelemetry Controller with *FortiTelemetry* enabled on the *System > Feature Visibility* page. For a summary of FortiTelemetry-related tasks that you can do in FortiOS, see FortiTelemetry on page 143. See also *FortiTelemetry Administration Guide*.

A telemetry type of firewall policy must be created on the FortiTelemetry Controller to send monitoring tasks to the agents.

The telemetry firewall policy has type set to *Telemetry*, source set to telemetry addresses or telemetry address groups, and a telemetry profile selected. FortiTelemetry Controller uses the following firewall policy configuration elements to automatically create a monitor task for agents:

- FortiTelemetry agent from the policy source

- Applications to monitor from the telemetry profile

FortiOS automatically places the telemetry policy at the top of the policy table for you. This position allows the policy to function correctly.

You must also allow the monitor traffic from FortiGate.

**To configure a telemetry policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New* to create a new firewall policy. **3.** Configure the following settings:

| **Name** | Enter a name for the policy. |
|---|---|
| **Action** | Set the action to *Accept* to send monitoring tasks to the agents. |
| **Type** | Select *Telemetry* as the policy type. |
| **Incoming Interface** | Choose the FortiGate port that is used to connect to the FortiTelemetry agent(s). |
| **Outgoing Interface** | Select the outgoing interface. |

**4.** Set *Source* to one or more telemetry addresses or address groups.

<!-- page 2177 -->

See Telemetry addresses and address groups on page 2364 for more information. **a.** Click *Source*, and select *Telemetry Address* to display a list of telemetry addresses and telemetry address groups.

**b.** Select one or more addresses or address groups. **c.** Click *Close* when done. **5.** Set *Telemetry* to a telemetry security profile configured on the FortiGate. See Telemetry profile on page 2745 for more information. **6.** Click *OK* to save the policy. A message is displayed:

**7.** Click *OK* to continue. The policy is saved and displayed at the top of the policy table. The *Type* column displays *Telemetry*.

**To configure a FortiTelemetry policy in the CLI:**

**1.** Use the following commands to configure a telemetry policy in the CLI:

```
config firewall policy
  edit "3"
    show
      config firewall policy
        edit 3
          set name "FTLPolicyWin136"
          set uuid 2a86e78c-d9c9-51ef-33d5-6ddd81cfcc63
          set srcintf "port3"
          set dstintf "port1"
          set action accept
          set srcaddr "FTLWIN4665500001"
          set dstaddr "all"
          set schedule "always"
          set service "ALL"
          set telemetry-profile "default"
          set logtraffic all
          set nat enable
          set comments "FTLPolicyWin136"
        next
      end
```

<!-- page 2178 -->
## Access control lists

An access control list (ACL) is a granular, targeted blocklist that is used to block IPv4 and IPv6 packets on a specified interface based on the criteria configured in the ACL policy.

On FortiGate models with ports that are connected through an internal switch fabric with TCAM capabilities, ACL processing is offloaded to the switch fabric and does not use CPU resources. VLAN interfaces that are based on physical switch fabric interfaces are also supported. Interfaces that are connected through an internal switch fabric usually have names prefixed with *port* or *lan*, such as *port1* or *lan2*; other interfaces are not supported.

The packets will be processed by the CPU when offloading is disabled or not possible, such as when a port on a supported model does not connect to the internal fabric switch.

For a list of models that support ACL see config firewall acl.

### Example

**To block all IPv4 and IPv6 telnet traffic from port2 to Company_Servers:**

```
config firewall acl
    edit 1
       set interface "port2"
       set srcaddr "all"
       set dstaddr "Company_Servers"
       set service "TELNET"
    next
end
config firewall acl6
    edit 1
        set interface "port2"
        set srcaddr "all"
        set dstaddr "Company_Servers_v6"
        set service "TELNET"
    next
end
```

<!-- page 2179 -->
### Diagnose commands

**To check the number of packets dropped by an ACL:**

```
# diagnose firewall acl counter
ACL id 1 dropped 0 packets
# diagnose firewall acl counter6
ACL id 2 dropped 0 packets
```

**To clear the packet drop counters:**

```
# diagnose firewall acl clearcounter
# diagnose firewall acl clearcounter6
```

## Interface policies

Interface policies are implemented before the security policies and are only flow-based. They are configured in the CLI.

This feature allows you to attach a set of IPS policies with the interface instead of the forwarding path, so packets can be delivered to IPS before entering the firewall. This feature is used for following IPS deployments:

- One-Arm: By defining interface policies with IPS and DoS anomaly checks and enabling sniff-mode on the interface, the interface can be used for one-arm IDS. IPv6 IPS: IPS inspection can be enabled through interface IPv6 policy.

- 

- Scan traffic that is destined to the FortiGate.

- Scan and log traffic that are silently dropped or flooded by Firewall or Multicast traffic.

IPS sensors can be assigned to an interface policy. Both incoming and outgoing packets are inspected by IPS sensor (signature).

**To configure an interface policy:**

```
config firewall interface-policy
    edit 1
        set status enable
        set comments 'test interface policy #1'
        set logtraffic utm
        set interface "port2"
        set srcaddr all
        set dstaddr all
        set service "ALL"
        set application-list-status disable
        set ips-sensor-status disable
        set dsri disable
        set av-profile-status enable
        set av-profile default
        set webfilter-profile-status disable
    next
end
```

<!-- page 2180 -->
## Source NAT

Network Address Translation (NAT) is the process that enables a single device, such as a router or firewall, to act as an agent between the internet or public network and a local or private network. This agent acts in real-time to translate the source or destination IP address of a client or server on the network interface. Source IP translation enables a single, public address to represent a significantly larger number of private addresses. Destination IP translation enables the firewall to translate a public, destination address to a private address. So we don't have to configure a real public IP address for the server deployed in a private network.

NAT can be subdivided into two types:

- Source NAT (SNAT)

- Destination NAT (DNAT)

This section is about SNAT. Three NAT working modes are supported: static SNAT, dynamic SNAT, and central SNAT. For information about DNAT, see Destination NAT on page 2206.

The following topics provide instructions on configuring policies with source NAT:

- Static SNAT on page 2180

- Dynamic SNAT on page 2181

- Central SNAT on page 2191

- Configuring an IPv6 SNAT policy on page 2202

- SNAT policies with virtual wire pairs on page 2204

- Configuring PCP port mapping with SNAT and DNAT on page 2281

### Static SNAT

In static SNAT all internal IP addresses are always mapped to the same public IP address. This is a port address translation, Since we have 60416 available port numbers, this one public IP address can handle the conversion of 60,416 internal IP addresses to the same service, where a service is defined by a specified protocol, destination IP address, and destination port.

FortiGate firewall configurations commonly use the Outgoing Interface address.

<!-- page 2181 -->

### Sample configuration

The following example of static SNAT uses an internal network with subnet 10.1.100.0/24 (vlan20) and an external/ISP network with subnet 172.16.200.0/24 (vlan30).

When the clients in internal network need to access the servers in external network, We need to translate IP addresses from 10.1.100.0/24 to an IP address 172.16.200.0/24, In this example, we implement static SNAT by creating a firewall policy.

**To configure static NAT:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Configure the required policy parameters. **3.** Enable *NAT* and select *Use Outgoing Interface Address*. For packets that match this policy, its source IP address is translated to the IP address of the outgoing interface. **4.** The default setting for *Source Port Translation* is *When Port Conflicts*, which uses the original source port unless there is a conflict. If required, set it to *Always* to always change the source port for Source NAT, or *Never* to prevent Source NAT from changing a session's source port.

**5.** Click *OK*.

### Dynamic SNAT

Dynamic SNAT maps the private IP addresses to the first available public address from a pool of addresses. In the FortiGate firewall, this can be done by using IP pools. IP pools is a mechanism that allows sessions leaving the FortiGate firewall to use NAT. An IP pool defines a single IP address or a range of IP addresses to be used as the source address for the duration of the session. These assigned addresses are used instead of the IP address assigned to that FortiGate interface.

### IP pool types

FortiGate uses four types of IPv4 IP pools. This topic focuses on some of the differences between them.

**Overload**

This type of IP pool is similar to static SNAT mode. We need to define an external IP range that contains one or more IP addresses. When there is only one IP address it is almost the same as static SNAT, the outgoing

<!-- page 2182 -->

interface address is used. When it contains multiple IP addresses, it is equivalent to an extended mode of static SNAT.

For instance, if we define an overload type IP pool with two external IP addresses (172.16.200.1—172.16.200.2), since there are 60,416 available port numbers per IP, this IP pool can handle 60,416*2 internal IP addresses to the same service, where a service is defined by a specific protocol, destination IP address, and destination port.

The mapped IP address can be calculated from the source IP address. The index number of the address in the pool is the remainder of the source IP address, in decimal, divided by the number addresses in the pool.

To calculate the decimal value of the source IP address, either use an online calculator, or use the following equation: *a.b.c.d = a * (256)3 + b * (256)2 + c * (256) + d* For example: *192.168.0.1 = 192 * (256)3 + 168 * (256)2 + 0 * (256) + 1 = 3232235521*

If there is one IP pool, where:

- *P1* = the first address in the IP pool

- *R1* = the number of IP addresses in the IP pool

- *X* = the source IP address as a decimal number

- *Y* = the mapped IP address

Then the equation to determine the mapped address is:

*Y = P1 + X mod R1* For example:

| **IP pool** | **Source IP address** |
|---|---|
| 172.26.73.20 to 172.26.73.90 | 192.168.1.200 |

**1.** Convert the source IP address to a decimal number: *192 * (256)3 + 168 * (256)2 + 1 * (256) + 200 = 3232235976* **2.** Determine the number of IP addresses in the pool: *172.26.73.90 - 172.26.73.20 = 71* **3.** Find the remainder of the source IP address divided by the number of addresses in the pool: *3232235976 mod 71 = 26* **4.** Add the remainder to the first IP address in the pool: *172.26.73.20 + 26 = 172.26.73.46*

<!-- page 2183 -->

So, the mapped IP address is **172.26.73.46**.

If there are multiple IP pools, the calculation is similar to when there is only one pool.

If there are two IP pools, where:

- *P1* = the first address in the first IP pool

- *P2* = the first address in the second IP pool

- *R1* = the number of IP addresses in the first IP pool

- *R2* = the number of IP addresses in the second IP pool

- *X* = the source IP address as a decimal number

- *Y* = the mapped IP address

Then the equations to determine the mapped address are:

If *X mod (R1 + R2) >= R1*, then *Y = P2 + X mod R2* If *X mod (R1 + R2) < R1*, then *Y = P1 + X mod R1* For example:

| **IP pools** | **Source IP address** |
|---|---|
| pool01: 172.26.73.20 to 172.26.73.90 | 192.168.1.200 |

> pool02: 172.26.75.50 to 172.26.75.150

**1.** Convert the source IP address to a decimal number: *192 * (256)3 + 168 * (256)2 + 1 * (256) + 200 = 3232235976* **2.** Determine the total number of IP addresses in the pools: *(172.26.73.90 - 172.26.73.20) + (172.26.75.50 - 172.26.75.150) = 71 + 101 = 172* **3.** Find the remainder of the source IP address divided by the number of addresses in the pools: *3232235976 mod 172 = 108* **4.** The remainder is greater than the number of addresses in pool01, so the address is selected from pool02 and the remainder is recalculated based only on pool02: *3232235976 mod 101 = 40* **5.** Add the new remainder to the first IP address in pool02: *172.26.75.50 + 40 = 172.26.75.90* So, the mapped IP address is **172.26.75.90**.

**One-to-one**

This type of IP pool means that the internal IP address and the external (translated) IP address match one-to-one. The port address translation (PAT) is disabled when using this type of IP pool. For example, if we define a one-to-one type IP pool with two external IP addresses (172.16.200.1 - 172.16.200.2), this IP pool only can handle two internal IP addresses.

**Fixed port range**

For the overload and one-to-one IP pool types, we do not need to define the internal IP range. For the fixed port range type of IP pool, we can define both internal IP range and external IP range. Since each external IP address and the number of available port numbers is a specific number, if the number of internal IP addresses is also

<!-- page 2184 -->

determined, we can calculate the port range for each address translation combination. So we call this type fixed port range. This type of IP pool is a type of port address translation (PAT).

For instance, if we define one external IP address (172.16.200.1) and ten internal IP addresses (10.1.100.1-10.1.100.10), we have translation IP+Port combination like following table:

Custom port ranges, NAT64, and full cone NAT are supported. See Full cone NAT for fixed port range IP pools on page 2295 for more information about full cone NAT.

**Port block allocation**

This type of IP pool is also a type of port address translation (PAT). It gives users a more flexible way to control the way external IPs and ports are allocated. Users need to define *Block Size/Block Per User* and external IP range. *Block Size* means how many ports each Block contains. *Block per User* means how many blocks each user (internal IP) can use.

The following is a simple example:

- **External IP Range**: 172.16.200.1—172.16.200.1

- **Block Size**: 128

- **Block Per User**: 8

Result:

- **Total-PBAs**: 472 (60416/128)

- **Maximum ports can be used per User (Internal IP Address)**: 1024 (128*8)

- **How many Internal IP can be handled**: 59 (60416/1024 or 472/8)

Custom port ranges are supported.

A randomized port selection algorithm is also supported. The algorithm makes the port allocation process less predictable, which enhances security. The `port-random` option is available with:

- The `config firewall central-snat-map` command:

```
config firewall central-snat-map
    edit 1
        set port-preserve disable
        set port-random {enable | disable}
    next
end
```

- The `config firewall policy` command:

<!-- page 2185 -->

```
config firewall policy
    edit 1
        set port-preserve disable
        set port-random {enable | disable}
    next
end
```

| `port-random {enable \|` `disable}` | Enable/disable random source port selection for source NAT (default = disable). Available when `port-preserve` is disabled. |
|---|---|

Interim logs can be configured for port block allocation (PBA) NAT logging. This enables continuous access to PBA event logs during an ongoing session, and provides comprehensive logging throughout a session's lifespan.

PBA event logs are generated periodically based on the configured time interval:

```
config firewall ippool
    edit pba-ippool
        set type port-block-allocation
        set pba-interim-log <integer>
    next
end
```

For example, when the PBA interim log interval is set to 600 seconds, event logs are obtained every ten minutes:

- Configure the PBA IP pool with a time interval:

```
config firewall ippool
    edit "pba-ippool"
        set type port-block-allocation
        set startip 172.16.200.151
        set endip 172.16.200.151
        set block-size 64
        set num-blocks-per-user 1
        set pba-interim-log 600
    next
end
```

- Check the event logs:

```
# execute log display
2 logs found.
2 logs returned.
1: date=2024-02-04 time=13:34:04 eventtime=1707082444264865326 tz="-0800" logid="0100022024"
type="event" subtype="system" level="notice" vd="vdom1" logdesc="IP pool PBA interim log"
action="ippool-interim" saddr="10.1.100.42" nat=172.16.200.151 portbegin=5117 portend=5180
poolname="pba-ippool" duration=1200 msg="IPpool interim"
2: date=2024-02-04 time=13:24:03 eventtime=1707081844204865060 tz="-0800" logid="0100022024"
type="event" subtype="system" level="notice" vd="vdom1" logdesc="IP pool PBA interim log"
action="ippool-interim" saddr="10.1.100.42" nat=172.16.200.151 portbegin=5117 portend=5180
poolname="pba-ippool" duration=600 msg="IPpool interim"
```

<!-- page 2186 -->
### Sample configuration

When an IP pool object is created with *ARP Reply* enabled, the object does not need to be referenced in any policies before a FortiGate interface starts responding to ARP requests for the addresses in the IP pool.

**To configure overload IP pool in the GUI:**

**1.** In *Policy & Objects > IP Pools*, click *IP Pool*. **2.** Click *Create new*. **3.** Set *Type* to *Overload*. **4.** Enter the external IP range separated by a hyphen (*172.16.200.1-172.16.200.1*).

**5.** Click *OK*.

**To configure overload IP pool in the CLI:**

```
config firewall ippool
    edit "Overload-ippool"
        set startip 172.16.200.1
        set endip 172.16.200.1
    next
end
```

**To configure one-to-one IP pool using the GUI:**

**1.** In *Policy & Objects > IP Pools*, click *IP Pool*. **2.** Click *Create new*. **3.** Set *Type* to *One-to-One*. **4.** Enter the external IP range separated by a hyphen (*172.16.200.1-172.16.200.2*).

<!-- page 2187 -->

**5.** Click *OK*.

**To configure one-to-one IP pool in the CLI:**

```
config firewall ippool
    edit "One-to-One-ippool"
        set type one-to-one
        set startip 172.16.200.1
        set endip 172.16.200.2
    next
end
```

**To configure fixed port range IP pool in the GUI:**

**1.** In *Policy & Objects > IP Pools*, click *IP Pool*. **2.** Click *Create new*. **3.** Set *Type* to *Fixed Port Range*. **4.** Enter the external IP range separated by a hyphen *172.16.200.1-172.16.200.1*). **5.** Enter the internal IP range separated by a hyphen *10.1.100.1-10.1.100.10*). **6.** (Optional) Enter the start port and end port numbers.

<!-- page 2188 -->

**7.** Click *OK*.

**To configure fixed port range IP pool in the CLI:**

```
config firewall ippool
    edit "FPR-ippool"
        set type fixed-port-range
        set startip 172.16.200.1
        set endip 172.16.200.1
        set startport 5117
        set endport 65533
        set source-startip 10.1.100.1
        set source-endip 10.1.100.10
   next
end
```

**To configure NAT64 FPR IP pools in the GUI:**

**1.** Go to *Policy & Objects > IP Pools*. **2.** Select the *IP Pool* tab and click *Create New*. **3.** Set the following options:

| *Name* | Enter a name. |
|---|---|
| *Type* | Select *Fixed Port Range*. |
| *External IP Range* | Enter the IP address range. |
| *NAT64* | Enable. |
| *IPv6 Source Prefix* | Enter the source IPv6 network to be translated. |
| *Custom IPv6 Prefix Length* | Enter the subnet length of a single deterministic NAT64 client. |

<!-- page 2189 -->

**4.** Set the remaining options as needed and click *OK*.

**To configure NAT64 FPR IP pools in the CLI:**

```
config firewall ippool
    edit "test-new-fpr64-ippool"
        set type fixed-port-range
        set startip 172.16.202.0
        set endip 172.16.202.3
        set startport 1024
        set endport 65535
        set nat64 enable
        set source-prefix6 2000:10:1:100::/64
        set client-prefix-length 68
        set tcp-session-quota 20
        set udp-session-quota 20
        set icmp-session-quota 10
    next
end
```

**To configure port block allocation IP pool in the GUI:**

**1.** In *Policy & Objects > IP Pools*, click *IP Pool*. **2.** Click *Create new*. **3.** Set *Type* to *Port Block Allocation*. **4.** Enter the external IP range separated by a hyphen *172.16.200.1-172.16.200.1*).

<!-- page 2190 -->

**5.** Click *OK*.

**To configure port block allocation IP pool in the CLI:**

```
config firewall ippool
    edit PBA-ippool
        set type port-block-allocation
        set startip 172.16.200.1
        set endip 172.16.200.1
        set startport 5117
        set endport 65533
        set block-size 128
        set num-blocks-per-user 8
    next
end
```

### IP pools and VIPs as local IP addresses

IP pools and VIPs are considered local IP addresses if responding to ARP requests on these external IP addresses is enabled (`set arp-reply enable`, by default). In this case, the FortiGate is considered a destination for those IP addresses and can receive reply traffic at the application layer successfully.

However, as a side-effect, once an IP pool or VIP has been configured, even if it is never used in a firewall policy, the FortiGate considers it as a local address and will not forward traffic based on the routing table. Therefore, any unused IP pools or VIPs should be deleted to prevent any unexpected behavior.

For a history of behavior changes related to IP pools and VIPs, see Technical Tip: IP pool and virtual IP behavior changes in FortiOS 6.4, 7.0, 7.2, and 7.4.

<!-- page 2191 -->

### Central SNAT

The central SNAT table enables you to define and control (with more granularity) the address translation performed by FortiGate. With the NAT table, you can define the rules for the source address or address group, and which IP pool the destination address uses.

FortiGate reads the NAT rules from the top down until it hits a matching rule for the incoming address. This enables you to create multiple NAT policies that dictate which IP pool is used based on source address, destination address, and source port. NAT policies can be rearranged within the policy list. NAT policies are applied to network traffic after a security policy.

The central SNAT table allows you to create, edit, delete, and clone central SNAT entries.

### Central SNAT notes

- The central NAT feature is not enabled by default.

- If central NAT is enabled, the NAT option under IPv4 policies is skipped and SNAT must be done via `central-snat-map`. The firewall policy list and dialog boxes have messages and redirection links to show this information.

- If NGFW mode is policy-based, then it is assumed that central NAT (specifically SNAT) is enabled implicitly.

### Sample configuration

**To enable central SNAT from the GUI:**

**1.** In *System > Settings > General*, under *System Operations Settings*, enable *Central SNAT*. **2.** Click *Apply*.

**To enable or disable central SNAT using the CLI:**

```
config system settings
   set central-nat {enable | disable}
end
```

When central NAT is enabled, *Policy & Objects* displays the Central SNAT section.

The Central SNAT policy has many options:

| **Field** | **Description** |
|---|---|
| Type | Specify whether you are performing SNAT on IPv4 or IPv6. This option only appears when IPv6 is enabled under *Feature Visibility*. |
| Incoming Interface | Specify one or more interfaces for the ingress traffic. |
| Outgoing Interface | Specify one or more interfaces for the egress traffic. |
| Source Address | Specify the address or address group of the source. |
| Destination Address | Specify the address or address group of the destination. |
| **Field** | **Description** |
| NAT | Enable or disable to perform NAT. When disabled, no source address translation will occur. |
| IP Pool Configuration | Use outgoing interface address: • Use the address of the outgoing interfaces as source address. Use Dynamic IP Pool: • Choose an IP Pool to perform source NAT. |
| Protocol | Choose from any, TCP, UDP, SCTP, or specify the protocol number to match. For example, for ICMP, click *specify* with the protocol number 1. |
| Explicit port mapping | Enable in order to match this NAT policy only when the following ports are a match: • Choose an original source port from one to 65535. NAT'd port will be chosen by the FortiGate based on the IP Pool configuration. Explicit port mapping cannot apply to some protocols which do not use ports, such as ICMP. When enabling a NAT policy which uses Explicit port mapping, always consider that ICMP traffic will not match this policy. When using IP Pools, only the Overload type IP Pool allows Explicit port mapping. When Explicit port mapping is applied, you must define an original source port range and a translated sort port range. The source port will map one to one with the translated port. Refer to Dynamic SNAT to understand how each IP Pool type works. |
| Comments | Enter comments for this NAT policy. |
| Enable this policy | Enable or disable this policy. |

<!-- page 2192 -->

**To configure central SNAT using the CLI:**

```
config firewall central-snat-map
    edit <policyID number>
        set status {enable | disable}
        set orig-addr <valid address object preconfigured on the FortiGate>
        set srcintf <name of interface on the FortiGate>
        set dst-addr <valid address object preconfigured on the FortiGate>
        set dstintf <name of interface on the FortiGate>
        set protocol <integer for protocol number>
        set dst-port <integer for destination port or port range>
        set orig-port <integer for original port number>
        set nat-port <integer for translated port number>
        set comments <string>
    next
end
```

Setting the destination port for traffic matching is available when the protocols are TCP, UDP, or SCTP.

The following examples demonstrate configuring central SNAT:

<!-- page 2193 -->

- Example one: Apply SNAT to all traffic on page 2193

- Example two: Apply an IP pool to all TCP traffic on page 2193

- Example three: Apply an IP pool to all traffic with a specific original port range on page 2195

- Example four: Create two central SNAT rules on page 2196

- Example five: Fine-tuning source port behavior on page 2198

IP address external feed objects can also be used as the source address of central SNAT policies. See Apply external feed connectors as source addresses in central SNAT on page 5336.

### Example one: Apply SNAT to all traffic

Apply SNAT to all traffic from port2 to port3.

**To configure from the CLI:**

```
config firewall central-snat-map
    edit 1
        set srcintf "port3"
        set dstintf "port2"
        set orig-addr "all"
        set dst-addr "all"
    next
end
```

### Example two: Apply an IP pool to all TCP traffic

Apply an IP pool to all traffic from port3 to port2 that are TCP. NAT all other traffic using the outgoing interface IP.

**To configure from the CLI:**

```
config firewall ippool
    edit "Overload-IPPOOL"
        set startip 192.168.2.201
        set endip 192.168.2.202
    next
end
config firewall central-snat-map
    edit 1
        set srcintf "port3"
        set dstintf "port2"
        set orig-addr "all"
        set dst-addr "all"
        set protocol 6
        set nat-ippool "Overload-IPPOOL"
    next
    edit 2
        set srcintf "port3"
        set dstintf "port2"
        set orig-addr "all"
        set dst-addr "all"
    next
end
```

<!-- page 2194 -->
**To collect session table output from the CLI:**

```
diagnose sys session list
```

The TCP session (protocol 6) is NAT’d with Overload-IPPOOL to 192.168.2.201:

```
session info: proto=6 proto_state=05 duration=14 expire=0 timeout=3600 flags=00000000 socktype=0
sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty
statistic(bytes/packets/allow_err): org=860/7/1 reply=555/8/1 tuples=2
tx speed(Bps/kbps): 60/0 rx speed(Bps/kbps): 38/0
orgin->sink: org pre->post, reply pre->post dev=9->6/6->9 gwy=192.168.2.1/192.168.0.10
hook=post dir=org act=snat 192.168.0.10:49531->23.57.57.114:443(192.168.2.201:61776)
hook=pre dir=reply act=dnat 23.57.57.114:443->192.168.2.201:61776(192.168.0.10:49531)
pos/(before,after) 0/(0,0), 0/(0,0)
dst_mac=04:d5:90:5f:a2:2a
misc=0 policy_id=2 auth_info=0 chk_client_info=0 vd=0
serial=00011065 tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x040000
```

A UDP session (protocol 17) is NAT’d to the outgoing interface IP address 192.168.2.86:

```
session info: proto=17 proto_state=01 duration=16 expire=163 timeout=0 flags=00000000 socktype=0
sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ helper=dns-udp vlan_cos=0/255
state=may_dirty
statistic(bytes/packets/allow_err): org=59/1/1 reply=187/1/1 tuples=2
tx speed(Bps/kbps): 3/0 rx speed(Bps/kbps): 11/0
orgin->sink: org pre->post, reply pre->post dev=9->6/6->9 gwy=192.168.2.1/192.168.0.10
hook=post dir=org act=snat 192.168.0.10:52177->4.2.2.1:53(192.168.2.86:61770)
hook=pre dir=reply act=dnat 4.2.2.1:53->192.168.2.86:61770(192.168.0.10:52177)
dst_mac=04:d5:90:5f:a2:2a
misc=0 policy_id=2 auth_info=0 chk_client_info=0 vd=0
serial=00011061 tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x040000
```

<!-- page 2195 -->
### Example three: Apply an IP pool to all traffic with a specific original port range

Apply an IP Pool to all traffic from port3 to port2 that have a specific original port range, mapping the ports to the same NAT'd port range. Nat all other traffic using the outgoing interface IP.

**To configure from the CLI:**

```
config firewall central-snat-map
    edit 1
        set srcintf "port3"
        set dstintf "port2"
        set orig-addr "all"
        set dst-addr "all"
        set orig-port 50000-65535
        set nat-ippool "Overload-IPPOOL"
        set nat-port 50000-65535
    next
    edit 2
        set srcintf "port3"
        set dstintf "port2"
        set orig-addr "all"
        set dst-addr "all"
    next
end
```

**To collect session table output from the CLI:**

```
diagnose sys session list
```

Traffic with original port in the range between 50000-65535 will be NAT'd with the Overload type IP Pool. The mapped port is in the same port range:

```
session info: proto=17 proto_state=01 duration=3 expire=176 timeout=0 flags=00000000 socktype=0
sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ helper=dns-udp vlan_cos=0/255
state=may_dirty
statistic(bytes/packets/allow_err): org=71/1/1 reply=123/1/1 tuples=2
tx speed(Bps/kbps): 23/0 rx speed(Bps/kbps): 40/0
orgin->sink: org pre->post, reply pre->post dev=9->6/6->9 gwy=192.168.2.1/192.168.0.10
hook=post dir=org act=snat 192.168.0.10:52540->4.2.2.1:53(192.168.2.201:52540)
hook=pre dir=reply act=dnat 4.2.2.1:53->192.168.2.201:52540(192.168.0.10:52540)
dst_mac=04:d5:90:5f:a2:2a
misc=0 policy_id=2 auth_info=0 chk_client_info=0 vd=0
serial=00011399 tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x040000
```

Traffic with original port outside the range of 50000-65535 will be NAT'd to the outgoing interface IP:

<!-- page 2196 -->

```
session info: proto=6 proto_state=01 duration=3 expire=3597 timeout=3600 flags=00000000 socktype=0
sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty
statistic(bytes/packets/allow_err): org=2262/10/1 reply=2526/11/1 tuples=2
tx speed(Bps/kbps): 741/5 rx speed(Bps/kbps): 828/6
orgin->sink: org pre->post, reply pre->post dev=9->6/6->9 gwy=192.168.2.1/192.168.0.10
hook=post dir=org act=snat 192.168.0.10:49805->142.250.68.66:443(192.168.2.86:62214)
hook=pre dir=reply act=dnat 142.250.68.66:443->192.168.2.86:62214(192.168.0.10:49805)
pos/(before,after) 0/(0,0), 0/(0,0)
dst_mac=04:d5:90:5f:a2:2a
misc=0 policy_id=2 auth_info=0 chk_client_info=0 vd=0
serial=0001139a tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x040000
```

Protocols which do not use ports, such as ICMP, will be NAT'd to the outgoing interface IP:

```
session info: proto=1 proto_state=00 duration=7 expire=59 timeout=0 flags=00000000 socktype=0
sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty
statistic(bytes/packets/allow_err): org=480/8/1 reply=480/8/1 tuples=2
tx speed(Bps/kbps): 66/0 rx speed(Bps/kbps): 66/0
orgin->sink: org pre->post, reply pre->post dev=9->6/6->9 gwy=192.168.2.1/192.168.0.10
hook=post dir=org act=snat 192.168.0.10:1->4.2.2.1:8(192.168.2.86:62209)
hook=pre dir=reply act=dnat 4.2.2.1:62209->192.168.2.86:0(192.168.0.10:1)
dst_mac=04:d5:90:5f:a2:2a
misc=0 policy_id=2 auth_info=0 chk_client_info=0 vd=0
serial=0001138b tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x040000
```

### Example four: Create two central SNAT rules

In the following example, two central SNAT rules will be created:

Rule 3 will have a destination port set and IP pool `test-ippool4-3` applied.

- 

- Rule 5 will have IP pool `test-ippool4-1` applied but will not set the destination port.

Example traffic will then be passed to see how the rule is matched.

<!-- page 2197 -->

**To test central SNAT rule destination port support:**

**1.** Configure central SNAT rule 3 with the destination port range specified:

```
config firewall ippool
    edit "test-ippool4-3"
        set startip 172.16.200.150
        set endip 172.16.200.150
    next
end
config firewall central-snat-map
    edit 3
        set srcintf "port24"
        set dstintf "port17"
        set orig-addr "all"
        set dst-addr "all"
        set protocol 6
        set nat-ippool "test-ippool4-3"
        set dst-port 80-443
    next
end
```

**2.** Configure central SNAT rule 5:

```
config firewall ippool
    edit "test-ippool4-1"
        set startip 172.16.200.151
        set endip 172.16.200.151
    next
end
config firewall central-snat-map
    edit 5
        set srcintf "port24"
        set dstintf "port17"
        set orig-addr "all"
        set dst-addr "all"
        set nat-ippool "test-ippool4-1"
    next
end
```

**3.** Send HTTP traffic to pass through the FortiGate that is expected to match central SNAT rule 3. IP pool `test-ippool4-3` will perform source NAT. **4.** Check the session to review for expected behavior:

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=2 expire=3599 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty f00
statistic(bytes/packets/allow_err): org=1800/31/1 reply=77304/60/1 tuples=2
tx speed(Bps/kbps): 602/4 rx speed(Bps/kbps): 25854/206
orgin->sink: org pre->post, reply pre->post dev=24->17/17->24 gwy=172.16.200.55/10.1.100.42
hook=post dir=org act=snat 10.1.100.42:46731->172.16.200.55:80(172.16.200.150:46731)
hook=pre dir=reply act=dnat 172.16.200.55:80->172.16.200.150:46731(10.1.100.42:46731)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=99 pol_uuid_idx=15864 auth_info=0 chk_client_info=0 vd=0
serial=00003c37 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session 1
```

<!-- page 2198 -->
**5.** Send PING traffic to pass through the FortiGate that is expected to match central SNAT rule 5. IP pool `test-ippool4-1` will perform source NAT. **6.** Check the session to review for expected behavior:

```
# diagnose sys session list
session info: proto=1 proto_state=00 duration=2 expire=59 timeout=0 flags=00000000 socktype=0
sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty f00
statistic(bytes/packets/allow_err): org=252/3/1 reply=252/3/1 tuples=2
tx speed(Bps/kbps): 99/0 rx speed(Bps/kbps): 99/0
orgin->sink: org pre->post, reply pre->post dev=24->17/17->24 gwy=172.16.200.55/10.1.100.42
hook=post dir=org act=snat 10.1.100.42:36732->172.16.200.55:8(172.16.200.151:36732)
hook=pre dir=reply act=dnat 172.16.200.55:36732->172.16.200.151:0(10.1.100.42:36732)
misc=0 policy_id=99 pol_uuid_idx=15864 auth_info=0 chk_client_info=0 vd=0
serial=00003f62 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session 1
```

### Example five: Fine-tuning source port behavior

FortiOS supports maintaining or altering the original source port in SNAT using the `port-preserve` command:

- When `port-preserve` is enabled, SNAT will use the original source port if it is not already in use. This is the default.

- When `port-preserve` is disabled, SNAT will always change the source port to use the next higher, available port in the range. When the highest available port is reached, the counter will roll back to the first available port in the range. This allows ports to remain free until the counter rolls back to them.

The `port-preserve` command is available for the central SNAT or for firewall policies when NAT is enabled.

<!-- page 2199 -->

Only ports within the source port range of 5117 to 65533 will be preserved. Anything below 5117 will be translated to a port higher than 5117 based on the internal SNAT source port algorithm. If your source port is less than 5117 and you want to preserve it, explicit port mapping must be used. For more information, see Explicit port mapping on page 2192.

**To configure source port behavior for central SNAT:**

```
config firewall central-snat-map
    edit 1
        set port-preserve {enable | disable}
    next
end
```

**To preserve the original source port in a firewall policy:**

**1.** Enable original source port preservation in the policy:

```
config firewall policy
    edit 2
        set srcintf "port7"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
        set port-preserve enable
    next
end
```

**2.** Check the session after the first traffic passes through the FortiGate:

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=7 expire=3594 timeout=3600 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty src-vis
statistic(bytes/packets/allow_err): org=165/3/1 reply=112/2/1 tuples=2
tx speed(Bps/kbps): 21/0 rx speed(Bps/kbps): 14/0
orgin->sink: org pre->post, reply pre->post dev=15->9/9->15 gwy=0.0.0.0/10.2.2.1
hook=post dir=org act=snat 10.1.100.42:20042->172.16.200.155:2156(172.16.200.199:5162)
hook=pre dir=reply act=dnat 172.16.200.155:2156->172.16.200.199:5162(10.1.100.42:20042)
po/(before,after) 0/(0,0), 0/(0,0)
src_mac=94:ff:3c:6e:d2:90
                           dst_mac=00:0c:29:3d:83:02
misc=0 policy_id=2 pol_uuid_idx=16000 auth_info=0 chk_client_info=0 vd=1
serial=0001cf04 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 mac-host-check disabled-by-policy
total session: 1
```

<!-- page 2200 -->
SNAT uses source port 5162. **3.** Clear the old session. **4.** Send traffic again with the same source port from the client. **5.** Check the new session:

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=4 expire=3598 timeout=3600 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty src-vis
statistic(bytes/packets/allow_err): org=165/3/1 reply=112/2/1 tuples=2
tx speed(Bps/kbps): 41/0 rx speed(Bps/kbps): 28/0
orgin->sink: org pre->post, reply pre->post dev=15->9/9->15 gwy=0.0.0.0/10.2.2.1
hook=post dir=org act=snat 10.1.100.42:20042->172.16.200.155:2156(172.16.200.199:5162)
hook=pre dir=reply act=dnat 172.16.200.155:2156->172.16.200.199:5162(10.1.100.42:20042)
pos/(before,after) 0/(0,0), 0/(0,0)
src_mac=94:ff:3c:6e:d2:90
                           dst_mac=00:0c:29:3d:83:02
misc=0 policy_id=2 pol_uuid_idx=16000 auth_info=0 chk_client_info=0 vd=1
serial=0001d0bf tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 mac-host-check disabled-by-policy
total session: 1
```

The same source port has been used.

**To alter the original source port in a firewall policy:**

**1.** Disable original source port preservation in the policy:

```
config firewall policy
    edit 2
        set srcintf "port7"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
        set port-preserve disable
    next
end
```

<!-- page 2201 -->
**2.** Check the session after the first traffic passes through the FortiGate:

```
# diagnose sys session list
session info: proto=6 proto_state=05 duration=34 expire=113 timeout=3600 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty
statistic(bytes/packets/allow_err): org=269/5/1 reply=164/3/1 tuples=2
tx speed(Bps/kbps): 4/0 rx speed(Bps/kbps): 2/0
orgin->sink: org pre->post, reply pre->post dev=15->9/9->15 gwy=0.0.0.0/10.2.2.1
hook=post dir=org act=snat 10.1.100.42:20042->172.16.200.155:2156(172.16.200.199:5149)
hook=pre dir=reply act=dnat 172.16.200.155:2156->172.16.200.199:5149(10.1.100.42:20042)
pos/(before,after) 0/(0,0), 0/(0,0)
src_mac=94:ff:3c:6e:d2:90
                           dst_mac=00:0c:29:3d:83:02
misc=0 policy_id=2 pol_uuid_idx=16000 auth_info=0 chk_client_info=0 vd=1
serial=0004a004 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session: 1
```

SNAT uses source port 5149. **3.** Clear the old session. **4.** Send traffic again with the same source port from the client. **5.** Check the new session:

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=3 expire=3597 timeout=3600 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty
statistic(bytes/packets/allow_err): org=165/3/1 reply=112/2/1 tuples=2
tx speed(Bps/kbps): 49/0 rx speed(Bps/kbps): 33/0
orgin->sink: org pre->post, reply pre->post dev=15->9/9->15 gwy=0.0.0.0/10.2.2.1
hook=post dir=org act=snat 10.1.100.42:20042->172.16.200.155:2156(172.16.200.199:5151)
hook=pre dir=reply act=dnat 172.16.200.155:2156->172.16.200.199:5151(10.1.100.42:20042)
pos/(before,after) 0/(0,0), 0/(0,0)
src_mac=94:ff:3c:6e:d2:90
                           dst_mac=00:0c:29:3d:83:02
misc=0 policy_id=2 pol_uuid_idx=16000 auth_info=0 chk_client_info=0 vd=1
serial=0004a1a5 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session: 1
```

A new source port has been used. **6.** Clear the old session again.

<!-- page 2202 -->

**7.** Send traffic again with the same source port from the client. **8.** Check the new session:

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=20 expire=3581 timeout=3600 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty
statistic(bytes/packets/allow_err): org=165/3/1 reply=112/2/1 tuples=2
tx speed(Bps/kbps): 8/0 rx speed(Bps/kbps): 5/0
orgin->sink: org pre->post, reply pre->post dev=15->9/9->15 gwy=0.0.0.0/10.2.2.1
hook=post dir=org act=snat 10.1.100.42:20042->172.16.200.155:2156(172.16.200.199:5153)
hook=pre dir=reply act=dnat 172.16.200.155:2156->172.16.200.199:5153(10.1.100.42:20042)
pos/(before,after) 0/(0,0), 0/(0,0)
src_mac=94:ff:3c:6e:d2:90
                           dst_mac=00:0c:29:3d:83:02
misc=0 policy_id=2 pol_uuid_idx=16000 auth_info=0 chk_client_info=0 vd=1
serial=0004a519 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session: 1
```

Another new source port has been used.

### Configuring an IPv6 SNAT policy

IPv4 and IPv6 central SNAT maps are displayed in the same table.

**To configure an IPv6 policy with central SNAT in the GUI:**

**1.** Enable central SNAT: **a.** In the Global VDOM, go to *System > VDOM*. **b.** Select a VDOM and click *Edit*. The *Edit Virtual Domain Settings* pane opens. **c.** Enable *Central SNAT*.

**d.** Click *OK*.

<!-- page 2203 -->

**2.** In the VDOM with central SNAT enabled (FG-traffic in this example), go to *Policy & Objects > Central SNAT* and click *Create New*. **3.** Configure the policy settings: **a.** For *Type*, select *IPv6*. **b.** Enter the interface, address, and IP pool information. **c.** Configure the remaining settings as needed.

**d.** Click *OK*. The matching SNAT traffic will be handled by the IPv6 central SNAT map.

**To configure an IPv6 policy with central SNAT in the CLI:**

**1.** Enable central SNAT:

```
config vdom
    edit FG-traffic
        config system settings
            set central-nat enable
        end
    next
end
```

**2.** Create an IPv6 central SNAT policy:

```
config vdom
    edit FG-traffic
        config firewall central-snat-map
            edit 2
                set type ipv6
                set srcintf "wan2"
                set dstintf "wan1"
                set orig-addr6 "all"
                set dst-addr6 "all"
                set nat-ippool6 "test-ippool6-1"
            next
        end
    next
end
```

<!-- page 2204 -->
**3.** Verify the SNAT traffic:

```
(FG-traffic) # diagnose sniffer packet any icmp6 4
interfaces=[any]
filters=[icmp6]
3.602891 wan2 in 2000:10:1:100::41 -> 2000:172:16:200::55: icmp6: echo request seq 0
3.602942 wan1 out 2000:172:16:200::199 -> 2000:172:16:200::55: icmp6: echo request seq 0
3.603236 wan1 in 2000:172:16:200::55 -> 2000:172:16:200::199: icmp6: echo reply seq 0
3.603249 wan2 out 2000:172:16:200::55 -> 2000:10:1:100::41: icmp6: echo reply seq 0
4.602559 wan2 in 2000:10:1:100::41 -> 2000:172:16:200::55: icmp6: echo request seq 1
4.602575 wan1 out 2000:172:16:200::199 -> 2000:172:16:200::55: icmp6: echo request seq 1
4.602956 wan1 in 2000:172:16:200::55 -> 2000:172:16:200::199: icmp6: echo reply seq 1
4.602964 wan2 out 2000:172:16:200::55 -> 2000:10:1:100::41: icmp6: echo reply seq 1
^C
8 packets received by filter
0 packets dropped by kernel
```

### SNAT policies with virtual wire pairs

Source NAT (SNAT) can be configured in IPv4 and IPv6 policies with virtual wire pair (VWP) interfaces, and between VWP interfaces when central NAT is enabled.

**To configure a policy using SNAT and a VWP interface when central NAT is disabled:**

**1.** Create the VWP interface:

```
config system virtual-wire-pair
    edit "test-vw-1"
        set member "port1" "port4"
    next
end
```

**2.** Create the IP pool. The IP pool must have a different subnet than the VWP peers.

```
config firewall ippool
    edit "vwp-pool-1"
        set startip 172.16.222.99
        set endip 172.16.222.100
    next
end
```

<!-- page 2205 -->
**3.** Configure the firewall policy:

```
config firewall policy
    edit 88
        set srcintf "port4"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
        set ippool enable
        set poolname "vwp-pool-1"
    next
end
```

**4.** Verify the IP pool functions as expected and traffic passes through:

```
# diagnose sniffer packet any icmp 4
interfaces=[any]
filters=[icmp]
23.438095 port4 in 172.16.200.11 -> 172.16.200.156: icmp: echo request
23.438126 port1 out 172.16.222.100 -> 172.16.200.156: icmp: echo request
23.438492 port1 in 172.16.200.156 -> 172.16.222.100: icmp: echo reply
23.438501 port4 out 172.16.200.156 -> 172.16.200.11: icmp: echo reply
24.439305 port4 in 172.16.200.11 -> 172.16.200.156: icmp: echo request
24.439319 port1 out 172.16.222.100 -> 172.16.200.156: icmp: echo request
24.439684 port1 in 172.16.200.156 -> 172.16.222.100: icmp: echo reply
24.439692 port4 out 172.16.200.156 -> 172.16.200.11: icmp: echo reply
8 packets received by filter
0 packets dropped by kernel
```

**To configure a SNAT between VWP interfaces when central NAT is enabled:**

**1.** Enable central NAT:

```
config system settings
    set central-nat enable
end
```

**2.** Create the VWP interface:

```
config system virtual-wire-pair
    edit "test-vw-1"
        set member "port1" "port4"
    next
end
```

**3.** Create the IP pool. The IP pool must have a different subnet than the VWP peers.

<!-- page 2206 -->

```
config firewall ippool
    edit "vwp-pool-1"
        set startip 172.16.222.99
        set endip 172.16.222.100
    next
end
```

**4.** Configure the SNAT policy:

```
config firewall central-snat-map
    edit 2
        set srcintf "port4"
        set dstintf "port1"
        set orig-addr "all"
        set dst-addr "all"
        set nat-ippool "vwp-pool-1"
    next
end
```

**5.** Configure the firewall policy:

```
config firewall policy
    edit 90
        set srcintf "port4"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
end
```

## Destination NAT

Network Address Translation (NAT) is the process that enables a single device, such as a router or firewall, to act as an agent between the internet or public network and a local or private network. This agent acts in real-time to translate the source or destination IP address of a client or server on the network interface. NAT can be subdivided into two types:

- Source NAT (SNAT)

- Destination NAT (DNAT)

This section is about DNAT. For information about SNAT, see Source NAT on page 2180.

A virtual IP (VIP) maps external IP addresses to internal IP addresses for DNAT. See Configuring VIPs on page 2207 and Configuring VIP groups on page 2210.

The following types of VIPs can be created:

<!-- page 2207 -->

| Static VIP | A virtual IP that maps an IP address or range to another IP address or range. Custom settings can allow the VIP to be filtered by Source Address and/or services, so that the VIP only applies to the filtered traffic. See Static virtual IPs on page 2211. |
|---|---|
| Static VIP with services | A virtual IP that defines services for a single port number mapping. See Virtual IP with services on page 2212. |
| Static VIP with port forwarding | A virtual IP that hides the port number for an internal server or maps several internal servers to the same public IP address. See Virtual IPs with port forwarding on page 2214. See also . |
| FQDN-based VIP | A virtual IP mapped to an FQDN. See Configure FQDN-based VIPs on page 2228. |
| Virtual server load balancing | A special type of virtual IP used to implement server load balancing. See Virtual server load balance on page 2216. Virtual IPs can also be used for server load balance multiplexing. See Virtual server load balance multiplexing on page 2226. ZTNA access proxy VIPs support the same HTTP multiplexing settings. See HTTP2 connection coalescing and concurrent multiplexing for ZTNA on page 1899. |
| Central DNAT | Where DNAT is configured by creating virtual IPs and selecting the VIPs in firewall policies, central NAT is not configured in the firewall policy. Central NAT is enabled in *System Settings*. When enabled, the *Policy* *& Objects* tree displays the *Central SNAT* policy option. Use the *Central* *SNAT* policy to configure VIPs as separate objects. During use, FortiGate reads the enabled NAT rules from the top down, until it locates a matching rule. See Central DNAT on page 2229. |

See also Configuring PCP port mapping with SNAT and DNAT on page 2281.

### Configuring VIPs

Virtual IPs can be configured for IPv4 and IPv6. After creating the VIP, add it to a firewall policy.

FortiOS does not check whether VIPs overlap. As a result, you can configure multiple VIPs with the same external interface and IP. However, you can view overlapping VIPs in the security rating report. See Viewing VIP overlap in security rating reports on page 2209.

**To configure a VIP in the GUI:**

**1.** Go to *Policy & Objects > Virtual IPs*. **2.** Select the *Virtual IP* tab, and click *Create New*. **3.** Configure the following settings:

| Name | Enter a name for the VIP. |
|---|---|
| Comments | Enter a description of the VIP. |
| Color | Click *Change* to select a color for the VIP. |
| Network |  |

| Interface (`extintf`) | The external interface that the firewall policy source interface must match. For example, if the external interface is port1, then the VIP can be used in a policy from port1 to port3, but not in a policy from port2 to port3. If the external interface is *any*, then the VIP can be used in any firewall policy. |
|---|---|
| Type (`type`) | • Static NAT - Use an external IP address or address range. • FQDN - Use an external IP or FQDN address. • load-balance (CLI only) - Load balance traffic. • server-load-balance - Load balance traffic across multiple servers. SSL processing can be offloaded to the FortiGate. This type of VIP is configure from *Policy & Objects > Virtual Servers*. • dns-translation (CLI only) - DNS translation. • access-proxy - Used for ZTNA. See ZTNA web proxy example on page 1938 for details. |
| External IP address/range (`extip`) | In a static NAT VIP, the external IP address is the IP address that the FortiGate listens for traffic on. When the external interface is not *any*, 0.0.0.0 can be used to make the external IP address equivalent to the external interface's IP address. The external IP address is also used to perform SNAT for the mapped server when the server outbound traffic with a destination interface that matches the external interface. The firewall policy must also have NAT enabled. |

> Map to

| IPv4 address/range (`mappedip`) | The IPv4 address or range that the internal resource is being mapped to. |
|---|---|
| IPv6 address/range (`ipv6-mappedip`) | The IPv6 address or range that the internal resource is being mapped to. |

| Optional Filters | Enable to access additional options. |
|---|---|

| Source address (`src-filter`) | Restrict the source IP address, address range, or subnet that is allowed to access the VIP. |
|---|---|
| Services (`service`) | Set the services that are allowed to be mapped. |

| Port Forwarding (`portforward`) | Enable port forwarding and display additional options. Enable port forwarding to specify the port (`mappedport`) to map to. |
|---|---|

| Protocol (`protocol`) | Select the protocol to use when forwarding packets to the port. |
|---|---|

<!-- page 2208 -->

<!-- page 2209 -->

| Port Mapping Type | • One to one - Each external service port is mapped to one port. A range is allowed, but the number of ports should be the same. • Many to Many - The port mapping can be one to one, one to many, or many to one. There are no restrictions on how many external ports must map to internal ports. |
|---|---|
| External service port (`extport`) | Enter the external service port range to be mapped to a port range on the destination network. |
| Map to IPv4 port (`mappedport`) | Enter the mapped IPv4 port range on the destination network. |
| Map to IPv6 port (`ipv6-mappedport`) | Enter the mapped IPv6 port range on the destination network. |

**4.** Click *OK* to save the VIP.

### Viewing VIP overlap in security rating reports

There is no overlap check for VIPs, so there are no constraints when configuring multiple VIPs with the same external interface and IP. A new security rating report alerts users of any VIP overlaps.

**To configure two VIPs with the same external interface and IP:**

```
config firewall vip
    edit "test-vip44-1"
        set extip 10.1.100.154
        set mappedip "172.16.200.156"
        set extintf "port24"
    next
    edit "test-vip44-1_clone"
        set extip 10.1.100.154
        set mappedip "172.16.200.156"
        set extintf "port24"
        set src-filter 10.1.100.11
    next
end
```

No error message appears regarding the overlapping VIPs.

**To view the security rating report:**

**1.** Go to *Security Fabric > Security Rating* and click the *Optimization* scorecard. **2.** Expand the *Failed* section. The *Virtual IP Overlap* results show an overlap (*test-vip44-1* and *test-vip44-1_* *clone*) on the root FortiGate.

<!-- page 2210 -->

### Configuring VIP groups

Virtual IP addresses (VIPs) can be organized into groups. After creating the VIP group, add it to a firewall policy.

VIP groups are useful when multiple VIPs are used together in firewall policies. If the VIP group members change, or a group member's settings change (such as the IP address, port, or port mapping type), then those changes are automatically updated in the corresponding firewall policies.

The following table summarizes which VIP types are allowed and not allowed to be members of a VIP group:

| **Group type** | **VIP types allowed as members** | **VIP types not allowed as members** |
|---|---|---|
| IPv4 | • Static NAT • Load balance • DNS translation • FQDN | • Access proxy • Server load balance |
| IPv6 | • Static NAT | • Access proxy • Server load balance |

Different VIP types can be added to the same group.

**To configure a VIP group in the GUI:**

**1.** Go to *Policy & Objects > Virtual IPs*. **2.** Navigate to the *Virtual IP Group* or *IPv6 Virtual IP Group* tab. **3.** Click *Create new*. **4.** Enter a name. **5.** Optionally, enter additional information in the *Comments* field.

<!-- page 2211 -->

**6.** For IPv4 groups, select the *Interface*. Select a specific interface if all of the VIPs are on the same interface; otherwise, select *any*. **7.** Click the *+* in the *Members* field and select the members to add to the group. **8.** Click *OK*.

**To configure an IPv4 VIP group in the CLI:**

```
config firewall vipgrp
    edit <name>
        set interface <name>
        set member <vip1> <vip2> ...
    next
end
```

**To configure an IPv6 VIP group in the CLI:**

```
config firewall vipgrp6
    edit <name>
        set member <vip1> <vip2> ...
    next
end
```

### Static virtual IPs

Static Virtual IPs (VIP) are used to map external IP addresses to internal IP addresses. This is also called destination NAT, where a packet's destination is being NAT'd, or mapped, to a different address.

Static VIPs are commonly used to map public IP addresses to resources behind the FortiGate that use private IP addresses. A static one-to-one VIP is when the entire port range is mapped. A port forwarding VIP is when the mapping is configured on a specific port or port range.

When Central NAT is enabled, DNAT is no longer configured on the *Policy & Objects > Virtual IPs* page and is instead configured on the *Policy & Objects > DNAT & Virtual IPs* page. See Central DNAT on page 2229 for more information.

### Sample configuration

**To create a virtual IP in the GUI:**

**1.** Go to *Policy & Objects > Virtual IPs* or, if Central NAT is enabled, *Policy & Objects > DNAT & Virtual IPs*. **2.** Select the *Virtual IP* or *IPv6 Virtual IP* tab based on the IP versions used. **3.** Click *Create new*. **4.** Enter a unique name for the virtual IP.

<!-- page 2212 -->

**5.** Enter values for the external IP address/range and map to IPv4/IPv6 address/range fields. **6.** Click *OK*.

**To create a virtual IP in the CLI:**

```
config firewall vip
    edit "Internal_WebServer"
        set extip 10.1.100.199
        set extintf "any"
        set mappedip "172.16.200.55"
    next
end
```

**To apply a virtual IP to policy in the CLI:**

```
config firewall policy
    edit 8
        set name "Example_Virtual_IP_in_Policy"
        set srcintf "wan2"
        set dstintf "internal"
        set srcaddr "all"
        set dstaddr "Internal_WebServer"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

### IP pools and VIPs as local IP addresses

IP pools and VIPs are considered local IP addresses if responding to ARP requests on these external IP addresses is enabled (`set arp-reply enable`, by default). In this case, the FortiGate is considered a destination for those IP addresses and can receive reply traffic at the application layer successfully.

However, as a side-effect, once an IP pool or VIP has been configured, even if it is never used in a firewall policy, the FortiGate considers it as a local address and will not forward traffic based on the routing table. Therefore, any unused IP pools or VIPs should be deleted to prevent any unexpected behavior.

For a history of behaviour changes related to IP pools and VIPs, see Technical Tip: IP pool and virtual IP behaviour changes in FortiOS 6.4, 7.0, 7.2, and 7.4.

### Virtual IP with services

Virtual IP with services is a more flexible virtual IP mode. This mode allows users to define services to a single port number mapping.

<!-- page 2213 -->

This topic shows how to use virtual IP with services enabled. This example has one public external IP address. We map TCP ports 8080, 8081, and 8082 to an internal WebServer TCP port 80. This allows remote connections to communicate with a server behind the firewall.

### Sample configuration

**To create a virtual IP with services in the GUI:**

**1.** Go to *Policy & Objects > Virtual IPs* and select the *Virtual IP* tab. **2.** Click *Create new*. **3.** Enter a unique name for the virtual IP. **4.** Configure the fields in the *Network* section. For example:

- Set *Interface* to *any*.

- Set *External IP Address/Range* to *10.1.100.199*.

- Set *Mapped IP Address/Range* to *172.16.200.55*. **5.** Enable *Optional Filters* and then enable *Services*. **6.** In the *Services* field, add TCP ports 8080, 8081, 8082. See Internet service customization on page 2481 for information about creating a custom port range service. **7.** Enable *Port Forwarding* and set *Map to IPv4 port* to *80*.

**8.** Click *OK*.

**To see the results:**

**1.** Apply the above virtual IP to the firewall policy. **2.** The results are:

<!-- page 2214 -->

- Access 10.1.100.199:8080 from external network and FortiGate maps to 172.16.200.55:80 in internal network.

- Access 10.1.100.199:8081 from external network and FortiGate maps to 172.16.200.55:80 in internal network.

- Access 10.1.100.199:8082 from external network and FortiGate maps to 172.16.200.55:80 in internal network.

**To create a virtual IP with services in the CLI:**

```
config firewall vip
    edit "WebServer_VIP_Services"
        set service "TCP_8080-8082"
        set extip 10.1.100.199
        set extintf "any"
        set portforward enable
        set mappedip "172.16.200.55"
        set mappedport 80
    next
end
```

### Virtual IPs with port forwarding

If you need to hide the internal server port number or need to map several internal servers to the same public IP address, enable port-forwarding for Virtual IP.

This topic shows how to use virtual IPs to configure port forwarding on a FortiGate unit. This example has one public external IP address. We map TCP ports 8080, 8081, and 8082 to different internal WebServers' TCP port 80. This allows remote connections to communicate with a server behind the firewall.

### Sample configuration

**To create a virtual IP with port forwarding in the GUI:**

**1.** Go to *Policy & Objects > Virtual IPs* and select the *Virtual IP* tab. **2.** Click *Create new*. **3.** Enter a unique name for the virtual IP. **4.** Configure the fields in the *Network* section. For example:

- Set *Interface* to *any*.

- Set *External IP Address/Range* to *10.1.100.199*.

- Set *Mapped IP Address/Range* to *172.16.200.55*. **5.** Leave *Optional Filters* disabled. **6.** Enable *Port Forwarding* and configure the fields. For example:

- Set *Protocol* to *TCP*.

- Set *External Service Port* to *8080*.

- Set *Map to IPv4 port* to *80*.

<!-- page 2215 -->

**7.** Click *OK*. **8.** Follow the above steps to create two additional virtual IPs. **a.** For one virtual IP:

- Use a different *Mapped IP Address/Range*, for example *172.16.200.56*.

- Set *External Service Port* to *8081*.

- Use the same *Map to IPv4 port* number: *80*. **b.** For the other virtual IP:

- Use a different *Mapped IP Address/Range*, for example *172.16.200.57*.

- Set *External Service Port* to *8082*.

- Use the same *Map to IPv4 port* number: *80*. **9.** Create a *Virtual IP Group* and put the above three virtual IPs into that group: **a.** Go to *Policy & Objects > Virtual IPs* and select the *Virtual IP Group* tab. **b.** Click *Create new*. **c.** Enter a name for the group. **d.** Add the three previously created virtual IPs as members.

<!-- page 2216 -->

**e.** Click *OK*.

**To see the results:**

**1.** Apply the above virtual IP to the Firewall policy. **2.** The results are:

- Access 10.1.100.199:8080 from external network and FortiGate maps to 172.16.200.55:80 in internal network.

- Access 10.1.100.199:8081 from external network and FortiGate maps to 172.16.200.56:80 in internal network.

- Access 10.1.100.199:8082 from external network and FortiGate maps to 172.16.200.57:80 in internal network

### Virtual server load balance

This topic shows a special virtual IP type: virtual server. Use this type of VIP to implement server load balancing.

The FortiOS server load balancing contains all the features of a server load balancing solution. You can balance traffic across multiple backend servers based on multiple load balancing schedules including:

- Static (failover)

- Round robin

- Weighted (to account for different sized servers or based on the health and performance of the server including round trip time and number of connections)

The load balancer supports HTTP, HTTPS, IMAPS, POP3S, SMTPS, SSL/TLS, and generic TCP/UDP and IP protocols. Session persistence is supported based on the SSL session ID based on an injected HTTP cookie, or based on the HTTP or HTTPS host. SSL/TLS load balancing includes protection from protocol downgrade attacks. Server load balancing is supported on most FortiGate devices and includes up to 10,000 virtual servers on high-end systems.

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 133 for more information.

<!-- page 2217 -->

The following models do not support load balancing of Layer 7 protocols (HTTP, HTTPS, IMAPS, POP3S, SMTPS and SSL): FortiGate 40F, 60F and its variants. FortiOS HTTP and HTTPS server load balancing does not support load balancing based on URL routing. You can use FortiWeb server pools or FortiADC server load balancing to load balance sessions to two or more URL based routes.

A policy with proxy-based inspection can accept all types of protocols configured in the Virtual Server object. However, a policy with flow-based inspection can only accept TCP/UDP/IP types in the Virtual Server object.

### Sample topology

### SSL/TLS offloading

FortiGate SSL/TLS offloading is designed for the proliferation of SSL/TLS applications. The key exchange and encryption/decryption tasks are offloaded to the FortiGate unit where they are accelerated using FortiASIC technology which provides significantly more performance than a standard server or load balancer. This frees up valuable resources on the server farm to give better response to business operations. Server load balancing offloads most SSL/TLS versions including SSL 3.0, TLS 1.0, TLS 1.2, and TLS 1.3, and supports full mode or half mode SSL offloading with DH key sizes up to 4096 bits.

FortiGate SSL offloading allows the application payload to be inspected before it reaches your servers. This prevents intrusion attempts, blocks viruses, stops unwanted applications, and prevents data loss. SSL/TLS content inspection supports TLS versions 1.0, 1.1, 1.2, and 1.3 and SSL versions 1.0, 1.1, 1.2, and 3.0.

The certificate used for SSL/TLS offloading by the virtual server configuration may contain multiple domain names, including wildcard domains. This certificate is returned to clients attempting to connect to the real server behind the FortiGate.

### Virtual server requirements

When creating a new virtual server, you must configure the following options:

- Virtual Server Type.

- Load Balancing Methods.

- Health check monitoring (optional).

- Session persistence (optional).

- Virtual Server IP (External IP Address).

- Virtual Server Port (External Port).

- Real Servers (Mapped IP Address & Port).

<!-- page 2218 -->

**Virtual server types**

Select the protocol to be load balanced by the virtual server. If you select a general protocol such as IP, TCP, or UDP, the virtual server load balances all IP, TCP, or UDP sessions. If you select specific protocols such as HTTP, HTTPS, or SSL, you can apply additional server load balancing features such as *Persistence* and *HTTP* *Multiplexing*.

| **Protocol** | **Description** |
|---|---|
| **HTTP** | Select *HTTP* to load balance only HTTP sessions with the destination port number that matches the *Virtual Server Port* setting. Change *Virtual Server Port* to match the destination port of the sessions to be load balanced (usually port 80 for HTTP sessions). You can enable *HTTP Multiplexing*. You can also set *Persistence* to *HTTP Cookie* to enable cookie-based persistence. |
| **HTTPS** | Select *HTTPS* to load balance only HTTPS sessions with the destination port number that matches the *Virtual Server Port* setting. Change *Virtual Server Port* to match the destination port of the sessions to be load balanced (usually port 443 for HTTPS sessions). You can enable *HTTP Multiplexing*. You can also set *Persistence* to *HTTP Cookie* to enable cookie- based persistence, or you can set *Persistence* to *SSL Session ID*. |
| **IMAPS** | Select *IMAPS* to load balance only IMAPS sessions with the destination port number that matches the *Virtual Server Port* setting. Change *Virtual Server Port* to match the destination port of the sessions to be load balanced (usually port 993 for IMAPS sessions). You can also set *Persistence* to *SSL Session ID*. |
| **POP3S** | Select *POP3S* to load balance only POP3S sessions with the destination port number that matches the *Virtual Server Port* setting. Change *Virtual Server Port* to match the destination port of the sessions to be load balanced (usually port 995 for POP3S sessions). You can also set *Persistence* to *SSL Session ID*. |
| **SMTPS** | Select *SMTPS* to load balance only SMTPS sessions with the destination port number that matches the *Virtual Server Port* setting. Change *Virtual Server Port* to match the destination port of the sessions to be load balanced (usually port 465 for SMTPS sessions). You can also set *Persistence* to *SSL Session ID*. |
| **SSL** | Select *SSL* to load balance only SSL sessions with the destination port number that matches the *Virtual Server Port* setting. Change *Virtual Server Port* to match the destination port of the sessions to be load balanced. You can also set *Persistence* to *SSL Session ID*. |
| **TCP** | Select *TCP* to load balance only TCP sessions with the destination port number that matches the *Virtual Server Port* setting. Change *Virtual Server Port* to match the destination port of the sessions to be load balanced. |
| **UDP** | Select *UDP* to load balance only UDP sessions with the destination port number that matches the *Virtual Server Port* setting. Change *Virtual Server Port* to match the destination port of the sessions to be load balanced. |
| **IP** | Select *IP* to load balance all sessions accepted by the security policy that contains this virtual server. |

**Load balancing methods**

The load balancing method defines how sessions are load balanced to real servers.

<!-- page 2219 -->

All load balancing methods do not send traffic to real servers that are down or not responding. FortiGate can only determine if a real server is not responding by using a health check monitor. You should always add at least one health check monitor to a virtual server or to real servers; otherwise load balancing might try to distribute sessions to real servers that are not functioning.

| **Method** | **Description** |
|---|---|
| **Static** | The traffic load is statically spread evenly across all real servers. Sessions are not assigned according to how busy individual real servers are. This load balancing method provides some persistence because all sessions from the same source address always go to the same real server. Because the distribution is stateless, so if a real server is added, removed, or goes up or down, the distribution is changed and persistence might be lost. |
| **Round Robin** | Directs new requests to the next real server. This method treats all real servers as equals regardless of response time or the number of connections. This method does not direct requests to real servers that down or non responsive. |
| **Weighted** | Real servers with a higher weight value receive a larger percentage of connections. Set the real server weight when adding a real server. |
| **Least** **Session** | Directs requests to the real server that has the least number of current connections. This method works best in environments where the real servers or other equipment you are load balancing all have similar capabilities. This load balancing method uses the FortiGate session table to track the number of sessions being processed by each real server. The FortiGate unit cannot detect the number of sessions actually being processed by a real server. |
| **Least RTT** | Directs sessions to the real server with the lowest round trip time. The round trip time is determined by a ping health check monitor. The default is 0 if no ping health check monitors are added to the virtual server. |
| **First Alive** | Directs sessions to the first live real server. This load balancing schedule provides real server failover protection by sending all sessions to the first live real server. If a real server fails, all sessions are sent to the next live real server. Sessions are not distributed to all real servers so all sessions are processed by the first real server only. |
| **HTTP Host** | Load balances HTTP host connections across multiple real servers using the host’s HTTP header to guide the connection to the correct real server. |

**Health check monitoring**

In the FortiGate GUI, you can configure health check monitoring so that the FortiGate unit can verify that real servers are able respond to network connection attempts. If a real server responds to connection attempts, the load balancer continues to send sessions to it. If a real server stops responding to connection attempts, the load balancer assumes that the server is down and does not send sessions to it. The health check monitor configuration determines how the load balancer tests real servers. You can use a single health check monitor for multiple load balancing configurations. You can configure TCP, HTTP, DNS, and ping health check monitors. You usually set the health check monitor to use the same protocol as the traffic being load balanced to it. For example, for an HTTP load balancing configuration, you would normally use an HTTP health check monitor.

**Session persistence**

Use persistence to ensure a user is connected to the same real server every time the user makes an HTTP, HTTPS, or SSL request that is part of the same user session. For example, if you are load balancing HTTP and

<!-- page 2220 -->

HTTPS sessions to a collection of eCommerce web servers, when users make a purchase, they will be starting multiple sessions as they navigate the eCommerce site. In most cases, all the sessions started by this user during one eCommerce session should be processed by the same real server. Typically, the HTTP protocol keeps track of these related sessions using cookies. HTTP cookie persistence ensure all sessions that are part of the same user session are processed by the same real server.

When you configure persistence, the FortiGate unit load balances a new session to a real server according to the load balance method. If the session has an HTTP cookie or an SSL session ID, the FortiGate unit sends all subsequent sessions with the same HTTP cookie or SSL session ID to the same real server.

**Real servers**

Starting in FortiOS 7.6.4, certificate verification of the real server is enabled by default. See Certificate verification for real servers on page 1887 for more details. You can manually adjust the setting using the following CLI command:

```
config realservers
    edit <id>
        set verify-cert {enable | disable}
    next
end
```

Add real servers to a load balancing virtual server to provide information the virtual server requires to send sessions to the server. A real server configuration includes the IP address of the real server and port number the real server receives sessions on. The FortiGate unit sends sessions to the real server’s IP address using the destination port number in the real server configuration.

When configuring a real server, you can also specify the weight (if the load balance method is set to *Weighted*) and you can limit the maximum number of open connections between the FortiGate unit and the real server. If the maximum number of connections is reached for the real server, the FortiGate unit automatically switches all further connection requests to other real servers until the connection number drops below the limit. Setting *Maximum Connections* to 0 means that the FortiGate unit does not limit the number of connections to the real server.

### Sample of HTTP load balancing to three real web servers

This example describes the steps to configure the load balancing configuration below. In this configuration, a FortiGate unit is load balancing HTTP traffic from the Internet to three HTTP servers on the internal network. HTTP sessions are accepted at the wan1 interface with destination IP address 172.20.120.121 on TCP port 8080, and forwarded from the internal interface to the web servers. When forwarded, the destination address of the session is translated to the IP address of one of the web servers.

This load balancing configuration also includes session persistence using HTTP cookies, round-robin load balancing, and TCP health monitoring for the real servers. Ping health monitoring consists of the FortiGate unit using ICMP ping to ensure the web servers can respond to network traffic.

<!-- page 2221 -->

**General steps:**

**1.** Create a health check monitor. A ping health check monitor causes the FortiGate to ping the real servers every 10 seconds. If one of the servers does not respond within 2 seconds, the FortiGate unit will retry the ping 3 times before assuming that the HTTP server is not responding. **2.** Create a load balance virtual server with three real servers. **3.** Add the load balancing virtual server to a policy as the destination address.

To see the virtual servers and health check monitors options in the GUI, *Load Balance* must be enabled in *Feature Visibility > Policy & objects*. See Feature visibility on page 4435 on page 1 for details.

**Configure a load balancing virtual server in the GUI**

**To create a health check monitor:**

**1.** Go to *Policy & Objects > Health Check*. **2.** Click *Create New*. **3.** Set the following:

- *Name* to *Ping-mon-1*

- *Type* to *Ping*

- *Interval* to *10* seconds

- *Timeout* to *2* seconds

- *Retry* to *3* attempt(s)

<!-- page 2222 -->

**4.** Click *OK*.

**To create a virtual server:**

**1.** Go to *Policy & Objects > Virtual Servers*. **2.** Click *Create New*. **3.** Set the following:

- *Name* to *Vserver-HTTP-1*

- *Type* to *HTTP*

- *Interface* to *wan1*

- *Virtual Server IP* to *172.20.120.121*

- *Virtual Server Port* to *8080*

- *Load Balance Method* to *Round Robin*

- *Persistence* to *HTTP Cookie*

- *Health Check* to *Ping-mon-1*

<!-- page 2223 -->

**4.** In the *Real Servers* table, click *Create New*. **5.** Set the following for the first real server:

- *Type* to *IP*

- *IP Address* to *10.31.101.30*

- *Port* to *80*

- *Max Connections* to *0*

- *Mode* to *Active*

**6.** Click *OK*. Configure two more real servers with IP addresses 10.31.101.40 and 10.31.101.50, and the same settings as the first real server. **7.** Click *OK*.

**To create a security policy that includes the load balance virtual server as the destination address:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. **3.** Set the *Inspection Mode* to *Proxy-based*. A flow-based firewall policy can only accept TCP/UDP/IP type virtual servers. **4.** Set the following:

- *Name* to *LB-policy*

- *Incoming Interface* to *wan1*

- *Outgoing Interface* to *internal*

- *Source* to *all*

- *Destination* to *Vserver-HTTP-1*

- *Schedule* to *always*

- *Service* to *ALL*

- *Action* to *ACCEPT* **5.** Enable *NAT* and set *IP Pool Configuration* to *Use Outgoing Interface Address*. **6.** Enable *AntiVirus* and select an antivirus profile.

<!-- page 2224 -->

**7.** Click *OK*.

**Configure a load balancing virtual server in the CLI**

**To configure HTTP load balancing to three real web servers in the CLI:**

**1.** Create a health check monitor:

```
config firewall ldb-monitor
    edit "Ping-mon-1"
        set type ping
        set interval 10
        set timeout 2
        set retry 3
    next
end
```

**2.** Create a virtual server:

```
config firewall vip
    edit "Vserver-HTTP-1"
        set type server-load-balance
        set extip 172.20.120.121
        set extintf "any"
        set server-type http
        set monitor "Ping-mon-1"
        set ldb-method round-robin
        set persistence http-cookie
        set extport 8080
        config realservers
            edit 1
                set type ip
                set ip 10.31.101.30
                set port 80
            next
            edit 2
                set type ip
                set ip 10.31.101.40
                set port 80
            next
            edit 3
                set type ip
                set ip 10.31.101.50
                set port 80
            next
        end
    next
end
```

<!-- page 2225 -->
**3.** Add the load balancing virtual server to a policy as the destination address:

```
config firewall policy
    edit 2
        set name "LB-policy"
        set inspection-mode proxy
        set srcintf "wan1"
        set dstintf "internal"
        set srcaddr "all"
        set dstaddr "Vserver-HTTP-1"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set av-profile "default"
        set fsso disable
        set nat enable
    next
end
```

**Results**

Traffic accessing 172.20.120.121:8080 is forwarded in turn to the three real servers.

If the access request has an http-cookie, FortiGate forwards the access to the corresponding real server according to the cookie.

<!-- page 2226 -->

### Virtual server load balance multiplexing

HTTP2 connection coalescing and concurrent multiplexing allows multiple HTTP2 requests to share the same TLS connection when the destination IP is the same.

The `http-multiplex` commands are also used by ZTNA access proxy VIPs (`set type access-proxy`). For the ZTNA configuration, see HTTP2 connection coalescing and concurrent multiplexing for ZTNA on page 1899

**To configure the load balanced virtual server:**

```
config firewall vip
    edit <name>
        set type server-load-balance
        set server-type {http | https}
        set http-multiplex {enable | disable}
        set http-multiplex-ttl <integer>
        set http-multiplex-max-request <integer>
        set http-multiplex-max-concurrent-request <integer>
        set h2-support {enable | disable}
        set log-blocked-traffic {enable | disable}
    next
end
```

| `http-multiplex {enable \|` `disable}` | Enable/disable HTTP multiplexing (default = disable). |
|---|---|
| `http-multiplex-ttl <integer>` | Set the time-to-live for idle connections to servers (in seconds, 0 - 2147483647, default = 15). |
| `http-multiplex-max-request` `<integer>` | Set the maximum number of requests that the multiplex server can handle before disconnecting (0 - 2147483647, default = 0 (unlimited)). |
| `http-multiplex-max-` `concurrent-request` `<integer>` | Set the maximum number of concurrent requests that the multiplex server can handle (0 - 2147483647, default = 0 (unlimited)). |
| `h2-support {enable \|` `disable}` | Enable/disable HTTP2 support (default = enable). |
| `log-blocked-traffic {enable` `\| disable}` | Enable/disable logging of blocked traffic (default = enable). |

### Example

In this example, multiple clients submit requests in HTTP2. The requests hit the VIP address, and then FortiGate opens a session between itself (172.16.200.6) and the server (172.16.200.99). The coalescing occurs in this session as the multiple streams share the same TLS session to connect to the same destination server.

<!-- page 2227 -->

**To configure connection coalescing and concurrent multiplexing with virtual server load balancing:**

**1.** Configure the virtual server:

```
config firewall vip
    edit "vip-test"
        set type server-load-balance
        set extip 10.1.100.222
        set extintf "port2"
        set server-type https
        set extport 443
        config realservers
            edit 1
                set ip 172.16.200.99
                set port 443
            next
        end
        set http-multiplex enable
        set ssl-mode full
        set ssl-certificate "Fortinet_SSL"
    next
end
```

**2.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port3"
        set action accept
        set srcaddr "all"
        set dstaddr "vip-test"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection-clone"
        set av-profile "av"
        set logtraffic all
        set nat enable
    next
end
```

<!-- page 2228 -->
**3.** Get the clients to access the VIP address (10.1.100.222). The FortiGate shares the first TLS connection with second TLS connection. **4.** Verify the sniffer packet capture on the FortiGate server side. There is one client hello.

**5.** Disable HTTP multiplexing:

```
config firewall vip
    edit "vip-test"
        config realservers
            edit 1
                set type ip
                set ip 172.16.200.99
                set port 443
            next
        end
        set http-multiplex disable
    next
end
```

**6.** Verify the sniffer packet capture. This time, the FortiGate does reuse the TLS connection, so there are two client hellos sent to the real server.

### Configure FQDN-based VIPs

In public cloud environments, sometimes it is necessary to map a VIP to an FQDN address.

<!-- page 2229 -->

**To configure an FQDN-based VIP in the GUI:**

**1.** Go to *Policy & Objects > Virtual IPs* and select the *Virtual IP* tab. **2.** Click *Create new*. **3.** Enter a name for the VIP. **4.** Select an interface. **5.** For *Type*, select *FQDN*. **6.** For *External*, select *IP* and enter the external IP address. **7.** For *Mapped address*, select an FQDN address.

**8.** Click *OK*.

**To configure an FQDN-based VIP in the CLI:**

```
config firewall vip
    edit "FQDN-vip-1"
        set type fqdn
        set extip 10.2.2.199
        set extintf "any"
        set mapped-addr "destination"
    next
end
```

### Central DNAT

Central NAT allows for the central configuration of SNAT (source NAT) and DNAT (destination NAT).

**To enable central NAT in the GUI:**

**1.** Go to *System > Settings > General*. **2.** In the *System Operation Settings*, enable *Central SNAT*. **3.** Click *Apply*.

<!-- page 2230 -->

**To enable central NAT in the CLI:**

```
config system settings
    set central-nat {enable | disable}
end
```

When central NAT is enabled, virtual IPs (VIPs) are not configured in the firewall policy. The VIPs are configured as separate objects where their status must be enabled.

This option is only available for IPv4 VIP and VIP46 objects.

Configuring a DNAT and VIP object in central NAT mode is similar to configuring a VIP when central NAT is disabled. See Static virtual IPs on page 2211 for more information on each setting.

VIP objects can carry over when switching from non-central NAT mode to central NAT mode or vice-versa. However, if a VIP is assigned to a firewall policy in non-central NAT mode, it must be unassigned before switching to central NAT mode.

In this example, a DNAT and VIP are configured to forward traffic from 10.1.100.130 to 172.16.200.44. This example assumes that the firewall address, Addr_172.16.200.44/32, has already been configured.

**To configure DNAT and a VIP in the GUI:**

**1.** Configure the VIP: **a.** Go to *Policy & Objects > DNAT & Virtual IPs* and on the *Virtual IP* tab, click *Create New*. **b.** Enter a name (*test-vip44-1*). **c.** Set the *External IP address/range* to *10.1.100.130*. **d.** Set the *Map to IPv4 address/range* to *172.16.200.44*.

**e.** Click *OK*. **2.** Configure a firewall policy that allows traffic in the direction of the VIP:

<!-- page 2231 -->

**a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Configure the following settings:

| **Name** | *VIP-port2toport3* |
|---|---|
| **Source** | *all* |
| **Destination** | *Addr_172.16.200.44* |
| **Schedule** | *always* |
| **Service** | *ALL* |
| **Action** | *ACCEPT* |

**c.** Configure the other settings as needed. There is no SNAT configuration section, so central SNAT policies will be applied.

**d.** Click *OK*.

**To configure DNAT and a VIP in the CLI:**

**1.** Configure the VIP:

```
config firewall vip
    edit "test-vip44-1"
        set extip 10.1.100.130
        set mappedip "172.16.200.44"
        set extintf "any"
        set status enable
    next
end
```

<!-- page 2232 -->
**2.** Configure a firewall policy that allows traffic in the direction of the VIP:

```
config firewall policy
    edit 3
        set name "VIP-port2toport3"
        set srcintf "port2"
        set dstintf "port3"
        set action accept
        set srcaddr "all"
        set dstaddr "Addr_172.16.200.44"
        set schedule "always"
        set service "ALL"
    next
end
```

**To verify the DNAT and VIP:**

If the VIP status is enabled, it will appear in the VIP table:

```
# diagnose firewall iprope list 100000
policy index=7 uuid_idx=625 action=accept
flag (8000104): f_p nat pol_stats
cos_fwd=0
           cos_rev=0
group=00100000 av=00000000 au=00000000 split=00000000
host=0 chk_client_info=0x0 app_list=0 ips_view=0
misc=0
zone(1): 0 -> zone(1): 0
source(1): 0.0.0.0-255.255.255.255, uuid_idx=0,
dest(1): 10.1.100.130-10.1.100.130, uuid_idx=625,
service(1):
        [0:0x0:0/(0,0)->(0,0)] helper:auto
nat(1): flag=0 base=10.1.100.130:0 172.16.200.44-172.16.200.44(0:0)
```

If the VIP status is disabled, it will not appear in the VIP table.

In this example, a one-to-one static NAT is enabled. Send a ping to 10.1.100.130, and the traffic will be forwarded to the destination 172.16.200.44.

## Examples and policy actions

The following topics provide examples and instructions on policy actions:

- NAT46 and NAT64 policy and routing configurations on page 2233

- Hairpin NAT on page 2244

- Mirroring SSL traffic in policies on page 2248

- Recognize anycast addresses in geo-IP blocking on page 2250

<!-- page 2233 -->

- Matching GeoIP by registered and physical location on page 2251

- HTTP to HTTPS redirect for load balancing on page 2253

- Use Active Directory objects directly in policies on page 2255

- No session timeout on page 2259

- MAP-E support on page 2260

- DHCP-PD support for MAP-E on page 2265

- Seven-day rolling counter for policy hit counters on page 2271

- Cisco Security Group Tag as policy matching criteria on page 2273

- Virtual patching on the local-in management interface on page 2276

- Configuring PCP port mapping with SNAT and DNAT on page 2281

- Refreshing active sessions for specific protocols and port ranges per VDOM in a specified direction on page 2290

- Per-policy disclaimer messages on page 2293

- Full cone NAT for fixed port range IP pools on page 2295

- TCP sessions without SYN on page 2298

- Virtual server load balance upstream SSL/TLS on page 2304

- SNMP support for new IP pool statistics OIDs on page 2307

- Ordering virtual IPs and detecting overlaps on page 2309

### NAT46 and NAT64 policy and routing configurations

Multiple NAT46 and NAT64 related objects are consolidated into regular objects. A per-VDOM virtual interface, naf.<vdom>, is automatically added to process NAT46/NAT64 traffic. The features include:

- `vip46` and `vip64` settings are consolidated in `vip` and `vip6` configurations.

- `policy46` and `policy64` settings are consolidated in `firewall policy` settings.

- `nat46`/`nat64` are included in `firewall policy` settings.

- `ippool` and `ippool6` support NAT46 and NAT64 (when enabled, the IP pool should match a subnet).

- Central SNAT supports NAT46 and NAT64.

- `add-nat46-route` in `ippool6` and `add-nat64-route` in `ippool` are enabled by default. The FortiGate generates a static route that matches the IP range in `ippool6` or `ippool` for the naf tunnel interface.

Automatic processing of the naf tunnel interface is not supported in security policies.

To configure NAT46/NAT64 translation, use the standard `vip`/`vip6` setting, apply it in a firewall policy, enable NAT46/NAT64, and enter the IP pool to complete the configuration.

The external IP address cannot be the same as the external interface IP address.

### Examples

IPv6 must be enabled to configure these examples. In the GUI, go to *System > Feature Visibility*. Search for and enable *IPv6*. In the CLI, enter the following:

<!-- page 2234 -->

```
config system global
    set gui-ipv6 enable
end
```

**NAT46 policy**

In this example, a client PC is using IPv4 and an IPv4 VIP to access a server that is using IPv6. The FortiGate uses NAT46 to translate the request from IPv4 to IPv6 using the virtual interface naf.root. An `ippool6` is applied so that the request is SNATed to the `ippool6` address (2000:172:16:101::1 - 2000:172:16:101::1).

**To create a NAT46 policy in the GUI:**

**1.** Configure the VIP: **a.** Go to *Policy & Objects > Virtual IPs* and select the *Virtual IP* tab. **b.** Click *Create new*.

| **Name** | test-vip46-1 |
|---|---|
| **Interface** | To_vlan20 |
| **Type** | Static NAT |
| **External IP address/range** | 10.1.100.150 |
| **Map to IPv6 address/range** | 2000:172:16:200::156 |

Enter the following: **c.** Click *OK*. **2.** Configure the IPv6 pool:

<!-- page 2235 -->

**a.** Go to *Policy & Objects > IP Pools* and select the *IPv6 IP Pool* tab. **b.** Click *Create new*. **c.** Enter the following:

| **Name** | test-ippool6-1 |
|---|---|
| **External IP address/range** | 2000:172:16:101::1-2000:172:16:101::1 |
| **NAT46** | Enable |

**d.** Click *OK*. **3.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New* or edit an existing policy. **b.** Enter the following:

| **Name** | policy46-1 |
|---|---|
| **Schedule** | always |
| **Action** | ACCEPT |
| **Incoming Interface** | To_vlan20 |
| **Outgoing Interface** | To_vlan30 |
| **Source** | all |
| **Destination** | test-vip46-1 |
| **Service** | ALL |
| **NAT** | NAT46 |
| **IP Pool Configuration** | test-ippool6-1 |

**c.** Configure the other settings as needed.

<!-- page 2236 -->

**d.** Click *OK*.

**To create a NAT46 policy in the CLI:**

**1.** Configure the VIP:

```
config firewall vip
    edit "test-vip46-1"
        set extip 10.1.100.150
        set nat44 disable
        set nat46 enable
        set extintf "port24"
        set arp-reply enable
        set ipv6-mappedip 2000:172:16:200::156
    next
end
```

**2.** Configure the IPv6 pool:

```
config firewall ippool6
    edit "test-ippool6-1"
        set startip 2000:172:16:101::1
        set endip 2000:172:16:101::1
        set nat46 enable
        set add-nat46-route enable
    next
end
```

<!-- page 2237 -->
**3.** Configure the firewall policy:

```
config firewall policy
    edit 2
        set name "policy46-1"
        set srcintf "port24"
        set dstintf "port17"
        set action accept
        set nat46 enable
        set srcaddr "all"
        set dstaddr "test-vip46-1"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set auto-asic-offload disable
        set ippool enable
        set poolname6 "test-ippool6-1"
    next
end
```

**To verify the traffic and session tables:**

**1.** Verify the traffic by the sniffer packets:

```
(root) # diagnose sniffer packet any 'icmp or icmp6' 4
interfaces=[any]
filters=[icmp or icmp6]
2.593302 port24 in 10.1.100.41 -> 10.1.100.150: icmp: echo request
2.593344 naf.root out 10.1.100.41 -> 10.1.100.150: icmp: echo request
2.593347 naf.root in 2000:172:16:101::1 -> 2000:172:16:200::156: icmp6: echo request seq 1
2.593383 port17 out 2000:172:16:101::1 -> 2000:172:16:200::156: icmp6: echo request seq 1
2.593772 port17 in 2000:172:16:200::156 -> 2000:172:16:101::1: icmp6: echo reply seq 1
2.593788 naf.root out 2000:172:16:200::156 -> 2000:172:16:101::1: icmp6: echo reply seq 1
2.593790 naf.root in 10.1.100.150 -> 10.1.100.41: icmp: echo reply
2.593804 port24 out 10.1.100.150 -> 10.1.100.41: icmp: echo reply
11 packets received by filter
0 packets dropped by kernel
```

**2.** Verify the session tables for IPv4 and IPv6:

```
(root) # diagnose sys session list
session info: proto=1 proto_state=00 duration=2 expire=59 timeout=0 flags=00000000 socktype=0
sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty f00 netflow-origin netflow-reply
statistic(bytes/packets/allow_err): org=252/3/1 reply=252/3/1 tuples=2
tx speed(Bps/kbps): 106/0 rx speed(Bps/kbps): 106/0
orgin->sink: org pre->post, reply pre->post dev=24->53/53->24 gwy=10.1.100.150/10.1.100.41
hook=pre dir=org act=noop 10.1.100.41:29388->10.1.100.150:8(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.150:29388->10.1.100.41:0(0.0.0.0:0)
peer=2000:172:16:101::1:29388->2000:172:16:200::156:128 naf=1
hook=pre dir=org act=noop 2000:172:16:101::1:29388->2000:172:16:200::156:128(:::0)
hook=post dir=reply act=noop 2000:172:16:200::156:29388->2000:172:16:101::1:129(:::0)
misc=0 policy_id=2 auth_info=0 chk_client_info=0 vd=0
serial=00012b77 tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x040001 no_offload
no_ofld_reason:  disabled-by-policy non-npu-intf
total session 1
(root) # diagnose sys session6 list
session6 info: proto=58 proto_state=00 duration=5 expire=56 timeout=0 flags=00000000
sockport=0 socktype=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=log may_dirty
statistic(bytes/packets/allow_err): org=312/3/0 reply=312/3/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=53->17/17->53
hook=pre dir=org act=noop 2000:172:16:101::1:29388->2000:172:16:200::156:128(:::0)
hook=post dir=reply act=noop 2000:172:16:200::156:29388->2000:172:16:101::1:129(:::0)
peer=10.1.100.150:29388->10.1.100.41:0 naf=2
hook=pre dir=org act=noop 10.1.100.41:29388->10.1.100.150:8(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.150:29388->10.1.100.41:0(0.0.0.0:0)
misc=0 policy_id=2 auth_info=0 chk_client_info=0 vd=0
serial=00001bbc tos=ff/ff ips_view=1024 app_list=0 app=0 url_cat=0
rpdb_link_id = 00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:  disabled-by-policy
total session 1
```

<!-- page 2238 -->
The IPv4 session is between the incoming physical interface port24 and naf.root. The IPv6 session is between the naf.root and the outgoing physical interface port17.

**NAT64 policy**

In this example, a client PC is using IPv6 and an IPv6 VIP to access a server that is using IPv4. The FortiGate uses NAT64 to translate the request from IPv6 to IPv4 using the virtual interface naf.root. An `ippool` is applied so that the request is SNATed to the `ippool` address (172.16.101.2 - 172.16.101.3).

An embedded VIP64 object is used in this configuration so a specific IPv4 mapped IP does not need to be set. The lower 32 bits of the external IPv6 address are used to map to the IPv4 address. Only an IPv6 prefix is defined. In this example, the IPv6 prefix is 2001:10:1:100::, so the IPv6 address 2001:10:1:100::ac10:c89c will be translated to 172.16.200.156.

<!-- page 2239 -->

**To create a NAT64 policy in the GUI:**

**1.** Configure the VIP: **a.** Go to *Policy & Objects > Virtual IPs* and select the *IPv6 Virtual IP* tab. **b.** Click *Create new*. **c.** Enter the following:

| **Name** | test-vip64-1 |
|---|---|
| **External IP address/range** | 2000:10:1:100::150 |
| **Map to IPv4 address/range** | **Specify**: 172.16.200.156 |

**d.** Click *OK*. **2.** Configure the VIP with the embedded IPv4 address enabled: **a.** Go to *Policy & Objects > Virtual IPs* and select the *IPv6 Virtual IP* tab. **b.** Click *Create new*. **c.** Enter the following:

| **Name** | test-vip64-2 |
|---|---|
| **External IP address/range** | 2001:10:1:100::-2001:10:1:100::ffff:ffff |
| **Map to IPv4 address/range** | Use Embedded |

**d.** Click *OK*. **3.** Configure the IP pool: **a.** Go to *Policy & Objects > IP Pools* and select the *IP Pool* tab. **b.** Click *Create new*.

<!-- page 2240 -->

**c.** Enter the following:

| **Name** | test-ippool4-1 |
|---|---|
| **Type** | Overload |
| **External IP address/range** | 172.16.101.2-172.16.101.3 |
| **NAT64** | Enable |

**d.** Click *OK*. **4.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New* or edit an existing policy. **b.** Enter the following:

**c.**

| **Name** | policy64-1 |
|---|---|
| **Incoming Interface** | To_vlan20 |
| **Outgoing Interface** | To_vlan30 |
| **Source** | all |
| **Destination** | test-vip64-1 test-vip64-2 |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |
| **NAT** | NAT64 |
| **IP Pool Configuration** | test-ippool4-1 |

**d.** Configure the other settings as needed.

<!-- page 2241 -->

**e.** Click *OK*.

**To create a NAT64 policy in the CLI:**

**1.** Configure the VIP:

```
config firewall vip6
    edit "test-vip64-1"
        set extip 2000:10:1:100::150
        set nat66 disable
        set nat64 enable
        set ipv4-mappedip 172.16.200.156
    next
end
```

**2.** Configure the VIP with the embedded IPv4 address enabled:

```
config firewall vip6
    edit "test-vip64-2"
        set extip 2001:10:1:100::-2001:10:1:100::ffff:ffff
        set nat66 disable
        set nat64 enable
        set embedded-ipv4-address enable
    next
end
```

<!-- page 2242 -->
**3.** Configure the IP pool:

```
config firewall ippool
    edit "test-ippool4-1"
        set startip 172.16.101.2
        set endip 172.16.101.3
        set nat64 enable
        set add-nat64-route enable
    next
end
```

**4.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set name "policy64-1"
        set srcintf "port24"
        set dstintf "port17"
        set action accept
        set nat64 enable
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "test-vip64-1" "test-vip64-2"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set auto-asic-offload disable
        set ippool enable
        set poolname "test-ippool4-1"
    next
end
```

**To verify the traffic and session tables:**

**1.** Verify the VIP64 traffic by the sniffer packets:

```
(root) # diagnose sniffer packet any 'icmp or icmp6' 4
interfaces=[any]
filters=[icmp or icmp6]
20.578417 port24 in 2000:10:1:100::41 -> 2000:10:1:100::150: icmp6: echo request seq 1
20.578495 naf.root out 2000:10:1:100::41 -> 2000:10:1:100::150: icmp6: echo request seq 1
20.578497 naf.root in 172.16.101.2 -> 172.16.200.156: icmp: echo request
20.578854 port17 out 172.16.101.2 -> 172.16.200.156: icmp: echo request
20.579083 port17 in 172.16.200.156 -> 172.16.101.2: icmp: echo reply
20.579093 naf.root out 172.16.200.156 -> 172.16.101.2: icmp: echo reply
20.579095 naf.root in 2000:10:1:100::150 -> 2000:10:1:100::41: icmp6: echo reply seq 1
20.579377 port24 out 2000:10:1:100::150 -> 2000:10:1:100::41: icmp6: echo reply seq 1
11 packets received by filter
0 packets dropped by kernel
```

<!-- page 2243 -->
**2.** Verify the session tables for IPv6 and IPv4:

```
(root) # diagnose sys session6 list
session6 info: proto=58 proto_state=00 duration=5 expire=56 timeout=0 flags=00000000
sockport=0 socktype=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=log may_dirty
statistic(bytes/packets/allow_err): org=312/3/0 reply=312/3/0 tuples=2
tx speed(Bps/kbps): 55/0 rx speed(Bps/kbps): 55/0
orgin->sink: org pre->post, reply pre->post dev=24->53/53->24
hook=pre dir=org act=noop 2000:10:1:100::41:29949->2000:10:1:100::150:128(:::0)
hook=post dir=reply act=noop 2000:10:1:100::150:29949->2000:10:1:100::41:129(:::0)
peer=172.16.101.2:45392->172.16.200.156:8 naf=1
hook=pre dir=org act=noop 172.16.101.2:45392->172.16.200.156:8(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.156:45392->172.16.101.2:0(0.0.0.0:0)
misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=0
serial=000021ec tos=ff/ff ips_view=1024 app_list=0 app=0 url_cat=0
rpdb_link_id = 00000000 ngfwid=n/a
npu_state=0x040001 no_offload
no_ofld_reason:  disabled-by-policy non-npu-intf
total session 1
(root) # diagnose sys session list
session info: proto=1 proto_state=00 duration=7 expire=54 timeout=0 flags=00000000 socktype=0
sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty f00
statistic(bytes/packets/allow_err): org=252/3/1 reply=252/3/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=53->17/17->53 gwy=172.16.200.156/172.16.101.2
hook=pre dir=org act=noop 172.16.101.2:45392->172.16.200.156:8(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.200.156:45392->172.16.101.2:0(0.0.0.0:0)
peer=2000:10:1:100::150:29949->2000:10:1:100::41:129 naf=2
hook=pre dir=org act=noop 2000:10:1:100::41:29949->2000:10:1:100::150:128(:::0)
hook=post dir=reply act=noop 2000:10:1:100::150:29949->2000:10:1:100::41:129(:::0)
misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=0
serial=0001347f tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:  disabled-by-policy
total session 1
```

The IPv6 session is between the incoming physical interface port24 and naf.root. The IPv4 session is between the naf.root and the outgoing physical interface port17.

<!-- page 2244 -->

**3.** Verify the embedded VIP64 traffic by the sniffer packets:

```
(root) # diagnose sniffer packet any 'icmp or icmp6' 4
interfaces=[any]
filters=[icmp or icmp6]
7.696010 port24 in 2000:10:1:100::41 -> 2001:10:1:100::ac10:c89c: icmp6: echo request seq 1
7.696057 naf.root out 2000:10:1:100::41 -> 2001:10:1:100::ac10:c89c: icmp6: echo request seq 1
7.696060 naf.root in 172.16.101.2 -> 172.16.200.156: icmp: echo request
7.696544 port17 out 172.16.101.2 -> 172.16.200.156: icmp: echo request
7.696821 port17 in 172.16.200.156 -> 172.16.101.2: icmp: echo reply
7.696839 naf.root out 172.16.200.156 -> 172.16.101.2: icmp: echo reply
7.696841 naf.root in 2001:10:1:100::ac10:c89c -> 2000:10:1:100::41: icmp6: echo reply seq 1
7.697167 port24 out 2001:10:1:100::ac10:c89c -> 2000:10:1:100::41: icmp6: echo reply seq 1
11 packets received by filter
0 packets dropped by kernel
```

### Hairpin NAT

Hairpin NAT, also known as NAT loopback or U-turn NAT, allows devices on the same internal network to communicate using their external IP addresses. This simplifies network configurations and enhances connectivity.

How hairpin NAT works:

**1.** Request initiation: An employee within the office network attempts to access an internal resource using its external IP address. **2.** NAT processing: The request is sent to the FortiGate, which recognizes that the destination IP address is its own external IP on the WAN interface. **3.** Hairpin NAT: The FortiGate redirects the request back into the internal network, forwarding it to the web server’s internal IP address and allowing the employee to access the internal web server using the external address.

### Example

This configuration allows both internal and remote employees to use the same domain name to access the server. Hairpin NAT ensures consistency, avoiding confusion and complications in network configurations. This setup is particularly useful for companies that save bookmarks to internal web servers using public domain names in users’ profiles, ensuring access whether connected to the internal LAN or the internet.

In this scenario, the user can access saved bookmarks containing public domain names from both their office computer on the internal network and their personal computer over the internet.

Before continuing, make sure that the port1 and wan interfaces have been configured with valid IP addresses and some publicly accessible domain names are saved as bookmarks in the user profile.

<!-- page 2245 -->

It is assumed that you have administrative access, the FortiGate is incorporated into your network, and the external IP address is the same as the FortiGate wan interface.

The configuration has four steps:

**1.** Create a VIP: Map the external IP address to the internal IP address. **2.** Create a firewall policy for DNAT: Attach the VIP to a firewall policy, allowing external users to access the internal server using the external IP address. See Static virtual IPs on page 2211 for more information. **3.** Create a firewall policy for SNAT: Allow internal users to access the external servers using the external IP address. See Static SNAT on page 2180 for more information. **4.** Verify the result: Confirm that the employee can access the internal web server using the external address.

**To create a VIP in the GUI:**

**1.** Go to *Policy & Objects > Virtual IPs* or, if Central NAT is enabled, *Policy & Objects > DNAT & Virtual IPs*. **2.** Select the *Virtual IP* and click *Create new*. **3.** Configure the following:

| **Field** | **Value** |
|---|---|
| *Name* | Internal_WebServer |
| *Interface* | any |
| *Type* | Static NAT |
| *External IP address/range* | 13.13.13.13 |
| *IPv4 address/range* | 172.16.200.55 |

**4.** Click *OK*.

**To create a firewall policy for DNAT in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **2.** Configure the following:

| **Field** | **Value** |
|---|---|
| *Name* | wan-lan |
| *Schedule* | always |
| *Action* | ACCEPT |
| *Type* | Standard |
| *Incoming interface* | wan |
| *Outgoing interface* | port1 |
| *Source* | all |
| *Destination* | Internal_WebServer |
| *Service* | ALL |
| **Field** | **Value** |
| *NAT* | Enabled |
| *IP pool configuration* | Use Outgoing Interface Address |
| *Log allowed traffic* | All sessions |

<!-- page 2246 -->

**3.** Click *OK*.

**To create a firewall policy for SNAT in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **2.** Configure the following:

| **Field** | **Value** |
|---|---|
| *Name* | lan-wan |
| *Schedule* | always |
| *Action* | ACCEPT |
| *Type* | Standard |
| *Incoming interface* | port1 |
| *Outgoing interface* | wan |
| *Source* | all |
| *Destination* | all |
| *Service* | ALL |
| *NAT* | Enabled |
| *IP pool configuration* | Use Outgoing Interface Address |
| *Log allowed traffic* | All sessions |

**3.** Click *OK*.

**To configure the VIP and policies in the CLI:**

**1.** Create the VIP:

```
config firewall vip
    edit "Internal_WebServer "
        set extip 13.13.13.13
        set mappedip "172.16.200.55"
        set extintf "any"
    next
end
```

**2.** Create firewall policies for DNAT (`wan-lan`) and SNAT (`lan-wan`):

<!-- page 2247 -->

```
config firewall policy
    edit 2
        set name "wan-lan"
        set srcintf "wan"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "Internal_WebServer"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
    next
    edit 3
        set name "lan-wan"
        set srcintf "port1"
        set dstintf "wan"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
    next
end
```

**To verify the results:**

**1.** Access the internal machine and use the saved bookmark or the external IP address of the internal web server to access it. This should be successful, and the web server should load correctly. On the FortiGate, this can be verified using the logs and session list **2.** On the FortiGate, go to *Log & Report > Forward Traffic* and double click the desired log entry to view its details, or use the CLI to view the logs:

```
#execute log filter category 0
#execute log display
1: date=2024-12-05 time=11:43:58 eventtime=1733427838055576829 tz="-0800" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=172.16.200.13 srcport=54134
srcintf="port1" srcintfrole="undefined" dstip=13.13.13.13 dstport=443 dstintf="wan"
dstintfrole="undefined" srccountry="Reserved" dstcountry="Reserved" sessionid=5797 proto=6
action="close" policyid=2 policytype="policy" poluuid="1dbc281e-b32c-51ef-f783-7b95542c1baf"
policyname="wan-lan" service="HTTPS" trandisp="snat+dnat" tranip=172.16.200.55 tranport=443
transip=172.16.200.1 transport=54134 appcat="unscanned" duration=2 sentbyte=2063 rcvdbyte=1748
sentpkt=8 rcvdpkt=5
```

If the logs are missing, go to *Log & Report > Forward Traffic* and increase the time frame to ensure that all pertinent log entries are available.

**3.** Check session list:

<!-- page 2248 -->

```
#get system session list | grep 13.13.13.13
PROTO
        EXPIRE SOURCE
                                SOURCE-NAT
                                                DESTINATION
                                                                 DESTINATION-NAT
tcp
        59
               172.16.200.13:3
                                172.16.200.1:3
                                                13.13.13.13:8
                                                                 172.16.200.55:3
```

### Mirroring SSL traffic in policies

SSL mirroring allows the FortiGate to decrypt and mirror traffic to a designated port. A new decrypted traffic mirror profile can be applied to IPv4, IPv6, and explicit proxy firewall policies in both flow and proxy mode. Full SSL inspection and in flow mode, a security profile, must be used in the policy for the traffic mirroring to occur. Proxy mode must be used if a security profile cannot be applied.

**To configure SSL mirroring in a policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Create a new policy, or edit an existing one. **3.** Configure the interfaces, sources, and other required information. **4.** In the *Security Profiles* section, for *SSL Inspection*, select *deep-inspection*, or another profile that uses *Full* *SSL Inspection*. **5.** If using flow mode, apply a security profile. **6.** Enable *Decrypted Traffic Mirror* . The terms of use agreement opens.

<!-- page 2249 -->

**7.** Click *Agree* to accept the terms. **8.** In the drop-down list, select a decrypted traffic mirror, or click *Create* to create a new one. In this example, a new decrypted traffic mirror is created using the port3 interface.

**9.** Click *OK* to save the policy.

**To configure SSL mirroring in proxy mode in the CLI:**

**1.** Create the decrypted traffic mirror profile:

```
config firewall decrypted-traffic-mirror
    edit SSL-to-port3
        set dstmac ff:ff:ff:ff:ff:ff
        set traffic-type ssl
        set traffic-source client
        set interface port3
    next
end
```

**2.** Configure the policy to enable SSL traffic mirroring. If using flow mode, a security profile must also be applied.

```
config firewall policy
    edit 1
        set name "mirror-policy"
        set srcintf "port1"
        set dstintf "port2"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
        set ssl-ssh-profile "deep-inspection"
        set decrypted-traffic-mirror "SSL-to-port3"
THIS IS A LEGALLY BINDING AGREEMENT BETWEEN YOU, THE USER AND ITS ORGANIZATION ("CUSTOMER"),
AND FORTINET. BEFORE YOU CONTINUE WITH THE TERMS AND CONDITIONS OF THIS CONTRACT (THE "FEATURE
ENABLEMENT") CAREFULLY READ THE TERMS AND CONDITIONS OF THIS AGREEMENT. BY ENTERING YES, YOU,
AS AN AUTHORIZED REPRESENTATIVE ON BEHALF OF CUSTOMER, CONSENT TO BE BOUND BY AND BECOME A
PARTY TO THIS AGREEMENT ("AGREEMENT") AND YOU REPRESENT THAT YOU HAVE READ AND UNDERSTAND THIS
AGREEMENT AND HAVE HAD SUFFICIENT OPPORTUNITY TO CONSULT WITH COUNSEL, PRIOR TO AGREEING TO
THE TERMS HEREIN AND ENABLING THIS FEATURE. IF YOU HAVE ANY QUESTIONS OR CONCERNS, OR DESIRE
TO SUGGEST ANY MODIFICATIONS TO THIS AGREEMENT, PLEASE CONTACT YOUR FORTINET SUPPORT
REPRESENTATIVE TO BE REFERRED TO FORTINET LEGAL. IF YOU DO NOT AGREE TO ALL OF THE TERMS OF
THIS AGREEMENT, DO NOT CONTINUE WITH THE ACCEPTANCE PROCESS. BY ACCEPTING THE TERMS AND
CONDITIONS HEREIN, CUSTOMER HEREBY AGREES THAT:
1. Customer represents and warrants that Customer, not Fortinet, is engaging this feature.
2. Customer represents and warrants that Customer has provided the requisite notice(s) and
obtained the required consent(s) to utilize this feature.
3. Customer represents and warrants that Customer will only access data as necessary in a good
faith manner to detect malicious traffic and will put in place processes and controls to
ensure this occurs.
4. Customer represents and warrants that Customer has the right to enable and utilize this
feature, and Customer is fully in compliance with all applicable laws in so doing.
5. Customer shall indemnify Fortinet in full for any of the above certifications being untrue.
6. Customer shall promptly notify Fortinet Legal in writing of any breach of these Terms and
Conditions and shall indemnify Fortinet in full for any failure by Customer or any of its
employees or representatives to abide in full by the Terms and Conditions above.
7. Customer agrees that these Terms and Conditions shall be governed by the laws of the State
of California, without regards to the choice of laws provisions thereof and Customer hereby
agrees that any dispute related to these Terms and Conditions shall be resolved in Santa Clara
County, California, USA, and Customer hereby consents to personal jurisdiction in Santa Clara
County, California, USA.
Do you want to continue? (y/n) y
    next
end
```

<!-- page 2250 -->
### Recognize anycast addresses in geo-IP blocking

An anycast IP can be advertised from multiple locations and the router selects a path based on latency, distance, cost, number of hops, and so on. This technique is widely used by providers to route users to the closest server. Since the IP is hosted in multiple geographic locations, there is no way to specify one single location to that IP.

Anycast IP address ranges can be bypassed in geo-IP blocking. The ISDB contains a list of confirmed anycast IP ranges that can be used for this purpose.

When the source or destination is set to `geoip`, you can enable the `geoip-anycast` option. Once enabled, IPs where the anycast option is set to `1` in `geoip_db` are bypassed in country matching and blocking.

You can only use the CLI to configure this feature.

<!-- page 2251 -->

**To enable the geoip-anycast option using the CLI:**

```
config firewall policy
    edit 1
        set name "policyid-1"
        set srcintf "wan2"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "test-geoip-CA_1"
        set action accept
        set schedule "always"
        set service "ALL"
        set geoip-anycast enable
        set logtraffic all
        set nat enable
    next
end
```

**To check the geoip-anycast option for an IP address using the CLI:**

```
# diagnose geoip ip2country 1.0.0.1
    1.0.0.1 - Australia, is anycast ip
```

The anycast IP is `1.0.0.1`.

### Matching GeoIP by registered and physical location

IP addresses have both a physical and registered location in the geography IP database. Sometimes these two locations are different. The `geoip-match` command allows users to match an IPv4 address in an firewall policy to its physical or registered location when a GeoIP is used as a source or destination address. IPv6 policies currently support geography address objects but do not support `geoip-match`.

In the following example, the physical location of 220.243.219.10 is CA (Canada), the registered location is CN (China), and it is not an anycast IP.

**To configure GeoIP matching based on registered location:**

**1.** Create a firewall policy to match the IP:

```
config firewall policy
    edit 1
        set name "policy_id_1"
        set srcintf "wan2"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "test-geoip-CA"
        set action accept
        set schedule "always"
        set service "ALL"
        set geoip-match registered-location
        set logtraffic all
        set auto-asic-offload disable
        set nat enable
    next
end
```

<!-- page 2252 -->
Since CA is applied as a destination address and registered location IP matching is enabled, if the destination IP of the traffic is 220.243.219.10, then the traffic will be blocked because the registered location is CN. **2.** Verify that the policy is blocking traffic from the IP address:

```
# diagnose sniffer packet any icmp 4
interfaces=[any]
filters=[icmp]
5.383798 wan2 in 10.1.100.41 -> 220.243.219.10: icmp: echo request
6.381982 wan2 in 10.1.100.41 -> 220.243.219.10: icmp: echo request
7.382608 wan2 in 10.1.100.41 -> 220.243.219.10: icmp: echo request
^C
3 packets received by filter
0 packets dropped by kernel
```

**To configure GeoIP matching based on physical location:**

**1.** Create a firewall policy to match the IP:

```
config firewall policy
    edit 1
        set name "policy_id_1"
        set srcintf "wan2"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "test-geoip-CA"
        set action accept
        set schedule "always"
        set service "ALL"
        set geoip-match physical-location
        set logtraffic all
        set auto-asic-offload disable
        set nat enable
    next
end
```

Since CA is applied as a destination address and physical location IP matching is enabled, if the destination IP of the traffic is 220.243.219.10, then the traffic will pass through. **2.** Verify that the policy is allowing traffic from the IP address:

```
# diagnose sniffer packet any icmp 4
interfaces=[any]
filters=[icmp]
5.273985 wan2 in 10.1.100.41 -> 220.243.219.10: icmp: echo request
5.274176 wan1 out 172.16.200.10 -> 220.243.219.10: icmp: echo request
6.274426 wan2 in 10.1.100.41 -> 220.243.219.10: icmp: echo request
6.274438 wan1 out 172.16.200.10 -> 220.243.219.10: icmp: echo request
7.273978 wan2 in 10.1.100.41 -> 220.243.219.10: icmp: echo request
7.273987 wan1 out 172.16.200.10 -> 220.243.219.10: icmp: echo request
^C
6 packets received by filter
0 packets dropped by kernel
```

<!-- page 2253 -->
### HTTP to HTTPS redirect for load balancing

You can configure a virtual server with HTTP to HTTPS redirect enabled. When enabled, a virtual server can convert a client's HTTP requests to HTTPS requests. Through this mandatory conversion, HTTP traffic is converted to HTTPS traffic. This conversion improves the security of the user network.

You can only enable this feature by using the CLI. After you enable this feature, traffic flows as follows:

- When FortiGate receives an HTTP request for an external IP, such as 10.1.100.201 in the following example, FortiGate sends an HTTP 303 response back to the original client and redirects HTTP to HTTPS, instead of forwarding the HTTP request to the real backend servers.

- The client browser restarts the TCP session to HTTPS.

- The HTTPS session comes to the FortiGate where a matching firewall policy allows the HTTPS traffic and establishes a secure SSL connection, and then forwards the request to the real backend servers.

**To configure virtual server with HTTPS redirect enabled:**

**1.** Create a virtual server with `server-type` set to `http`:

```
config firewall vip
    edit "virtual-server-http"
        set type server-load-balance
        set extip 10.1.100.201
        set extintf "wan2"
        set server-type http
        set ldb-method round-robin
        set extport 80
        config realservers
            edit 1
                set ip 172.16.200.44
                set port 80
            next
            edit 2
                set ip 172.16.200.55
                set port 80
            next
        end
    next
end
```

**2.** Create a virtual server with `server-type` set to `https` and with the same external IP address:

<!-- page 2254 -->

```
config firewall vip
    edit "virtual-server-https"
        set type server-load-balance
        set extip 10.1.100.201
        set extintf "wan2"
        set server-type https
        set ldb-method round-robin
        set extport 443
        config realservers
            edit 1
                set ip 172.16.200.44
                set port 443
            next
            edit 2
                set ip 172.16.200.55
                set port 443
            next
        end
        set ssl-certificate "Fortinet_SSL"
    next
end
```

**3.** Enable the `http-redirect` option for the virtual server with `server-type` set to `http`:

```
config firewall vip
    edit "virtual-server-http"
        <b>set http-redirect enable</b>
    next
end
```

**4.** Add the two virtual servers to a policy:

```
config firewall policy
    edit 9
        set srcintf "wan2"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "virtual-server-http" "virtual-server-https"
        set action accept
        set schedule "always"
        set service "ALL"
        set inspection-mode proxy
        set logtraffic all
        set auto-asic-offload disable
        set nat enable
    next
end
```

<!-- page 2255 -->
### Use Active Directory objects directly in policies

Active Directory (AD) groups can be used directly in identity-based firewall policies. You do not need to add remote AD groups to local FSSO groups before using them in policies.

FortiGate administrators can define how often group information is updated from AD LDAP servers.

**To retrieve and use AD user groups in policies:**

**1.** Set the FSSO Collector Agent AD access mode on page 2255 **2.** Add an LDAP server on page 2256 **3.** Create the FSSO collector that updates the AD user groups list on page 2257 **4.** Use the AD user groups in a policy on page 2258

### Set the FSSO Collector Agent AD access mode

To use this feature, you must set FSSO Collector Agent to *Advanced* AD access mode. If the FSSO Collector Agent is running in the default mode, FortiGate cannot correctly match user group memberships.

<!-- page 2256 -->

### Add an LDAP server

When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials.

- To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See Configuring an LDAP server on page 3949 and Configuring client certificate authentication on the LDAP server on page 3964.

- Apply the principle of least privilege. For the LDAP regular bind operation, do not use credentials that provide full administrative access to the Windows server when using credentials. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3957.

**To add an LDAP server in the GUI:**

**1.** Go to *User & Authentication > LDAP Servers*. **2.** Click *Create New*. **3.** Configure the settings as needed.

**4.** If secure communication over TLS is not supported by the remote AD LDAP server, disable the secure connection in the CLI:

```
config user ldap
    edit "AD-ldap"
        set secure disable
    next
end
```

**5.** Click *OK*.

<!-- page 2257 -->

**To add an LDAP server in the CLI:**

```
config user ldap
    edit "AD-ldap"
        set server "10.1.100.131"
        set cnid "cn"
        set dn "dc=fortinet-fsso,dc=com"
        set type regular
        set username "cn=Administrator,cn=users,dc=fortinet-fsso,dc=com"
        set password XXXXXXXXXXXXXXXXXXXXXXXX
    next
end
```

### Create the FSSO collector that updates the AD user groups list

**To create an FSSO agent connector in the GUI:**

**1.** Go to *Security Fabric > External Connectors*. **2.** Click *Create New*. **3.** In the *Endpoint/Identity* section, click *FSSO Agent on Windows AD*. **4.** Fill in the *Name* **5.** Set the *Primary FSSO Agent* to the IP address of the FSSO Collector Agent, and enter its password. **6.** Set the *User group source* to *Local*. **7.** Set the *LDAP server* to the just created *AD-ldap* server. **8.** Enable *Proactively retrieve from LDAP server*. **9.** Set the *Search filter* to *(&(objectClass=group)(cn=group*))*. The default search filter retrieves all groups, including Microsoft system groups. In this example, the filter is configured to retrieve *group1*, *group2*, etc, and not groups like *grp199*. The filter syntax is not automatically checked; if it is incorrect, the FortiGate might not retrieve any groups. **10.** Set the *Interval (minutes)* to configure how often the FortiGate contacts the remote AD LDAP server to update the group information.

<!-- page 2258 -->

**11.** Click *OK*. **12.** To view the AD user groups that are retrieved by the FSSO agent, hover the cursor over the group icon on the fabric connector listing.

**To create an FSSO agent connector in the CLI:**

```
config user fsso
    edit "ad-advanced"
        set server "10.1.100.131"
        set password XXXXXXXXXXXXXX
        set ldap-server "AD-ldap"
        set ldap-poll enable
        set ldap-poll-interval 2
        set ldap-poll-filter "(&amp;(objectClass=group)(cn=group*))"
    next
end
```

You can view the retrieved AD user groups with the `show user adgrp` command.

### Use the AD user groups in a policy

The AD user groups retrieved by the FortiGate can be used directly in firewall policies.

<!-- page 2259 -->

### No session timeout

To allow clients to permanently connect with legacy medical applications and systems that do not have keepalive or auto-reconnect features, the session timeout can be set to never for firewall services, policies, and VDOMs.

The options to disable session timeout are hidden in the CLI.

**To set the session TTL value of a custom service to never:**

```
config firewall service custom
    edit "tcp_23"
        set tcp-portrange 23
        set session-ttl never
    next
end
```

**To set the session TTL value of a policy to never:**

```
config firewall policy
    edit 201
        set srcintf "wan1"
        set dstintf "wan2"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "TCP_8080"
        set logtraffic disable
        set session-ttl never
        set nat enable
    next
end
```

<!-- page 2260 -->
**To set the session TTL value of a VDOM to never:**

```
config system session-ttl
    set default never
    config port
        edit 1
            set protocol 6
            set timeout never
            set start-port 8080
            set end-port 8080
        next
    end
end
```

**To view a session list with the timeout set to never:**

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=9 expire=never timeout=never flags=00000000
sockflag=00000000 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty f00
statistic(bytes/packets/allow_err): org=2290/42/1 reply=2895/34/1 tuples=2
tx speed(Bps/kbps): 238/1 rx speed(Bps/kbps): 301/2
orgin->sink: org pre->post, reply pre->post dev=18->17/17->18 gwy=172.16.200.55/10.1.100.41
hook=post dir=org act=snat 10.1.100.41:34256->172.16.200.55:23(172.16.200.10:34256)
hook=pre dir=reply act=dnat 172.16.200.55:23->172.16.200.10:34256(10.1.100.41:34256)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=9 auth_info=0 chk_client_info=0 vd=1
serial=00000b27 tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id = 00000000 ngfwid=n/a
dd_type=0 dd_mode=0
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session 1
```

### MAP-E support

On a customer edge (CE) FortiGate, an IPv4-over-IPv6 (MAP-E) tunnel can be created between the FortiGate and the border relay (BR) operating in an IPv6 network. A tunnel interface is created between the FortiGate and BR, which can be applied to firewall policies and IPsec VPN.

<!-- page 2261 -->

**To configure a MAP-E tunnel between the FortiGate and the BR:**

**1.** Configure fixed IP mode. **a.** Configure IPv6 on the interface:

```
config system interface
    edit "wan1"
        config ipv6
            set autoconf enable
            set unique-autoconf-addr enable
            set interface-identifier ::6f:6c1f:3400:0
        end
    next
end
```

The `interface-identifier` is an IPv6 address. Its last 64-bit will be kept and the rest will be cleared automatically. It will combine with the IPv6 prefix it gets from the IPv6 router to generate the IPv6 address of the interface. By default, `unique-autoconf-addr` is disabled. It must be enabled so it can handle IPv6 prefix changing. **b.** Configure the VNE tunnel:

<!-- page 2262 -->

```
config system vne-interface
    edit vne1
        set interface "wan1"
        set mode fixed-ip
        set ipv4-address 10.10.81.81 255.255.255.255
        set br 2001:160::82
        set update-url http://qa.forosqa.com/update?user=xxxx&pass=yyyy
    next
end
```

Initial sequence overview of VNE tunnel under fixed IP mode:

Once the IPv6 address of the FortiGate changes, the tunnel will be down because the BR does not know the FortiGate's new IPv6 address. The FortiGate uses `update-url` to update the new IPv6 address to the provisioning server. The provisioning server updates the FortiGate’s IPv6 address to the BR so the VNE tunnel can be re-established. Communication sequence overview of re-establishing VNE tunnel:

<!-- page 2263 -->

**2.** Configure the VNE tunnel to use MAP-E mode:

```
config system vne-interface
    edit vne1
        set interface 'wan1'
        set ssl-certificate "Fortinet_Factory"
        set bmr-hostname ********
        set auto-asic-offload enable
        set mode map-e
    next
end
```

Initial sequence overview of VNE tunnel under MAP-E mode:

The FortiGate sends a MAP rule request to the MAP distribution server once the IPv6 address is configured on the FortiGate by RS/RA. Next, the FortiGate will send an AAAA query to get the IPv6 address of the MAP distribution server. After sending the BMR request to the MAP distribution server, the FortiGate will get the IPv4 address, port set, BR IPv6 address, and hostname of the address resolution server from the BMR reply. The VNE tunnel between the FortiGate and BR is now established. The address resolution server is actually a dynamic DNS. The hostname is used for the FortiGate to maintain an IPv6 address when it changes. The FortiGate updates the DDNS server with its IPv6 address whenever it updates, which in turn provides the update to the MAP distribution server and BR so they know how to resolve the FortiGate by hostname. Once the VNE tunnel is established, an IPv4-over-IPv6 tunnel is set up between the FortiGate and BR. The route, firewall policy, and DNS server can now be configured to let the traffic go through the VNE tunnel and

<!-- page 2264 -->

protect the end-user. The VNE tunnel can also be used in IPsec phase 1. **3.** Configure the route:

```
config router static
    edit 1
        set device "vne1"
    next
end
```

**4.** Configure the firewall policy:

```
config firewall policy
    edit 111
        set name "ff"
        set srcintf "port2"
        set dstintf "vne1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set av-profile "default"
        set nat enable
    next
end
```

**5.** Configure the DNS server:

```
config system dns-server
    edit "port2"
    next
end
```

MAP-E can also operate in DHCPv6-PD environments; see DHCP-PD support for MAP-E on page 2265 for more information.

### IPsec over VNE and offloading

In some scenarios, after the VNE tunnel is established, users might want to build IPsec tunnels over VNE for end-to-end encryption. This allows IPsec traffic to be encapsulated within the VNE tunnel to pass through the IPv6 ISP infrastructure and stay encrypted as it reaches the VPN Gateway and final destination.

<!-- page 2265 -->

In these scenarios, NP-offloading (NP7 and NP7Lite) is supported over the IPsec tunnel when the following criteria are met:

**1.** The interface settings of the IPsec phase1-interface must be either a physical, trunk, or npu-vlink interface, or a VLAN on one of these interfaces. **2.** The interface setting of the IPsec phase1-interface cannot be set to the VNE tunnel interface. **3.** If the npu-vlink is used, the VNE and IPsec tunnels must be in different VDOMs.

### DHCP-PD support for MAP-E

Mapping of address and port with encapsulation (MAP-E) can operate in DHCPv6 prefix delegation (DHCPv6-PD) environments, providing greater flexibility, improved automation, and scalability in network configurations. Previously, MAP-E utilized the RA IPv6 prefix for deployment; see MAP-E support on page 2260.

### MAP-E mode

**To configure MAP-E mode:**

**1.** Configure the border relay FortiGate:

```
config system interface
    edit "core-br21"
        set vdom "br2"
        set type vdom-link
        set snmp-index 27
        config ipv6
            set ip6-address 2001:db8:b2c::b/64
            set ip6-allowaccess ping
        end
    next
end
config system ipv6-tunnel
    edit "6"
        set source 2001:db8:b2c::b
        set destination 2400:4050:6:0:c0:2:2200:0
    next
end
```

<!-- page 2266 -->
**2.** Configure the CPE FortiGate: **a.** Configure port6 to get an IPv6 address through the delegate:

```
config system interface
    edit "port6"
        set vdom "root"
        set type physical
        set snmp-index 6
        config ipv6
            set ip6-mode delegated
            set ip6-allowaccess ping
            set dhcp6-prefix-delegation enable
            set ip6-delegated-prefix-iaid 1
            set ip6-upstream-interface "port6"
            set ip6-subnet ::1/64
            config dhcp6-iapd-list
                edit 1
                    set prefix-hint ::/56
                next
            end
        end
    next
end
# dianose ipv ad list | grep port6
dev=7 devname=port6 flag= scope=0 prefix=64 addr=2400:4050:6::1 preferred=22 valid=45
cstamp=9913 tstamp=6047755
dev=7 devname=port6 flag=P scope=253 prefix=64 addr=fe80::20c:29ff:fe7b:d83b
preferred=4294967295 valid=4294967295 cstamp=6263 tstamp=6263
```

**b.** Configure the virtual network enabler (VNE) tunnel:

```
config system vne-interface
    edit "vne.port6"
        set interface "port6"
    next
end
# diagnose test application vned 1
----------------------------------------------------------------------------
vdom: root/0, is master, devname=port6 link=1 tun=vne.port6 mode=map-e ssl_cert=Fortinet_
Factory
end user ipv6 perfix: 2400:4050:6::/56
interface ipv6 addr: 2400:4050:6::1
bmr rule ipv6 perfix: 2400:4050:6::/56
bmr rule ipv4 perfix: 192.0.2.34/32
bmr rule br: 2001:db8:b2c::b
bmr rule hostname: Testbed6_dhcpv6-pd-IP1
saved hostname: Testbed6_dhcpv6-pd-IP1
tunnel br: 2001:db8:b2c::b
tunnel ipv6 addr: 2400:4050:6:0:c0:2:2200:0
tunnel ipv4 addr: 192.0.2.34/255.255.255.255
update result: good
Map-e rule client: state=succeed retries=0 interval=60 expiry=23634 reply_code=200
fqdn=rule.map.ocn.ad.jp num=1 cur=0 ttl=86400 expiry=0
2001:db8:c::1
Map-e DDNS client: state=succeed retries=0 interval=120 expiry=61372 reply_code=200
fqdn=ipoe-static.ocn.ad.jp num=1 cur=0 ttl=86400 expiry=0
2001:db8:c::2
```

<!-- page 2267 -->
vne.port6 is automatically configured after the VNE tunnel is set up:

```
config system interface
    edit "vne.port6"
        set vdom "root"
        set ip 192.0.2.34 255.255.255.255
        set type tunnel
        set snmp-index 16
        set interface "port6"
    next
end
# diagnose ipv ad li | grep port6
dev=7 devname=port6 flag=Pn scope=0 prefix=128 addr=2400:4050:6:0:c0:2:2200:0
preferred=4294967295 valid=4294967295 cstamp=10620 tstamp=10620
dev=7 devname=port6 flag= scope=0 prefix=64 addr=2400:4050:6::1 preferred=37 valid=60
cstamp=9913 tstamp=6108593
dev=7 devname=port6 flag=P scope=253 prefix=64 addr=fe80::20c:29ff:fe7b:d83b
preferred=4294967295 valid=4294967295 cstamp=6263 tstamp=6263
```

**c.** Traffic can now pass through the VNE tunnel:

```
config router static
    edit 1
        set device "vne.port6"
    next
end
# execute ping 8.8.8.8
PING 8.8.8.8 (8.8.8.8): 56 data bytes
64 bytes from 8.8.8.8: icmp_seq=0 ttl=116 time=5.3 ms
64 bytes from 8.8.8.8: icmp_seq=1 ttl=116 time=4.1 ms
64 bytes from 8.8.8.8: icmp_seq=2 ttl=116 time=3.7 ms
64 bytes from 8.8.8.8: icmp_seq=3 ttl=116 time=4.2 ms
64 bytes from 8.8.8.8: icmp_seq=4 ttl=116 time=4.0 ms
--- 8.8.8.8 ping statistics ---
5 packets transmitted, 5 packets received, 0% packet loss
round-trip min/avg/max = 3.7/4.2/5.3 ms
# diagnose sniffer packet port6 'ip6'
Using Original Sniffing Mode
interfaces=[port6]
filters=[ip6]
pcap_lookupnet: port6: no IPv4 address assigned
3.091513 2400:4050:6:0:c0:2:2200:0 -> 2001:db8:b2c::b: 192.0.2.34 -> 8.8.8.8: icmp: echo
request
3.096651 2001:db8:b2c::b -> 2400:4050:6:0:c0:2:2200:0: 8.8.8.8 -> 192.0.2.34: icmp: echo
reply
4.091842 2400:4050:6:0:c0:2:2200:0 -> 2001:db8:b2c::b: 192.0.2.34 -> 8.8.8.8: icmp: echo
request
4.095918 2001:db8:b2c::b -> 2400:4050:6:0:c0:2:2200:0: 8.8.8.8 -> 192.0.2.34: icmp: echo
reply
5.092029 2400:4050:6:0:c0:2:2200:0 -> 2001:db8:b2c::b: 192.0.2.34 -> 8.8.8.8: icmp: echo
request
5.095576 2001:db8:b2c::b -> 2400:4050:6:0:c0:2:2200:0: 8.8.8.8 -> 192.0.2.34: icmp: echo
reply
6.092221 2400:4050:6:0:c0:2:2200:0 -> 2001:db8:b2c::b: 192.0.2.34 -> 8.8.8.8: icmp: echo
request
6.096358 2001:db8:b2c::b -> 2400:4050:6:0:c0:2:2200:0: 8.8.8.8 -> 192.0.2.34: icmp: echo
reply
7.092372 2400:4050:6:0:c0:2:2200:0 -> 2001:db8:b2c::b: 192.0.2.34 -> 8.8.8.8: icmp: echo
request
7.096299 2001:db8:b2c::b -> 2400:4050:6:0:c0:2:2200:0: 8.8.8.8 -> 192.0.2.34: icmp: echo
reply
```

<!-- page 2268 -->
**Fixed IP mode**

<!-- page 2269 -->

**To configure fixed IP mode:**

**1.** Configure the border relay FortiGate:

```
config system ipv6-tunnel
    edit "VNE-IPV6-2"
        set source 2606:f900:8102:302::2
        set destination 2606:f900:8102:301:8000::
        set interface "port3"
    next
end
config system interface
    edit "port3"
        set vdom "root"
        set type physical
        set snmp-index 9
        config ipv6
            set ip6-address 2606:f900:8102:302::2/64
            set ip6-allowaccess ping
        end
    next
end
```

**2.** Configure the CPE FortiGate: **a.** Configure port3 to get an IPv6 address through the delegate:

```
config system interface
    edit "port3"
        set vdom "root"
        set type physical
        set snmp-index 9
        config ipv6
            set ip6-mode delegated
            set ip6-allowaccess ping
            set dhcp6-prefix-delegation enable
            set ip6-delegated-prefix-iaid 1
            set ip6-upstream-interface "port3"
            set ip6-subnet ::8000:0:0:0/64
            config dhcp6-iapd-list
                edit 1
                    set prefix-hint 2606:f900:8102:301::/64
                next
                edit 2
                    set prefix-hint 2606:f900:8102:303::/64
                next
            end
        end
    next
end
# diagnose ipv ad list | grep port3
dev=13 devname=port3 flag=P scope=0 prefix=64 addr=2606:f900:8102:301:8000::
preferred=4294967295 valid=4294967295 cstamp=61106 tstamp=61106
dev=13 devname=port3 flag=P scope=253 prefix=64 addr=fe80::e223:ffff:fe67:8e6e
preferred=4294967295 valid=4294967295 cstamp=56882 tstamp=56882
```

<!-- page 2270 -->
**b.** Configure the VNE tunnel:

```
config system vne-interface
    edit "VNE"
        set interface "port3"
        set ipv4-address 10.100.100.1 255.255.255.255
        set br "2606:f900:8102:302::2"
        set update-url "http://test.com"
        set mode fixed-ip
    next
end
# diagnose test application vned 1
----------------------------------------------------------------------------
vdom: root/0, is master, devname=port3 link=1 tun=VNE mode=fixed-ip ssl_cert=Fortinet_
Factory
end user ipv6 perfix: 2606:f900:8102:301::/64
interface ipv6 addr: 2606:f900:8102:301:8000::
config ipv4 perfix: 10.100.100.1/255.255.255.0
config br: 2606:f900:8102:302::2
HTTP username:
update url: http://test.com
host: test.com path: / port:80 ssl: 0
tunnel br: 2606:f900:8102:302::2
tunnel ipv6 addr: 2606:f900:8102:301:8000::
tunnel ipv4 addr: 10.100.100.1/255.255.255.0
update result:
Fixed IP rule client: state=succeed retries=0 interval=0 expiry=0 reply_code=0
fqdn=2606:f900:8102:302::2 num=1 cur=0 ttl=4294967295 expiry=0
2606:f900:8102:302::2
Fixed IP DDNS client: state=init retries=0 interval=10 expiry=4 reply_code=0
fqdn=test.com num=0 cur=0 ttl=0 expiry=0
```

**c.** Traffic can now pass through the VNE tunnel:

```
# execute ping 8.8.8.8
PING 8.8.8.8 (8.8.8.8): 56 data bytes
64 bytes from 8.8.8.8: icmp_seq=0 ttl=52 time=5.0 ms
64 bytes from 8.8.8.8: icmp_seq=1 ttl=52 time=6.4 ms
64 bytes from 8.8.8.8: icmp_seq=2 ttl=52 time=4.7 ms
64 bytes from 8.8.8.8: icmp_seq=3 ttl=52 time=4.6 ms
64 bytes from 8.8.8.8: icmp_seq=4 ttl=52 time=4.6 ms
--- 8.8.8.8 ping statistics ---
5 packets transmitted, 5 packets received, 0% packet loss
round-trip min/avg/max = 4.6/5.0/6.4 mss
# diagnose sniffer packet port3 'ip6'
interfaces=[port3]
filters=[ip6]
4.319283 2606:f900:8102:301:8000:: -> 2606:f900:8102:302::2: 10.100.100.1 -> 8.8.8.8:
icmp: echo request
4.324193 2606:f900:8102:302::2 -> 2606:f900:8102:301:8000::: 8.8.8.8 -> 10.100.100.1:
icmp: echo reply
5.331276 2606:f900:8102:301:8000:: -> 2606:f900:8102:302::2: 10.100.100.1 -> 8.8.8.8:
icmp: echo request
5.337550 2606:f900:8102:302::2 -> 2606:f900:8102:301:8000::: 8.8.8.8 -> 10.100.100.1:
icmp: echo reply
6.341289 2606:f900:8102:301:8000:: -> 2606:f900:8102:302::2: 10.100.100.1 -> 8.8.8.8:
icmp: echo request
6.345900 2606:f900:8102:302::2 -> 2606:f900:8102:301:8000::: 8.8.8.8 -> 10.100.100.1:
icmp: echo reply
7.351258 2606:f900:8102:301:8000:: -> 2606:f900:8102:302::2: 10.100.100.1 -> 8.8.8.8:
icmp: echo request
7.355743 2606:f900:8102:302::2 -> 2606:f900:8102:301:8000::: 8.8.8.8 -> 10.100.100.1:
icmp: echo reply
8.361257 2606:f900:8102:301:8000:: -> 2606:f900:8102:302::2: 10.100.100.1 -> 8.8.8.8:
icmp: echo request
8.365788 2606:f900:8102:302::2 -> 2606:f900:8102:301:8000::: 8.8.8.8 -> 10.100.100.1:
icmp: echo reply
```

<!-- page 2271 -->
### Seven-day rolling counter for policy hit counters

Instead of storing a single number for the hit count and byte count collected since the inception of each policy, seven numbers for the last seven days and an active counter for the current day are stored. The past seven-day hit count is displayed in the policy list and policy pages. A seven-day bar chart shows statistics on each policy page. This feature is currently supported in firewall and multicast policies, but not security policies.

**To view the rolling counter information in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* or *Policy & Objects > Multicast Policy*. **2.** Select a policy and hover over the *Bytes*, *Packets*, or *Hit Count* values to view the tooltip with the corresponding traffic statistics and bar graph (this example uses firewall policies).

<!-- page 2272 -->

**3.** Click *Edit*. The policy traffic statistics appear in the right-hand side of the page. **4.** Use the dropdowns to filter the bar graph data by counter (*Bytes*, *Packets*, or *Hit Count*) and policy type (*IPv4*, *IPv6*, or *IPv4 + IPv6*).

**5.** Optionally, click *Clear Counters* to delete the traffic statistics for the policy. **6.** Click *OK*.

**To view the rolling counter information in the CLI:**

```
# diagnose firewall iprope show 100004 2
idx=2 pkts/bytes=14709/18777329 asic_pkts/asic_bytes=8087/10413737 nturbo_pkts/nturbo_
bytes=8087/10413737 flag=0x0 hit count:19 (4 7 0 1 1 3 3 0)
    first:2021-03-02 17:09:00 last:2021-03-08 17:23:40
 established session count:0
    first est:2021-03-02 17:11:20 last est:2021-03-08 17:23:40
# diagnose firewall iprope6 show 100004 2
idx=2 pkts/bytes=15698/19307164 asic_pkts/asic_bytes=7006/8578911 nturbo_pkts/nturbo_
bytes=7006/8578911 flag=0x0 hit count:19 (4 7 0 1 3 2 2 0)
    first:2021-03-02 17:10:32 last:2021-03-08 17:23:33
 established session count:0
    first est:2021-03-02 17:11:43 last est:2021-03-08 17:23:33
```

<!-- page 2273 -->
### Cisco Security Group Tag as policy matching criteria

The FortiGate can read the Cisco Security Group Tag (SGT) in Ethernet frames, and use them as matching criteria in firewall policies. A policy can match based on the presence of an SGT, or the detection of a specific ID or IDs.

When a packet with a SGT passes through and a session is established, the `ext_header_type=0xc5:0xc5` flag is included in the session table.

This feature is available in flow mode policies for virtual wire pair policies only.

**To configure a firewall policy to detect SGTs in Ethernet frames:**

```
config firewall policy
    edit 1
        set sgt-check {enable | disable}
        set sgt <ID numbers>
    next
end
```

### Examples

In these examples, wan1 and wan2 are in a virtual wire pair. Firewall policies are created that pass traffic with SGTs with a specific ID number, any ID number, or either of two specific ID numbers.

**To configure the virtual wire pair:**

```
config system virtual-wire-pair
    edit "test-vwp-1"
        set member "wan1" "wan2"
        set wildcard-vlan enable
    next
end
```

<!-- page 2274 -->
**To configure a firewall policy to match frames that have an SGT with ID 20 and allow them through:**

```
config firewall policy
    edit 1
        set srcintf "wan1"
        set dstintf "wan2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set sgt-check enable
        set sgt 20
    next
end
```

**To configure a firewall policy to match frames that have an SGT with any ID:**

```
config firewall policy
    edit 1
        set srcintf "wan1"
        set dstintf "wan2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set sgt-check enable
    next
end
```

**To configure a firewall policy to match frames that have the SGT with IDs 20 or 21:**

```
config firewall policy
    edit 1
        set srcintf "wan1"
        set dstintf "wan2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set sgt-check enable
        set sgt 20 21
    next
end
```

<!-- page 2275 -->
**Processing only Ethernet frames with a Cisco Security Group Tag**

In this example, an Ethernet frame is sent from PC01 with an SGT tag (ID 20), which can pass through to PC05 based on any of the firewall policies in the previous examples.

**To verify the configuration:**

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=10 expire=3593 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=log may_dirty br dst-vis f00
statistic(bytes/packets/allow_err): org=112/2/1 reply=60/1/1 tuples=2
tx speed(Bps/kbps): 10/0 rx speed(Bps/kbps): 5/0
orgin->sink: org pre->post, reply pre->post dev=13->10/10->13 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 10.1.1.11:36970->10.1.2.11:80(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.2.11:80->10.1.1.11:36970(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
dst_mac=00:b0:e1:22:cf:e4
misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=1
serial=0000183c tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
ext_header_type=0xc5:0xc5
total session 1
```

**Processing Ethernet frames with a Cisco Security Group Tag and VLAN tag**

The FortiGate has the ability to process Ethernet frames with both the Cisco Security Group Tag and VLAN tag.

In this example, PC02 is connected to a switch port configured for VLAN 2. An Ethernet frame is sent from PC02 with an SGT tag (ID 20) and VLAN ID (2), which can pass through to PC05 based on any of the firewall policies in the previous examples.

**To verify the configuration:**

**1.** Check the session list:

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=2007 expire=3482 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=may_dirty br
statistic(bytes/packets/allow_err): org=164/3/1 reply=120/2/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=8->7/7->8 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 10.1.1.11:36970->10.1.2.11:80(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.2.11:80->10.1.1.11:36970(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=1 pol_uuid_idx=572 auth_info=0 chk_client_info=0 vd=0
serial=0432fb8f tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
vlanid=2
npu_state=0x4000001 no_offload
no_ofld_reason:  disabled-by-policy
           ext_header_type=0xc5:0xc5
```

<!-- page 2276 -->
**2.** Perform a packet capture on PC05 (Wireshark is used in this example) and check that the packet includes the VLAN ID and Cisco SGT fields.

### Virtual patching on the local-in management interface

Virtual patching is a method of mitigating vulnerability exploits by using the FortiGate’s IPS engine to block known vulnerabilities. Virtual patching can be applied to traffic destined to the FortiGate by applying the FMWP (Firmware Virtual Patch) database to the local-in interface using local-in policies. Attacks geared towards GUI and SSH management access, for example, can be mitigated using the FMWP database pushed from FortiGuard, thereby virtually patching these vulnerabilities.

When the `virtual-patch` option is enabled in a local-in policy, the IPS engine queries the FortiGuard API server using the WAD process to obtain a list of vulnerabilities targeting the FortiGate on a particular version. IPS enables vulnerability rules to scan local-in traffic on the specified interface. All matched local-in traffic is dropped accordingly. This will be applied to any new sessions after virtual patching is enabled. Reset your sessions accordingly if this needs to apply to existing long-lived sessions.

If a tagged session lacks vulnerability signatures for the FortiOS version, then the IPS engine bypasses the session. This optimizes performance by only scanning and dropping sessions that are exploiting a vulnerability. Only SSL VPN and web GUI services are optimized for tagging. Other protocols are scanned, but do not have tag optimization.

**To configure virtual patching:**

```
config firewall local-in-policy
    edit <id>
        set action accept
        set virtual-patch {enable | disable}
    next
end
```

<!-- page 2277 -->
The FortiGate must have a valid FMWR (Firmware) license to install the FMWP database. The FMWP database can be viewed by running the `diagnose autoupdate versions` command.

```
# diagnose autoupdate versions
FMWP Definitions
---------
Version: 23.00084 signed
Contract Expiry Date: Wed Jan
                               1 2031
Last Updated using manual update on Wed Sep
                                             6 15:19:11 2023
Last Update Attempt: Wed Sep
                              6 15:40:08 2023
Result: No Updates
```

Once `virtual-patch` is enabled, the WAD process will periodically query vulnerability items from the FortiGuard API server and forward it to IPS.

For Agentless VPN and ZTNA connections that terminate on the FortiGate from a client that is using a client certificate, enabling `virtual-patch` will cause the connection to fail. Do not enable `virtual-patch` if you are using either of these configurations.

**Sample vulnerability item found on the FortiGuard API server**

```
{"ID":918630,"product":"fortios","vendor":"fortinet","max_version":"7.2.5","min_
version":"7.2.0","severity":"high","vuln_type":"Format String","refs":
["https://www.fortiguard.com/psirt/FG-IR-23-137"],"description":"This indicates detection of a
Zero-Day vulnerability protected by a signature from Fortinet's FortiGuard Labs. This signature
should help mitigate the threat proactively both prior to, and after an official statement is
available from the vendor. Once an official advisory or statement is available from the vendor,
the signature name and its description will be updated to provide more details regarding this
vulnerability. Further details may also be made available in an advisory on FortiGuard Center
(http://www.fortiguard.com).","patch_sig_id":10004065,"patch_sig_ids":[],"detection_sig_
ids":null,"date_added":"2023-08-22T13:09:11","date_updated":"2023-08-22T13:09:11"}
```

FortiGuard can be queried from the FortiOS CLI for a list of vulnerability rules while specifying parameters for the vendor, version, product, and model by running the `diagnose wad dev-vuln query` command. For example, to query Fortinet Inc.'s FortiOS 7.2.5:

```
# diagnose debug enable
# diagnose wad dev-vuln query vendor=fortinet&version=7.2.5&product=fortios
Dev-Vuln Lookup result: success, cache: found, fgd: unknown, item: 0x7fb474e0b4a0
Vulnerability details:
info entry (1):
        'vendor' = fortinet
       'product' = fortios
         'model' = N/A
   'version.min' = 7.2.0
   'version.max' = 7.2.5
      'firmware' = N/A
         'build' = N/A
    'date_added' = 2023-08-22T13:09:11
  'date_updated' = 2023-08-22T13:09:11
        'sig_id' = 10004065
       'vuln_id' = 918630
      'severity' = 3
...
# diagnose debug disable
```

<!-- page 2278 -->
After receiving the vulnerability rules from the WAD process, the IPS engine marks them as virtual patch rules mapped to each CVE vulnerability signature. For example:

FortiOS.NodeJS.Proxy.Authentication.Bypass(CVE-2022-40684)

FortiOS.SSL.VPN.Web.Portal.Password.Improper.Authentication(CVE-2018-13382)

FortiOS.SSL.VPN.Web.Protoal.Pathname.Information.Disclosure(CVE-2018-13379)

**To show the list of available FMWP signatures from the FMWP database:**

```
# get rule fmwp status
rule-name: "FortiOS.Fclicense.Daemon.Format.String."
rule-id: 10004067
rev: 23.082
date: 1697644800
action: block
status: enable
log: disable
log-packet: disable
severity: 3.high
service: TCP, HTTP
location: server
os: Linux
application: Other
rate-count: 0
rate-duration: 0
rate-track: none
rate-mode: continuous
vuln_type: Format String
cve: 202329181
fos_comp: Web-GUI
....
```

The following are the diagnose commands:

```
# diagnose ips vpatch {fmwp-status | fmwp-enable-all
                                                     | fmwp-reset}
```

| `fmwp-status` | Shows the current status of enabled FMWP signatures. |
|---|---|
| `fmwp-enable-all` | Enable all FMWP signatures in FMWP database. |
| `fmwp-reset` | Revert the results of `fmwp-enable-all`. |

<!-- page 2279 -->

### Example

In this example, virtual patching is enabled for the local-in policy and the following scenarios are described:

- FortiGate with an Agentless VPN vulnerability

- FortiGate with a web GUI vulnerability

- FortiGate with both an Agentless VPN and web GUI vulnerability

**To enable virtual patching:**

**1.** Enable virtual patching in the local-in policy:

```
config firewall local-in-policy
    edit 1
        set intf "port2"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set service "ALL"
        set schedule "always"
        set virtual-patch enable
    next
end
```

For enabling virtual patching in a local-in policy in the GUI, see Local-in policy on page 2153.

Because the IPS engine can currently only tag services related to Agentless VPN and web GUI signatures, all other protocols are scanned when `service` is set to `ALL`. However, you can bypass scanning of other protocols, such as SSH and FTP, by setting `service` to only `HTTPS`.

**2.** Observe the outcome of the following scenarios:

- In this example, FortiOS has an Agentless VPN vulnerability. The IPS engine drops Agentless VPN traffic to the local-in interface on the FortiGate and bypasses web GUI traffic. Traffic for other services is scanned and passed to the interface. Following is a log of the Agentless VPN traffic that was dropped because of the vulnerability. Bypassed web GUI traffic did not generate any logs.

```
# diagnose ips vpatch fmwp-
status
Enabled FMWP signatures: 3
  10002887 FortiOS.SSL-VPN.Heap.Buffer.Overflow.
1: date=2023-11-07 time=14:53:44 eventtime=1699325624346021995 tz="+1200"
logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root"
severity="critical" srcip=10.1.100.22 srccountry="Reserved" dstip=10.1.100.1
dstcountry="Reserved" srcintf="port2" srcintfrole="undefined" dstintf="root"
dstintfrole="undefined" sessionid=284 action="dropped" proto=6 service="HTTPS" policyid=1
attack="FortiOS.SSL-VPN.Heap.Buffer.Overflow." srcport=53250 dstport=11443
hostname="myfortigate.example" url="/error" httpmethod="POST" direction="outgoing"
attackid=10002887 ref="http://www.fortinet.com/ids/VID10002887" incidentserialno=99614721
msg="vPatch: FortiOS.SSL-VPN.Heap.Buffer.Overflow." crscore=50 craction=4096
crlevel="critical"
```

<!-- page 2280 -->
- In this example, FortiOS has a web GUI vulnerability. The IPS engine drops web GUI traffic to the local-in interface on the FortiGate and bypasses Agentless VPN traffic. Traffic for other services is scanned and passed to the interface. Following is a log of the web GUI traffic that was dropped because of the vulnerability. Bypassed Agentless VPN traffic did not generate any logs.

```
# diagnose ips vpatch fmwp-status
Enabled FMWP signatures: 2
  10002156 FortiOS.NodeJS.Proxy.Authentication.Bypass.
  10002890 FortiOS.HTTPD.Content-Length.Memory.Corruption.
1: date=2023-11-07 time=14:55:15 eventtime=1699325715311370215 tz="+1200"
logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root"
severity="critical" srcip=10.1.100.22 srccountry="Reserved" dstip=10.1.100.1
dstcountry="Reserved" srcintf="port2" srcintfrole="undefined" dstintf="root"
dstintfrole="undefined" sessionid=304 action="dropped" proto=6 service="HTTPS" policyid=1
attack="FortiOS.NodeJS.Proxy.Authentication.Bypass." srcport=53622 dstport=443
hostname="127.0.0.1:9980" url="/api/v2/cmdb/system/admin" agent="Node.js" httpmethod="GET"
direction="outgoing" attackid=10002156 ref="http://www.fortinet.com/ids/VID10002156"
incidentserialno=99614722 msg="vPatch: FortiOS.NodeJS.Proxy.Authentication.Bypass."
crscore=50 craction=4096 crlevel="critical"
```

- In this example, FortiOS has an Agentless VPN and a web GUI vulnerability. The IPS engine drops both Agentless VPN and web GUI traffic to the local-in interface on the FortiGate. Traffic for other services is scanned and passed to the interface. Following is a log of the Agentless VPN and web GUI traffic that was dropped because of the vulnerability.

```
# diagnose ips vpatch fmwp-
status
Enabled FMWP signatures: 3
  10002156 FortiOS.NodeJS.Proxy.Authentication.Bypass.
  10002887 FortiOS.SSL-VPN.Heap.Buffer.Overflow.
  10002890 FortiOS.HTTPD.Content-Length.Memory.Corruption.
1: date=2023-11-07 time=06:42:44 eventtime=1699296164649894963 tz="+1200"
logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root"
severity="critical" srcip=10.1.100.22 srccountry="Reserved" dstip=10.1.100.1
dstcountry="Reserved" srcintf="port2" srcintfrole="undefined" dstintf="root"
dstintfrole="undefined" sessionid=1094 action="dropped" proto=6 service="HTTPS" policyid=1
attack="FortiOS.SSL-VPN.Heap.Buffer.Overflow." srcport=44164 dstport=10443
hostname="myfortigate.example" url="/error" httpmethod="POST" direction="outgoing"
attackid=10002887 ref="http://www.fortinet.com/ids/VID10002887" incidentserialno=116392250
msg="vPatch: FortiOS.SSL-VPN.Heap.Buffer.Overflow." crscore=50 craction=4096
crlevel="critical"
2: date=2023-11-07 time=06:42:09 eventtime=1699296129458704870 tz="+1200"
logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root"
severity="critical" srcip=10.1.100.22 srccountry="Reserved" dstip=10.1.100.1
dstcountry="Reserved" srcintf="port2" srcintfrole="undefined" dstintf="root"
dstintfrole="undefined" sessionid=1066 action="dropped" proto=6 service="HTTPS" policyid=1
attack="FortiOS.NodeJS.Proxy.Authentication.Bypass." srcport=42352 dstport=443
hostname="127.0.0.1:9980" url="/api/v2/cmdb/system/admin" agent="Node.js" httpmethod="GET"
direction="outgoing" attackid=10002156 ref="http://www.fortinet.com/ids/VID10002156"
incidentserialno=116392236 msg="vPatch: FortiOS.NodeJS.Proxy.Authentication.Bypass."
crscore=50 craction=4096 crlevel="critical"
```

<!-- page 2281 -->
### Air-gapped and closed networks

In air-gapped and closed networks, it is possible to bypass direct queries to the FortiGuard server for vulnerability items by using a FortiManager as an override server. This defers the FortiGuard queries to the FortiManager, and FortiGate only talks to the FortiManager inside the closed network.

For information about how this is configured, see Using FortiManager as an override server for IoT query services on page 4394.

### Configuring PCP port mapping with SNAT and DNAT

FortiOS supports the Port Control Protocol (PCP) by allowing the FortiGate to act as a PCP server, and dynamically manage network addresses and port translations for PCP clients.

IPv6 PCP for DNAT46 is also supported, enabling inbound PCP MAP requests in NAT64 deployments and allowing FortiOS to dynamically manage IPv6-to-IPv4 mappings through PCP, improving compatibility with CLAT-based CPEs.

The PCP server must be enabled with a pool (`config system pcp-server`). In the firewall policy, enable either `pcp-outbound` or `pcp-inbound` mode and assign the pool.

```
config system pcp-server
    set status {enable | disable}
    config pools
        edit <name>
            set client-subnet <ip_address/subnet>
            set client6-prefix <IPv6 client prefixes>
            set ext-intf <string>
            set extip ip>[-<ip>]
            set extport <port>[-<port>]
            set minimal-lifetime <integer>
            set maximal-lifetime <integer>
            set client-mapping-limit <integer>
            set mapping-filter-limit <integer>
            set allow-opcode {map peer announce}
            set third-party {allow | disallow}
            set multicast-announcement {enable | disable}
            set announcement-count <integer>
            set intl-intf <string>
            set recycle-delay <integer>
            set nat46 {enable | disable}
        next
    end
end
```

<!-- page 2282 -->
| **Command** | **Description** |
|---|---|
| `client-subnet <ip_` `address/subnet>` | Enter the IP address with subnet from which PCP requests are accepted. |
| `client6-prefix <IPv6 client` `prefixes>` | Prefixes from which PCP requests are accepted. |
| `ext-intf <string>` | Enter the external interface name. |
| `extip <ip>[-<ip>]` | Enter the IP address or address range on the external interface to map to an address on the internal network. |
| `extport <port>[-<port>]` | Enter the incoming port number or port range to map to a port number on the internal network. |
| `minimal-lifetime <integer>` | Set the minimal lifetime of a PCP mapping, in seconds (60 - 300, default = 120). |
| `maximal-lifetime <integer>` | Set the maximal lifetime of a PCP mapping, in seconds (3600 - 604800, default = 86400). |
| `client-mapping-limit` `<integer>` | Mapping limit per client (0 - 65535, default = 0, 0 = unlimited). |
| `mapping-filter-limit` `<integer>` | Filter limit per mapping (0 - 5, default = 1). |
| `allow-opcode {map peer` `announce}` | Set the allowed PCP OpCode: • `map`: allow MAP OpCode • `peer`: allow PEER OpCode • `announce`: allow ANNOUNCE OpCode |
| `third-party {allow \|` `disallow}` | Allow/disallow the third-party option. |
| `multicast-announcement` `{enable \| disable}` | Enable/disable multicast announcements. |
| `announcement-count <integer>` | Set the number of multicast announcements (3 - 10, default = 3). |
| `intl-intf <string>` | Enter the internal interface name. |
| `recycle-delay <integer>` | Set the minimum delay the PCP server will wait before recycling mappings that have expired, in seconds (0 - 3600, default = 0). |
| `nat46 {enable \| disable}` | Enable/disable NAT46. |

The following topology is used in examples one and two to demonstrate PCP mapping with SNAT and DNAT.

<!-- page 2283 -->

- Example 1: PCP mapping with SNAT on page 2283

- Example 2: PCP mapping with DNAT on page 2285

- Example 3: PCP IPv6-to-IPv4 mapping with NAT64/DNAT46 on page 2287

### Example 1: PCP mapping with SNAT

This example demonstrates how PCP mapping works with SNAT. In the FortiGate PCP server settings, the pcp-pool1 pool is applied in the firewall policy with `pcp-outbound` mode. A PCP request is sent from Client-1 to the FortiGate to create PCP outbound mapping. When traffic is sent from Client-1 to Client-2, SNAT is performed by the PCP outbound mapping.

**To configure the FortiGate as a PCP server:**

**1.** Configure the PCP server settings:

```
config system pcp-server
    set status enable
    config pools
        edit "pcp-pool1"
            set client-subnet "10.1.100.41/32"
            set ext-intf "wan1"
            set extip 172.16.200.231
            set extport 50000-51000
            set intl-intf "wan2"
        next
    end
end
```

**2.** Configure the firewall policy:

```
config firewall policy
    edit 999
        set name "Outbound-pcp-policy999"
        set srcintf "wan2"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set auto-asic-offload disable
        set nat enable
        set pcp-outbound enable
        set pcp-poolname "pcp-pool1"
    next
end
```

<!-- page 2284 -->
**To verify the configuration:**

**1.** Generate a PCP peer request from Client-1 (10.1.100.41) to the FortiGate. **2.** Verify the client's PCP request to the PCP server. In this example, an PCP client was installed on Ubuntu:

```
root@pc41:~# pcp -i 10.1.100.41:41111 -p 172.16.200.55:80 -s 10.1.100.8
```

**3.** On the FortiGate, verify the PCP outbound mappings list:

```
# diagnose firewall pcp-mapping list outbound
PCP outbound mappings (vdom=root):
pool:1 nonce:04307eb4037e0448317dc8b7 protocol:6 duration:8 lifetime:900 expiry:893
intl:10.1.100.41:41111 ext:172.16.200.231:50000 remote:172.16.200.55:80
```

**4.** Send HTTP traffic that passes through the FortiGate and access Client-2 (172.16.200.55:80) from Client-1. **5.** On the FortiGate, verify the session list. The source IP address of Client-1 is translated to 172.16.200.231:50000, which follows the PCP outbound mapping:

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=8 expire=3599 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty f00 pcp_outbound
statistic(bytes/packets/allow_err): org=1812/33/1 reply=124168/92/1 tuples=2
tx speed(Bps/kbps): 204/1 rx speed(Bps/kbps): 13998/111
orgin->sink: org pre->post, reply pre->post dev=8->7/7->8 gwy=172.16.200.55/10.1.100.41
hook=post dir=org act=snat 10.1.100.41:41111->172.16.200.55:80(172.16.200.231:50000)
hook=pre dir=reply act=dnat 172.16.200.55:80->172.16.200.231:50000(10.1.100.41:41111)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=999 pol_uuid_idx=677 auth_info=0 chk_client_info=0 vd=0
serial=0000b4f8 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session 1
```

**6.** Send HTTP traffic that passes through the FortiGate and access another server from Client-1. **7.** On the FortiGate, verify the session list. This time, the source IP address of Client-1 is not translated to 172.16.200.231:50000, since the traffic does not match the existing PCP outbound mapping:

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=6 expire=3596 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty f00
statistic(bytes/packets/allow_err): org=1449/26/1 reply=98808/72/1 tuples=2
tx speed(Bps/kbps): 215/1 rx speed(Bps/kbps): 14703/117
orgin->sink: org pre->post, reply pre->post dev=8->7/7->8 gwy=172.16.200.155/10.1.100.41
hook=post dir=org act=snat 10.1.100.41:41111->172.16.200.155:80(172.16.200.8:41111)
hook=pre dir=reply act=dnat 172.16.200.155:80->172.16.200.8:41111(10.1.100.41:41111)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=999 pol_uuid_idx=677 auth_info=0 chk_client_info=0 vd=0
serial=0000b596 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session 1
```

<!-- page 2285 -->
### Example 2: PCP mapping with DNAT

This example demonstrates how PCP mapping works with DNAT. In the FortiGate PCP server settings, the pcp-pool1 pool is applied in the firewall policy with `pcp-inbound` mode. A PCP request is sent from Client-1 to the FortiGate to create PCP inbound mapping. When traffic is sent from Client-2 to access the external IP of Client-1 (172.16.200.231:50000), traffic passes by due to the PCP inbound mapping.

**To configure the FortiGate as a PCP server:**

**1.** Configure the PCP server settings:

```
config system pcp-server
    set status enable
    config pools
        edit "pcp-pool1"
            set client-subnet "10.1.100.41/32"
            set ext-intf "wan1"
            set extip 172.16.200.231
            set extport 50000-51000
            set intl-intf "wan2"
        next
    end
end
```

**2.** Configure the firewall policy:

```
config firewall policy
    edit 998
        set name "Inbound-pcp-policy998"
        set srcintf "wan1"
        set dstintf "wan2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set auto-asic-offload disable
        set nat enable
        set pcp-inbound enable
        set pcp-poolname "pcp-pool1"
    next
end
```

<!-- page 2286 -->
**To verify the configuration:**

**1.** Generate a PCP peer request from Client-1 (10.1.100.41) to the FortiGate. **2.** Verify the client's PCP request to the PCP server. In this example, an PCP client was installed on Ubuntu:

```
root@pc41:~# pcp -i 10.1.100.41:80 -s 10.1.100.8
```

**3.** On the FortiGate, verify the PCP inbound mappings list:

```
# diagnose firewall pcp-mapping list inbound
PCP inbound mappings (vdom=root):
pool:1 nonce:35e2ff035b959f7a4e669791 protocol:6 duration:3 lifetime:900 expiry:900
intl:10.1.100.41:80 ext:172.16.200.231:50000
```

**4.** From Client-2 (172.16.200.55:80), send traffic that passes through the FortiGate and access the external IP of Client-1 (172.16.200.231:50000). **5.** On the FortiGate, run a sniffer trace. The traffic is allowed through policy 998, and the destination IP:port is translated from 172.16.200.231:50000 to 10.1.100.41:80, which follows the PCP inbound mapping:

```
# diagnose sniffer packet any 'tcp and port 50000 or port 80' 4
interfaces=[any]
filters=[tcp and port 50000 or port 80]
2.959915 wan1 in 172.16.200.55.43284 -> 172.16.200.231.50000: syn 3480016601
2.960051 wan2 out 10.1.100.8.43284 -> 10.1.100.41.80: syn 3480016601
2.960390 wan2 in 10.1.100.41.80 -> 10.1.100.8.43284: syn 2813145613 ack 3480016602
2.960447 wan1 out 172.16.200.231.50000 -> 172.16.200.55.43284: syn 2813145613 ack 3480016602
2.960644 wan1 in 172.16.200.55.43284 -> 172.16.200.231.50000: ack 2813145614
2.960664 wan2 out 10.1.100.8.43284 -> 10.1.100.41.80: ack 2813145614
2.961194 wan1 in 172.16.200.55.43284 -> 172.16.200.231.50000: psh 3480016602 ack 2813145614
2.961209 wan2 out 10.1.100.8.43284 -> 10.1.100.41.80: psh 3480016602 ack 2813145614
2.961516 wan2 in 10.1.100.41.80 -> 10.1.100.8.43284: ack 3480016686
2.961533 wan1 out 172.16.200.231.50000 -> 172.16.200.55.43284: ack 3480016686
2.993623 wan2 in 10.1.100.41.80 -> 10.1.100.8.43284: psh 2813145614 ack 3480016686
2.993637 wan1 out 172.16.200.231.50000 -> 172.16.200.55.43284: psh 2813145614 ack 3480016686
2.993947 wan1 in 172.16.200.55.43284 -> 172.16.200.231.50000: ack 2813145875
2.993962 wan2 out 10.1.100.8.43284 -> 10.1.100.41.80: ack 2813145875
2.995677 wan1 in 172.16.200.55.43284 -> 172.16.200.231.50000: fin 3480016686 ack 2813145875
2.995691 wan2 out 10.1.100.8.43284 -> 10.1.100.41.80: fin 3480016686 ack 2813145875
2.996059 wan2 in 10.1.100.41.80 -> 10.1.100.8.43284: fin 2813145875 ack 3480016687
2.996075 wan1 out 172.16.200.231.50000 -> 172.16.200.55.43284: fin 2813145875 ack 3480016687
2.996230 wan1 in 172.16.200.55.43284 -> 172.16.200.231.50000: ack 2813145876
2.996245 wan2 out 10.1.100.8.43284 -> 10.1.100.41.80: ack 2813145876
```

<!-- page 2287 -->
Only traffic matching the PCP inbound mapping will be forwarded by policy 998. Any other traffic is dropped.

### Example 3: PCP IPv6-to-IPv4 mapping with NAT64/DNAT46

This example demonstrates how PCP IPv6-to-IPv4 mappings work with NAT64/DNAT46.

Client-1 has an IPv6 IP address, and Client-2 has an IPv4 address. On the FortiGate, a PCP server is configured with a PCP pool that has NAT46 enabled. The PCP pool is applied to a NAT46 firewall policy with pcp-inbound enabled and the pool specified. Client-1 sends an IPv6 PCP request to FortiGate to request a PCP inbound mapping. FortiGate uses the inbound PCP mapping to DNAT translate the IPv4 IP address from Client-2 to the IPv6 IP address for Client-1.

**To configure the FortiGate as a PCP server:**

**1.** Configure the PCP server settings: The pool is named `35366_pool46_inbound`. NAT46 is enabled and an IPv6 prefix is defined. One IP/host subnet is used for both client and external IP.

```
config system pcp-server
   set status enable
   config pool
        edit "35366_pool46_
inbound"
            set client-subnet "10.1.100.41/32"
            set client6-prefix "2000:10:1:100::41/128"
            set ext-intf "port1"
            set extip 172.16.200.121
            set extport 50000-51000
            set intl-intf "port9"
            set nat46 enable
        next
   end
end
```

**2.** Configure the firewall policy: In the firewall policy, `nat46` is enabled, `pcp-inbound` is enabled, and the PCP pool name (`35366_pool46_` `inbound`) is specified. The external interface (`ext-intf`) is port1, and the internal interface (`intl-intf`) is port9.

<!-- page 2288 -->

```
config firewall policy
    edit 46
        set name "pcp-46-inbound"
        set uuid de6c3632-95a6-51f0-0124-aa2705db9569
        set srcintf
"port1"
        set dstintf "port9"
        set action accept
        set nat46 enable
        set custom-tags "test_tag_pcp_test"
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set auto-asic-offload disable
        set pcp-inbound enable
        set pcp-poolname "35366_pool46_inbound"
        set ippool enable
        set poolname6 "pcp_ippool6_1"
    next
end
```

**To verify the configuration:**

**1.** Generate a PCP map request from Client-1 (IPv6 2000:10:1:100::41) to the FortiGate:

```
root@pc41:~# pcp -i [2000:10:1:100::41]:80 -s [2000:10:1:100::5]
```

**2.** On the FortiGate, verify the PCP inbound mappings list:

```
# diagnose firewall pcp-mapping list inbound
PCP inbound mappings (vdom=root):
pool:2 nonce:19c410963f68158746b735ba protocol:6 duration:809 lifetime:900 expiry:90
intl:2000:10:1:100::41:80 ext:172.16.200.121:50000
```

**3.** From Client-2 (IPv4 172.16.200.155), send traffic to pass through FortiGate and access the external interface (`extip`) of Client-1 (IPv4 172.16.200.121:50000). The traffic passes by the policy (policy id `46`), and the destination IP:port is DNAT translated from `172.16.200.231:50000` to `2000:10:1:100::41:80`, which follows the inbound pcp-mapping. Policy 46 only forwards traffic that matches the inbound PCP mapping (`pcp-mapping`). Other traffic is dropped.

```
# diagnose sniffer packet any 'tcp and port 80 or port 50000' 4
interfaces=[any]
filters=[tcp and port 80 or port 50000]
4.645467 port1 in 172.16.200.155.56926 -> 172.16.200.121.50000: syn 3388939279
4.645517 naf.root out 172.16.200.155.56926 -> 172.16.200.121.50000: syn 3388939279
4.645521 naf.root in 2000:10:1:100::121.56926 -> 2000:10:1:100::41.80: syn 3388939279
4.645557 port9 out 2000:10:1:100::121.56926 -> 2000:10:1:100::41.80: syn 3388939279
4.645866 port9 in 2000:10:1:100::41.80 -> 2000:10:1:100::121.56926: syn 3670124269 ack
3388939280  [flowlabel 0x60fc6]
4.645882 naf.root out 2000:10:1:100::41.80 -> 2000:10:1:100::121.56926: syn 3670124269 ack
3388939280  [flowlabel 0x60fc6]
4.645884 naf.root in 172.16.200.121.50000 -> 172.16.200.155.56926: syn 3670124269 ack
3388939280
4.645906 port1 out 172.16.200.121.50000 -> 172.16.200.155.56926: syn 3670124269 ack 3388939280
4.646006 port1 in 172.16.200.155.56926 -> 172.16.200.121.50000: ack 3670124270
4.646013 naf.root out 172.16.200.155.56926 -> 172.16.200.121.50000: ack 3670124270
4.646014 naf.root in 2000:10:1:100::121.56926 -> 2000:10:1:100::41.80: ack 3670124270
4.646020 port9 out 2000:10:1:100::121.56926 -> 2000:10:1:100::41.80: ack 3670124270
4.646138 port1 in 172.16.200.155.56926 -> 172.16.200.121.50000: psh 3388939280 ack 3670124270
4.646141 naf.root out 172.16.200.155.56926 -> 172.16.200.121.50000: psh 3388939280 ack
3670124270
4.646142 naf.root in 2000:10:1:100::121.56926 -> 2000:10:1:100::41.80: psh 3388939280 ack
3670124270
4.646144 port9 out 2000:10:1:100::121.56926 -> 2000:10:1:100::41.80: psh 3388939280 ack
3670124270
4.646227 port9 in 2000:10:1:100::41.80 -> 2000:10:1:100::121.56926: ack 3388939364  [flowlabel
0x60fc6]
4.646232 naf.root out 2000:10:1:100::41.80 -> 2000:10:1:100::121.56926: ack 3388939364
[flowlabel 0x60fc6]
4.646233 naf.root in 172.16.200.121.50000 -> 172.16.200.155.56926: ack 3388939364
4.646236 port1 out 172.16.200.121.50000 -> 172.16.200.155.56926: ack 3388939364
4.646587 port9 in 2000:10:1:100::41.80 -> 2000:10:1:100::121.56926: psh 3670124270 ack
3388939364  [flowlabel 0x60fc6]
4.646590 naf.root out 2000:10:1:100::41.80 -> 2000:10:1:100::121.56926: psh 3670124270 ack
3388939364  [flowlabel 0x60fc6]
4.646591 naf.root in 172.16.200.121.50000 -> 172.16.200.155.56926: psh 3670124270 ack
3388939364
4.646593 port1 out 172.16.200.121.50000 -> 172.16.200.155.56926: psh 3670124270 ack 3388939364
4.646668 port1 in 172.16.200.155.56926 -> 172.16.200.121.50000: ack 3670124531
4.646671 naf.root out 172.16.200.155.56926 -> 172.16.200.121.50000: ack 3670124531
4.646672 naf.root in 2000:10:1:100::121.56926 -> 2000:10:1:100::41.80: ack 3670124531
4.646675 port9 out 2000:10:1:100::121.56926 -> 2000:10:1:100::41.80: ack 3670124531
4.648833 port1 in 172.16.200.155.56926 -> 172.16.200.121.50000: fin 3388939364 ack 3670124531
4.648836 naf.root out 172.16.200.155.56926 -> 172.16.200.121.50000: fin 3388939364 ack
3670124531
4.648837 naf.root in 2000:10:1:100::121.56926 -> 2000:10:1:100::41.80: fin 3388939364 ack
3670124531
4.648839 port9 out 2000:10:1:100::121.56926 -> 2000:10:1:100::41.80: fin 3388939364 ack
3670124531
4.649053 port9 in 2000:10:1:100::41.80 -> 2000:10:1:100::121.56926: fin 3670124531 ack
3388939365  [flowlabel 0x60fc6]
4.649057 naf.root out 2000:10:1:100::41.80 -> 2000:10:1:100::121.56926: fin 3670124531 ack
3388939365  [flowlabel 0x60fc6]
4.649058 naf.root in 172.16.200.121.50000 -> 172.16.200.155.56926: fin 3670124531 ack
3388939365
4.649061 port1 out 172.16.200.121.50000 -> 172.16.200.155.56926: fin 3670124531 ack 3388939365
4.649138 port1 in 172.16.200.155.56926 -> 172.16.200.121.50000: ack 3670124532
4.649142 naf.root out 172.16.200.155.56926 -> 172.16.200.121.50000: ack 3670124532
4.649143 naf.root in 2000:10:1:100::121.56926 -> 2000:10:1:100::41.80: ack 3670124532
4.649146 port9 out 2000:10:1:100::121.56926 -> 2000:10:1:100::41.80: ack 3670124532
^C
40 packets received by filter
0 packets dropped by kernel
```

<!-- page 2290 -->
### Refreshing active sessions for specific protocols and port ranges per VDOM in a specified direction

Active sessions can be refreshed for specific protocols and port ranges per VDOM in a specified direction. This option can help prevent potential denial of service (DoS) attacks by controlling the direction of traffic that refreshes existing sessions.

```
config system session-ttl
    config port
        edit <id>
            set protocol <integer>
            set timeout <timeout_value>
            set refresh-direction {both | outgoing | incoming}
        next
    end
end
```

Setting the `refresh-direction` to `outgoing` will use the original direction, while `incoming` will use the reply direction. To refresh in both directions, select `both`.

### Example

In this example, active sessions for UDP port 5001 will be refreshed in the incoming direction.

**To refresh active sessions for UDP port 5001 in the incoming direction:**

**1.** Configure the global session TTL timer:

```
config system session-ttl
    set default 3600
    config port
        edit 5001
            set protocol 17
            set timeout 5001
            set refresh-direction incoming
            set start-port 5001
            set end-port 5001
        next
    end
end
```

<!-- page 2291 -->
**2.** Send UDP 5001 traffic from the client to the server. **3.** Verify the session table:

```
# diagnose sys session list
session info: proto=17 proto_state=00 duration=77 expire=4923 timeout=5001 refresh_dir=reply
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=log may_dirty f00
statistic(bytes/packets/allow_err): org=58/2/1 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=18->17/17->18 gwy=172.16.200.55/0.0.0.0
hook=post dir=org act=snat 10.1.100.41:2041->172.16.200.55:5001(172.16.200.10:62458)
hook=pre dir=reply act=dnat 172.16.200.55:5001->172.16.200.10:62458(10.1.100.41:2041)
src_mac=00:0c:29:b6:e8:be
                           dst_mac=00:0c:29:92:89:96
misc=0 policy_id=99 pol_uuid_idx=1501 auth_info=0 chk_client_info=0 vd=0
serial=00005071 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session: 1
```

The timeout and refresh for the reply direction are attached to the session. **4.** Send UDP 5001 traffic again from the client to the server. **5.** Verify the diagnostics. **a.** Run the sniffer trace:

```
# diagnose sniffer packet any 'udp and port 5001' 4
interfaces=[any]
filters=[udp and port 5001]
3.387747 wan2 in 10.1.100.41.2041 -> 172.16.200.55.5001: udp 1
3.387757 wan1 out 172.16.200.10.62458 -> 172.16.200.55.5001: udp 1
^C
2 packets received by filter
0 packets dropped by kernel
```

**b.** Verify the session table:

```
# diagnose sys session list
session info: proto=17 proto_state=00 duration=119 expire=4881 timeout=5001 refresh_
dir=reply flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=log may_dirty f00
statistic(bytes/packets/allow_err): org=116/4/1 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 1/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=18->17/17->18 gwy=172.16.200.55/0.0.0.0
hook=post dir=org act=snat 10.1.100.41:2041->172.16.200.55:5001(172.16.200.10:62458)
hook=pre dir=reply act=dnat 172.16.200.55:5001->172.16.200.10:62458(10.1.100.41:2041)
src_mac=00:0c:29:b6:e8:be
                           dst_mac=00:0c:29:92:89:96
misc=0 policy_id=99 pol_uuid_idx=1501 auth_info=0 chk_client_info=0 vd=0
serial=00005071 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session: 1
```

<!-- page 2292 -->
As the traffic flows from the client to the server (outgoing), the expiration timer continues to count down and is not refreshed. **6.** Send reverse UDP 5001 traffic from the server to the client. **7.** Verify the diagnostics again. **a.** Run the sniffer trace:

```
# diagnose sniffer packet any 'udp and port 62458 or port 2041' 4
interfaces=[any]
filters=[udp and port 62458 or port 2041]
3.237328 wan1 in 172.16.200.55.5001 -> 172.16.200.10.62458: udp 1
3.237339 wan2 out 172.16.200.55.5001 -> 10.1.100.41.2041: udp 1
^C
2 packets received by filter
0 packets dropped by kernel
```

**b.** Verify the session table:

```
# diagnose sys session list
session info: proto=17 proto_state=01 duration=1710 expire=4995 timeout=5001 refresh_
dir=reply flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=log may_dirty f00
statistic(bytes/packets/allow_err): org=116/4/1 reply=116/4/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=18->17/17->18
gwy=172.16.200.55/10.1.100.41
hook=post dir=org act=snat 10.1.100.41:2041->172.16.200.55:5001(172.16.200.10:62458)
hook=pre dir=reply act=dnat 172.16.200.55:5001->172.16.200.10:62458(10.1.100.41:2041)
src_mac=00:0c:29:b6:e8:be
                           dst_mac=00:0c:29:92:89:96
misc=0 policy_id=99 pol_uuid_idx=1501 auth_info=0 chk_client_info=0 vd=0
serial=00005071 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session: 1
```

<!-- page 2293 -->
As the traffic flows from the server to the client (incoming), the expiration timer is refreshed.

### Per-policy disclaimer messages

FortiOS supports a customizable captive portal to direct users to install or enable required software.

Per-policy custom disclaimers in each VDOM are supported. For example, you may want to configure three firewall policies, each of which matches traffic from endpoints with different FortiClient statuses:

| **Endpoint status** | **FortiOS behavior** |
|---|---|
| Endpoint does not have FortiClient installed. | Traffic matches a firewall policy that displays an in-browser warning to install FortiClient from the provided link. |
| Endpoint has FortiClient installed, registered to EMS, and connected to the FortiGate. | Traffic matches a dynamic firewall policy which allows the endpoint to reach its destination via this policy. |
| Endpoint is deregistered from EMS and disconnected from the FortiGate. | Traffic matches another dynamic firewall policy that displays warning to register FortiClient to EMS. |

The replacement message groups and policy disclaimer settings must be enabled.

**To enable per-policy disclaimer messages in the GUI:**

**1.** Go to *System > Feature Visibility*. **2.** Search for and enable *Replacement Message Groups*. **3.** Click *Apply*.

**To enable per-policy disclaimer messages in the CLI:**

```
config system global
    set gui-replacement-message-groups enable
end
config system settings
    set gui-policy-disclaimer enable
end
```

**To configure per-policy disclaimers in the GUI:**

**1.** Ensure the per-policy disclaimer messages option is enabled. **2.** Go to *Policy & Objects > Firewall Policy*. **3.** Edit the policy that applies when an endpoint does not have FortiClient installed. **4.** Under *Disclaimer Options*, enable *Display Disclaimer* and *Customize Messages*. **5.** Add a replacement message group:

<!-- page 2294 -->

**a.** Select an existing replacement message group from the dropdown and click *Edit Disclaimer Message*. **b.** Click *Create*, enter a name, and click *OK*. Select the replacement message group and click *Edit* *Disclaimer Message*.

**6.** Edit the message to warn users to install FortiClient, and provide the FortiClient download link. **7.** Click *Save*. **8.** Repeat the above steps for each policy that requires a custom disclaimer message.

**To configure per-policy disclaimers in the CLI:**

```
config firewall policy
    edit 1
        set name "111"
        set srcintf "port12"
        set dstintf "port11"
        set srcaddr "all"
        set dstaddr "pc155_address"
        set action accept
        set schedule "always"
        set service "ALL"
        set wsso disable
        set groups "ems_03_group"
        set disclaimer enable
        set replacemsg-override-group "test"
        set nat enable
    next
    edit 4
        set name "44"
        set srcintf "port12"
        set dstintf "port11"
        set srcaddr "all"
        set dstaddr "pc5-address"
        set action accept
        set schedule "always"
        set service "ALL"
        set wsso disable
        set groups "ems_03_group"
        set disclaimer enable
        set replacemsg-override-group "test2"
        set nat enable
    next
    edit 6
        set name "66"
        set srcintf "port12"
        set dstintf "port11"
        set srcaddr "all"
        set dstaddr "all"
        set status disable
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set fsso disable
        set block-notification enable
        set replacemsg-override-group "endpoint-override"
    next
end
```

<!-- page 2295 -->
### Full cone NAT for fixed port range IP pools

Full cone Network Address Translation (NAT) support is added for Fixed Port Range (FPR) IP pools. It allows all external hosts to send packets to internal hosts through a mapped external IP address and port, enhancing connectivity and communication efficiency. Full cone NAT is also known as Endpoint Independent Filtering (EIF).

To enable full cone NAT, enable the `permit-any-host` command when configuring the FPR IP pool.

```
config firewall ippool
    edit <name>
        set type fixed-port-range
        set permit-any-host {enable | disable}
    next
end
```

Only UDP is supported for full cone NAT. To support HA session synchronization for full cone NAT, see FGCP and FGSP synchronizes full-cone expectation sessions when session-pickup-expectation enabled on page 4643.

<!-- page 2296 -->

In this example, a NAT44 FPR IP pool with `permit-any-host` enabled is created and applied to a policy. The packet is sent from Client1 to Server1 that hits the policy. The session list is checked for the NAT IP address and port, 172.16.201.3 and 1033. The expectation session list is checked to see that the session will be used to allow access to the NAT IP address and port from any other external host, such as Server2. The packet sent from Server2 to the NAT IP address and port is forwarded to Client1.

**To configure and check the full cone IP pool:**

**1.** Create an IP pool with full cone NAT:

```
config firewall ippool
    edit "test-new-fpr-ippool-1"
        set type fixed-port-range
        set startip 172.16.201.3
        set endip 172.16.201.4
        set startport 1024
        set endport 1087
        set source-startip 10.1.100.41
        set source-endip 10.1.100.42
        set port-per-user 64
        set permit-any-host enable
        set comments "test"
    next
end
```

**2.** Use the IP pool with full cone NAT in a policy:

```
config firewall policy
    edit 7
        set name "policy-fpr-ippool"
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set auto-asic-offload disable
        set nat enable
        set ippool enable
        set poolname "test-new-fpr-ippool-1"
    next
end
```

<!-- page 2297 -->
**3.** Check the session list:

```
# diagnose sys session list
session info: proto=17 proto_state=00 duration=65 expire=175 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=5
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=log may_dirty f00
statistic(bytes/packets/allow_err): org=58/2/1 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=8->7/7->8 gwy=0.0.0.0/0.0.0.0
hook=post dir=org act=snat 10.1.100.41:20041->172.16.200.155:2156(172.16.201.3:1033)
hook=pre dir=reply act=dnat 172.16.200.155:2156->172.16.201.3:1033(10.1.100.41:20041)
misc=0 policy_id=7 pol_uuid_idx=8173 auth_info=0 chk_client_info=0 vd=0
serial=0001fb57 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
total session: 1
```

**4.** Check the expectation session list:

```
# diagnose sys session list expectation
session info: proto=17 proto_state=00 duration=74 expire=-44 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=2
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=255/255
state=new log f31
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=8->7/7->8 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=dnat 10.1.100.41:0->172.16.201.3:1033(10.1.100.41:0)
hook=pre dir=org act=noop 0.0.0.0:0->0.0.0.0:0(0.0.0.0:0)
misc=0 policy_id=7 pol_uuid_idx=8173 auth_info=0 chk_client_info=0 vd=0
serial=0001fb57 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 new disabled-by-policy
session info: proto=17 proto_state=00 duration=74 expire=-44 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=2
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=1 tunnel=/ vlan_cos=255/255
state=new log f31
statistic(bytes/packets/allow_err): org=0/0/0 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=0->8/8->0 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=dnat 0.0.0.0:0->172.16.201.3:1033(10.1.100.41:20041)
hook=pre dir=org act=noop 0.0.0.0:0->0.0.0.0:0(0.0.0.0:0)
misc=0 policy_id=7 pol_uuid_idx=8173 auth_info=0 chk_client_info=0 vd=0
serial=0001fb57 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 new disabled-by-policy
```

<!-- page 2298 -->
**5.** Check that the packet sent from Server2 to the NAT IP address and port number is forwarded to Client1:

```
# diagnose sniffer packet any 'udp and port 1033 or 20041' 4
interfaces=[any]
filters=[udp and port 1033 or 20041]
12.001145 port1 in 172.16.200.55.4155 -> 172.16.201.3.1033: udp 4
12.001180 port2 out 172.16.200.55.4155 -> 10.1.100.41.20041: udp 4
2 packets received by filter
0 packets dropped by kernel
# diagnose sys session list
session info: proto=17 proto_state=00 duration=234 expire=1734 timeout=0 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=1 tunnel=/ vlan_cos=255/255
state=log intree
statistic(bytes/packets/allow_err): org=32/1/0 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=7->8/8->7 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=dnat 172.16.200.55:4155->172.16.201.3:1033(10.1.100.41:20041)
hook=post dir=reply act=snat 10.1.100.41:20041->172.16.200.55:4155(172.16.201.3:1033)
misc=0 policy_id=7 pol_uuid_idx=8173 auth_info=0 chk_client_info=0 vd=0
serial=0001fb57 tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x000001 no_offload
no_ofld_reason:
                 disabled-by-policy
```

### TCP sessions without SYN

The `tcp-session-without-syn` setting controls how a FortiGate handles TCP packets that arrive without a prior SYN-based handshake. This is relevant in asymmetric routing scenarios where a FortiGate sees only part of a TCP flow, for example, mid-session packets arriving without the FortiGate ever having seen the initiating SYN, or in environments where TCP sessions are established outside the FortiGate's visibility.

By default, a FortiGate enforces stateful TCP inspection and drops any TCP packet that does not match an existing session table entry. The setting operates at two levels: globally in `config system settings` and per-policy in `config firewall policy`. Both levels must be configured to allow non-SYN packets to create sessions.

<!-- page 2299 -->

### How it works

When a TCP packet arrives, the FortiGate checks its session table. If a matching session exists, the packet is forwarded. If no session exists:

- **Default (**`disable` **globally or no per-policy override)**: All non-SYN packets are dropped. Only a SYN packet can create a new session.

- **Global** `enable` **+ per-policy** `data-only` **or** `all`: The FortiGate creates a session for any TCP packet regardless of flags and forwards it.

### CLI syntax

**Global setting** (`config system settings`):

```
config system settings
    set tcp-session-without-syn {enable | disable}
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `tcp-session-without-syn` | Prerequisite switch that must be enabled before the per-policy option takes effect. When disabled, all non- SYN packets are dropped regardless of the per-policy setting. | `enable` / `disable` (default: `disable`) |

**Per-policy setting** (`config firewall policy`):

```
config firewall policy
    edit <policy-id>
        set tcp-session-without-syn {none | data-only | all}
    next
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `none` | Per-policy override is disabled. Only SYN packets can create sessions. All other non-SYN TCP packets are dropped. | — |
| `data-only` | Allows non-SYN packets to create sessions and be forwarded. Requires global `enable`. | — |
| `all` | Same forwarding behavior as `data-` `only`. Requires global `enable`. | — |

The global `tcp-session-without-syn` must be set to `enable` before `data-only` or `all` in the firewall policy have any effect.

<!-- page 2300 -->

### Scope and limitations

- Both the global setting and the per-policy setting must be configured. Enabling the global setting alone does not permit non-SYN packets to create sessions—the matching firewall policy must also have `data-only` or `all` explicitly set.

- The `data-only` and `all` per-policy options produce identical forwarding behavior. Consult Fortinet documentation or Fortinet Technical Support for any logging or session-handling distinctions between the two values.

- Enabling `tcp-session-without-syn` reduces the strictness of stateful TCP inspection. Use with care in security-sensitive environments.

### Examples

All examples use the following topology:

**Example 1: Default behavior, all non-SYN TCP packets are dropped**

With the default configuration, the FortiGate drops all TCP packets that do not match an existing session entry. Only a SYN packet can initiate a new session.

### Prerequisites

- `tcp-session-without-syn` is disabled (default).

- A firewall policy permits traffic between the source and destination.

- No existing session for the source IP in the session table.

### Configuration

```
config system settings
    set tcp-session-without-syn disable
end
```

### Results / Output

Any non-SYN packet without a prior session entry is dropped:

```
func=ip_session_core_in line=6580 msg="no session matched"
```

A SYN packet creates a session normally:

<!-- page 2301 -->

```
func=init_ip_session_common line=6073 msg="allocate a new session-0000f362"
func=fw_forward_handler line=995 msg="Allowed by Policy-1:"
```

**Example 2: Global enable only, all non-SYN packets still dropped**

Enabling `tcp-session-without-syn` globally without a matching per-policy setting is not sufficient to allow non-SYN traffic. All non-SYN packets are still dropped.

### Prerequisites

- `tcp-session-without-syn enable` set in `config system settings`.

- Firewall policy does **not** include `set tcp-session-without-syn data-only` or `all`.

- No existing session for the source IP.

### Configuration

```
config system settings
    set tcp-session-without-syn enable
end
config firewall policy
    edit 1
        set srcintf "port6" "port7"
        set dstintf "port8" "port9"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
end
```

### Results / Output

All non-SYN packets are dropped regardless of TCP flags:

```
func=fw_forward_handler line=869 msg="Denied by TCP SYN check, drop"
```

**Example 3: Global enable and per-policy set to data-only, all non-SYN packets allowed**

When `tcp-session-without-syn enable` is set globally and the firewall policy is configured with `set tcp-session-without-syn data-only`, the FortiGate creates sessions and forwards any TCP packet regardless of flags.

<!-- page 2302 -->

### Prerequisites

- `tcp-session-without-syn enable` set in `config system settings`.

- Firewall policy includes `set tcp-session-without-syn data-only`.

- No existing session for the source IP.

### Configuration

```
config system settings
    set tcp-session-without-syn enable
end
config firewall policy
    edit 1
        set srcintf "port6" "port7"
        set dstintf "port8" "port9"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set tcp-session-without-syn data-only
    next
end
```

### Results / Output

All non-SYN packets are forwarded. Example for an ACK-only (A) packet:

```
func=init_ip_session_common line=6073 msg="allocate a new session-00010300"
func=fw_forward_handler line=995 msg="Allowed by Policy-1:"
5.331383 port6 in
                   172.16.1.11.20
                                   -> 172.20.21.11.22: ack 0
5.346050 port9 out 172.16.1.11.20
                                   -> 10.1.1.11.22:
                                                      ack 0
```

Example for a PSH-ACK (PA) packet:

```
4.763820 port6 in
                   172.16.1.11.20
                                   -> 172.20.21.11.22: psh ack 0
4.771775 port9 out 172.16.1.11.20
                                   -> 10.1.1.11.22:
                                                      psh ack 0
```

**Example 4: Global enable and per-policy set to all**

The `all` per-policy option produces the same forwarding behavior as `data-only`: all TCP packets are accepted and forwarded regardless of flags.

<!-- page 2303 -->

### Configuration

```
config system settings
    set tcp-session-without-syn enable
end
config firewall policy
    edit 1
        ...
        set tcp-session-without-syn all
    next
end
```

### Results / Output

All non-SYN packets are forwarded:

```
func=fw_forward_handler line=995 msg="Allowed by Policy-1:"
```

### Behavior summary

| **Global setting** | **Per-policy setting** | **Non-SYN packets** | **SYN packets** |
|---|---|---|---|
| `disable` | N/A | Dropped: `no session` `matched` | Allowed |
| `enable` | `none` (not set) | Dropped: `Denied by TCP` `SYN check, drop` | Allowed |
| `enable` | `data-only` | Allowed (session created) | Allowed |
| `enable` | `all` | Allowed (session created) | Allowed |

### Troubleshooting and debugging

Use the following commands to enable packet flow debugging and session inspection:

```
diagnose debug console timestamp enable
diagnose debug flow show function-name enable
diagnose debug flow filter saddr <source-IP>
diagnose debug flow trace start 100
diagnose debug enable
diagnose sniffer packet any 'host <source-IP>' 4
```

Verify the session table for a specific host:

<!-- page 2304 -->

```
diagnose sys session list | grep "<source-IP>"
diagnose sys session list | grep -c "<source-IP>"
```

**Common debug messages and their meaning:**

| **Message** | **Meaning** |
|---|---|
| `no session matched` | No existing session; global `tcp-session-without-syn` is disabled. Packet dropped. |
| `Denied by TCP SYN check,` `drop` | Global `enable` is set but the per-policy setting is not configured. Packet dropped. |
| `allocate a new session-` `<id>` | The FortiGate created a new session entry for the non-SYN packet. |
| `Allowed by Policy-<id>:` | The packet matched a firewall policy and was forwarded. |

### Virtual server load balance upstream SSL/TLS

FortiOS supports SSL/TLS connectivity for upstream HTTPS virtual load-balancing servers. When enabled, FortiGate converts an incoming HTTP connection to HTTPS between itself and the real server. This can apply to cases where resource-constrained devices within an internal, trusted network connect through a VIP to upstream real servers that are in untrusted networks, thereby securing the connection in the untrusted network.

The `config firewall vip` command includes a new option when `server-type` is set to `http`:

```
config firewall vip
    edit <id>
        set type server-load-balance
        set server-type http
        ...
        set ssl-upstream {enable | disable}
        set ssl-http-strip-secure-cookies {enable | disable}
        set ssl-http-location-conversion {enable | disable}
        set ssl-server-client-certificate <string>
        ...
    next
end
```

| **Option** | **Description** |
|---|---|
| `ssl-upstream {enable \|` `disable}` | Enable/disable SSL encryption between the FortiGate and the upstream server (default = disable). Available when `server-type` is set to `http`. |
| `ssl-http-strip-secure-` `cookies {enable \| disable}` | Enable/disable removal of HTTPS-only directives in the reply's Set-Cookie HTTP header fields (default = disable). |
| `ssl-http-location-` `conversion {enable \|` `disable}` | Enable to convert HTTP/HTTPS in the reply's Location HTTP header field (default = disable). |
| **Option** | **Description** |
| `ssl-server-client-` `certificate` | Name of the client certificate presented to realserver during SSL/TLS handshake if requested. |

<!-- page 2305 -->

When the `server-type` is `http` and `ssl-upstream` is set to `enable`:

- The following parameters are supported: `ssl-dh-bits`, `ssl-send-empty-frags`, `h2-support`, `h3-support`, `ssl-server-session-state-type`, `ssl-server-algorithm`, `ssl-server-min-version`, `ssl-server-max-version`, `ssl-server-renegotiation`, and `verify-cert`.

- The `client` option in `ssl-server-algorithm`/`min-version`/`max-version` is hidden.

- The `ssl-certificate` and `ssl-accept-ffdhe-groups` are hidden.

- If an existing `client` option is enabled, it is set to the default value following the same logic as `ssl-algorithm`/`min-version`/`max-version`, with an info message printed.

- If a conflict occurs between `min-version` and `max-version`, an error message is printed.

- FortiGate removes HTTPS-only response headers, such as HSTS and HPKP, by default

A new option, `ssl-http-strip-secure-cookies`, allows HTTPS-only attributes (including `Secure`, `Partitioned`, and `SameSite=None`) to be stripped from `Set-Cookie` headers before forwarding responses to HTTP clients.

The `ssl-http-location-conversion` option is now supported and visible when SSL upstream is enabled. When enabled, HTTPS URLs in the `Location` response header are rewritten to HTTP.

### Example

In this example, a resource-constrained client inside a trusted network is trying to reach a real server over a virtual server load-balancing VIP. This connection is established over HTTP between the client and the FortiGate, but the upstream connection to the real server is converted to HTTPS.

<!-- page 2306 -->

**To enable VIP server with ssl-upstream:**

**1.** Create a VIP with `server-type` set to `http`:

```
config firewall vip
    edit test_vip4
        set type server-load-balance
        set server-type http
        set extip 10.2.2.199
        set extintf port3
        set extport 80
        config realservers
            edit 1
                set ip 172.16.200.55
                set port 443
                set max-connections 100
                set verify-cert disable
            next
        end
    next
end
```

**2.** Enable SSL parameters, including `ssl-upstream`:

```
config firewall vip
    edit test_vip4
        set http-multiplex enable
        set ssl-upstream enable
        set ssl-server-algorithm high
        set ssl-server-min-version tls-1.1
        set ssl-server-max-version tls-1.3
    next
end
```

**3.** Reference the configured VIP in a firewall policy:

```
config firewall policy
    edit 0
        set srcintf "port3"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "test_vip4"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set nat enable
    next
end
```

**4.** Confirm HTTP access to the VIP server from the client.

<!-- page 2307 -->

In this example, cURL is used to confirm FortiGate accepts the HTTP request and securely forwards it to the VIP server (10.2.2.199) over HTTPS. A successful test returns an `HTTP/1.1 200 OK` response; failure may result in connection errors or HTTP 404.

```
fosqa@pc01:~$ curl -vk http://10.2.2.199:80
   *
       Trying 10.2.2.199:80...
   * TCP_NODELAY set
   * Connected to 10.2.2.199 (10.2.2.199) port 80 (#0)
   > GET / HTTP/1.1
   > Host: 10.2.2.199
   > User-Agent: curl/7.68.0
   > Accept: */*
   >
   * Mark bundle as not supporting multi-use
   < HTTP/1.1 200 OK
   < Date: Tue, 19 Aug 2025 21:54:56 GMT
   < Server: Apache/2.4.41 (Ubuntu)
```

### SNMP support for new IP pool statistics OIDs

SNMP support added for five new OIDs to monitor IP pool block size, port range, and client IP range, enabling enhanced visibility into IP pool configurations through SNMP queries.

**To verify the supported OIDs:**

**1.** Configure IP pools:

```
config firewall ippool
    edit "test-pba"
        set type port-block-allocation
        set startip 10.30.1.1
        set endip 10.30.100.254
        set block-size 256
        set num-blocks-per-user 128
        set permit-any-host enable
    next
    edit "fixed"
        set type fixed-port-range
        set startip 115.0.4.0
        set endip 115.0.4.255
        set startport 19000
        set endport 20000
        set source-startip 5.0.6.1
        set source-endip 5.0.6.100
    next
end
```

**2.** Configure SNMP:

<!-- page 2308 -->

**a.** Configure interface access:

```
config system interface
    edit port1
        append allowaccess snmp
    next
end
```

**b.** Configure the SNMP agent:

```
config system snmp sysinfo
    set status enable
    set description Branch
    set contact-info Jane Doe
    set location Burnaby
end
```

**c.** Configure an SNMP Community:

```
config system snmp community
    edit 1
        set name "REGR-SYS"
        config hosts
            edit 1
                set ip 172.16.200.55 255.255.255.255
            next
        end
    next
end
```

**3.** List the IP pools:

```
# diagnose firewall ippool list
list ippool info:(vf=vdom1)
ippool test-pba: id=1, block-sz=256, num-block=128, fixed-port=no, use=2
        nat ip-range=10.30.1.1-10.30.100.254, port-range=5117-65533, num-pba-per-ip=236
        TCP/UDP/ICMP-session-quota=0/0/0
        clients=0, inuse-NAT-IPs=0, failed-clients=0
        total-PBAs=6041128, inuse-PBAs=0, expiring-PBAs=0, free-PBAs=100.00%
        allocate-PBA-times=0, reuse-PBA-times=0
ippool fixed: id=2, block-sz=1001, num-block=1, fixed-port=no, use=2
        nat ip-range=115.0.4.0-115.0.4.255, port-range=19000-20000, num-pba-per-ip=1
        source ip-range=5.0.6.1-5.0.6.100
                                           deterministic NAT
        TCP/UDP/ICMP-session-quota=0/0/0
        clients=0, inuse-NAT-IPs=0, failed-clients=0
        total-PBAs=256, inuse-PBAs=0, expiring-PBAs=0, free-PBAs=100.00%
        allocate-PBA-times=0, reuse-PBA-times=0
```

**4.** Run SNMP queries from a client PC and confirm that they show the same values as the FortiGate.

```
pc05:~$ snmpwalk -v1 -c REGR-SYS 172.16.200.1 fgFwIppStatsBlockSize
FORTINET-FORTIGATE-MIB::fgFwIppStatsBlockSize.10.30.1.1.10.30.100.254.2 = Gauge32: 256
pc05:~$ snmpwalk -v1 -c REGR-SYS 172.16.200.1 fgFwIppStatsPortStart
FORTINET-FORTIGATE-MIB::fgFwIppStatsPortStart.10.30.1.1.10.30.100.254.2 = Gauge32: 5117
pc05:~$ snmpwalk -v1 -c REGR-SYS 172.16.200.1 fgFwIppStatsPortEnd
FORTINET-FORTIGATE-MIB::fgFwIppStatsPortEnd.10.30.1.1.10.30.100.254.2 = Gauge32: 65533
pc05:~$ snmpwalk -v1 -c REGR-SYS 172.16.200.1 fgFwIppStatsStartClientIP
FORTINET-FORTIGATE-MIB::fgFwIppStatsStartClientIP.115.0.4.0.115.0.4.255.2 = IpAddress: 5.0.6.1
pc05:~$ snmpwalk -v1 -c REGR-SYS 172.16.200.1 fgFwIppStatsEndClientIP
FORTINET-FORTIGATE-MIB::fgFwIppStatsEndClientIP.115.0.4.0.115.0.4.255.2 = IpAddress: 5.0.6.100
```

<!-- page 2309 -->
### Ordering virtual IPs and detecting overlaps

Administrators can use the GUI to reorder virtual IP (VIP) entries when central NAT is disabled, including inline *Insert > Above* and *Insert > Below* creation options. In addition, Security Rating automatically detects and highlights overlapping or shadowed VIPs, helping administrators identify and resolve VIP ordering conflicts.

Only IPv4 VIPs are supported; IPv6 VIPs are not supported.

### Example

Central NAT is disabled for all examples.

**To reorder VIPs:**

**1.** Go to *Policy & Objects > Virtual IPs*. In this example, two VIPs have been created.

**2.** Over the first cell in the table row, press and hold the left mouse button to drag and drop the VIP in its new position. In this example, *VIP-2* was moved about *VIP-1*.

<!-- page 2310 -->

**To create a new VIP above an existing VIP:**

**1.** On the *Policy & Objects > Virtual IPs* pane, right-click *VIP-1* and select *Insert > Above*.

The *New Virtual IP* pane opens. **2.** Complete the options and click *OK*. The new VIP (*VIP-3*) is created above *VIP-1*.

**To create a new VIP below an existing VIP:**

**1.** On the *Policy & Objects > Virtual IPs* pane, right-click *VIP-1* and select *Insert > Below*. The *New Virtual IP* pane opens. **2.** Complete the options and click *OK*. The new VIP (*VIP-5*) is created below *VIP-1*.

**To discover overlapping VIPs:**

**1.** On the *Policy & Objects > Virtual IPs* pane, yellow highlight appears on VIPs and the *Security Rating Insights* button when VIP definitions overlap.

<!-- page 2311 -->

**2.** Hover the mouse over a highlighted VIP to display the *Security Rating Insights* message about the overlapping VIP.

**3.** On the *Security Rating Insights* dialog box, click the *Virtual IP Overlap* message to view more detailed instructions. Click *Close* to close the dialog box.

**4.** Click the *Security Rating Insights* button and select Virtual IP Overlap to display only VIPs with overlap. In the *Search* bar, clear the *Virtual IP Overlap* filter to display all VIPs again.

<!-- page 2312 -->

**5.** Drag and drop the position of a VIP to trigger a recalculation of the Security Rating. In this example, *VIP-Overlapping-2* is dragged above *VIP-Overlapping-1* to trigger the Security Rating calculation.
