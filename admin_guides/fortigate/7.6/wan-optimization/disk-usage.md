---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "WAN optimization"
title: "Disk usage"
pages: [4710, 4711]
---

# Disk usage

<!-- page 4710 -->

Both logging and WAN optimization use hard disk space to save data. In FortiOS, you cannot use the same hard disk for both WAN optimization and logging.

- If the FortiGate has one hard disk, then it can be used for either disk logging or WAN optimization, but not both. By default, the hard disk is used for disk logging.

Only physical FortiGate devices can switch between disk logging and WAN optimization in the case of a single hard disk. FortiGate-VM must have two virtual disks apart from the boot disk for WAN optimization to work.

- If the FortiGate has two hard disks, then one disk is always used for disk logging and the other disk is always used for WAN optimization.

On the FortiGate, go to *System > Settings > Disk Settings* to switch between *Local Log* and *WAN Optimization*.

You can also change disk usage from the CLI using the following command:

```
config system storage
    edit <name>
        set usage
                   {log | wanopt}
        set wanopt-mode {mix | wanopt | webcache}
    next
end
```

| **Option** | **Description** |
|---|---|
| `wanopt-mode` | WAN optimization mode: • `mix`: This is the default mode. • `wanopt`: Recommended if only the WANopt feature is enabled. • `webcache`: Recommended if only the webcache feature is enabled. If only one of the two features is being used, using the applicable recommended mode will give a higher cache capacity and improve performance. |

Enabling WAN optimization affects more than just disk logging. The following table shows other features affected by the FortiGate disk configuration.

| **Feature** | **1 hard disk** | **2 hard disks** |
|---|---|---|
| **Logging** | Not supported | Supported |
| **Report/Historical FortiView** | Not supported | Supported |
| **Feature** | **1 hard disk** | **2 hard disks** |
| **Firewall Packet Capture** **(Policy Capture and Interface** **Capture)** | Not supported | Supported |
| **AV Quarantine** | Not supported | Supported |
| **IPS Packet Capture** | Not supported | Supported |
| **DLP Archive** | Not supported | Supported |

| **Sandbox DB & Results** | FortiSandbox database and results are also stored on disk, but will not be affected by this feature. |
|---|---|
| **Remote Logging** | Remote logging (including logging to FortiAnalyzer and Syslog servers) is not affected by this features. |

<!-- page 4711 -->

Changing the disk setting formats the disk, erases current data stored on the disk, and disables either disk logging or WAN optimization.

The following sections provide information about WAN optimization:

- Overview on page 4711

- Example topologies on page 4723

- Configuration examples on page 4725
