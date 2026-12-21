---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Network"
title: "Diagnostics"
pages: [970, 982]
---

# Diagnostics

<!-- page 970 -->

Administrators can use the *Diagnostics* page to access the following tools:

| Capture packet | Captures packet streams in real-time to let you view header and payload information. See Using the packet capture tool on page 970. |
|---|---|
| Debug flow | Traces packet flow through FortiOS to help you diagnose and debug issues. See Using the debug flow tool on page 977. |

See also Performing a sniffer trace or packet capture on page 4808 and Debugging the packet flow on page 4810.

## Using the packet capture tool

Administrators can use the packet capture tool to select a packet and view its header and payload information in real-time. Once completed, packets can be filtered by various fields or through the search bar. The capture can be saved as a PCAP file that you can use with a third-party application, such as Wireshark, for further analysis.

Packet capture criteria can be stored for the re-initiation of packet captures multiple times using the same parameters, such as interface, filters, and so on.

<!-- page 971 -->

Packet capture criteria can be created and stored in order to re-initiate packet captures in the GUI with the same parameters. Capture cards in the *Network > Diagnostics* page are sorted in alphabetical order of the configured name and colored depending on state:

- Green: The packet capture is running.

- Gray: The packet capture has not started yet, has completed, or the capture files have been deleted.

When creating the packet capture:

- The *Name* field must be a unique name for the packet capture criteria being configured.

- Enabling *Include non-IP packets* allows non-IP address packets to be captured when enabled. Supported non-IP address packet types include ARP, RARP, LLC, LLDP, VLAN, and LACPDU. When the packet capture is complete, non-IP address packets will include header information, however, unsupported types will display as *Unknown*.

- After configuring the packet capture criteria, you can choose to *Start capture*, *Save settings for later*, or *Close*. Starting a packet capture or saving the configured settings will both store criteria for future use.

<!-- page 972 -->

System event logs are generated when a packet capture is started or stopped in the GUI.

**To use the packet capture tool in the GUI:**

**1.** Go to *Network > Diagnostics* and select the *Packet Capture* tab. **2.** Optionally, select an *Interface* (*any* is the default). **3.** Optionally, enable *Filters* and select a *Filtering syntax*: **a.** *Basic*: enter criteria for the *Host*, *Port*, and *Protocol number*.

**b.** *Advanced*: enter a string, such as *src host 172.16.200.254 and dst host 172.16.200.1 and dst port 443*. **4.** Click *Start capture*. The capture is visible in real-time. **5.** While the capture is running, select a packet, then click the *Headers* or *Packet data* tabs to view more information.

When the packet capture is running, disable *Auto-scroll* to stop automatic scrolling behavior when new packets arrive.

<!-- page 973 -->

**6.** When the capture is finished, click *Save as pcap*. The PCAP file is automatically downloaded. **7.** Optionally, use the *Search* bar or the column headers to filter the results further.

### Multiple packet captures

Multiple packet captures can be run simultaneously for when many packet captures are needed for one situation. For example, ingress and egress interfaces can be captured at the same time to compare traffic or the physical interface and VPN interface can be captured using different filters to see if packets are leaving the VPN.

The packet capture dialog can be docked and minimized to run in the background. The minimized dialog aligns with other CLI terminals that are minimized.

How many packet captures and the number of packets that can be captured depend on the device model. Whether the device model has disk storage affects when packet captures are deleted. Without disk storage, packet captures are deleted 24 hours after completion or immediately after reboot. With disk storage, packet captures are deleted after 7 days. To find the limit on the number of packet captures supported for a specific device model, use the Maximum Values Table, and search for the object `firewall.on-demand-sniffer`.

**To run multiple packet captures at the same time:**

**1.** Go to *Network > Diagnostics*. **2.** Configure the first packet capture:

<!-- page 974 -->

**a.** Click *New packet capture*. **b.** Select the *Interface* and configure other settings as needed. **c.** Click *Start capture*. The first packet capture begins. **3.** Minimize the packet capture. The packet capture continues to run. **4.** Configure the second packet capture: **a.** Click *New packet capture*. **b.** Select the *Interface* and configure other settings as needed. **c.** Click *Start capture*. The second packet capture begins. **5.** When the captures are complete, expand the dialog and select *Save as pcap* for each packet capture.

## Persistent packet captures

If the browser is closed or refreshed, users can return at a later time to view, stop, restart, and download the packet capture.

The limit of simultaneous packet captures and the number of packets per capture that can be saved is dependent on the FortiGate model and capabilities. If this limit is reached, new packet captures cannot be created. Go to *Network > Diagnostics* to view the limit values.

**To interact with a packet capture in the GUI:**

**1.** Go to *Network > Diagnostics*. **2.** Click *New packet capture*. **3.** Configure the packet capture fields. **4.** Click *Start Capture*. **5.** Stop the packet capture:

- If you have closed the packet capture, select the packet capture and click *Stop*.

- If you are viewing the packet capture, click *Stop capture*.

<!-- page 975 -->

**6.** Download the packet capture:

- If you have closed the packet capture, select the packet capture and click *Download*.

- If you are viewing the packet capture, click *Save as .pcap*.

**7.** Restart the packet capture:

<!-- page 976 -->

- If you have closed the packet capture, select the packet capture and click *Restart*.

- If you are viewing the packet capture, click *Restart capture*.

You will have the option to save the previous packet capture or discard it.

### Controlling GUI packet captures in the CLI

GUI packet captures can be controlled in the CLI using the `on-demand-sniffer` commands.

**To control GUI packet captures in the CLI:**

**1.** Add a new firewall on-demand sniffer table to store the GUI packet capture settings and filters:

```
config firewall on-demand-sniffer
    edit "port1 Capture"
        set interface "port1"
        set max-packet-count 10000
        set advanced-filter "net 172.16.200.0/24 and port 443 and port 49257"
    next
end
```

**2.** Run packet capture commands: **a.** List all of the packet captures:

```
# diagnose on-demand-sniffer
list
mkey: port1 Capture
interface: port1
status: not_started
start
time:
end time:
```

<!-- page 977 -->
**b.** Start a packet capture:

```
# diagnose on-demand-sniffer start "port1 Capture"
```

**c.** Stop a packet capture:

```
# diagnose on-demand-sniffer stop "port1 Capture"
```

**d.** Delete the result of a packet capture:

```
# diagnose on-demand-sniffer delete-results "port1 Capture"
```

**To clean packet capture files:**

```
# diagnose test application forticron 14
Running packet capture cleanup forcefully
```

For more information about running a packet capture in the CLI, see Performing a sniffer trace or packet capture on page 4808.

## Using the debug flow tool

Administrators can use the debug flow tool to display debug flow output in real-time until it is stopped. The completed output can be filtered by time, message, or function. The output can be exported as a CSV file.

For information about using the debug flow tool in the CLI, see Debugging the packet flow on page 4810.

**To run a debug flow:**

**1.** Go to *Network > Diagnostics* and select the *Debug Flow* tab. **2.** Optionally, enable *Filters* and select a *Filter type*: **a.** *Basic*: filter by *IP address*, *Port*, and *Protocol*, which is the equivalent of:

- 

```
# diagnose debug flow filter addr <addr/range>
```

- 

```
# diagnose debug flow filter port <port/range>
```

- 

```
# diagnose debug flow filter proto <protocol>
```

<!-- page 978 -->
**b.** *Advanced*: filter by *Source IP*, *Source port*, *Destination IP*, *Destination port*, and *Protocol*, which is the equivalent of:

- 

```
# diagnose debug flow filter saddr <addr/range>
```

- 

```
# diagnose debug flow filter sport <port/range>
```

- 

```
# diagnose debug flow filter daddr <addr/range>
```

- 

```
# diagnose debug flow filter dport <port/range>
```

- 

```
# diagnose debug flow filter proto <protocol>
```

**3.** Click *Start debug flow*. The debug messages are visible in real-time.

<!-- page 979 -->

**4.** When the debug flow is finished (or you click *Stop debug flow*), click *Save as CSV*. The CSV file is automatically downloaded.

<!-- page 980 -->

The current output can be filtered by *Time* and *Message*. The *Function* field can be added. **5.** Hover over the table header and click the gear icon (*Configure Table*). **6.** Select *Function* and click *Apply*. The *Function* column is displayed and can be used to filter the output for further analysis.

<!-- page 981 -->

<!-- page 982 -->
