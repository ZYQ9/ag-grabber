---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Security Profiles"
title: "Virtual patching"
pages: [2616, 2631]
---

# Virtual patching

<!-- page 2616 -->

Virtual patching can detect vulnerabilities on OT and IoT devices, and mitigate vulnerability exploits by applying virtual patches on the FortiGate against OT devices. This is done in several steps:

**1.** A FortiGate uses the OT Detection Signatures and Service to collect device information from OT and IoT devices that are connected to an interface. **2.** The device information is used to perform a vulnerability lookup by querying FortiGuard for device-specific vulnerabilities and mitigation rules. FortiGuard returns OT virtual patching signatures and IPS signatures. **3.** The FortiGate caches the applicable signatures and mitigation rules that apply to each device. The signatures and rules are mapped to the MAC address of the device. **4.** When a virtual patching profile is applied to a firewall policy, traffic that enters the firewall policy is subject to signature matching on a per-device basis. **a.** The IPS engine uses the MAC address of the device to match any mitigation rules that should apply. **b.** If the MAC address is in the exempted list, then patching is exempted or skipped. **c.** If the signature rule is in the exempted list, then patching is also exempted or skipped for that signature. **d.** Otherwise, all applicable rules for the device will be applied.

<!-- page 2617 -->

## OT and IoT device detection

When device detection is enabled on a LAN interface, FortiGate detects OT and IoT devices that are connected to the interface by using the OT Detection Signatures and Service.

Device detection can be enabled in the GUI and CLI. In the GUI, go to *Network > Interfaces*, edit a LAN interface, enable *Device detection*, and click *OK*. In the CLI:

```
config system interface
    edit <name>
        set device-identification enable
    next
end
```

You can further refine OT and IoT device detection by excluding OT and/or IoT application control signatures in the CLI.

```
config system interface
    edit <name>
        set device-identification enable
        set exclude-signatures {iot ot}
    next
end
```

| **Command** | **Description** |
|---|---|
| device-identification {enable \| disable} | Enable/disable passively gathering of device identity information about the devices on the network connected to this interface (default = disable). |
| exclude-signatures {iot ot} | Exclude OT and/or IoT application control signatures. This option is hidden when device-identification is disabled. |

For example, when an IoT application control signature is excluded from device detection (`exclude-signatures` `iot`), IoT devices are not detected.

When OT and IoT signatures are included in the policy interfaces, FortiGate automatically creates and applies a built-in application list to ensure relative IoT and OT device categories are active.

A firewall policy with `utm-status` enabled must be configured for the LAN interface for OT and IoT device detection to occur.

Vulnerabilities detected on OT and IoT devices can be viewed from the GUI, CLI, and logs:

- Go to *Dashboard > Assets & Identities > Assets* and hover over the *Vulnerabilities* column to open a tooltip showing the severity counts. Click *View IoT/OT Vulnerabilities* to open the per-device list. See Virtual patching signatures on page 2620 for more details.

- In the CLI, run `diagnose user-device-store device memory list` and check the `iot_info` section to confirm whether the device's information, such as OS and OS version, has been detected by IPS. All vulnerability reports are driven by the information gathered by IPS under the `iot_info` section. When `iot_info` is present, other information such as the following will also be included: `iot_vuln_count`, `iot_vuln_count_info`, i`ot_vuln_count_low`, `iot_vuln_count_medium`, `iot_vuln_count_high`, and `iot_` `vuln_count_critical`.

- The app-control (`app-ctrl`) logs are where an IoT/OT device's identity is actually recorded. For example:

<!-- page 2618 -->

```
logid="1059028704" type="utm" subtype="app-ctrl" eventtype="signature"
... appcat="OT" app="Canonical.Ubuntu" hostname="ca.archive.ubuntu.com"
url="/ubuntu/dists/bionic/InRelease" agent="Debian APT-HTTP/1.3 (1.6.17)"
msg="OT: Canonical.Ubuntu" clouddevice="Vendor=Canonical, Product=Ubuntu, Version=18.04"
apprisk="low"
```

The `clouddevice` field carries the device identity that triggers the FortiGuard vulnerability query. If no such log exists for a device, no vulnerability lookup happened. An empty GUI/CLI result usually means that no matching IoT/OT traffic was seen, not that the device has no vulnerabilities.

## Virtual patching profiles

A virtual patching profile can be applied to firewall policies in any direction, protecting traffic from or to the vulnerable OT and IoT devices. Virtual patching profiles can also be combined with virtual patching on NAC policies, so that vulnerable OT and IoT devices are first assigned to a protected VLAN, and then firewall policies associated with the VLAN will apply the virtual patching profile. See OT and IoT virtual patching on NAC policies on page 2628 for more information.

The following are requirements for the virtual patching feature:

- Purchase the appropriate OT-related license (virtual patching only applies to OT devices). See License and entitlement information for more details.

- Enable device detection on the LAN interface.

- Configure a firewall policy with `utm-status` enabled in order for device detection to occur.

The following options can be configured in a virtual patching profile (see also OT virtual patching basic examples on page 2622):

| **GUI option** | **CLI option** | **Description** |
|---|---|---|

> **Basic profile settings**

| *Name* | `name <string>` | Enter a unique name for the profile. |
|---|---|---|
| *Severity* | `severity {info low medium` `high critical}` | Relative severity of the signature. |
| *Action* | `action {pass \| block}` | Set the action to take for a matched device: • *Pass*/`pass`: allow sessions that match the profile. • *Block*/`block`: block sessions that match the profile (default). |
| *Logging* | `log {enable \| disable}` | Enable/disable detection logging. This setting is enabled by default. |
| *Comments* | `comment <var-string>` | Enter a comment (optional). |

> **Virtual patching exemptions settings**

| *Status* | `status {enable \| disable}` | Enable/disable the exemption. |
|---|---|---|

<!-- page 2619 -->

| **GUI option** | **CLI option** | **Description** |
|---|---|---|
| *MAC addresses* | `device <mac_address1>, <mac_` `address2>, ...` | Select the device MAC addresses to exempt. |
| *Virtual Patch Signature* | `rule <id1>, <id2>, ...` | Select the signatures to exempt. See Virtual patching exemptions for more details. |

To configure virtual patching in the GUI, ensure that *Virtual Patching* is enabled on the *System > Feature Visibility* page.

### Virtual patching exemptions

Set the device MAC addresses and virtual patch signatures to exempt.

<!-- page 2620 -->

## Virtual patching signatures

The *Security Profiles > Virtual Patching Signatures* page displays all OT virtual patching signatures. When using multi-VDOM mode, the OT virtual patching signatures are displayed per VDOM.

The *Dashboard > Assets & Identities > Assets* widget displays a tooltip for detected IoT and OT vulnerabilities when hovering over the *Vulnerabilities* column.

Clicking *View IoT/OT Vulnerabilities* in the tooltip displays a list of vulnerabilities retrieved from the FortiGuard API server for the device. The *OT Virtual Patching Signature* column includes the virtual patch signature ID that is mapped to the *Vulnerability ID*.

<!-- page 2621 -->

## License and entitlement information

If a FortiGate does not have a valid OT license, a warning message is included in top of the IoT and OT vulnerabilities tooltip (*Assets* widget), indicating that OT vulnerabilities will not be detected.

In a Security Fabric, each device must have a license.

The right-side gutter of virtual patching profile pages includes information about the following:

- *Operational Technology (OT) Security Service* entitlement status

- *OT Detection Definitions Package* version

- *OT Virtual Patching Signatures Package* version

The *System > FortiGuard > Subscriptions* tab also includes the list of signatures under the *Operational* *Technology (OT) Security Service* entitlement.

<!-- page 2622 -->

## OT virtual patching basic examples

This topic contains two OT virtual patching examples: a basic configuration, and configuration that uses a NAC policy.

### Example 1: basic configuration

This example demonstrates the flow for OT virtual patching from start to finish. First, a device (10.1.100.22) goes through device detection, which matches an OT detection signature downloaded on the FortiGate. Next, known vulnerabilities and OT patch signatures for this device are mapped to its MAC address. When traffic is generated by this device, IPS scans the traffic to identify any traffic patterns that match known OT patch signatures for this device. If a match is found, traffic is blocked by the FortiGate.

For demonstrative purposes, the simulated vulnerable OT device is a PC simulating web traffic from an iPad. An OT detection signature is specially crafted to match this Apple iPad traffic to the OT device category. To simulate vulnerable traffic, a test OT patch signature is used to match a generic cross-site scripting (XSS) attack over HTTP.

**To verify the status of the OT related definitions:**

**1.** Verify the current contracts licensed to the FortiGate:

```
# diagnose test update info
…
OTDT,Mon Sep 24 17:00:00 2029
OTVP,Mon Sep 24 17:00:00 2029
…
```

**2.** Verify the versions and status of the OT definitions:

```
# diagnose autoupdate versions
…
OT Detect Definitions
---------
Version: 23.00545 signed
Contract Expiry Date: Sun Sep 23 2029
Last Updated using manual update on Thu Jul 20 09:40:03 2023
Last Update Attempt: n/a
Result: Updates Installed
--
OT Patch Definitions
---------
Version: 23.00505 signed
Contract Expiry Date: Sun Sep 23 2029
Last Updated using manual update on Thu Jul 20 09:39:50 2023
Last Update Attempt: n/a
Result: Updates Installed
…
```

<!-- page 2623 -->
**3.** View the OT detection rules downloaded on the FortiGate. In this example, the OT detection rule ID 10000870 is a specially crafted signature to match Apple iPad traffic to the OT category:

```
# get rule otdt status
app-name: "Apple.iPad"
id: 10000870
category: "OT"
cat-id: 34
popularity: 5.low
risk: 1.medium
weight: 10
shaping: 0
protocol: 1.TCP, 9.HTTP
vendor: 7.Apple
technology: 0.Network-Protocol
behavior:
dev_cat: Other
```

**4.** View the OT patch rules downloaded on the FortiGate. In this example, the OT patch rule is a specially crafted signature to match a generic XSS attack to a vulnerability:

```
# get rule otvp status
rule-name: "WAP.Generic.XSS"
rule-id: 10000684
rev: 20.321
date: 1653379200
action: pass
status: enable
log: disable
log-packet: disable
severity: 2.medium
service: TCP, HTTP
location: server
os: Other
application: Other
rate-count: 0
rate-duration: 0
rate-track: none
rate-mode: continuous
vuln_type: XSS
cve: 20198625
```

<!-- page 2624 -->
**To configure virtual patching in the GUI:**

**1.** Enable device detection on port2 : **a.** Go to *Network > Interfaces* and edit port2. **b.** In the *Network* section, enable *Device detection*. **c.** Click *OK*. **2.** Configure the virtual patching profile: **a.** Go to *Security Profiles > Virtual Patching* and click *Create New*. **b.** Configure the following settings:

| **Name** | *test* |
|---|---|
| **Severity** | Select *Info*, *Low*, *Medium*, *High*, and *Critical* |
| **Action** | *Block* |
| **Logging** | *Enable* |

**c.** Click *OK*. **3.** Apply the virtual patching profile to a firewall policy for traffic from port2 to port1: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** In the *Security Profiles* section, enable *Virtual Patching* and select the virtual patch profile (*test*). **c.** Set *SSL Inspection* to a profile that uses deep inspection profile in order to scan SSL encrypted traffic. **d.** Configure the other settings as needed. **e.** Click *OK*.

**To configure virtual patching in the CLI:**

**1.** Enable device detection on port2:

```
config system interface
    edit "port2"
        set device-identification enable
    next
end
```

**2.** Configure the virtual patching profile:

```
config virtual-patch profile
    edit "test"
        set comment ''
        set severity info low medium high critical
        set action block
        set log enable
    next
end
```

<!-- page 2625 -->
**3.** Apply the virtual patching profile to a firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "custom-deep-inspection"
        set virtual-patch-profile "default"
        set nat enable
    next
end
```

**To test the virtual patching:**

**1.** On the PC, generate traffic that simulates web traffic from an iPad. This traffic is generated in order for the FortiGate to perform device detection on port2. The OT detection signature 10000870 will be triggered, which considers this traffic from an OT device in this simulated scenario:

```
# curl 172.16.200.55 -H "User-Agent: Mozilla/5.0 (iPad; CPU OS 12_5_5 like Mac OS X)
AppleWebKit/605.1.15 (KHTML, like Gecko) Version/10.1.2 Mobile/15E148 Safari/604.1"
```

A log is generated, indicating the traffic that triggered the match:

```
3: date=2023-07-24 time=15:31:26 eventtime=1690237885960202460 tz="-0700" logid="1059028704"
type="utm" subtype="app-ctrl" eventtype="signature" level="information" vd="root"
appid=10000870 srcip=10.1.100.22 srccountry="Reserved" dstip=172.16.200.55
dstcountry="Reserved" srcport=51548 dstport=80 srcintf="port2" srcintfrole="undefined"
dstintf="port1" dstintfrole="undefined" proto=6 service="HTTP" direction="outgoing" policyid=1
poluuid="a3424268-1ffc-51ed-3ba9-f3a60e2271cf" policytype="policy" sessionid=7284
applist="default" action="pass" appcat="OT" app="Apple.iPad" hostname="172.16.200.55"
incidentserialno=18882457 url="/" agent="Mozilla/5.0 (iPad; CPU OS 12_5_5 like Mac OS X)
AppleWebKit/605.1.15 (KHTML, like Gecko) Version/10.1.2 Mobile/15E148 Safari/604.1"
httpmethod="GET" msg="OT: Apple.iPad" clouddevice="Vendor=Apple, Product=ipados,
Version=12.5.5, Firmware=IOS" apprisk="low"
```

The FortiGate queries the FortiGuard OT query service with information about the OT device vendor and product. The service responds with the vulnerabilities and patch_sign_id applicable to this device. IPS caches this information in its device vulnerability database. **2.** Verify the vulnerability by device MAC and IP address:

```
# diagnose user-device-store device memory vulnerability-query f2:d7:39:5d:40:21 10.1.100.22
Got 28 vulnerabilities, response size:1792
[Vulnerability-0]
        'vulnerability_id' = '110977'
        'severity' = '2'
        'signature' = '10000684'
```

<!-- page 2626 -->
**3.** Verify the virtual patch signatures stored and enabled on the FortiGate:

```
# diagnose ips share list otvp_cfgcache
f2:d7:39:5d:40:21 1 10000684
```

**4.** Using the vulnerable device 10.1.100.22, generate vulnerable traffic to the destination server 172.16.200.55. The traffic from this IP and MAC address triggers OT patch signature 1000684 to match and is subsequently blocked by the firewall policy:

```
# curl -X POST http://172.16.200.55/'index.html?<javascript>'
```

**5.** Verify the UTM virtual patch log that was recorded with information about the vulnerability that was virtually patched:

```
# execute log filter category 24
# execute log display
2 logs found.
2 logs returned.
1: date=2023-07-20 time=16:03:00 eventtime=1689894179977743851 tz="-0700" logid="2400064600"
type="utm" subtype="virtual-patch" eventtype="virtual-patch" level="warning" vd="root"
count=medium srcip=10.1.100.22 profiletype="Reserved" dstip=172.16.200.55 direction="Reserved"
srcintfrole="port2" dstintf="undefined" dstintfrole="port1" sessionid=undefined
eventtype="12514" action="dropped" proto=6 service="HTTP" policyid=1 poluuid="a3424268-1ffc-
51ed-3ba9-f3a60e2271cf" policytype="policy" attack="WAP.Generic.XSS" srcport=47830 dstport=80
hostname="172.16.200.55" url="/index.html?<javascript>" agent="curl/7.61.1" httpmethod="POST"
direction="outgoing" attackid=10000684
```

### Example 2: NAC policy

In this example, a NAC policy is pre-configured to detect devices with information or higher vulnerabilities, as demonstrated in OT and IoT virtual patching on NAC policies on page 2628. The NAC policy assigns the devices to vlan300.

A virtual patching profile is created to block any vulnerabilities with low, medium, high, or critical severity. The profile is applied to a firewall policy for outbound traffic.

<!-- page 2627 -->

**To configure virtual patching in the GUI:**

**1.** Enable device detection on vlan300: **a.** Go to *Network > Interfaces* and edit vlan300. **b.** In the *Network* section, enable *Device detection*. **c.** Click *OK*. **2.** Configure the virtual patching profile: **a.** Go to *Security Profiles > Virtual Patching* and click *Create New*, or edit an existing profile. **b.** Configure the following settings:

| **Name** | *OT_check* |
|---|---|
| **Severity** | Select *Info*, *Low*, *Medium*, *High*, and *Critical* |
| **Action** | *Block* |
| **Logging** | *Enable* |

**c.** Click *OK*. **3.** Apply the virtual patching profile to a firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*, or edit an existing policy. **b.** In the *Security Profiles* section, enable *Virtual Patching* and select the virtual patch profile (*OT_check*). **c.** Configure the other settings as needed. **d.** Click *OK*.

**To configure virtual patching in the CLI:**

**1.** Enable device detection on vlan300:

```
config system interface
    edit "vlan300"
        set device-identification enable
    next
end
```

**2.** Configure the virtual patching profile:

```
config virtual-patch profile
    edit "OT_check"
        set severity info low medium high critical
    next
end
```

**3.** Apply the virtual patching profile to a firewall policy:

```
config firewall policy
    edit 1
        set name "virtualpatch-policy"
        set srcintf "vlan300"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set virtual-patch-profile "OT_check"
        set logtraffic all
    next
end
```

<!-- page 2628 -->
**4.** Verify the logs:

```
# execute log filter category utm-virtual-patch
# execute log display
...
1: date=2023-06-20 time=16:21:00 eventtime=1686180059982988434 tz="-0700" logid="2400064600"
type="utm" subtype="virtual-patch" eventtype="virtual-patch" level="warning" vd="root"
severity="medium" srcip=10.1.100.11 srccountry="Reserved" dstip=172.16.200.55
dstcountry="Reserved" srcintf="vlan300" srcintfrole="undefined" dstintf="port1"
dstintfrole="undefined" sessionid=1445 action="dropped" proto=6 service="HTTP" policyid=1
poluuid="ce6b724c-0558-51ee-e9d3-f0b8ef1c115f" policytype="policy" attack="WAP.Generic.XSS"
srcport=37062 dstport=80 hostname="172.16.200.55" url="/index.html?<javascript>"
agent="curl/7.61.1" httpmethod="POST" direction="outgoing" attackid=10000684
ref="http://www.fortinet.com/ids/VID10000684" incidentserialno=214959182 msg="vPatch:
WAP.Generic.XSS" crscore=10 craction=16384 crlevel="medium"
```

## OT and IoT virtual patching on NAC policies

OT and IoT virtual patching can be applied to a NAC policy by setting the category to *Vulnerability* and configuring the *Match* criteria based on severity. Devices that match the criteria can be assigned and isolated to a NAC VLAN.

### Example

In this example, a device with a certain vulnerability severity is detected by the NAC policy on the FortiGate. Subsequently, the FortiSwitch port in which it is connected to is moved to vlan300 where traffic can be controlled for vulnerable devices. For more information about NAC policies, see Defining a FortiSwitch NAC policy in the FortiLink Administration Guide. This example assumes the vlan300 has already been configured.

The following settings are required for IoT device detection:

- A valid Attack Surface Security Rating service license to download the IoT signature package.

- Enable device detection on the LAN interface used by IoT devices.

<!-- page 2629 -->

- In the GUI, go to *Network > Interfaces*, edit a LAN interface, enable *Device detection*, and click *OK*.

- In the CLI, enter:

```
config system interface
    edit <name>
        set device-identification enable
    next
end
```

- Configure a firewall policy with `utm-status` enabled in order for device detection to occur.

**To configure virtual patching on NAC policies**

**1.** Configure the NAC policy: **a.** Go to *WiFi & Switch Controller > NAC Policies* and click *Create New*, or edit an existing policy. **b.** In the *Device Patterns* section, set *Category* to *Vulnerability*. **c.** Set *Match* to *Severity is at least* and select a severity level (*Information* is used in this example). **d.** In the *Switch Controller Action* section, enable *Assign VLAN* and select *vlan300*.

**e.** Configure the other settings as needed. **f.** Click *OK*. **2.** Enable NAC mode on the desired FortiSwitch ports (port6 in this example): **a.** Go to *WiFi & Switch Controller > FortiSwitch Ports*. **b.** Select *port6*, then right-click and set the *Mode* to *NAC*. **3.** Enable utm-status on the firewall policy that is used to control outbound internet access for vulnerable devices (vlan300 to port1).

```
config firewall policy
    edit <name>
        set utm-status enable
    next
end
```

<!-- page 2630 -->
**4.** Generate traffic on the vulnerable client device. **5.** Once the NAC policy is matched, go to *WiFi & Switch Controller > NAC Policies* to view the device matched to the policy.

The vulnerable device is also shown on *Dashboards > Assets & Identities* in the *Matched NAC Devices* widget.

**To configure virtual patching on NAC policies in the CLI:**

**1.** Configure the VLAN in the MAC policy:

```
config switch-controller mac-policy
    edit "IoT"
        set fortilink "fortilink"
        set vlan "vlan300"
    next
end
```

**2.** Configure the NAC policy:

```
config user nac-policy
    edit "IoT"
        set category vulnerability
        set severity 0 1 2 3 4
        set switch-fortilink "fortilink"
        set switch-mac-policy "IoT"
    next
end
```

**3.** Enable NAC mode on the desired FortiSwitch ports:

<!-- page 2631 -->

```
config switch-controller managed-switch
    edit "S248E***********"
        config ports
            edit "port6"
                set access-mode nac
            next
        end
    next
end
```

**4.** Configure a firewall policy with `utm-status` enabled to limit access for devices in this VLAN (vlan300).
