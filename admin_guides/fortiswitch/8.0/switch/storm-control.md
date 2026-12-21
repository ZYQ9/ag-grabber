---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "Switch"
title: "Storm control"
pages: [388, 391]
---

# Storm control

<!-- page 388 -->

Storm control protects a LAN from disruption by traffic storms, which stem from mistakes in network configuration or denial-of-service attacks. A traffic storm, which can consist of broadcast, multicast, or unicast traffic, creates excessive traffic on the LAN and degrades network performance.

By default, storm control is disabled on a FortiSwitch unit. When enabled, it measures the data rate (in packets-per-second) for unknown unicast, unknown multicast, and broadcast traffic. You can enable and disable storm control for each of these traffic types individually. If the traffic rate for any of the types exceeds the configured threshold, the FortiSwitch unit drops the excess traffic.

By default, storm control configuration is global. Starting in FortiSwitchOS 6.2.0, you can configure storm control on a port level.

Starting in FortSwitchOS 6.4.3, you can configure the maximum burst size allowed by storm control. Select the burst-size level from 0 to 4 with the highest number for the highest maximum burst size allowed. The maximum number of packets or bytes allowed for each burst-size level depends on the switch model.

The burst-size level cannot be controlled on a port level for the FS-124E, FS-124E-POE, and FS-124E-FPOE models.

This section covers the following topics:

- Configuring system-wide storm control on page 388

- Configuring port-level storm control on page 389

- Monitoring storm control on page 390

- Checking the storm-control configuration on page 390

## Configuring system-wide storm control

If you set the rate to zero, the system drops all packets (for the enabled traffic types).

Using the GUI:

1. Go to Switch > Storm Control. 2. Select Restrict Traffic.

<!-- page 389 -->

3. Select Broadcast, Unknown Unicast, and Unknown Multicast as required. 4. Select the action to take, either Drop Packets or Rate Limit. 5. If you selected Rate Limit, enter the number of packets per second. 6. Select a Fixed Level or Custom burst size. 7. If you selected Custom for the burst size, enter the burst-size level from 1-4. 8. Click Update to save the changes.

Using the CLI:

```
config switch storm-control
   set broadcast {enable | disable}
   set burst-size-level <0-4>
   set rate [0 | 2-10000000]
   set unknown-unicast {enable | disable}
   set unknown-mcast {enable | disable}
end
```

## Configuring port-level storm control

Using the GUI:

1. Go to Switch > Physical Ports. 2. Select a port and then select Edit. 3. In the Storm Control area, select Configure Manually. 4. Select one or more of the packet types: Broadcast, Unknown Multicast, and Unknown Unicast. 5. Select the action to take, either Drop Packets or Rate Limit. 6. If you selected Rate Limit, enter the number of packets per second. 7. Select a Fixed Level or Custom burst size.

8. If you selected Custom for the burst size, enter the burst-size level from 1-4.

9. Click Update to save the changes.

Using the CLI:

```
config switch physical-port
   edit <port_name>
      set storm-control-mode override
         config storm-control
            set broadcast {enable | disable}
            set burst-size-level <0-4>
            set rate [0 | 2-10000000]
            set unknown-multicast {enable | disable}
            set unknown-unicast {enable | disable}
         end
      end
```

<!-- page 390 -->
## Monitoring storm control

Starting in FortiSwitchOS 7.4.3, you can use the CLI to monitor the rate at which packets are dropped when storm control is enabled and generate a log message when a specified threshold is exceeded.

To monitor storm control:

```
config switch global
   set storm-control-monitor {enable | disable}
   set storm-control-high-rate <0-65536>
   set storm-control-rate-filter <0-100>
end
```

| storm-control-monitor {enable \| disable} | Enable or disable storm-control monitoring. | disable |
|---|---|---|
| storm-control-high-rate <0- 65536> | When this rate (in dropped packets per second) is exceeded, a log message is generated. This command is only available when `storm-` `control-monitor` is enabled. | 300 |
| storm-control-rate-filter <0- 100> | Set the percentage for how sensitive storm-control monitoring is to changes in the `storm-control-` `high-rate`. Higher percentages mean that the storm-control monitoring is more sensitive to changes in the `storm-control-high-rate`. This command is only available when `storm-` `control-monitor` is enabled. | 20 |

In the following example, storm-control monitoring is enabled, and a log message is generated when the rate (100 dropped packets per second) is exceeded. The sensitivity filter is set at 50 percent.

```
config switch global
   set storm-control-monitor enable
   set storm-control-high-rate 100
   set storm-control-rate-filter 50
end
```

## Checking the storm-control configuration

To display the system-wide storm-control configuration:

```
get switch storm-control
```

To display whether storm-control monitoring is enabled, the drop threshold, the drop filter percentage, and the port rate:

```
diagnose switch storm-control
```

<!-- page 391 -->
