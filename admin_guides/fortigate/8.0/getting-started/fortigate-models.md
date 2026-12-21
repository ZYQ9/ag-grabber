---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Getting started"
title: "FortiGate models"
pages: [129, 140]
---

# FortiGate models

<!-- page 129 -->

Not all FortiGates have the same features, and some models support low encryption. This section also describes typical LEDs found on FortiGate models.

- Differences between models on page 129

- Low encryption models on page 130

- LEDs on page 130

- Proxy-related features not supported on FortiGate 2 GB RAM models on page 133

- GUI features not supported on FortiGate 2 GB RAM models on page 135

- FGR-70G/70F/70F-3G4G GPIO/DIO module on page 136

## Differences between models

Not all FortiGates have the same features, particularly entry-level models (models 30 to 90). A number of features on these models are only available in the CLI.

Consult your model's QuickStart Guide, hardware manual, or the Feature / Platform Matrix for further information about features that vary by model.

FortiGate models differ principally by the names used and the features available:

- Naming conventions may vary between FortiGate models. For example, on some models the hardware switch interface used for the local area network is called *lan*, while on other units it is called *internal*.

- Certain features are not available on all models. Additionally, a particular feature may be available only through the CLI on some models, while that same feature may be viewed in the GUI on other models. If you believe your FortiGate model supports a feature that does not appear in the GUI, go to *System* *> Feature Visibility* and confirm that the feature is enabled. For more information, see Feature visibility on page 4435.

<!-- page 130 -->

## Low encryption models

Some FortiGate models support a low encryption (LENC) license. With an LENC license, FortiGate devices are considered low encryption models and are identified by *LENC*, for example FG-100E-LENC.

LENC models cannot use or inspect high encryption protocols, such as 3DES and AES. LENC models only use 56-bit DES encryption to work with Agentless VPN and IPsec VPN, and they are unable to perform SSL inspection.

For a list of FortiGate models that support an LENC license, see FortiGate LENC Models.

## LEDs

Check your device's QuickStart guide for specific LED information: FortiGate QuickStart Guides.

The following faceplates show examples of where the LEDs are typically found on FortiGate models:

The following tables list the possible LED states and their meanings. Not all devices include every LED or support every state.

| **LED** | **State** | **Description** |
|---|---|---|
| Logo | Green or Blue | The unit is on |

| Off | The unit is off |
|---|---|

<!-- page 131 -->

| **LED** | **State** | **Description** |
|---|---|---|
| Power (PWR) | Green | The unit is on and/or both power supplies are functioning |

| Amber or Red | Only one power supply is functional |
|---|---|
| Flashing Amber or Red | Power failure |
| Off | The unit is off |

| Status (STA) | Green | Normal |
|---|---|---|

| Flashing Green | Booting up |
|---|---|
| Amber | Major or minor alarm |
| Red | Major alarm |
| Flashing Amber or Red | BLE is on |
| Off | The unit is off |

| Bypass (BYP) | Amber | Bypass Port Pair is active |
|---|---|---|

| Off | Bypass Port Pair is off |
|---|---|

| Alarm | Red | Major alarm |
|---|---|---|

| Amber | Minor alarm |
|---|---|
| Off | No alarms |

| HA | Green | Operating in an HA cluster |
|---|---|---|

| Amber or Red | HA failover |
|---|---|
| Off | HA disabled |

| Max PoE | Green, Amber, or Red | Maximum PoE power allocated |
|---|---|---|

| Off | PoE power available or normal |
|---|---|

| PoE | Green | Power delivered |
|---|---|---|

| Flashing Green | Error or PoE device requesting power |
|---|---|
| Off | No PoE device connected or no power delivered |

| SVC | Green | SVC is on |
|---|---|---|

| Flashing Green | SVC activity |
|---|---|
| Off | SVC is off |

<!-- page 132 -->

| **LED** | **State** | **Description** |
|---|---|---|
| 3G4G, 3G / 4G | Green | 3G / 4G service is on |

| Flashing Green | 3G / 4G activity |
|---|---|
| Off | 3G / 4G service is off |

| WiFi | Green | WiFi connected |
|---|---|---|

| Flashing Green | WiFi activity |
|---|---|
| Off | WiFi is off |

| DSL LINK/ACT | Green | DSL connected |
|---|---|---|

| Flashing Green | DSL activity |
|---|---|
| Off | DSL not connected |

| xDSL | Green | VDSL connected |
|---|---|---|

| Amber | ADSL connected |
|---|---|
| Off | DSL not connected |

| BLE | Blue | BLE on |
|---|---|---|

| Flashing Blue | BLE in discovery |
|---|---|
| Off | BLE off |

| Signed Firmware1 | Green | High: Unsigned firmware blocked (default) |
|---|---|---|

| Red | Low: Unsigned firmware allowed with a warning |
|---|---|

| Power supplies and fans | See your device's QuickStart guide for power supply and fan LED information: FortiGate QuickStart Guides. |
|---|---|

1 See BIOS-level signature and file integrity checking on page 4489 for more information.

**Port LEDs**

| **LED** | **State** | **Description** |
|---|---|---|
| Ethernet and SFP | Solid color | Connected |

| Flashing color | Transmitting and receiving data |
|---|---|
| Off | No link established |

| Speed | Green | Connected at maximum speed |
|---|---|---|

| Amber | Connected at a midrange speed |
|---|---|
| Off | Not connected or connected at minimum speed |

<!-- page 133 -->

| **LED** | **State** | **Description** |
|---|---|---|
| PoE | Green | PoE power on or PoE device receiving power |

| Amber | Providing power |
|---|---|
| Red | Connected but not powered |
| Off | PoE power off or no device receiving power |

### Alarm levels

**Minor alarm**

Also called an IPMI non-critical (NC) alarm, it indicates a temperature or power level outside of the normal operating range that is not considered a problem. For a minor temperature alarm, the system could respond by increasing the fan speed. A non-critical threshold can be an upper non-critical (UNC) threshold (for example, a high temperature or a high power level) or a lower non-critical (LNC) threshold (for example, a low power level).

**Major alarm**

Also called an IPMI critical or critical recoverable (CR) alarm, it indicates that the system is unable to correct the cause of the alarm, and that intervention is required. For example, the cooling system cannot provide enough cooling to reduce the temperature. It can also mean that the conditions are approaching the outside limit of the allowed operating range. A critical threshold can also be an upper critical (UC) threshold (such as a high temperature or high power level) or a lower critical (LC) threshold (such as a low power level).

**Critical alarm**

Also called an IPMI non-recoverable (NR) alarm, it indicates that the system has detected a temperature or power level that is outside of the allowed operating range and physical damage is possible.

## Proxy-related features not supported on FortiGate 2 GB RAM models

As part of improvements to enhance performance and optimize memory usage on FortiGate models with 2 GB RAM or less, FortiOS 7.6.5 and later no longer supports most proxy-related features. For a list of affected models, see the *FortiOS 8.0.3 Release Notes*.

FortiGate VMs are not affected by the size of the memory and will continue to support proxy-related features after upgrading to FortiOS 7.4.4 or later. However, it is recommended to have at least 4 GB of RAM for proper operation.

After upgrade to FortiOS 7.6.5 or later, the following proxy features are no longer supported on impacted devices:

<!-- page 134 -->

- Zero Trust Network Access (ZTNA) This includes all ZTNA objects and functionality. However, starting with FortiOS 7.6.3, ZTNA tags in IP/MAC-based access control are now supported. For example, users can enable `ztna-status`, and use `ztna-ems-tag` and `ztna-geo-tag`.

- UTM profile with proxy-based inspection mode, except for email protocols

- Firewall policy with proxy-based inspection mode, except for email protocols

- Explicit and transparent proxies

- Layer 7 Virtual server load balance protocols (HTTP, HTTPS, IMAPS, POP3S, SMTPS and SSL)

- Proxy-only UTM profiles:

- Video Filter

- Inline CASB

- ICAP

- Web application firewall (WAF)

- SSH Filter

- WAN optimization

In FortiOS 7.6.0 or later, the following proxy features are no longer supported on impacted devices:

- Within `firewall profile-protocol-options`, SSH and MAPI are not supported.

- Within `firewall profile-protocol-options`, NNTP is still supported for flow mode, but the `splice` option is no longer supported.

- Within `firewall ssl-ssh-profile`, SSH is not supported.

FortiOS 7.6.5 and later brings back proxy-based inspection for email protocols on FortiGate models with 2 GB RAM. This covers the following services:

- SMTP(s)

- POP3(s)

- IMAP(s)

- NNTP

Firewall policies can once again support proxy-based inspection mode when users select one or more of the above services in the firewall policy. See Proxy-based inspection for email protocols supported on models with 2 GB RAM on page 2507 for details.

To confirm whether your FortiGate model has 2 GB RAM or less, enter `diagnose hardware sysinfo conserve` in the CLI. If the total RAM value is below 2000 MB (1000 MB = 1 GB), then your device has 2 GB RAM or less.

### Upgrading from previous firmware versions

Before starting the upgrade from a firmware version that supports proxy-related features to FortiOS 7.6.5 or later that no longer supports most proxy-related features on FortiGate 2 GB RAM models, it is crucial that you carefully review the following upgrade scenarios. The scenarios provide important information about the upgrade process and its potential impacts. Please proceed with the upgrade only after you fully understand and are comfortable with the conditions and potential outcomes outlined in these upgrade scenarios.

<!-- page 135 -->

| **Previous version** | **Upon upgrade to FortiOS 7.6.5 or later** |
|---|---|
| Proxy-based inspection mode is enabled on a firewall policy. | Proxy-based inspection mode for email protocols is retained. However inspection mode for unsupported protocols is converted to flow mode. |
| Proxy-based inspection mode is enabled on a firewall policy with proxy-only UTM profiles, such as WAF applied. | Inspection mode is converted to flow mode, and the proxy-only UTM profiles are removed. Proxy-only UTM profiles are no longer supported. |
| Proxy-related settings are configured on a security profile, such as Content Disarm on an AntiVirus Profile. | The security profile is converted to flow-based, and the proxy-related setting is no longer available. |
| A proxy-only feature, such as ZTNA, explicit proxy or WAN optimization, is enabled. | The proxy-only configuration is removed. |

Before initiating the firmware upgrade process, it is crucial to create a backup of the current working configuration. This step ensures that you have a fallback option in case of any unforeseen issues during the upgrade. Once you have secured a backup, you can proceed with the upgrade process. After the upgrade has been successfully completed, it is highly recommended to thoroughly review all your policies. This review process lets you confirm that all the policies that you expect to be in place are present and will function as intended. Ensure any settings that are removed do not impact the security of your firewall policy. See the Best Practices guide for more information.

## GUI features not supported on FortiGate 2 GB RAM models

Fortinet has optimized memory usage on physical FortiGate devices with 2 GB of RAM to ensure smooth performance and reliability by adjusting memory used by some GUI features. This change prioritizes device stability and reduces the risk of performance issues.

Changes:

- **Removed CLI Command**: The `gui-rest-api-cache` command (under `config system global`) is no longer available. This command was used to enable/disable REST API result caching on FortiGate.

- **Streamlined GUI Pages**: The following pages in the *Security Fabric* section have been removed:

- Physical Topology

- Logical Topology

- Security Rating

- **Security Rating**: With *Security Rating* page removed, security insights no longer show on pages, such as firewall policy, interface, or address object. Security rating event logs are no longer generated. However, PSIRT advisory warnings and critical vulnerability warnings are still visible in the GUI.

- **Visibility in Security Fabric topologies**: Since physical FortiGate devices with 2 GB RAM do not support topology features, any downstream physical FortiGate with 2 GB RAM will not appear in the *Physical* *Topology* or *Logical Topology* pages of the upstream root device’s GUI, even if the upstream device has

<!-- page 136 -->

more than 2 GB of RAM. To verify the downstream device’s connection, use the following CLI on the upstream FortiGate instead:

```
# diagnose sys csf downstream
```

- **Retired REST API Endpoints**: The `/api/v2/monitor/system/security-rating/*` endpoints are no longer supported.

These adjustments free up critical memory resources to help your FortiGate device operate more efficiently and reliably and to remain stable under typical workloads.

These changes apply exclusively to physical FortiGate devices with 2 GB of RAM, leaving devices with higher memory unaffected. Specifically, the impacted models are:

- FortiGate/FortiWiFi 40F and 60F series and their variants

- FortiGate-Rugged 60F (only the 2 GB versions) To confirm whether your FortiGate model has 2 GB RAM, enter `diagnose hardware sysinfo` `conserve` in the CLI. If the total RAM value is around 2000 MB (1000 MB = 1 GB), then your device has 2 GB RAM.

## FGR-70G/70F/70F-3G4G GPIO/DIO module

FortiGate Rugged 70G, 70F, 70F-3G4G include a general purpose input output (GPIO) module, also known as a digital I/O (DIO) module. This module activates a digital output when triggered by a change in any digital input. For example, the digital input can be connected to a cabinet door to monitor the open/close status or low/high voltage status, and the output can be connected to a buzzer. When the DIO module detects a change from open to closed or a voltage change from low to high, it triggers the buzzer.

CLI for configuring DIO module alarms is available only on FortiGate Rugged 70G, 70F, and 70F-3G4G devices.

Use the `config system digital-io` command to configure the input status for the DIO module to monitor:

```
config system digital-io
    set input1-detection-mode {default | voltage}
    set input2-detection-mode {default | voltage}
    set output-keep-last-state {enable | disable}
end
```

| **Parameter** | **Description** |
|---|---|
| `input1-detection-mode` `{default \| voltage}` | Configure the input mode: • `default`: Detect change from open to closed or closed to open. • `voltage`: Detect change from low to high voltage or high to low voltage. |
| `output-keep-last-state` `{enable \| disable}` | Enable/disable FortiGate to keep the alarm status after a reboot. |

Use the `execute digital-io set-output` command to configure the output mode when an alarm is triggered, namely, the state of the normally closed to common (`NC_COM`) output and the normally open to common (`NO_COM`) output:

<!-- page 137 -->

```
# execute digital-io set-output
alternating
                Alternates between default and opposite.
default
                NC_COM=closed and NO_COM=open.
opposite
                NC_COM=open and NO_COM=closed.
```

Use the `diagnose sys digital-io state` command to check the input and output status reported by the DIO module:

```
# diagnose sys digital-io state
Input1:
           mode=default(open/closed) and state=open.
Input2:
           mode=voltage(low/high) and state=low.
Output:
           state=default, NO_COM=open, and NC_COM=closed.
output-keep-last-state: enable
```

New commands are also available to trigger SNMP traps and automation stitches for the DIO module. See SNMP traps and automation-stitch notifications for DIO module on page 4359 for more information.

For more information about the DIO module, see the the FortiGate Rugged 70G Series QuickStart Guide, the FortiGate Rugged 70F Series QuickStart Guide, and the Technical Tip: Overview of the Digital Input/Output (DIO) Module in FortiGate Rugged 70F Series community article.

### Example

In this example, a FortiGate Rugged 70F is configured to monitor the open/close and low/high voltage status of a cabinet door, and the output is connected to a buzzer. When the status of the cabinet door changes, FortiGate triggers the buzzer

**To configure the DIO module alarm:**

**1.** Configure the input-detection mode: In this example, the input-detection mode for input1 is set to `default` and input2 is set to `voltage`, and the last output state is retained if FortiGate reboots.

```
config system digital-io
    set input1-detection-mode default
    set input2-detection-mode voltage
    set output-keep-last-state enable
end
```

**2.** Configure the output mode: In this example, the output is set to `default`. When triggered, the output is in a default state with the normally open to common (`NO_COM`) output being open, and the normally closed to common (`NC_COM`) output being closed. The output is triggered when the DIO module detects a change in the status of the inputs or detects an alarm event.

```
# execute digital-io set-output default
```

<!-- page 138 -->
**3.** View the input/output status being reported by the DIO module: In this example, the default state of `Input1` is `open`, and the default state of `Input2` is `low` voltage, which means the cabinet door is open, and the voltage is low.

```
# diagnose sys digital-io state
Input1: mode=default(open/closed),
state=open
Input2: mode=voltage(low/high),
state=low
Output: state=default, NO_COM=open, NC_COM=closed
output-keep-last-state: enable
```

**4.** Close the cabinet door. **5.** View the input/output status being reported by the DIO module: The state of `Input1` has changed to `closed`, and the state of `Input2` has changed to `high` voltage.

```
# diagnose sys digital-io state
Input1: mode=default(open/closed), state=closed
Input2: mode=voltage(low/high), state=high
Output: state=default, NO_COM=open, NC_COM=closed
output-keep-last-state: enable
```

The change in state triggers the buzzer.

## Default SD-WAN configuration on FortiGate models with two WAN ports

FortiGate models with two WAN ports have the following added to their default configuration:

- Both WAN ports are set to DHCP mode.

- An SD-WAN (sd-wan) zone is created, and both WAN ports are added as members.

- Default firewall policy utilizes the SD-WAN zone.

- An SLA is created, utilizing IP addresses 1.1.1.1 and 9.9.9.9 for internet connectivity evaluation.

**To view the default configuration:**

**1.** On a supported device, view the SD-WAN configuration:

- An SD-WAN (`sd-wan`) zone is created.

- The zone members include `wan1` and `wan2`.

- An SLA (`Default_Ping`) is created.

```
show system sdwan
config system sdwan
    set status enable
    config zone
        edit "sd-wan"
        next
    end
    config members
        edit 1
            set interface "wan1"
            set zone "sd-wan"
        next
        edit 2
            set interface "wan2"
            set zone "sd-wan"
        next
    end
    config health-check
        edit "Default_Ping"
            set server "1.1.1.1" "9.9.9.9"
            set members 0
        next
    end
end
```

<!-- page 139 -->
**2.** View the interface settings for wan1 and wan2 to see the mode is set to DHCP:

- View settings for wan1:

```
show system interface
                       wan1
config system interface
    edit "wan1"
        set vdom "root"
        set mode dhcp
        set allowaccess ping fgfm
        set type physical
        set role wan
        set snmp-index 3
        config ipv6
            set ip6-mode dhcp
            set ip6-allowaccess ping
        end
    next
end
```

- View settings for wan2:

```
show system interface
                       wan2
config system interface
    edit "wan2"
        set vdom "root"
        set mode dhcp
        set allowaccess ping
        set type physical
        set role wan
        set snmp-index 4
        config ipv6
            set ip6-mode dhcp
            set ip6-allowaccess ping
        end
    next
end
```

<!-- page 140 -->
**3.** View the default firewall policy that utilizes the SD-WAN zone.

```
show firewall policy
config firewall policy
    edit 1
        set uuid 119c2598-b5ab-51f0-2303-861480a28741
        set srcintf "lan"
        set dstintf "sd-wan"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```
