---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Network"
title: "Monitor device status using monitoring profile"
pages: [1133, 1141]
---

# Monitor device status using monitoring profile

<!-- page 1133 -->

Administrators can manually quarantine a device connected behind a FortiAP or FortiSwitch via the GUI, CLI, or API. The **device status monitor** feature extends this capability by allowing the FortiGate to monitor connected devices when user-defined conditions are met within a device status monitor profile. When a matching device has been online for the configured duration, the monitor generates an event log. An automation stitch consumes that log and performs the quarantine action.

<!-- page 1134 -->

This is useful in environments that provide open, unauthenticated network access (for example, free public Wi-Fi) but still need to control how long certain device types remain connected. For example, a venue may want staff laptops and tablets to be automatically quarantined after they have been online for more than four hours, while other mobile devices continue to access the network freely.

The feature is implemented in two parts:

**1. Device status monitor (WAD device store)**: one or more monitoring profiles that match devices by MAC address, operating system, hardware vendor, online duration, and other device attributes. When a matching device has been online for the configured duration, the monitor logs a device-status event. **2. Automation stitch**: an automation trigger that listens for the device-status event log and performs an action such as quarantining the matched device by MAC address.

When a device matches a monitor profile's filters and its online duration exceeds the configured threshold, FortiOS generates an event log. An automation stitch can then consume that log and quarantine the device automatically.

## Pre-requisites

- The monitor relies on the device store (maintained by the WAD daemon) to know each device's attributes and online duration. The FortiGate must therefore be able to see the device through its normal device-detection and FortiAP/FortiSwitch topology. Therefore, device detection must be enabled on all interfaces that should be monitored. See Interface settings on page 239.

## CLI syntax

`config system device-status-monitor`

Configures one or more device status monitor profiles. Each profile defines the criteria used to match devices and the online-duration threshold after which an event log is generated.

```
config system device-status-monitor
    edit "name"
        set status [enable|disable*]
        set online-duration <seconds>
        set offline-tolerance <percentage>
        set match-logic [or|and]
        set monitor-maclist <maclist-name>
        config filters
            edit <id>
                set type [hardware-vendor|os-name|...]
                set value <string>
                set negate [disable*|enable]
            next
        end
    next
end
```

**Profile-level parameters**

<!-- page 1135 -->

| **Parameter** | **Description** | **Default** |
|---|---|---|
| `status` | Enable or disable the monitor profile. | `disable` |
| `online-duration` | Minimum online duration, in seconds, before an event log is generated for matching devices. | None |
| `offline-tolerance` | Tolerance for brief offline periods, expressed as a percentage of `online-duration`. A device that drops offline briefly within this tolerance is still counted as continuously online. | None |
| `match-logic` | Logic used to combine multiple filters. `or`: a device matches if any filter matches. `and`: a device matches only if all filters match. | `or` |
| `monitor-maclist` | Name of a `device-monitor-maclist` entry that defines the MAC addresses to monitor or exempt. This links the maclist to the profile. | None |
| `filters` | Subtable of match criteria (see below). | None |

The `monitor-maclist` setting links a `device-monitor-maclist` to the profile. Without it, the maclist has no effect on monitoring.

**Filter parameters (under** `config filters`**)**

| `type` | **Description** | **Example** `value` |
|---|---|---|
| `hardware-vendor` | Hardware vendor reported by device detection. | `Apple` |
| `os-name` | Operating system reported by device detection. | `Windows` |
| `srcmac` | Source MAC address of the device. | `00:1d:4f:46:f0:e1` |

The filter must match the aspects of the monitored devices. If a filter does not match the devices in the monitor list, those devices will not be monitored.

| **Filter parameter** | **Description** | **Default** |
|---|---|---|
| `type` | The device attribute to match. | None |
| `value` | The value to compare against the selected `type`. | None |
| `negate` | When `enable`, the filter matches devices that do **not** equal `value`. | `disable` |

`config system device-monitor-maclist`

Defines a list of MAC addresses to monitor or to exempt from monitoring. The list is linked to a monitor profile via the profile's `monitor-maclist` setting.

<!-- page 1136 -->

```
config system device-monitor-maclist
    edit "name"
        set type [monitor-list|monitor-exempt-list]
        config entries
            edit <id>
                set macaddr <mac-address>
            next
        end
    next
end
```

| **Parameter** | **Description** |
|---|---|
| `type` | `monitor-list`: monitor only the MAC addresses in the list. `monitor-exempt-` `list`: monitor all MAC addresses **except** those in the list. |
| `entries` | Subtable of MAC address entries (see below). |

| **Entry parameter** | **Description** |
|---|---|
| `macaddr` | A single MAC address to include in the monitor or exempt list. |

`config system automation-trigger`

Configures a trigger that fires when a matching event log is generated. The trigger is used by an automation stitch to act on the device-status event.

```
config system automation-trigger
    edit "name"
        set event-type event-log
        set logid 20151
    next
end
```

| **Parameter** | **Description** |
|---|---|
| `event-type` | Set to `event-log` so the trigger fires on a log event. |
| `logid` | The log ID of the device-status event generated by the device status monitor. Use `20151`. |

`config system automation-stitch`

Binds the trigger to one or more quarantine actions. When the trigger fires, the action places the matched device into the firewall address group `QuarantinedDevices`.

```
config system automation-stitch
    edit "name"
        set trigger "trigger-name"
        config actions
            edit 1
                set action "Access Layer Quarantine"
                set required enable
            next
        end
    next
end
```

<!-- page 1137 -->
| **Parameter** | **Description** |
|---|---|
| `trigger` | Name of the automation trigger defined under `config system automation-` `trigger`. |
| `actions` | Subtable of actions to perform when the trigger fires. |
| `action` (under `actions`) | Name of the quarantine action to perform. |
| `required` (under `actions`) | Set to `enable` to make the action mandatory. |

## Example 1: Monitor a specific known device and quarantine after a duration

An administrator wants to monitor a couple of specific devices whose MAC addresses have already been collected. A `monitor-list` named `monitor-listA` is created containing the known MAC address `00:1d:4f:46:f0:e1` (an Apple Mac desktop). The monitor profile `monitor-profile` uses a `hardware-vendor` filter set to `Apple` and links to the `monitor-listA` monitor list. When the device has been online for 1800 seconds, an event log is generated.

Device-detection must be enabled on all related interfaces before this configuration will work.

### Configuration steps (CLI)

**1.** Create the monitor MAC list containing the known device:

```
config system device-monitor-maclist
    edit "monitor-listA"
        set type monitor-list
        config entries
            edit 12
                set macaddr "00:1d:4f:46:f0:e1"
            next
        end
    next
end
```

**2.** Create the device status monitor profile. The filter must match the devices in the monitor list (here, `hardware-vendor` is `Apple`):

```
config system device-status-monitor
    edit "monitor-profile"
        set online-duration 1800
        set offline-tolerance 10
        set match-logic or
        config filters
            edit 70
                set type hardware-vendor
                set value "Apple"
            next
        end
        set monitor-maclist "monitor-listA"
    next
end
```

<!-- page 1138 -->
### Results

When the Apple device with MAC address `00:1d:4f:46:f0:e1` has been online for 1800 seconds, the monitor generates a device-status event log with logid `20151`. The automation stitch (configured in the quarantine action section below) then places the device into the `QuarantinedDevices` firewall address group.

## Example 2: Monitor a group of devices by OS or vendor, with an exempt list

The administrator wants to monitor devices by operating system or hardware vendor (Huawei, Linux, Fortinet, Windows, Amazon) but exempt a specific device from monitoring. A `monitor-exempt-list` named `monitor-listB` is created containing MAC address `d4:a2:cd:8e:22:d5`. The monitor profile `device_monitor` uses multiple filters with `match-logic or` and links to the `monitor-listB` exempt list. All MAC addresses in the exempt list are excluded from monitoring.

### Configuration steps (CLI)

**1.** Create the exempt MAC list:

```
config system device-monitor-maclist
    edit "monitor-listB"
        set type monitor-exempt-list
        config entries
            edit 11
                set macaddr "d4:a2:cd:8e:22:d5"
            next
        end
    next
end
```

**2.** Create the device status monitor profile with multiple filters. All MAC addresses in the `monitor-listB` list will be exempted:

```
config system device-status-monitor
    edit "device_monitor"
        set online-duration 3600
        set offline-tolerance 10
        set match-logic or
        config filters
            edit 11
                set type hardware-vendor
                set value "Huawei"
            next
            edit 1
                set type os-name
                set value "Linux"
            next
            edit 40
                set type hardware-vendor
                set value "Fortinet"
            next
            edit 50
                set type os-name
                set value "Windows"
            next
            edit 60
                set type hardware-vendor
                set value "Amazon"
            next
        end
        set monitor-maclist "monitor-listB"
    next
end
```

<!-- page 1139 -->
### Results

When a device matching any of the configured filters (hardware vendor Huawei or Fortinet or Amazon, or OS Linux or Windows) has been online for 3600 seconds, and the device is not in the `monitor-listB` exempt list, the monitor generates a device-status event log with logid `20151`. The automation stitch then places the device into the `QuarantinedDevices` firewall address group.

## Quarantine action

After devices meet the monitor's trigger condition, a quarantine action is performed using an automation trigger and automation stitch. The automation trigger listens for the device-status event log (logid `20151`). The automation stitch binds the trigger to the quarantine action, which places matched devices into the firewall address group `QuarantinedDevices`. A firewall policy blocks all traffic from quarantined devices.

<!-- page 1140 -->

### Configuration steps (CLI)

**1.** Create the automation trigger:

```
config system automation-trigger
    edit "test-device-monitor1"
        set event-type event-log
        set logid 20151
    next
end
```

**2.** Create the automation stitch. The trigger is used to generate the quarantine action, and matched devices are placed into the firewall address `QuarantinedDevices`:

```
config system automation-stitch
    edit "device-monitor-stitch"
        set trigger "test-device-monitor1"
        config actions
            edit 1
                set action "Access Layer Quarantine"
                set required enable
            next
        end
    next
end
```

**3.** Create a firewall policy to block all traffic from quarantined devices:

```
config firewall policy
    edit 10
        set action deny
        set srcintf "any"
        set dstintf "any"
        set srcaddr "QuarantinedDevices"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
end
```

### Results

When a matched device's online duration reaches the configured threshold, the device is placed into the `QuarantinedDevices` firewall address group. The firewall policy blocks all traffic sourced from that address group.

<!-- page 1141 -->

### Verify the device store and monitor status

The WAD daemon maintains the device store and runs the device status monitor. Use the following diagnostic command to display the current monitor status and matched devices:

```
diagnose test application wad 204
```

Output:

```
vdom=root
vdom=v1
  profile="monitor-profile" dev_cnt=1 online_duration=1800 offline_tolerance=180
    idx=0
           mac=00:1D:4F:46:F0:E1 online=1 monitor_start=1785376965 elapsed=207s last_offline=0
```
