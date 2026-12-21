---
product: "FortiSwitchOS"
version: "7.6.7"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9c663509-50a3-11f1-a33a-02356ffb40d9/FortiSwitchOS-7.6.7-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/7.6.7/fortiswitchos-administration-guide"
chapter: "Switch"
title: "Network monitor"
pages: [376, 381]
---

# Network monitor

<!-- page 376 -->

You can monitor specific unicast MAC addresses in directed mode, monitor all detected MAC addresses on a FortiSwitch unit in survey mode, or do both. The FortiSwitch unit gives the directed mode a higher priority than survey mode. The directed mode and survey mode are disabled by default.

This section covers the following topics:

- Survey mode on page 377

- Directed mode on page 378

- Network-monitoring statistics on page 379

<!-- page 377 -->

## Survey mode

In survey mode, the FortiSwitch unit detects MAC addresses to monitor for a specified number of seconds. You can specify network monitoring for 120 to 3,600 seconds. The default time is 120 seconds. The FortiSwitch unit detects various fields of the packet—such as MAC address, IP address, VLAN, and user name—and stores the data in either of two databases.

Using the GUI:

1. Go to Switch > Network Monitor > Settings.

2. Select the Enabled checkbox.

3. In the DB Aging Interval (Seconds) field, enter the number of seconds for entries in the network monitor database to be kept.

By default, entries are kept for 1 hour.

4. Select the Survey Mode checkbox.

5. In the Survey Mode Interval (Seconds) field, enter the number of seconds that the network monitor will operate in survey mode.

By default, the network monitor will operate for 2 minutes.

6. Click Update.

Using the CLI:

```
config switch network-monitor settings
   set status enable
   set db-aging-interval <3600-86400>
   set survey-mode enable
   set survey-mode-interval <120-3600>
end
```

For example:

```
config switch network-monitor settings
   set status enable
   set survey-mode enable
   set survey-mode-interval 480
end
```

<!-- page 378 -->
## Directed mode

In directed mode, you select which unicast MAC addresses that you want examined. The FortiSwitch unit detects various fields of the packet—such as MAC address, IP address, VLAN, and user name—and stores the data in either of two databases.

NOTE: You cannot specify broadcast or multicast MAC addresses.

The maximum number of MAC addresses that can be monitored depends on the FortiSwitch model.

| Platform Series | Maximum Number of MAC Addresses Monitored | Maximum Number of Hosts |
|---|---|---|
| 1xx, 2xx | 10 | 250 |
| 4xx, 5xx | 20 | 1,024 |
| 10xx, 30xx | 30 | 4,096 |

Using the GUI:

1. Go to Switch > Network Monitor > Settings.

2. Select the Enabled checkbox.

3. Under Directed, click +.

4. In the Monitor MAC column, enter the MAC address (formatted like this: xx:xx:xx:xx:xx:xx) to monitor.

5. If you want to add another MAC address, click + under Directed.

6. Click Update.

<!-- page 379 -->

Using the CLI:

1. Find out how many network monitors are available:

```
diagnose switch network-monitor cfg-stats
Network Monitor Configuration Statistics:
----------------------------------
Adds
             : 0
Deletes
             : 0
Free Entries : 20
```

2. Find out which network monitors are being used currently:

```
diagnose switch network-monitor dump-monitors
  Entry ID
                Monitor Type
                                   Monitor MAC
                                                    Packet-count
  =================================================================
  1
                 directed-mode
                                 00:01:02:03:04:05
                                                         10
  2
                 directed-mode
                                 10:01:02:03:04:05
                                                         0
  3
                 survey-mode
                                 08:5b:0e:c1:07:65
                                                         419
  4
                 survey-mode
                                 08:5b:0e:4f:af:38
                                                         101
  5
                 survey-mode
                                 08:5b:0e:ce:59:40
                                                         2347
  6
                 survey-mode
                                 08:5b:0e:4f:af:44
                                                         0
  7
                 survey-mode
                                 08:5b:0e:c1:07:65
                                                         0
  8
                 survey-mode
                                 08:5b:0e:4f:af:38
                                                         80
  9
                 survey-mode
                                 08:5b:0e:ce:59:40
                                                         117
  10
                 survey-mode
                                 08:5b:0e:4f:af:44
                                                         0
```

3. Enable network monitoring:

```
config switch network-monitor settings
   set status enable
end
```

4. Specify a single unicast MAC address to be monitored:

```
config switch network-monitor directed
   edit <unused network monitor>
      set monitor-mac <MAC address>
   next
end
```

For example:

```
config switch network-monitor directed
   edit 1
      set monitor-mac 00:25:00:61:64:6d
   next
end
```

## Network-monitoring statistics

After you have enabled network monitoring, you can view the statistics for the number and types of packets.

<!-- page 380 -->

Using the GUI:

1. Go to Switch > Network Monitor > Settings.

2. Make certain that the Enabled checkbox is selected and then click Update.

NOTE: After the Enabled checkbox is selected, it takes about 10 seconds for results to be displayed.

3. Go to Switch > Network Monitor > Statistics.

4. If you want to delete the current statistics, click Clear Cache.

5. If you want to display the most recent results, click Refresh.

To view the type of packets going to and from monitored MAC addresses:

```
diagnose switch network-monitor parser-stats
Network Monitor Parser Statistics:
----------------------------------
 Arp
             : 0
 Ip
             : 1
 Udp
             : 46
 Tcp
             : 353
 Dhcp
             : 0
 Eapol
             : 0
 Unsupported : 352
```

To view the number of packets going to and from monitored MAC addresses:

```
diagnose switch network-monitor dump-monitors
  Entry ID
                Monitor Type
                                   Monitor MAC
                                                    Packet-count
  =================================================================
  1
                 directed-mode
                                 00:01:02:03:04:05
                                                         10
  2
                 directed-mode
                                 10:01:02:03:04:05
                                                         0
  3
                 survey-mode
                                 08:5b:0e:c1:07:65
                                                         419
  4
                 survey-mode
                                 08:5b:0e:4f:af:38
                                                         101
  5
                 survey-mode
                                 08:5b:0e:ce:59:40
                                                         2347
  6
                 survey-mode
                                 08:5b:0e:4f:af:44
                                                         0
  7
                 survey-mode
                                 08:5b:0e:c1:07:65
                                                         0
  8
                 survey-mode
                                 08:5b:0e:4f:af:38
                                                         80
  9
                 survey-mode
                                 08:5b:0e:ce:59:40
                                                         117
  10
                 survey-mode
                                 08:5b:0e:4f:af:44
                                                         0
```

<!-- page 381 -->
The FortiSwitch unit creates an entry in the layer-3 database using the exact packet contents when they were parsed. If the MAC address is then assigned to a different VLAN, this change might not be detected immediately. If there is a discrepancy in the output for the `diagnose switch network-monitor dump-l2-db` and `diagnose` `switch network-monitor dump-l3-db` commands, use the output with the more recent time stamp.

To view all detected devices from the layer-2 database:

```
diagnose switch network-monitor dump-l2-db
mac 00:01:02:03:04:05 vlan 1
created 19 secs ago, last seen 16 secs ago
user JoE sources: eapol
```

To view all detected devices from the IP address database:

```
diagnose switch network-monitor dump-l3-db
mac 08:5b:0e:c1:07:65 ip 169.254.2.2 vlan 4094
created 63614 secs ago, last seen 2 secs ago
sources: arp ip
mac 00:10:20:30:40:50 ip 10.10.10.111 vlan 123
created 75 secs ago, last seen 45 secs ago
sources: arp ip
mac 00:11:22:33:44:55 ip 30.30.30.115 vlan 1
created 53 secs ago, last seen 53 secs ago
sources: dhcp arp ip
```
