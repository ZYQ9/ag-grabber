---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Security Profiles"
title: "Custom signatures"
pages: [3108, 3120]
---

# Custom signatures

<!-- page 3108 -->

You can create the following custom signatures and apply them to firewall policies:

<!-- page 3109 -->

- Application group

- Application signature

- IPS signature

The following topic provides information about custom signatures:

- Configuring custom signatures on page 3109

- Blocking applications with custom signatures on page 3110

- Filters for application control groups on page 3114

- Application groups in traffic shaping policies on page 3117

## Configuring custom signatures

IPS signatures are the basis of signature-based intrusion prevention. Every attack can be reduced to a particular string of commands or a sequence of commands and variables. See Intrusion prevention on page 2827 for more information.

An IPS signature identifies characteristics of a packet that are unique to an attack, such as the protocol type, an option/value pair within the payload, other special aspects of the payload, or specific application options. Custom IPS signatures can be created to block, monitor, or quarantine specific traffic that is not covered by the IPS definitions list. To view the IPS definitions list:

- Go to *Security Profiles > IPS Signatures*.

- Go to *Security Profiles > Intrusion Prevention*, edit an existing IPS sensor, and click *View IPS Signatures* in the right-hand pane.

- Go to *System > FortiGuard*, in the *Subscriptions > Licensed* tab, expand *Intrusion Prevention System (IPS)*, and in the *IPS Signatures* row click *Actions > View List*.

An application signature identifies characteristics of a packet that is unique to an application. Custom application signatures can be used in application control profiles to block traffic from specific applications that are not covered by the application control signatures list. To view the application control signatures list:

- Go to *Security Profiles > Application Signatures* and select the *Signature* view.

- Go to *Security Profiles > Application Control*, edit an existing application sensor, and click *View Application* *Signatures* in the right-hand pane.

- Go to *System > FortiGuard*, in the *Subscriptions > Licensed* tab, expand *Firmware, VM, and base* *subscriptions*, and in the *Application Control Signatures* row click *Actions > View List*.

Application groups can be created by selecting individual application, or by filtering by application category. The groups can then be used in firewall policies.

For information about the syntax for building IPS and application control signatures, see the Custom IPS and Application Control Signature Syntax Guide.

**To make the application signatures settings visible in the GUI:**

**1.** Go to *System > Feature Visibility* **2.** Search for and enable *Application Control*. **3.** Click *Apply*.

<!-- page 3110 -->

**To configure custom signatures:**

**1.** Custom application and IPS signatures can be configured:

- To configure custom application signatures, go to *Security Profiles > Application Signatures* and click *Create New > Custom Application Signature*. See Blocking applications with custom signatures on page 3110 for an example.

- To configure custom IPS signatures, go to *Security Profiles > IPS Signatures* and click *Create New*. **2.** Configure the following settings:

| *Name* | Enter a unique name for the signature. |
|---|---|
| *Comments* | Enter a comment (optional). |
| *Signature* | Enter the signature. |

**3.** Click *OK*.

**To configure application groups:**

**1.** Go to *Security Profiles > Application Signatures* and click *Create New > Application Group*. **2.** Configure the following settings:

| *Group Name* | Enter a unique name for the signature group. |
|---|---|
| *Type* | Set the application group type, either application ID or application filter. See Filters for application control groups on page 3114 for information about the available filters. |
| *Members* | Select the applications or filter to include in the group. |
| *Comments* | Enter a comment (optional). |

**3.** Click *OK*. See Application groups in traffic shaping policies on page 3117 for more information.

## Blocking applications with custom signatures

Custom signatures can be used in application control profiles to block web traffic from specific applications, such as out of support operating systems.

In this example, a custom signature is created to detect PCs running Windows NT 6.3 operating systems, including Windows 8.1. The signature is added to an application control profile and the action is set to block. The profile is then used in a firewall policy so that web traffic matching the signature is blocked. The logs generated by this example can be used to help identify other computers that need to be blocked.

**To create the custom application signature:**

**1.** Go to *Security Profiles > Application Signatures* and click *Create New > Custom Application Signature*. **2.** Enter a name for the custom signature, such as *block_nt_6.3*. **3.** Enter the *Signature*. In this example:

<!-- page 3111 -->

```
F-SBID( --name "Windows.NT.6.3.Web.Surfing.Test"; --service HTTP; --protocol tcp; --app_cat
25; --flow from_client; --pattern !"FCT"; --pattern "Windows NT 6.3"; --no_case; --context
header; --weight 40; )
```

This signature scans HTTP and HTTPS traffic that matches the pattern *Windows NT 6.3* in its header. For blocking older versions of Windows, such as Windows XP, you would use the pattern *Windows NT 5.1*. An attack ID is automatically generated when the signature is created.

**4.** Click *OK*. The signature is included in the *Custom application signature* section of the signature list.

**To use the signature in an application control profile:**

**1.** Go to *Security Profiles > Application Control*. **2.** Create a new profile, or edit an existing one. **3.** In the *Application and Filter Overrides* table, click *Create New*. **4.** Set *Type* to *Application* and *Action* to *Block*. **5.** Select the custom signature from the list, using the search feature if required.

<!-- page 3112 -->

**6.** Click *OK*. The signature is added to the table. **7.** Click *OK*.

**To add the application control profile to a firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Edit the policy that currently allows a connection from the internal network to the internet. **3.** In the *Security Profiles* section, enable *Application Control* and select the profile. If deep inspection is not enabled, then only HTTP traffic will be scanned. To scan HTTPS traffic, set SSL Inspection to a profile that includes deep inspection. See SSL & SSH Inspection on page 3064 for more information. **4.** Click *OK*.

### Results

When a PC running one of the affected operating systems tries to connect to the internet using a web browser, a replacement message is shown. For information on customizing replacement messages, see Replacement messages on page 4376.

<!-- page 3113 -->

Go to *Log & Report > Security Events* to view the web traffic that is logged for the PC that is blocked by the application signature in the *Application Control* card.

The raw logs can also be downloaded:

```
date=2023-09-20 time=14:01:18 id=7281016160055722045 itime="2023-09-20 14:01:19" euid=3 epid=1045
dsteuid=3 dstepid=101 logver=704012463 sfsid=7281016183678284934 type="utm" subtype="app-ctrl"
level="warning" action="block" sessionid=139787 policyid=13 srcip=10.100.91.100
dstip=XXX.XXX.XXX.XXX srcport=7436 dstport=80 proto=6 logid=1059028705 service="HTTP"
eventtime=1695243678286416491 incidentserialno=153203213 direction="outgoing" appid=6483
srcintfrole="lan" dstintfrole="wan" applist="default" appcat="Web.Client"
app="Windows.NT.6.3.Web.Surfing" hostname="nhl.com" url="/" eventtype="signature" srcintf="port3"
dstintf="port1" msg="Web.Client: Windows.NT.6.3.Web.Surfing" tz="-0700" policytype="policy"
srccountry="Reserved" dstcountry="United States" poluuid="645f5f78-57db-51ee-9b3a-ea49bd1203ab"
agent="Mozilla/5.0 (Windows NT 6.3; Win64; x64; rv:109.0) Gecko/20100101 Firefox/115.0"
httpmethod="GET" devid="FGVM02XXXXXXXXXX" vd="root" csf="fabric" dtime="2023-09-20 14:01:18"
itime_t=1695243679 devname="Enterprise_Core"
```

<!-- page 3114 -->
## Filters for application control groups

When defining application groups in NGFW policy or profile mode, the following group filters are available: protocols, risk, vendor, technology, behavior, popularity, and category.

```
config application group
    edit <name>
        set type filter
        set protocols <integer>
        set risk <integer>
        set vendor <id>
        set technology <id>
        set behavior <id>
        set popularity <integer>
        set category <id>
    next
end
```

| **Command** | **Description** |
|---|---|
| `protocols <integer>` | Application protocol filter (0 - 47, or all). |
| `risk <integer>` | Risk or impact of allowing traffic from this application to occur (1 - 5; low (1), elevated (2), medium (3), high (4), and critical (5)). |
| `vendor <id>` | Application vendor filter (0 - 25, or all). |
| `technology <id>` | Application technology filter: • all • 0 (network-protocol) • 1 (browser-based) • 2 (client-server) • 4 (peer-to-peer) |
| `behavior <id>` | Application behavior filter: • all • 2 (botnet) • 3 (evasive) • 5 (excessive bandwidth) • 6 (tunneling) • 9 (cloud) |
| `popularity <integer>` | Application popularity filter (1 - 5, from least to most popular). |
| `category <id>` | Application category filter: • 2 (P2P) • 3 (VoIP) • 5 (video/audio) • 6 (proxy) • 7 (remote access) |
| **Command** | **Description** |
|  | • 8 (game) • 12 (general interest) • 15 (network service) • 17 (update) • 21 (email) • 22 (storage backup) • 23 (social media) • 25 (web client) • 26 (industrial) • 28 (collaboration) • 29 (business) • 30 (cloud IT) • 31 (mobile) • 32 (unknown applications) • 36 (generative AI) |

<!-- page 3115 -->

### Sample configurations

In this example, a single filter (risk level 1) is configured in the application group in NGFW policy mode, so only signatures matching this filter will match the security policy.

**To configure the application group:**

```
config application group
    edit "risk_1"
        set type filter
        set risk 1
    next
end
```

**To configure the security policy:**

```
  config firewall security-policy
     edit 1
         set srcintf "port2"
         set dstintf "port1"
         set srcaddr "all"
         set dstaddr "all"
         set action accept
         set status enable
         set schedule "always"
         set enforce-default-app-port disable
         set service "ALL"
         set app-group risk_1
         set logtraffic all
    next
end
```

<!-- page 3116 -->
In this example, the application group is configured so that only signatures matching both filters, category 5 (video/audio) and technology 1 (browser-based), will match the security policy. The application group can also be configured in a traffic shaping policy.

**To configure the application group:**

```
config application group
    edit "two"
        set type filter
        set category 5
        set technology 1
    next
 end
```

**To configure the security policy:**

```
config firewall security-policy
    edit 1
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set status enable
        set schedule "always"
        set enforce-default-app-port disable
        set service "ALL"
        set app-group two
        set logtraffic all
    next
end
```

**To configure the traffic shaping policy:**

```
config firewall shaping-policy
    edit
1
        set ip-version 4
        set service "ALL"
        set app-group two
        set dstintf port1
        set traffic-shaper "max-100"
        set traffic-shaper-reverse "max-100"
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

<!-- page 3117 -->
## Application groups in traffic shaping policies

Application groups can be configured in traffic shaping policies. In this example, there are two traffic shaping policies:

- Policy 1 is for traffic related to cloud applications and has high priority.

- Policy 2 is for other traffic and has low priority.

At least one firewall policy must have application control enabled for the applications to match any policy traffic.

**To configure a traffic shaping policy to use an application group in the GUI:**

**1.** Configure an application group for cloud applications: **a.** Go to *Security Profiles > Application Signatures*. **b.** Click *Create New > Application Group*. The *New Application Group* page opens. **c.** Enter a name for the group, and for *Type*, select *Application*. **d.** Click the *+* to add the group the members.

**e.** Click *OK*. **2.** Create the shaping policy for the high priority cloud application traffic: **a.** Go to *Policy & Objects > Traffic Shaping*, select the *Traffic Shaping Policy* tab, and click *Create New*. **b.** Enter the following:

| **Name** | For Cloud Traffic |
|---|---|
| **Source** | All |
| **Destination** | All |
| **Service** | All |
| **Application** | Add the *Cloud.IT* category and the *cloud app group* application group. |
| **Outgoing interface** | port1 |
| **Shared shaper** | high-priority |
| **Reverse shaper** | high-priority |

<!-- page 3118 -->

**c.** Click *OK*. **3.** Create the shaping policy for the low priority other traffic:

<!-- page 3119 -->

**a.** Click *Create New* and enter the following:

| **Name** | For Other Traffic |
|---|---|
| **Source** | All |
| **Destination** | All |
| **Service** | All |
| **Outgoing interface** | port1 |
| **Shared shaper** | low-priority |
| **Reverse shaper** | low-priority |

**b.** Click *OK*.

**To configure a traffic shaping policy to use an application group in the CLI:**

**1.** Configure an application group for cloud applications:

```
config application group
    edit "cloud app group"
        set application 27210 36740 35944 43296 33048
    next
end
```

**2.** Create the shaping policies for the high priority cloud application traffic and low priority other traffic:

```
config firewall shaping-policy
    edit 1
        set name "For Cloud Traffic"
        set service "ALL"
        set app-category 30
        set app-group "cloud app group"
        set dstintf "port1"
        set traffic-shaper "high-priority"
        set traffic-shaper-reverse "high-priority"
        set srcaddr "all"
        set dstaddr "all"
    next
    edit 2
        set name "For Other Traffic"
        set service "ALL"
        set dstintf "port1"
        set traffic-shaper "low-priority"
        set traffic-shaper-reverse "low-priority"
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

<!-- page 3120 -->
