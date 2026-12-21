---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "FortiView"
title: "Monitors"
pages: [138, 159]
---

# Monitors

<!-- page 138 -->

The monitors in *FortiView* are designed for a network and security operations center where multiple dashboards are displayed on large monitors.

In the *FortiView* monitors, dashboards display widgets with both real-time monitoring and historical trends. Centralized monitoring and awareness help you to effectively monitor network events, threats, and security alerts. Use the *FortiView* monitors to view multiple panes of network activity, including monitoring network security, indicators of compromise, endpoints, Security Fabric, WiFi security, and FAZ system performance.

A typical scenario is to set up dashboards and widgets to display information most relevant to your network and security operations. Use the main monitors in the middle to display important dashboards in a larger size. Then use the monitors on the sides to display other information in smaller widgets.

For example, use the top monitor in the middle to display the *Top Threat Destinations* widget in full screen, use the monitor(s) below that to display other *Threats* widgets, use the monitors on the left to display *WiFi* widgets at the top and *Local System Performance* widgets at the bottom, and use the monitors on the right as a workspace to display widgets showing the busiest network activity. You can move, add, or remove widgets.

<!-- page 139 -->

Monitor dashboards and widgets are very flexible and have the following features:

- You can create predefined or custom dashboards.

- For both predefined and custom dashboards, you can add, delete, move, or resize widgets.

- You can add the same dashboard multiple times on the same or different monitors.

- Each widget monitors one activity.

- You can add the same widget multiple times and apply different settings to each one. For example, you can add widgets to monitor the same activity using a different chart type, refresh interval, or time period.

- You can resize widgets or display a widget in full screen.

Some dashboards and widgets require that specific log types are enabled before they can be used. When an ADOM does not include any logs of the required type, the dashboard or widget appears in gray and includes an information icon that indicates what logs must be enabled before it can be used.

Some dashboards and widgets display maps, which require an internet connection. For more information, see Google Map integration on page 44. The maps will use the devices' geographic coordinates, which can be set when Editing device information on page 108

*FortiView*, including the monitors, can be disabled to improve performance in high capacity environments. For more information, see Enabling and disabling FortiView on page 159

To prevent timeout, ensure *Idle Timeout* is greater than the widget's *Refresh Interval*. See Idle timeout on page 656 and Settings icon on page 156.

## FortiView monitors

*FortiView* includes predefined dashboards, which are listed below the separator in the *FortiView* tree menu.

<!-- page 140 -->

Both predefined and custom dashboards can be modified. For example, the default *Threats* dashboard includes four widgets: *Top Threats*, *Top Threat Destinations*, *Threat Map*, and *Top Virus Incidents Over Time*. These widgets can be removed, enlarged, reduced, or customized, and new widgets can be added to the dashboard.

For more information, see Customizing the monitors dashboard on page 156.

FortiView include the following predefined monitors:

| **Category** | **Monitor** | **Description** |
|---|---|---|
| **Threats &** **Events** | Threats on page 142 | Monitor the top security threats to your network. |

| Indicator of Compromise on page 143 | Monitor compromised and suspicious web use in your network. |
|---|---|
| FortiSandbox Detections on page 143 | Monitor FortiSandbox detections on your network. |
| Local Threat Research on page 144 | Monitor local threat research. |
| Data Loss Prevention on page 144 | Monitor data loss prevention detection. |
| Threat (FortiClient) on page 144 | Monitor threat activity from FortiClient. |

<!-- page 141 -->

| **Category** | **Monitor** | **Description** |
|---|---|---|
| **Traffic** **Analysis** | Traffic on page 145 | Monitor the traffic on your network. |

| Applications & Websites on page 145 | Monitor the application and website traffic on your network. |
|---|---|
| ZTNA on page 146 | Monitor ZTNA metrics. |
| VPN on page 147 | Monitor VPN activity on your network. |
| Traffic Shaping Monitor on page 147 | Monitor traffic shaping information. |
| Endpoints on page 147 | Monitor endpoint activity on your network. |
| Endpoints (FortiClient) on page 148 | Monitor endpoint activity from FortiClient. |
| Traffic (FortiDDOS) on page 148 | Monitor FortiDDoS detected traffic activity. This chart requires Intrusion Prevention logs to be enabled. |
| Traffic (FortiFirewall) on page 149 | Monitors FortiFirewall traffic. |
| Applications & Websites (FortiClient) on page 149 | Monitor application and website activity from FortiClient. |
| VPN (FortiFirewall) on page 149 | Monitors FortiFirewall VPN usage. |
| FortiClient Software Inventory on page 149 | Monitor the FortiClient endpoints sending logs to FortiAnalyzer. |
| FortiMail on page 150 | Monitor FortiMail statistics. |
| FortiProxy on page 151 | Monitor information from FortiProxy devices. |

<!-- page 142 -->

| **Category** | **Monitor** | **Description** |
|---|---|---|
| **SD-WAN** | SD-WAN Network on page 151 | Monitor secure software-defined networking. |

| SD-WAN Application on page 152 | Monitor SD-WAN applications. |
|---|---|
| SD-WAN Summary on page 153 | Monitor SD-WAN operations. |

| **Fabric Devices** | WiFi on page 153 | Monitor WiFi access points and SSIDs. |
|---|---|---|

| IoT on page 154 | Monitor IoT devices. |
|---|---|
| Fabric State of Security on page 154 | Monitor your network's Security Fabric rating, score, and topology. The information for this dashboard is available after you create a Security Fabric group in FortiGate and add it in FortiAnalyzer. The Security Fabric can be selected in the settings options for each widget. |

| **Local System** **Performance** | Local System Performance on page 154 | Monitor the local system performance of the FortiAnalyzer unit. |
|---|---|---|

When upgrading versions prior to FortiAnalyzer 6.2.0, custom dashboards will not be migrated and must be recreated.

### Threats

Threats includes the following widgets:

| **Threat Map** | Threats happening across the world. By default, the threats are displayed in *Realtime*. Open the settings for the widget to filter the time, source, and destination. |
|---|---|
| **Top Threat** **Destinations** | A world map, spinning 3D globe, or table showing the top 10, 20, 50, 100 threat destinations. On the map view, hover the cursor over data points to see the source device and IP address, destination IP address and country, threat level, and the number of incidents (blocked and allowed). |
| **Top Threats** | The top threats to your network. Hover the cursor over data points to see the threat, category, threat level, threat score (blocked and allowed), and the number of incidents (blocked and allowed). The following incidents are considered threats: • Risk applications detected by application control • Intrusion incidents detected by IPS • Malicious web sites detected by web filtering |
|  | • Malware/botnets detected by antivirus |
| **Top Threats by** **Weight & Count** | The top threats by weight and count to your network from risk applications, intrusion incidents, malicious websites, and malware/botnets. |
| **Top Virus** **Incidents Over** **Time** | The top virus incidents over time. |

<!-- page 143 -->

### Indicator of Compromise

Indicator of Compromise includes the following widget:

| **Indicator of** **Compromise** | Suspicious web use compromises. By default, this widget includes two panes: a rotating list of users and a map of incidents. The rotating list of users automatically rotates through indicators of compromise. You can pause autoplay or click > or < to manually move to another user. The map displays the location of incidents. Click the *Rescan Task* icon to configure the rescan settings and check rescan results. For more information, see Managing an IOC rescan policy on page 131. Click the *Settings* icon to change the following: • *Chart Type*: users IOC (default) or table. • *Show Top*: different options are available according to the *Chart Type*. • *Refresh Interval*: *Every 30 Minutes* by default. • *Autoplay Interval*: *Every 20 Seconds* by default. • *Show Acknowledged*: disabled by default. • *Only Show Rescan*: disabled by default. |
|---|---|

For more information, see Viewing Indicators of Compromise on page 126.

### FortiSandbox Detections

FortiSandbox Detections includes the following widgets:

| **FortiSandbox** **Detection** | FortiSandbox detection detail, including date, file name, end user, destination IP, analysis, action, and service. |
|---|---|
| **FortiSandbox -** **Scanning** **Statistics** | The number of files detected by FortiSandbox by type: Malicious, Suspicious, Clean, and Others. |
| **FortiSandbox -** **Top Malicious** **& Suspicious File** **Users** | Users or IP addresses that have the highest number of malicious and suspicious files detected by FortiSandbox. |

<!-- page 144 -->

### Local Threat Research

Local Threat Research includes the following widgets:

| **Local Threat** **Prevalence** | The top threats based on the current ADOM. The threat map can be viewed by *Virus*, *IPS*, *Botnet*, and *Application*. Hover your mouse over a datapoint in the chord chart to view additional details. Local Threat Research data is from FortiGuard and not from FortiGate. |
|---|---|

### Threat (FortiClient)

Threat (FortiClient) includes the following widgets:

| **Threat** | The top threats to your network from risk applications, intrusion alerts, malicious websites, and malware/botnets. Only visible in a Fabric ADOM. |
|---|---|

### Data Loss Prevention

The *Data Loss Prevention* monitor requires a valid license for the FortiAnalyzer Security Automation Service (`SOAR`).

*Data Loss Prevention* includes the following widgets:

| **DLP Trends** | Data loss prevention trends by number of blocked and allowed events. |
|---|---|
| **Top Destination** **Countries** | Top destination countries by data loss prevention occurrences and bytes. |
| **Top Users** | Top users by data loss prevention occurrences and bytes. |
| **Top Protocols** | Top protocols by data loss prevention occurrences and bytes. |
| **Top DLP Events** | Top data loss prevention events in a table view. |
| **Top DLP Profile** **Hits** | Top data loss prevention profile hits by occurrences and bytes. |
| **Sensitive Files** **being Accessed** | Sensitive files being accessed, including their data loss prevention occurences. |

<!-- page 145 -->

### Traffic

Traffic includes the following widgets:

| **Top Sources** | The highest network traffic by source IP address and interface, sessions (blocked and allowed), threat score (blocked and allowed), and bandwidth (sent and received). |
|---|---|
| **Top** **Country/Region** | The historical network traffic by country/region, sessions, bandwidth, or threat score. |
| **Top Policy Hits** | Top policy hits from recent traffic. |
| **Top Destinations** | Top destinations from recent traffic by bandwidth or sessions. |
| **Traffic Over Time** **by Sessions** | The historical destinations from recent traffic. |
| **Policy Hits Over** **Time by** **Bandwidth** | The historical policy hits from recent traffic. |
| **User Data Flow** | Bandwidth breakdown of top user destination country/region or application usage. |
| **Top Sources** **Today** | Near real-time network traffic by blocked and allowed sessions. |
| **Top Interface of** **Sent Bit Rate** | Line charts for the top 10 sent bit rate of interfaces over the specified time period. Mouse over the line charts to view bit rate information for each interface. |
| **Top Interface of** **Received Bit Rate** | Line charts for the top 10 received bit rate of interfaces over the specified time period. Mouse over the line charts to view bit rate information for each interface. |

### Applications & Websites

Applications & Websites includes the following widgets:

| **Top Website** **Domains** | Top website domains from recent traffic. |
|---|---|
| **Top Cloud** **Applications** | Top cloud applications from recent traffic. |
| **Top Applications** | The top applications used on the network, including application name, risk level, category, sessions (blocked and allowed), and bytes (sent and received). |
| **Top Browsing User** | Top browsing users from recent traffic. |
| **Cloud Applications** **Over Time by** **Sessions** | The historical sessions of cloud applications used on the network. |
| **Top Applications** **Over Time by** **Sessions** | The historical sessions of applications used on the network, including application name, risk level, category, sessions (blocked and allowed), and bytes (sent and received). |
| **Top Endpoint** **Applications** | The top applications used on the network, including application name, risk level, category, sessions (blocked and allowed), and bytes (sent and received). Only available in a Fabric ADOM. |
| **Website Browsing** **Over Time by** **Sessions** | The historical websites browsing sessions from recent traffic. |
| **Browsing User** **Over Time by** **Bandwidth** | The historical browsing users from recent traffic. |

<!-- page 146 -->

### ZTNA

ZTNA includes the following widgets:

| **Statistics** | The number of blocked sessions, users, and devices. |
|---|---|
| **Connection Attempts** | The number of connection attempts allowed and blocked. |
| **Devices** | The number of devices connected and blocked. |
| **ZTNA Device Tags** | The number of ZTNA device tags. |
| **User Overview** | The number of high risk users, including a summary of the top high risk users. |
| **Known Devices with Failed** **Posture Check** | The number of known devices with a failed posture check by user. |
| **Bandwidth Trends** | Bandwidth trends. |
| **Top Users by Connections** | Top users by number of connections, allowed and blocked. |
| **Private Apps Access** | A list of private apps, including their number of allowed and blocked connections. |
| **Public Cloud Business Apps** **Access** | A list of public cloud business apps, including their number of allowed and blocked connections. |
| **Users** | The number of users connected and blocked. |
| **Policy Overview** | The number of violated policies, including a summary of the top violated policies. |
| **Private & Public Applications** **Access Failure History** | Private and public app access failures. |
| **CASB Apps Access** | A list of CASB apps, including their number of allowed and blocked sessions. |

<!-- page 147 -->

### VPN

VPN includes the following widgets:

| **Top Dialup VPN** | The users accessing the network using SSL or IPsec over a VPN tunnel. |
|---|---|
| **VPN Site-to-Site** | The names of VPN tunnels with Internet protocol security (IPsec) that are accessing the network. |

### Traffic Shaping Monitor

This dashboard monitors the traffic shaping information in FortiGate logs. It includes the following widgets:

| **Bandwidth** | The bandwidth of traffic shapers over time. Mouse over the line chart to display the bandwidth at a specific time. |
|---|---|
| **Top Applications** **and Traffic** **Shaping** | The total traffic by application. Mouse over the stacked bar chart to display a summary of application traffic and dropped bytes for that application. Click a bar in the chart to display the user information for that application in a table view. This view includes a summary of the application traffic, including the number of sessions and bytes (sent/received) by user. This widget displays the top five applications by default. |
| **Dropped Bytes** **Over Time Per** **Shaper** | The total dropped bytes per shaper. Mouse over the line chart to display a summary of dropped bytes per shaper at a specific time. Click a shaper in the legend to hide/unhide it in the line chart. Greyed-out shapers in the legend are hidden in the line chart. Click *More details* to display the traffic shaping policy hits information in a table view. This table includes the total sessions and bytes (sent/received) by shaping policy. |

### Endpoints

Endpoints includes the following widgets:

| **Top Endpoint** **Vulnerabilities** | Vulnerability information about FortiClient endpoints including vulnerability name and CVE ID. |
|---|---|
| **Top Endpoint** **Vulnerabilities** **(FortiClient)** | Vulnerability information about FortiClient endpoints including vulnerability name and CVE ID. Only available in a Fabric ADOM. |
| **Top Endpoint** **Devices with** **Vulnerabilities** | Vulnerability information about FortiClient endpoints including source IP address and device. |
| **Top Endpoint** **Devices with** **Vulnerabilities** **(FortiClient)** | Vulnerability information about FortiClient endpoints including source IP address and device. Only available in a Fabric ADOM. |
| **User** **Vulnerabilities** **Summary** | User vulnerabilities summary. |
| **All Endpoints** | All endpoints. |
| **All Endpoints** **(FortiClient)** | All endpoints. |
| **Top Endpoint** **Threats** | Top threats from all endpoints. |
| **Top Endpoints** **Applications** | Top applications from all endpoints. Only available in a Fabric ADOM. |

<!-- page 148 -->

### Endpoints (FortiClient)

Endpoints (FortiClient) includes the following widgets:

| **Top Endpoint** **Vulnerabilities** **(FortiClient)** | Vulnerability information about FortiClient endpoints including vulnerability name and CVE ID. Only available in a Fabric ADOM. |
|---|---|
| **Endpoint Devices** | Information about FortiClient endpoints including source IP address, device, and vulnerabilities. Only available in a Fabric ADOM. |
| **All Endpoints** **(FortiClient)** | All endpoints. |

### Traffic (FortiDDOS)

Traffic (FortiDDOS) includes the following widgets:

| **Top Source** **(FortiDDoS)** | Top source IP addresses from recent traffic. Only available in a Fabric ADOM. |
|---|---|
| **Top Destination** **(FortiDDoS)** | Top destination IP addresses from recent traffic. Only available in a Fabric ADOM. |
| **Top Type** **(FortiDDoS)** | Top types from recent traffic. Only available in a Fabric ADOM. |

<!-- page 149 -->

### Traffic (FortiFirewall)

Traffic (FortiFirewall) includes the following widgets:

| **Top Sources** | The highest network traffic by source IP address and interface, sessions (blocked and allowed), threat score (blocked and allowed), and bandwidth (sent and received). |
|---|---|
| **Top** **Country/Region** | The historical network traffic by country/region, sessions, bandwidth, or threat score. |
| **Top Policy Hits** | Top policy hits from recent traffic. |
| **Top Destinations** | Top destinations from recent traffic by bandwidth or sessions. |
| **Traffic Over Time** **by Sessions** | The historical destinations from recent traffic. |
| **Policy Hits Over** **Time by** **Bandwidth** | The historical policy hits from recent traffic. |
| **User Data Flow** | Bandwidth breakdown of top user destination country/region or application usage. |

### Applications & Websites (FortiClient)

Applications & Websites (FortiClient) includes the following widgets:

| **Application** | The top applications used on the network, including application name, risk level, category, sessions (blocked and allowed), and bytes (sent and received). Only available in a Fabric ADOM. |
|---|---|
| **Website** | Top website domains from recent traffic. Only available in a Fabric ADOM. |

### VPN (FortiFirewall)

VPN (FortiFirewall) includes the following widgets:

| **Top Dialup VPN** | The users accessing the network using SSL or IPsec over a VPN tunnel. |
|---|---|
| **VPN Site-to-Site** | The names of VPN tunnels with Internet protocol security (IPsec) that are accessing the network. |

### FortiClient Software Inventory

FortiClient Software includes the following widget:

<!-- page 150 -->

| **FortiClient** **Software** **Inventory** | The total number of apps installed, top apps, new apps installed, top apps by installs, and top hosts by number of apps. |
|---|---|

### FortiMail

FortiMail includes the following widgets:

| **Statistics History** | The statistics history from FortiMail that displays the summary of total messages and spam in the selected time period. Place your mouse over a line in the chart to view a tooltip which includes the total messages and total spam for the corresponding date and time. |
|---|---|
| **Top Sender by** **Categories** | The top email, virus, and spam senders in the selected time period. Place your mouse over a bar in the graph to view a tooltip which includes the sender, count, size, virus count, and spam count. This widget may be viewed by *Count*, *Size*, *Virus Count*, and *Spam Count*. |
| **Top Recipient by** **Categories** | The top email, virus, and spam recipients in the selected time period. Place your mouse over a bar in the graph to view a tooltip which includes the recipient, count, size, virus count, and spam count. This widget may be viewed by *Count*, *Size*, *Virus Count*, and *Spam Count*. |
| **Threat Statistics** | The summary of spam and virus mail in the selected time period. Place your mouse over a bar in the graph to view a tooltip which includes the date/time, classifier, and count. This widget may be viewed by *Count* and *Size*. This widget can be also be displayed as a donut chart which includes charts for total mail, virus mail, and spam mail. |
| **Mail Statistics** | The summary of email messages where the FortiMail detected viruses, spam, or neither in the selected time period. Place your mouse over a bar in the graph to view a tooltip which includes the date/time, classifier, and count. This widget may be viewed by *Count*, *Size*, *Scan Speed*, and *Transfer Speed*. |
| **Outbreak** **Statistics** **(FortiSandbox)** | The summary of the number of email messages that the FortiSandbox unit is scanning in the selected time period. Email messages are tracked as either clean, containing a malicious file, or containing a malicious URL. Place your mouse over a bar in the graph to view a tooltip which includes the date/time, clean, malicious file, and malicious URL. This widget requires a FortiSandbox. |
| **Statistics** **Summary** | The summary of spam, viruses, and not spam in the selected time period, including the classifier details per category, the corresponding total number of every classifier, the subtotal number, the subtotal percentage of every category, and the total number of all emails. |

<!-- page 151 -->

### FortiProxy

FortiProxy includes the following widgets:

| **Top Proxy Sources** | Top proxy sources by number of sessions. |
|---|---|
| **Top Proxy** **Destinations** | Top proxy destinations by number of sessions. |
| **Top Website** **Domains** | Top website domains by number of sessions. |
| **Top Threats** **Destinations** | Top threat destinations by threat level. |
| **Top Threats** | Top threats by threat level. |
| **Top Applications** | Top applications by risk. |
| **Top DLP Events** | Top DLP events by number of incidents. |

### SD-WAN Network

The *SD-WAN > Network* monitor includes the following widgets:

| **SD-WAN** **Bandwidth** **Overview** | The bandwidth of the SD-WAN network over time. This widget displays a line chart of the sent/received rate (bps) in the selected time period for SD-WAN members interfaces. |
|---|---|
| **SD-** **WAN Performance** **Status** | The SD-WAN performance status comparison with interfaces. Mousing over the scatter chart displays the status for health checks and member interface in a tooltip. The colors (red, orange, yellow, and green) indicate the different percentage of a member's interface or health check. Click on a scatter chart to view additional details. |
| **Top SD-WAN** **SLA Issues** | The top SD-WAN SLA issues. The *Sort By: Speed* option in this widget requires event logs generated by speed tests from FortiOS 7.4.0 or higher. |
| **SD-WAN Events** | This widget displays a table chart for SD-WAN event logs which have a level higher than notice (warning, error, etc.) within the selected time period. |
| **SD-WAN** **Interfaces** | The information for SD-WAN interfaces and ADVPN shortcut interfaces. *Latency*, *Jitter*, and *Packet Loss* metrics are available. |
| **Audio MOS Score** | The MOS score by interface. Mousing over the chart displays a summary of the MOS score and VoIP quality at that point. The interface must have a performance SLA with MOS enabled to display in the chart. |
| **Speed Test** | The upload and download speeds for all tests run on SD-WAN interfaces through a specified time. This widget requires event logs generated by speed tests from FortiOS 7.4.0 or higher. |
| **Health Check** **Status** | This widget dynamically creates a child-widget for each health check where a line chart of latency, jitter, and packet loss in the selected time period for SD-WAN interfaces is displayed. |

<!-- page 152 -->

To update the *Refresh Interval*, click the settings icon at the top of the widget, and then select a value from the dropdown. To filter a chart, click a key in the legend.

### SD-WAN Application

The *SD-WAN > Application* monitor includes the following widgets:

| **Application** **Performance** **Overview** | A table view for application performance, including the following columns: • *Application Name* • *Latency (ms)* • *Jitter (ms)* • *Packet Loss (%)* • *TCP Retransmission* • *SYN/ACK Retransmission* Double-click a row in the table to drill down for further information about the application. This drill down includes the following widgets: • *Latency Overview*: a line chart displaying total response time, server response time, and network response time. • *Connection Stability*: a line chart displaying jitter, original packet jitter, and reply packet jitter. • *Retransmission*: a stacked bar chart displaying the original, reply, SYN, and SYN- ACK retransmission by time. • *Reliability Monitor*: a bar chart displaying the packet loss, original packet loss, and reply packet loss percentages as well as the original TCP reset and reply TCP reset. |
|---|---|
| **SD-WAN Rules** **Utilization** | The SD-WAN rule traffic utilization by interface and application. |
| **SD-WAN** **Utilization by** **Application** | The share of bandwidth utilization by application for each WAN link. |
| **Application** **Bandwidth** **Utilization** | The total bandwidth from all applications as well as the bandwidth per-SD- WAN interface. This widget can be viewed in a sanky chart or table chart format. |
| **Per-Application** **Performance** | The performance for the selected application based on chosen metric. You can select an application in the widget's *Application* dropdown menu. *Latency*, *Jitter*, *Packet Loss*, and *Bandwidth* metrics are available. |
| **Global-Application** **Performance** | The global application performance for the selected metric. *Latency*, *Jitter*, and *Packet Loss* metrics are available. |

<!-- page 153 -->

To update the *Refresh Interval*, click the settings icon at the top of the widget, and then select a value from the dropdown. To filter a chart, click a key in the legend.

### SD-WAN Summary

The *SD-WAN > Summary* monitor includes the following widgets:

| **SD-WAN Health** **Overview** | The SD-WAN devices' status. |
|---|---|
| **Top SD-** **WAN SLA Issues** | The SD-WAN SLA issues. The *Sort By: Speed* option in this widget requires event logs generated by speed tests from FortiOS 7.4.0 or higher. |
| **Top SD-WAN** **Applications** | The SD-WAN devices' top applications. |
| **SD-WAN Top** **Device** **Throughput** | The SD-WAN devices' throughput. |
| **Top SD-WAN** **Talkers** | The SD-WAN devices' top talkers. |
| **Speed Test By** **Bandwidth** | The combined upload and download speeds for all tests run on SD-WAN interfaces on each device. This widget requires event logs generated by speed tests from FortiOS 7.4.0 or higher. |
| **Speed Test** **Summary** | The upload and download speeds for all tests run on SD-WAN interfaces through the specified time period on selected devices. This widget requires event logs generated by speed tests from FortiOS 7.4.0 or higher. |

To update the *Refresh Interval*, click the settings icon at the top of the widget, and then select a value from the dropdown. To filter a chart, click a key in the legend.

### WiFi

WiFi includes the following widgets:

| **Authorized APs** | The names of authorized WiFi access points on the network. |
|---|---|
| **Top Rogue APs** | The top SSID (service set identifiers) of unauthorized WiFi access points on the network. Hover the cursor over data points to see the SSID and total live time. |
| **Top SSID** | The top SSID (service set identifiers) of authorized WiFi access points on the network. Hover the cursor over data points to see the SSID and bytes (sent and received). |
| **Top SSID Over** **Time by** **Bandwidth** | The historical SSID (service set identifiers) traffic of authorized WiFi access points on the network. |
| **WiFi Clients** | The top WiFi access points on the network by bandwidth/sessions. |

<!-- page 154 -->

### IoT

IoT includes the following widget:

| **IoT Inventory** | The total number of IoT devices installed. This includes summaries for the new IoT apps installed, top IoT apps, top IoT users, and top IoT by number of hosts. |
|---|---|

### Fabric State of Security

Security Fabric includes the following widgets.

The information for this dashboard is available after you create a Security Fabric group in FortiGate and add it in FortiAnalyzer. The Security Fabric can be selected in the settings options for each widget.

| **Security Fabric** **Rating Report** | A report showing the security rating details of connected Security Fabric devices. Click a milestone to drill down and hover the cursor over data points to see more details. |
|---|---|
| **Security Fabric** **Score** | The current and historical Security Fabric scores. The Historical Security Fabric Scores pane displays your Security Fabric score over time and how it compares to the industry average and the industry score range. You can hide the Historical Security Fabric Scores pane. |
| **Security Fabric** **Topology** | A topology map showing the logical structure of connected Security Fabric devices. |
| **Best Practices** **Overview** | Overview of the device best practices across regions of North America, Latin America, EMEA, and APAC. |

### Local System Performance

This dashboard monitors the system performance of the FortiAnalyzer unit running FortiView. It includes the following widgets:

| **Multi Core CPU** **Usage** | The usage status of a multi-core CPU. |
|---|---|
| **Insert Rate vs** **Receive Rate** | The number of logs received vs the number of logs actively inserted into the database, including the maximum and minimum rates. |
|  | • Receive rate: how many logs are being received. • Insert rate: how many logs are being actively inserted into the database. If the insert rate is higher than the log receive rate, then the database is rebuilding. The lag is the number of logs waiting to be inserted. |
| **CPU & Memory** **Usage** | The usage status of the CPU and memory. |
| **Disk I/O** | The disk *Transaction Rate* (I/Os per second), *Throughput* (KB/s), or *Utilization* (%). The *Transaction Rate* and *Throughput* graphs also show the maximum and minimum disk activity. |
| **Receive Rate vs** **Forwarding Rate** | The number of logs received vs the number of logs forwarded out, including the maximum and minimum rates. • Receive rate: how many logs are being received. • Forward rate: how many logs are being forwarded out. |
| **Resource Usage** **Average** | Overview of average resource usage history across all devices. |
| **Resource Usage** **Peak** | Overview of peak resource usage history across all devices. |
| **Failed** **Authentication** **Attempts** | Top unauthorized connections from recent traffic. |
| **System Events** | Top system events from recent traffic. |
| **Admin Logins** | Top admin logins from recent traffic. |

<!-- page 155 -->

## Using the monitors dashboard

FortiView monitors contain widgets that provide network and security information. Use the controls in the dashboard toolbar to work with a dashboard.

| **Add Widget** | Add widgets from the list available. |
|---|---|
| **Edit Layout** | Remove, resize, or move widgets on a predefined dashboard. |
| **Devices** | Select the devices to include in the widget data. The device list will also include a Security Fabric if available. To select a Security Fabric, you need to first create a Security Fabric group in FortiGate and add the Security Fabric group in FortiAnalyzer. |
| **Time Period** | Select a time period from the dropdown menu, or set a custom time period. |
| **Dark Mode** | Enable/disable dark mode. Dark mode shows a black background for the widgets in the dashboard. |
| **Refresh** | Refresh the data in the widgets. |
| **Hide Side-menu or** **Show Side-menu** | Using the main toolbar, you can hide or show the tree menu on the left. In a typical SOC environment, the side menu is hidden and dashboards are displayed in full screen mode. |

<!-- page 156 -->

Use the controls in the widget title bar to work with widgets.

| **Settings icon** | Change the settings of the widget. Widgets have settings applicable to that widget, such as how many of the top items to display, *Time Period*, *Refresh Interval*, and *Chart* *Type*. |
|---|---|
| **View different** **chart types** | Some widget settings let you choose different chart types such as the *Disk I/O* and *Top* *Countries* widget. You can add these widgets multiple times and set each widget to show a different chart type. |
| **Hide or show a** **data type** | For widgets that show different data types, click a data type in the title bar to hide or show that data type in the graph. For example, in the *Insert Rate vs Receive Rate* widget, click *Receive Rate* or *Insert* *Rate* in the title bar to hide or show that data. In the *Disk I/O* widget, click *Read* or *Write* in the title bar to hide or show that data type. |
| **View more details** | Hover the cursor over a widget’s data points to see more details. |
| **View a narrower** **time period** | Some widgets have buttons below the graph. Click and drag the buttons to view a narrower time period. |
| **Zoom in and out** | For widgets that show information on a map such as the *Top Threat Destinations* widget, use the scroll wheel to change the zoom level. Click and drag the map to view a different area. |

## Customizing the monitors dashboard

You can add any widget to a custom or predefined dashboard. You can also move, resize, or remove widgets. You cannot rename or delete a predefined dashboard. To reset a predefined dashboard to its default settings, open the dashboard and click *Edit Layout > Reset Layout*.

**To create a dashboard:**

**1.** In *FortiView*, click the menu icon for *Custom Views*. Mouse-over *Custom Views* to display the menu icon. **2.** From the shortcut menu, click *Create New*. **3.** Specify the *Name* and whether you want to create a blank dashboard or use a template. If you select *From Template*, specify which predefined dashboard you want to use as a template. **4.** Click *OK*. The new dashboard appears in the tree menu. **5.** Select widgets to include on the dashboard, and click *Save Changes*.

**To display Security Fabric in Monitor:**

**1.** Create a Security Fabric in FortiGate. **2.** Add the Security Fabric in FortiAnalyzer.

<!-- page 157 -->

**3.** Go to *FortiView > Fabric Devices > Fabric State of Security*. **4.** Select the Security Fabric from the *Devices* menu.

**To add a widget:**

**1.** Select the predefined or custom dashboard where you want to add a widget. **2.** Click *Add Widget* to see a list of available widgets. Select the widget(s) you would like to add. Some widgets can only be added when their corresponding log type is enabled in the ADOM, for example, the *Top Threats* widget requires that *Traffic* logs are enabled. Widgets that cannot be added appear in gray and include an information icon indicating what logs must be present in the ADOM before the widget can be added to the dashboard.

**3.** When you have finished adding widgets, click *Save Changes* to close the *Add Widget* pane.

## Creating custom widgets

Custom widgets can be created and added to custom dashboards in *FortiView > Monitors*.

**To create a custom widget:**

**1.** Go to *FortiView > Custom View* and select a previously configured custom dashboard. **2.** Click *Add Widget*. For information on creating and managing dashboards, see Customizing the monitors dashboard on page 156 **3.** Scroll to the *Custom Widgets* field and click *Add Widget*. The *Custom Widget Dashboard* opens.

<!-- page 158 -->

**4.** Configure the following information for your widget.

| **Name** | Enter a name for the widget. |
|---|---|
| **Data Source** | Select a data source for the widget. The following data sources are available: • soc-sources • soc-destinations • soc-threats • soc-sdwan-stats |
| **Time Frame** | Select the time frame. You can specify a custom time frame by clicking *Custom...*, choosing the start and end date, and clicking *Apply*. |
| **Chart Type** | Choose how the data is presented in the widget from one of the following options: • Bar Chart • Line Chart • Pie Chart • Donut Chart |
| **X Axis** | Select the source type for the X axis. The sources available for selection depend on the data source selected. X Axis is only available when the chart type is Bar or Line. |
| **Y Axis** | Select the source type for the Y axis. The sources available for selection depend on the data source selected. Y Axis is only available when the chart type is Bar or Line. |
| **Category** | Select the data category. The categories available for selection depend on the data source selected. |
|  | Category is only available when the chart type is Pie or Donut. |
| **Value** | Select the data value. The values available for selection depend on the data source selected. Value is only available when the chart type is Pie or Donut. |
| **Show Top** | Select the number of results that are displayed in the widget. Options include the top 10, 20, 50, and 100 results. |

<!-- page 159 -->

**5.** Click *Preview* to preview the widget based on the information selected. **6.** Click *Create* to save your changes. After the widget has been created, you can select it in the *Add Widget* window to add it to your dashboard. For information on managing your dashboard, see Using the monitors dashboard on page 155.

**To edit a custom widget:**

**1.** In any custom dashboard, click *Add Widget*. **2.** Right-click on the custom widget that you want to edit, and click *Edit* **3.** Edit the widget's settings, and click *Update*.

**To delete a custom widget:**

**1.** In any custom dashboard, click *Add Widget*. **2.** Right-click on the custom widget that you want to delete, and click *Delete*.
