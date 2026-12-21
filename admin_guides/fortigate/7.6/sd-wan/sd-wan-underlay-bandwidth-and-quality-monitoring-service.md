---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "SD-WAN"
title: "SD-WAN Underlay Bandwidth and Quality Monitoring service"
pages: [1176, 1243]
---

# SD-WAN Underlay Bandwidth and Quality Monitoring service

<!-- page 1176 -->

The SD-WAN Underlay Bandwidth and Quality Monitoring Service bundles a set of tools and services designed to enhance the experience of deploying SD-WAN on the FortiGate. The tools can be sorted into two categories:

- Application performance and configuration on page 1176

- Speed tests on page 1194

## Application performance and configuration

Fortinet’s SD-WAN solution includes several features designed to improve network visibility and simplify setup. The FortiGuard performance SLA database streamlines SLA creation by offering hundreds of preconfigured thresholds for popular SaaS and cloud services, helping reduce setup time and errors while optimizing application performance. Application Performance Monitoring provides end-to-end visibility into user experience by passively analyzing TCP metrics, enabling quick identification of network bottlenecks and issues. To facilitate rapid deployment and utilization of the above features, a guided underlay setup wizard walks users through provisioning steps using Fortinet best practices.

| **Service** | **Overview** | **License** |
|---|---|---|
| Application performance monitoring | Provides passive monitoring of common TCP metrics for each application and calculates application-level network performance metrics over multiple traffic sessions. | Requires a valid SD-WAN Underlay and Application Monitoring license. |
| **Service** | **Overview** | **License** |
| SD-WAN Setup wizard | Step through the configurations needed to provision a basic SD-WAN setup, including interface, networking, performance SLA, and SD-WAN rule settings | Requires a valid SD-WAN Underlay and Application Monitoring license. |
| FortiGuard SLA database for SD- WAN performance SLA | Includes popular SaaS and Internet destinations, as well as recommended settings that you can select as probe servers for SD-WAN Performance SLA configurations | Requires a valid SD-WAN Underlay and Application Monitoring license. |

<!-- page 1177 -->

### Application performance monitoring

FortiOS includes application performance monitoring (APM), which passively monitors common TCP metrics for each application and calculates application-level network performance metrics over multiple traffic sessions.

By leveraging these APM metrics, administrators can:

- Pinpoint latency and find issues quicker and proactively.

- Troubleshoot application performance through detailed network metrics.

- Simplify configuration and management of applications.

- Monitor trends over time of business-critical end user applications within your FortiGate LAN environment.

Starting in FortiOS 7.6.4, an SD-WAN passive health check does not need to be configured for APM to work.

**Considerations**

- When `app-monitor` is enabled in a firewall policy, NPU offloading for the firewall policy is automatically disabled.

- You can display TCP metrics using the `diagnose sys session list` command, or you can view traffic logs in the CLI or GUI.

- SD-WAN traffic steering remains independent from the measured TCP session metrics.

The new metrics include:

| **Metric** | **Description** |
|---|---|
| **Server Response Time** | Latency between the time a packet is sent from the origin and the time a response is sent back from the destination (milliseconds). |
| **Network Transfer Time** | Latency between the time a packet is sent to the origin and the time to get a response from the origin (milliseconds). Also known as TCP connection time. |
| **Latency** | Overall latency between origin and destination (milliseconds). |
| **Metric** | **Description** |
| RTT Sample | Number of sessions used to determine server response time, network transfer time, and latency metrics. |
| Origin Jitter | Jitter at the origin (milliseconds). |
| Reply Jitter | Jitter at the destination (milliseconds). |
| **Jitter** | Jitter between origin and destination (milliseconds). |
| Origin Packet Loss | Packet loss at the origin (percentage). |
| Reply Packet Loss | Packet loss at the destination (percentage). |
| **Packet Loss** | Overall packet loss between origin and destination (percentage). |
| Retransmission Sample | Number of sessions used to determine packet loss and retransmission metrics. |
| Origin Retransmission | Total number of retransmits that occurred in the origin to the destination traffic flow. |
| Reply Retransmission | Total number of retransmits that occurred in the destination to the origin traffic flow. |
| SYN Retransmission | Total number of SYN retransmits that occurred from the origin. |
| SYN-ACK Retransmission | Total number of SYN-ACK retransmits that occurred from the origin. |
| Origin Reset | Total number of origin resets that occurred. |
| Reply Reset | Total number of destination resets that occurred. |

<!-- page 1178 -->

The main network metrics used to quantify application-level performance are latency, jitter, and packet loss.

- Latency is the delay in seconds for packets to travel across the network, measured in milliseconds.

- Jitter is the variation in delay in seconds for packets to travel across the network, measured in milliseconds.

- Packet loss is the percentage of packets from the origin that fail to arrive at the destination when attempting to travel across the network.

**To enable passive monitoring of applications:**

```
config firewall policy
    edit <entry>
        set app-monitor enable
        set passive-wan-health-measurement enable
    next
end
```

### Example

In this example, SD-WAN is configured with a zone named virtual-wan-link, and it contains two members (vlan100 and vd1-p1). A firewall policy is configured for the SD-WAN zonemetrics with application performance monitoring from the PC to a server.

<!-- page 1179 -->

**To configure SD-WAN:**

**1.** Configure SD-WAN:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "vd1-p1"
        next
        edit 2
            set interface "vlan100"
            set gateway 172.16.206.2
        next
    end
    config service
        edit 1
            set name "1"
            set dst "all"
            set src "172.16.205.0"
            set priority-members 1 2
        next
    end
end
```

**2.** Identify the preferred interface: In this example `vd1-p1` is the preferred SD-WAN member.

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 2
  Gen(1), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(manual)
  Members(2):
    1: Seq_num(1 vd1-p1 virtual-wan-link), alive, selected
    2: Seq_num(2 vlan100 virtual-wan-link), alive, selected
  Src address(1):
        172.16.205.0-172.16.205.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

<!-- page 1180 -->
**3.** Configure a firewall policy for the SD-WAN zone to monitor traffic from the PC: In this example, the `dstintf` option is set to the SD-WAN zone (`virtual-wan-link`), the `srcaddr` option identifies the PC (172.16.205.0), and application performance monitoring is enabled.

```
config firewall policy
    edit 1
        set name "APM"
        set srcintf "any"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr "172.16.205.0"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set app-monitor enable
        set passive-wan-health-measurement enable
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set application-list "g-default"
        set logtraffic all
        set auto-asic-offload disable
    next
end
```

**4.** As traffic passes from the PC through FortiGate to the server, TCP traffic is measured and logged, and you can view a session list:

```
# diagnose sys session list
session info: proto=6 proto_state=11 duration=172 expire=3577 timeout=3600 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ tun_id=172.16.209.2/0.0.0.0 vlan_cos=0/255
state=log may_dirty f00 f02 app_valid
statistic(bytes/packets/allow_err): org=59961/864/1 reply=2663311/2103/1 tuples=2
tx speed(Bps/kbps): 2/0 rx speed(Bps/kbps): 3/0
orgin->sink: org pre->post, reply pre->post dev=15->115/115->15
gwy=172.16.209.2/172.16.205.100
hook=pre dir=org act=noop 172.16.205.100:51128->172.16.202.2:22(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.202.2:22->172.16.205.100:51128(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=1 pol_uuid_idx=843 auth_info=0 chk_client_info=0 vd=0
serial=00006eb8 tos=ff/ff app_list=6000 app=16060 url_cat=0
sdwan_mbr_seq=1 sdwan_service_id=1
rpdb_link_id=ff000001 ngfwid=n/a
tcp_srt=240 tcp_nrt=0 tcp_org_rtrs=17 tcp_rpl_rtrs=273 tcp_syn_rtrs=0 tcp_syn_ack_rtrs=0 tcp_
rst=00
npu_state=0x1041001 no_offload
no_ofld_reason:
                 disabled-by-policy non-npu-intf
total session: 1
```

<!-- page 1181 -->
**5.** View detailed application performance metrics in SD-WAN logs:

```
# execute log display
1: date=2025-03-06 time=09:40:33 eventtime=1741210833244790449 tz="+1200" logid="0113022941"
type="event" subtype="sdwan" level="information" vd="root" logdesc="SDWAN application
performance metrics via kernel" eventtype="Application Performance Metrics" appid=16091
interface="vd1-p1" serverresponsetime="162.0" networktransfertime="0.0" latency="162.0"
rttsample=5 originjitter="0" replyjitter="100" jitter="100.0" originpktloss="21.8"
replypktloss="2.6" packetloss="3.7" retransample=6 originretransmission=13
replyretransmission=17 synretransmission=0 synackretransmission=0 originreset=0 replyreset=0
msg="Application Performance Metrics via kernel"
```

To interpret this log: the application 16091 - Telnet is experiencing a latency of 162 ms on 5 session samples. Some packet losses were experienced in both origin and reply directions, leading to some retransmissions. Details are listed in the table.

| **Metric** | **Value** |
|---|---|
| **Server Response Time (ms)** | 162.0 |
| **Network Transfer Time (ms)** | 0.0 |
| **Latency (ms)** | 162.0 |
| RTT Sample | 5 |
| Origin Jitter (ms) | 0 |
| Reply Jitter (ms) | 100 |
| **Jitter (ms)** | 100.0 |
| Origin Packet Loss (%) | 21.8 |
| Reply Packet Loss (%) | 2.6 |
| **Packet Loss (%)** | 3.7 |
| Retransmission Sample | 6 |
| Origin Retransmission | 13 |
| Reply Retransmission | 17 |
| **Metric** | **Value** |
| SYN Retransmission | 0 |
| SYN-ACK Retransmission | 0 |
| Origin Reset | 0 |
| Reply Reset | 0 |

<!-- page 1182 -->

### SD-WAN Setup wizard

The *SD-WAN Setup* wizard helps you configure the following settings for a simple SD-WAN setup:

- Interface The wizard supports a maximum of two interfaces.

- Networking

- Performance SLA

- SD-WAN Rule

After completing the wizard, configure a default static route for the newly created SD-WAN interface.

FortiGate requires a valid SD-WAN Underlay and Application Monitoring license before the SD-WAN Setup wizard is visible.

See also FortiGuard SLA database for SD-WAN performance SLA on page 1189.

### Example

This example describes how to use the SD-WAN Setup wizard to create an SD-WAN configuration with one SD-WAN zone (named *Test*) and two SD-WAN members (*agg1* and *vlan100*). The wizard also guides you to complete the networking, performance SLA, and SD-WAN rule. After the wizard completes, configure a default static route for the SD-WAN interface.

<!-- page 1183 -->

**To use the SD-WAN Setup wizard to configure SD-WAN:**

**1.** Go to the *Network > SD-WAN > SD-WAN Zones* page to access the wizard:

- When no SD-WAN configuration exists, the following message is displayed. Click *Begin SD-WAN setup* *wizard* to access the wizard.

- When an SD-WAN configuration exists, click *Create New > SD-WAN Wizard* to access the wizard.

The *SD-WAN Setup* wizard opens on the *Interface* step. **2.** For the *Interface* step, identify a zone, and select one or two interfaces for the underlay: The selected interfaces become members of the SD-WAN zone. This example creates a zone named *Test* and uses two interfaces (*agg1* and *vlan100*). **a.** Set *SD-WAN Zone* to:

- *Use Existing* and select an existing SD-WAN zone. Or:

- *Create New* and type a name for the new SD-WAN zone. In this example, a new zone named *Test* is created.

<!-- page 1184 -->

**b.** Click *Add a new WAN underlay*, select an interface, and click *Apply*.

**c.** Click *Add a new WAN underlay* again, select an interface, and click *Apply*.

<!-- page 1185 -->

You have added two interfaces to the SD-WAN zone. **d.** Click *Next* to proceed to the *Networking* step. **3.** For the *Networking* step, set the gateway and priority for each interface, and click *Next*:

| Gateway | Select one of the following methods to assign a gateway IP address to the interface: • *Dynamic*: Select to leave the gateway undefined and proceed to the next screen. Can be used with interfaces set to use DHCP as a client. • *Specify*: Select to specify an IPv4 or IPv6 address for the gateway. |
|---|---|
| Cost | Used by the lowest-cost SLA strategy. The link with the lowest cost is chosen to pass traffic. The lowest possible cost is 0 |
| Fallback priority | Select one of the following methods to define the priority of SD-WAN members: • *Default*: Select to use the default, which is the same priority for all SD-WAN members. • *Specify*: Select to specify a priority for the SD-WAN member in the *Priority* box. The priority is used in the static route created for the SD-WAN member interface and in SD-WAN rules (including the implicit rule). When priority is used to determine the best route, the lower value takes precedence. |
| Priority | Available when *Fallback priority* is set to *Specify*. Specify a priority for the SD-WAN member (1 - 65535, default = 1). |

<!-- page 1186 -->

The wizard moves to the *Performance SLA* step. **4.** For the *Performance SLA* step, configure health-check for SD-WAN members, and click *Next*: Only the fields that you must set before you can proceed are described.

| Performance SLA | Select one of the following to choose how to define performance SLA: • *FortiGuard*: Select to use the FortiGuard SLA database. Select a predefined server from the *Server* list, and specify the protocol to use. • *Manual*: Select to manually define a server for the SLA. |
|---|---|

The wizard moves to the *Rule* step. **5.** For the *Rule* step, create a service rule, and click *Next*:

<!-- page 1187 -->

| Skip creation of SD-WAN rule and use implicit rule | Enable to use the implicit rule instead of creating an SD-WAN rule. |
|---|---|
| Interface selection strategy | Available when *Skip creation of SD-WAN rule and use implicit rule* is disabled. Specify how SD-WAN should select an interface: • *Best quality*: Select to use the interface with the best measured performance. • *Lowest cost (SLA)*: Select to use the interface that meets the defined performance SLA targets. When a tie occurs, the interface with the lowest assigned cost is selected. • *Maximize bandwidth*: Traffic is load balanced among interfaces that meet SLA targets. |

The wizard moves to the *Review* step. **6.** For the *Review* step, review the entries, and click *Apply* to create them:

| Zone | Displays the name of the SD-WAN zone that will be created. |
|---|---|
| Members | Displays the name of the interface members that will be added to the SD-WAN zone. |
| Performance SLA | Displays the name of the performance SLA configuration that will be used for the SD-WAN configuration. |
| Rule | Displays the name of the SD-WAN rule that will be used for the SD-WAN configuration |

<!-- page 1188 -->

The entries are created, and the wizard completes. **7.** Create a static route for the SD-WAN interface (that is the SD-WAN zone): **a.** Go to *Network > Static Routes*, and click *Create new*. **b.** Complete the options, and click *OK*.

**8.** Review the SD-WAN configuration: **a.** Go to *Network > SD-WAN > SD-WAN Zones*, and view the zone and members that you created.

**b.** On the *SD-WAN Rule* tab, view the rule that you created.

<!-- page 1189 -->

**c.** On the *Performance SLAs* tab, view the SLA configuration that you created.

### FortiGuard SLA database for SD-WAN performance SLA

A FortiGuard SLA database includes popular SaaS and Internet destinations as well as recommended settings that you can select as probe servers for SD-WAN Performance SLA configurations in the GUI or CLI.

In the GUI, go to *Network > SD-WAN > Performance SLA*, and click *Create New* to access the new database.

In the CLI, use the following options:

```
config system sdwan
    config health-check
        edit <health-check name>
            set fortiguard {enable | disable}
            set fortiguard-name <string>
        next
    end
end
```

| `fortiguard {enable \|` `disable}` | Enable/disable use of FortiGuard SLA database. |
|---|---|
| `fortiguard-name <string>` | Name of the predefined health-check target from the FortiGuard SLA database. |

The FortiGate requires a valid SD-WAN Underlay and Application Monitoring license before the FortiGuard SLA Database can be downloaded or updated.

See also SD-WAN Setup wizard on page 1182.

### Example

In this example, an SD-WAN performance SLA is configured to use the FortiGuard SLA database and its Amazon target.

<!-- page 1190 -->

**To configure a performance SLA in the GUI:**

**1.** Go to *Network > SD-WAN > Performance SLA*, and click *Create New*. The *New Performance SLA* pane is displayed. **2.** Set *Performance SLA* to *FortiGuard* to select the database, and set *SLA Target* to the *www.amazon.com* target from the database.

**3.** Complete the remaining options, and click *OK*. The configuration is displayed on the *Performance SLAs* pane. **4.** On the *Performance SLAs* pane, select the configuration to view the health-check status.

**To configure performance SLA in the CLI:**

**1.** Configure an SD-WAN health-check to use the SLA database and its Amazon target:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "agg1"
            set gateway 172.16.203.2
        next
        edit 2
            set interface "vlan100"
            set gateway 172.16.206.2
        next
    end
    config health-check
        edit "test"
            set fortiguard enable
            set fortiguard-name "Amazon"
            set server "www.amazon.com"
            set members 0
            config sla
                edit 1
                next
            end
        next
    end
end
```

<!-- page 1191 -->
**2.** Check the health status: In this example, the SLA database is enabled and Amazon is configured.

```
# diagnose sys sdwan
                      health-check
Health Check(test):
Seq(1 agg1): state(alive), packet-loss(1.000%), latency(55.557), jitter(1.245), mos(4.373),
bandwidth-up(999993), bandwidth-dw(999982), bandwidth-bi(1999975), sla_map=0x0
Seq(2 vlan100): state(alive), packet-loss(4.000%), latency(55.534), jitter(1.211), mos(4.372),
bandwidth-up(697383), bandwidth-dw(437492), bandwidth-bi(1134875), sla_map=0x0
```

**To view the performance SLA database in the CLI:**

**1.** View the SLA database version:

```
# diagnose autoupdate version
...
SLA Database
---------
Version: 1.00003
Contract Expiry Date: Wed Apr 30 2025
Last Updated using scheduled update on Mon Nov 25 09:46:47 2024
Last Update Attempt: Wed Nov 27 14:36:01 2024
Result: No Updates
Timezone Database
---------
Version: 1.0006
...
```

<!-- page 1192 -->
**2.** List the targets predefined by FortiGuard in the SLA database:

```
# diagnose sladb target-list
target-name:8X8
deprecated:0
sz_domain:6
target-name:ADP
deprecated:0
sz_domain:5
target-name:AOL
deprecated:0
sz_domain:9
target-name:AWS dynamodb
deprecated:0
sz_domain:27
target-name:AWS ec2
deprecated:0
sz_domain:27
target-name:AWS ecs
deprecated:0
sz_domain:27
target-name:AWS es
deprecated:0
sz_domain:27
target-name:AWS lambda
deprecated:0
sz_domain:27
...
```

**3.** List the domains under a specific target predefined by FortiGuard in the SLA database:

```
# diagnose sladb
                  domain-list ADP
domain-name:www.adp.com
desc:ADP (www.adp.com)
deprecated:0
sz_protocol:2
domain-name:ipay.adp.com
desc:Online payroll management and payment platform.
deprecated:0
sz_protocol:2
domain-name:workforcenow.adp.com
desc:Human resource management platform.
deprecated:0
sz_protocol:2
domain-name:globalview.adp.com
desc:Global HR management platform.
deprecated:0
sz_protocol:2
domain-name:mobile.adp.com
desc:Mobile app for ADP services.
deprecated:0
sz_protocol:2
```

<!-- page 1193 -->
**4.** List the protocols under a specific target and domain predefined by FortiGuard in the SLA database:

```
# diagnose sladb protocol-list ADP www.adp.com
target-name:ADP
domain-name:www.adp.com
        protocol: ping
        protocol: https
```

**5.** View the communication method between FortiGate and servers predefined by FortiGuard for SD-WAN health-checks.

```
# show system health-check-fortiguard
config system health-check-fortiguard
    edit "8X8"
        set server "www.8x8.com"
        set protocol https
    next
    edit "ADP"
        set server "www.adp.com"
    next
    edit "AOL"
        set server "www.aol.com"
    next
    edit "AWS dynamodb"
        set server "dynamodb.me-central-1.amazonaws.com"
    next
    edit "AWS ec2"
        set server "ec2.us-east-1.amazonaws.com"
    next
    edit "AWS ecs"
        set server "ecs.me-central-1.amazonaws.com"
    next
    edit "AWS es"
        set server "es.us-east-1.amazonaws.com"
    next
    edit "AWS lambda"
        set server "lambda.us-east-1.amazonaws.com"
    next
...
```

<!-- page 1194 -->
## Speed tests

Speed tests can be conducted either on-demand or according to a predetermined schedule, measuring upload and download speeds of up to 1 Gbps. The results of the tests can be used as reference for various applications, including the following:

- Configuring the estimated bandwidth of an interface, which can be employed in conjunction with various WAN intelligence strategies. See Using speed test results with SD-WAN on page 1233 for more information.

- Configuring the inbandwidth and outbandwidth of an interface for use in traffic shaping. See Using speed test results with traffic shaping on page 1235.

- Applying the speed test to dialup VPN tunnels in a hub and spoke deployment to conduct traffic shaping.

FortiOS offers a variety of methods for testing SD-WAN speed. The following table provides a brief overview of each method and guidance on when it might be most advantageous to use one method over the others.

| **Service** | **Overview** | **License** |
|---|---|---|
| CLI speed test on page 1196 | • Provides the most flexibility and options, which enables the speed test to operate with user- defined parameters. • Results can be used as reference to manually add to the interface's estimated bandwidth, or inbandwidth and outbandwidth. • Server is on the cloud, which is maintained by Fortinet. The nearest cloud servers are selected as the default server group to perform speed- test. • If the speed-test against a cloud server fails due to some issues, FortiGate will repeat the test in 5 minute intervals until it is successful or 30 minutes has elapsed. • The speed test can be run up to 10 times a day per licensed device. | Requires a valid SD-WAN Underlay and Application Monitoring license. |
| GUI speed test on page 1197 | • Downloads the speed test server list automatically. • Results can be added to the interface's estimated bandwidth with one click. • Results are automatically updated in the interface `measured-upstream-bandwidth` and `measured-downstream-bandwidth` fields. • Results can be used as a reference to manually configure an interface’s inbandwidth and outbandwidth. | Requires a valid SD-WAN Underlay and Application Monitoring license. |
| **Service** | **Overview** | **License** |
|  | • Easier to use. • Server is on the cloud, which is maintained by Fortinet. The nearest cloud servers are selected as the default server group to perform speed- test. • If the speed-test against a cloud server fails due to some issues, FortiGate will repeat the test in 5 minute intervals until it is successful or 30 minutes has elapsed. • The speed test can be run up to 10 times a day per licensed device. |  |
| Scheduled interface speed test on page 1198 | • Speed tests can be scheduled to run automatically. • Results are automatically updated in the interface `measured-upstream-bandwidth` and `measured-downstream-bandwidth` fields. • Results can be automatically applied to an interface's inbandwidth and outbandwidth, enabling dynamic QoS application. Minimum and maximum values may be applied to overwrite these results. • Possible to temporarily bypass the bandwidth limits set on the interface and configure custom maximum bandwidth limits. • Server is on the cloud, which is maintained by Fortinet. The nearest cloud servers are selected as the default server group to perform speed- test. • If the speed-test against a cloud server fails due to some issues, FortiGate will repeat the test in 5 minute intervals until it is successful or 30 minutes has elapsed. • The speed test can be run up to 10 times a day per licensed device. | Requires a valid SD-WAN Underlay and Application Monitoring license. |
| Hub and spoke speed tests on page 1199 | • Server is the spoke. • Tests initiated from the hub. • Results are cached for future use. • Results can be dynamically applied to the dialup tunnel for egress traffic shaping. • Results can be used as a reference to manually configure an interface’s inbandwidth and outbandwidth. | License not required. |
| **Service** | **Overview** | **License** |
| Speed test from spokes to hub | • Server is the hub. • Tests initiated from spokes, even when a spoke is behind a NAT device. • Results are cached on the spoke for future use and sent to the hub. • Results can be dynamically applied to the dialup tunnel for egress traffic shaping. • Results can be used as a reference to manually configure an interface’s inbandwidth and outbandwidth. | License not required. |

<!-- page 1195 -->

<!-- page 1196 -->

### CLI speed test

The speed test tool is compatible with iPerf3.6 with SSL support. It can test the upload bandwidth to the FortiGate Cloud speed test service. It can initiate the server connection and send download requests to the server. The tool can be run up to 10 times a day.

The FortiGate downloads the speed test server list. The list expires after 24 hours. One of the speed test servers is selected based on user input.

**To configure the speed test settings:**

```
config system speed-test-setting
    set latency-threshold <integer>
    set multiple-tcp-stream <integer>
end
```

| **Command** | **Description** |
|---|---|
| `latency-threshold <integer>` | Set the speed test threshold for the auto mode, in milliseconds (0 - 2000, default = 60). If the latency exceeds this threshold, the speed test will use the UDP protocol; otherwise, it will use the TCP protocol. |
| `multiple-tcp-stream` `<integer>` | Set the number of parallel client streams for the TCP protocol to run during the speed test (1 - 64, default = 4). |

**To download the server list of speed tests:**

**1.** Download the server list from FortiCloud:

```
# execute speed-test-server download
Download completed.
```

**2.** Verify the list:

```
# execute speed-test-server list
...
FTNT_CA_Toronto valid
        Host: 154.52.23.67 5200 fortinet
        ...
FTNT_CA_Vancouver valid
        Host: 154.52.20.6 5200 fortinet
        ...
FTNT_Global valid
        Host: 154.52.6.95 5203 fortinet
        ...
```

<!-- page 1197 -->
**To run the speed test:**

A speed test can be run with or without specifying a server. The system will automatically choose one server from the list and run the speed test. The test results are shown in the command terminal.

```
# execute speed-test <interface> <server> {Auto | TCP | UDP}
# diagnose netlink interface speed-test <interface> <server> {Auto | TCP | UDP}
```

See Speed test examples on page 1235 for a sample configurations.

### GUI speed test

An interface speed test can be manually performed on WAN interfaces in the GUI. The results of the test can be added to the interface's *Estimated bandwidth*. The estimated upstream and downstream bandwidths can be used in SD-WAN service rules to determine the best link to use when either load balancing or best quality strategies are selected. The tool can be run up to 10 times a day.

**To run an interface speed test on a WAN interface:**

**1.** Go to *Network > Interfaces*. **2.** Edit a WAN interface. The interfaces can be grouped by role using the grouping dropdown on the right side of the toolbar. **3.** Click *Execute speed test* in the right pane.

<!-- page 1198 -->

The CLI equivalent to running a speed test in the GUI is `execute speed-test <interface>`. **4.** When the test completes, click *OK* in the *Confirm* pane to apply the results to the estimated bandwidth. The results can also be applied later by clicking *Apply results to estimated bandwidth*. The speed test results are used to populate the *Estimated bandwidth* fields. **5.** Click *OK*.

The FortiGate must be connected to FortiGuard, and able to reach either the AWS or Google speed test servers.

### Scheduled interface speed test

The SD-WAN Underlay and Quality Monitoring service supports running a speed test based on a schedule. The test results are automatically updated in the interface `measured-upstream-bandwidth` and `measured-downstream-bandwidth` fields. These fields do not impact the interface inbound bandwidth, outbound bandwidth, estimated upstream bandwidth, or estimated downstream bandwidth settings. The tool can be run up to 10 times a day.

When the scheduled speed tests run, it is possible to temporarily bypass the bandwidth limits set on the interface and configure custom maximum or minimum bandwidth limits. These configurations are optional.

```
config system speed-test-schedule
    edit <interface>
        set mode {Auto | TCP | UDP}
        set schedules <schedule> ...
        set server-name <name>
        set update-inbandwidth enable {enable | disable}
        set update-outbandwidth enable {enable | disable}
        set update-inbandwidth-maximum <integer>
        set update-outbandwidth-maximum <integer>
        set retries <integer>
        set retry-pause <integer>
    next
end
```

<!-- page 1199 -->
| **Command** | **Description** |
|---|---|
| `mode {Auto \| TCP \| UDP}` | Set the protocol used for the speed test: • `Auto` (default): dynamically select TCP or UDP based on the speed test setting. • `UDP`: use UDP. • `TCP`: use TCP. |
| `schedules <schedule_name>` | Select the name of a firewall recurring schedule. |
| `server-name <name>` | Select the speedtest server from a list. Use show system speed-test-server to display the list. |
| `update-inbandwidth enable` `{enable \| disable}` | Enable/disable bypassing the interface's inbound bandwidth setting. |
| `update-outbandwidth enable` `{enable \| disable}` | Enable/disable bypassing the interface's outbound bandwidth setting. |
| `update-inbandwidth-maximum` `<integer>` | Set the maximum downloading bandwidth to be used in a speed test, in Kbps (0 - 16776000). |
| `update-outbandwidth-maximum` `<integer>` | Set the maximum uploading bandwidth to be used in a speed test, in Kbps (0 - 16776000). |
| `retries <integer>` | Maximum retry times for the same server when speed test fails. |
| `retry-pause <integer>` | Pause in seconds when switching servers due to speed failing. |

See Example 4 for a sample configuration.

### Hub and spoke speed tests

In an SD-WAN hub and spoke topology, connections between sites are typically made through VPN overlays. The hub usually acts as the VPN gateway with spokes connecting as dial-up VPN clients. In order to estimate the speed of the connection to each spoke, speed tests can be performed between the hub and each spoke. The results of the speed test can be used for egress traffic shaping on the VPN overlay tunnel. Hub and spoke speed test can only be used when ADVPN is enabled.

<!-- page 1200 -->

A speed test server can be enabled on the hub or spoke with custom speed-test listening ports. The test measures the speeds of the link to each spoke so that QoS can be applied on the hub to the egress traffic shaping profile assigned to the IPsec overlay tunnel interface and the respective tunnel. An egress-shaping profile can be applied to local, remote, or both local and remote IPsec tunnels or no IPsec tunnels. Tests can be in upload or download direction and support both TCP and UDP protocols.

Speed test results are cached for future use. When speed tests are initiated from the hub, the results are cached on the hub. When speed tests are initiated from the spoke, the results are cached on the spoke, but sent to the hub.

When a speed-test server is enabled on a hub or spoke, two speed test daemons are started and listen on different ports for different purposes:

- The controller speed test daemon listens on the IPsec overlay interfaces to assign an access token to each incoming speed test for authentication.

- The speed test daemon listens on the IPsec underlay interfaces to handle the speed tests.

Each incoming speed test request must present the obtained access token to prevent random, unauthorized requests. Otherwise, the connection is closed immediately. As such, speed test access must be enabled on both the underlay and the IPsec overlay tunnel interfaces.

```
config system interface
    edit <interface>
        set allowaccess speed-test [other access] ...
    next
end
```

If the IPsec tunnel has a configured `exchange-ip`, speed test access must also be configured on the associated interface, such as the loopback interface.

The speed test client can be a hub or a spoke and must have `system speed-test-schedule` configured and the `dynamic-server` setting enabled. The speed-test schedule initiates the test.

<!-- page 1201 -->

On the speed test client, specify whether and how to apply the test results in a shaping profile. The shaping profile must be configured in the phase1 interface before it can be used with a speed test.

```
config system speed-test-schedule
    edit <interface>
        set server-port <integer>
        set ctrl-port <integer>
        set update-shaper {disable | local | remote | both}
    next
end
```

| **Command** | **Description** |
|---|---|
| `server-port <integer>` | Specify the port number for the speed-test server used for speed tests (1 - 65535, default = 5201). |
| `ctrl-port <integer>` | Specify the port number for the controller on the speed-test server used for authentication (1 - 65535, default = 5200). |
| `update-shaper {disable \|` `local \| remote \| both}` | Set the egress shaper to use the speed test results: • `disable`: Disable updating the egress shaper (default). • `local`: Update the speed-test client egress shaper. • `remote`: Update the speed-test server egress shaper. • `both`: Update both the local and remote egress shapers. |

### CLI commands

**Enable the speed-test server:**

```
config system global
    set speedtest-server {enable | disable}
    set speedtestd-server-port <integer>
    set speedtestd-ctrl-port <integer>
end
```

| **Command** | **Description** |
|---|---|
| `speedtest-server {enable \|` `disable}` | Enable/disable the speed test server on the hub or spoke (default = disable).This enables iPerf in server mode, which listens on the default iPerf TCP port 5201. |
| `speedtestd-server-port` `<integer>` | Specify a custom port number (1024 - 65535, default = 5201) for the speed test daemon. The port is used to perform the speed test. |
| `speedtestd-ctrl-port` `<integer>` | Specify a custom port number (1024 - 65535. default = 5200) for the controller speed test daemon. The port is used to assign access tokens for authentication prior to performing the speed test. |

<!-- page 1202 -->

**Enable the speed test client:**

```
config system speed-test-schedule
     edit <interface>
        set dynamic-server {enable | disable}
        set ctrl-port <integer>
        set server-port <integer>
        set update-shaper {disable | local | remote | both}
     next
 end
```

| **Command** | **Description** |
|---|---|
| `<interface>` | The dial-up IPsec tunnel interface on the speed test client. The speed test client can be the hub or the spokes. |
| `dynamic-server {enable \|` `disable}` | Enable/disable the dynamic speed test server (default = disable). |
| `ctrl-port <integer>` | Specify the port number for the controller on the speed-test server used for authentication (1 - 65535, default = 5200). |
| `server-port <integer>` | Specify the port number for the speed-test server used for speed tests (1 - 65535, default = 5201). |
| `update-shaper {disable \|` `local \| remote \| both}` | Set the egress shaper to use the speed test results: • `disable`: Disable updating the egress shaper (default). • `local`: Update the speed-test client egress shaper. • `remote`: Update the speed-test server egress shaper. • `both`: Update both the local and remote egress shapers. |

To limit the maximum bandwidth used in the speed test, enable `set update-inbandwidth` and `set update-outbandwidth`. See Scheduled interface speed test on page 1198 for more information.

**Enable speed test access on both the underlay and the IPsec overlay tunnel interfaces on the speed test server:**

```
config system interface
    edit <interface>
        set allowaccess speed-test [other access] ...
    next
end
```

| **Command** | **Description** |
|---|---|
| `<interface>` | The dial-up IPsec tunnel interface on the speed test server. |
| `allowaccess {speed-test \|` `[other access]}` | Enable speed-test access on the underlay and IPsec overlay interfaces. |

<!-- page 1203 -->

**Allow an SD-WAN member on the spoke to switch routes when on speed test from the hub to spokes:**

```
config system sdwan
    set speedtest-bypass-routing {enable | disable}
    config neighbor
        edit <bgp neighbor>
            set mode speedtest
        next
    end
end
```

| **Command** | **Description** |
|---|---|
| `speedtest-bypass-routing` `{enable \| disable}` | Enable/disable bypass routing when doing a speed test on an SD-WAN member (default = disable). |
| `mode speedtest` | Use the speed test to select the neighbor. |

**Manually run uploading speed test on the physical interfaces of each tunnel of a dial-up IPsec interface:**

```
execute speed-test-ipsec <interface> <tunnel_name>
```

| **Command** | **Description** |
|---|---|
| `<interface>` | IPsec phase1 interface name. |
| `<tunnel_name>` | The tunnel name, or `all` for all tunnels. |

**Manually run a non-blocking uploading speed test:**

```
diagnose netlink interface speed-test-tunnel <interface> <tunnel_name>
```

**Debug and test commands:**

| `diagnose debug application speedtest` `<int>` | Enable debug of the speed test module in the forticron daemon. |
|---|---|
| `diagnose debug application speedtestd` `<int>` | Enable debug of the speed test server daemon. |
| `diagnose test application forticron 9` | List the scheduled speed tests. |
| `diagnose test application forticron 10` | Show the cached speed test results. |
| `diagnose test application forticron 11` | Write the cached speed test results to disk. |
| `diagnose test application forticron 12` | Load the speed test results from disk. |
| `diagnose test application forticron 99` | Cancel all pending speed tests. |

<!-- page 1204 -->

### Running speed tests from the hub to the spokes in dial-up IPsec tunnels

In this example, the hub is configured as a VPN dial-up server, and both of the spokes are connected to the hub. It is assumed that the VPN configuration is already done, with a dynamic gateway type and kernel device creation (`net-device`) disabled. Speed tests are configured on only one interface for the branch devices. Speed tests may be configured for all underlay interfaces, but care must be taken to avoid tests running at the same time when utilizing `speedtest-bypass-routing` to ensure there remains a viable path from Hub to Spokes.

The VPN interfaces and IP addresses are:

| **FortiGate** | **Interface** | **IP Address** |
|---|---|---|
| FGT_A (Hub) | hub-phase1 hub-phase11 | 10.10.100.254 10.10.100.253 |
| FGT_B (Spoke) | spoke11-p1 spoke12-p1 | 10.10.100.2 10.10.100.3 |
| FGT_D (Spoke) | spoke21-p1 spoke22-p1 | 10.10.100.4 10.10.100.5 |

A recurring speed test is configured that runs on the hub over the dial-up interfaces. The speed tests are performed over the underlay interface from the hub to the spoke. Each spoke is configured to operate as a speed test server and to allow the speed test to run on its underlay interface. The spokes establish a BGP peering with the hub (can be BGP per overlay or BGP on loopback) and advertises its loopback network to the hub. The specific configuration is only shown for FGT_B.

**To configure the spoke FortiGate (FGT_B) as a speed test server:**

**1.** Enable a speed test server with custom speed-test listening ports: A speed test server is enabled on the hub. Port 7000 will run speed tests, and port 6000 will be the controller used to issue access tokens for speed test authentication.

<!-- page 1205 -->

```
config system global
     set speedtest-server enable
     set speedtestd-ctrl-port 6000
     set speedtestd-server-port 7000
end
```

**2.** Allow speed tests on one underlay:

```
config system interface
    edit "port1"
        append allowaccess speed-test
    next
end
```

**3.** Allow speed tests on one overlay:

```
config system interface
    edit "hub-spoke11-p1"
        set allowaccess ping speed-test
        ...
        set interface "port1"
    next
end
```

**4.** Configure SD-WAN with bypass routing enabled for speed tests on member *spoke11-p1*:

```
config system sdwan
    set speedtest-bypass-routing enable
    config members
        edit 1
            set interface "spoke11-p1"
        next
        edit 2
            set interface "spoke12-p1"
        next
    end
    config neighbor
        edit "10.10.100.254"
            set member 1
            set mode speedtest
        next
       edit "10.10.100.253"
            set member 2
        next
    end
end
```

**5.** Configure BGP routing:

```
config router route-map
    edit "No_Speed-Test"
        config rule
            edit 1
                set action permit
            next
        end
    next
    edit "Start_Speed-Test"
        config rule
            edit 1
                set action deny
            next
        end
    next
end
config router bgp
    set as 65412
    config neighbor
        edit "10.10.100.254"
            set advertisement-interval 1
            set remote-as 65412
            set route-map-out "Start_Speed-Test"
            set route-map-out-preferable "No_Speed-Test"
        next
    end
    config network
        edit 1
            set prefix 2.2.2.2 255.255.255.255
        next
        edit 2
            set prefix 10.1.100.0 255.255.255.0
        next
    end
end
```

<!-- page 1206 -->
**Results**

**1.** Before the speed test starts, FGT_A can receive the route from FGT_B by BGP from both overlays:

```
# get router info routing-table bgp
Routing table for VRF=0
B
        2.2.2.2/32 [200/0] via 10.10.100.2 (recursive via 172.16.200.2, hub-phase1), 00:00:10
                        [200/0] via 10.10.100.3 (recursive via 172.16.200.3, hub-phase11), 00:00:10
B
        10.1.100.0/24 [200/0] via 10.10.100.2 (recursive via 172.16.200.2, hub-phase1),
00:00:10
                      [200/0] via 10.10.100.3 (recursive via 172.16.200.3, hub-phase11),
00:00:10
```

**2.** At the scheduled time, the speed test starts for the hub-phase1 interface from hub to spoke:

```
# diagnose test application forticron 9
Speed test schedules:
    Interface
                  Server
                             Update
                                       Up/Down-limit (kbps)
                                                                          Days
                                                                                      H:M
TOS
        Schedule
----------------------------------------------------------------------------------------------
-----------------------------
    hub-phase1
                  dynamic
                                                                          1111111
                                                                                     14:41
0x00
        speedtest_recurring
Active schedules:
        64002f: hub-phase1(port1) 172.16.200.2
                                                  hub-phase1_1
        64002e: hub-phase1(port1) 172.16.200.4
                                                  hub-phase1_0
```

<!-- page 1207 -->
The `diagnose debug application speedtest -1` command can be used on both the hub and spokes to check the speed test execution. **3.** While the speed test is running, FGT_A does not receive the route from FGT_B over that interface by BGP:

```
#
   get router info routing-table bgp
Routing table for VRF=0
B
        2.2.2.2/32 [200/0] via 10.10.100.3 (recursive via 172.16.200.3, hub-phase11), 00:00:20
B
        10.1.100.0/24 [200/0] via 10.10.100.3 (recursive via 172.16.200.3, hub-phase11),
00:00:20
```

**4.** Speed tests results can be dynamically applied to the dial-up tunnel for egress traffic shaping:

```
# diagnose vpn tunnel list
------------------------------------------------------
name=hub-phase1_0 ver=2 serial=c 172.16.200.1:0->172.16.200.4:0 tun_id=172.16.200.4 dst_
mtu=1500 dpd-link=on remote_location=0.0.0.0 weight=1
...
egress traffic control:
        bandwidth=737210(kbps) lock_hit=0 default_class=2 n_active_class=3
        class-id=2
                        allocated-bandwidth=73720(kbps)
                                                               guaranteed-bandwidth=73720
(kbps)
                        max-bandwidth=73720(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=low
                                        forwarded_bytes=52
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=3
                        allocated-bandwidth=221163(kbps)
                                                               guaranteed-bandwidth=221162
(kbps)
                        max-bandwidth=294883(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=medium
                                                forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=4
                        allocated-bandwidth=442325(kbps)
                                                               guaranteed-bandwidth=147441
(kbps)
                        max-bandwidth=442325(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=high
                                        forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
------------------------------------------------------
name=hub-phase1_1 ver=2 serial=d 172.16.200.1:0->172.16.200.2:0 tun_id=172.16.200.2 dst_
mtu=1500 dpd-link=on remote_location=0.0.0.0 weight=1
...
egress traffic control:
        bandwidth=726813(kbps) lock_hit=0 default_class=2 n_active_class=3
        class-id=2
                        allocated-bandwidth=72681(kbps)
                                                               guaranteed-bandwidth=72681
(kbps)
                        max-bandwidth=72681(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=low
                                        forwarded_bytes=123
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=3
                        allocated-bandwidth=218044(kbps)
                                                               guaranteed-bandwidth=218043
(kbps)
                        max-bandwidth=290725(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=medium
                                                forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=4
                        allocated-bandwidth=436087(kbps)
                                                               guaranteed-bandwidth=145362
(kbps)
                        max-bandwidth=436087(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=high
                                        forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
```

<!-- page 1208 -->
**5.** Speed test results can be cached, indexed, and written to disk:

```
# diagnose test application forticron 10
Speed test results:
1: vdom=root, phase1intf=hub-phase1, peer-id='spoke11-p1', bandwidth=737210, last_
log=1624226603
2: vdom=root, phase1intf=hub-phase1, peer-id='spoke21-p1', bandwidth=726813, last_
log=1624226614
# diagnose test application forticron 11
Write 2 logs to disk.
# diagnose test application forticron 12
load 2 results.
```

Disable then reenable the IPsec VPN tunnel and the cached speed test results can be applied to the tunnel again:

```
# diagnose vpn tunnel list
------------------------------------------------------
name=hub-phase1_0 ver=2 serial=c 172.16.200.1:0->172.16.200.4:0 tun_id=172.16.200.4 dst_
mtu=1500 dpd-link=on remote_location=0.0.0.0 weight=1
...
egress traffic control:
        bandwidth=737210(kbps) lock_hit=0 default_class=2 n_active_class=3
------------------------------------------------------
name=hub-phase1_1 ver=2 serial=d 172.16.200.1:0->172.16.200.2:0 tun_id=172.16.200.2 dst_
mtu=1500 dpd-link=on remote_location=0.0.0.0 weight=1
...
egress traffic control:
        bandwidth=726813(kbps) lock_hit=0 default_class=2 n_active_class=3
```

### Running speed tests from spokes to the hub in dial-up IPsec tunnels

In this hub and spoke example, the hub is configured as an IPsec VPN dial-up server with two IPsec tunnels, and each tunnel is connected to a spoke. The VPN interfaces and IP addresses are:

<!-- page 1209 -->

| **FortiGate** | **Interface** | **IP Address** |
|---|---|---|
| FGT_A (Hub) | hub-phase1 | 10.10.15.253 |
| FGT_B (Spoke) | spoke11-p1 | 10.10.15.2 |
| FGT_D (Spoke) | spoke21-p1 | 10.10.15.1 |

The hub (FGT_A) is configured as a speed-test server to listen on custom ports (6000 and 7000), and the spokes (FGT_B and FGT_D) are configured as speed-test clients. This setup allows speed tests to successfully perform when spokes are behind NAT devices. The results of the speed test will be applied to the hub-phase1 overlay tunnel(s) as specified by the speed-test clients.

The spokes are configured to initiate speed tests on a schedule on UDP. After the speed test completes, the results are sent to the hub, and the hub applies the results on its IPsec tunnels as egress traffic shaping. The results are also cached and can be used if an IPsec tunnel is disconnected and reconnected again.

**To configure the hub FortiGate (FGT_A) as the speed test server:**

**1.** Configure a shaping profile: In this example, the shaping profile is named profile_1.

```
config firewall shaping-profile
    edit "profile_1"
        set default-class-id 2
        config shaping-entries
            edit 1
                set class-id 2
                set priority low
                set guaranteed-bandwidth-percentage 10
                set maximum-bandwidth-percentage 10
            next
            edit 2
                set class-id 3
                set priority medium
                set guaranteed-bandwidth-percentage 30
                set maximum-bandwidth-percentage 40
            next
            edit 3
                set class-id 4
                set guaranteed-bandwidth-percentage 20
                set maximum-bandwidth-percentage 60
            next
        end
    end
end
```

<!-- page 1210 -->
Three classes are used in the profile for low, medium, and high priority traffic. Each class is assigned a guaranteed and maximum bandwidth as a percentage of the measured bandwidth from the speed test. **2.** Configure a shaping policy to assign certain traffic as a class ID: In this example, all traffic destined to the dialup tunnels are assigned class 3.

```
config firewall shaping-policy
    edit 2
        set service "ALL"
        set schedule "always"
        set dstintf "hub-phase1" "hub2-phase1"
        set class-id 3
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

**3.** Enable a speed test server with custom speed-test listening ports: A speed test server is enabled on the hub. Port 7000 will run speed tests, and port 6000 will be the controller used to issue access tokens for speed test authentication.

```
config system global
    ...
    set speedtest-server
enable
    set speedtestd-ctrl-port
6000
    set speedtestd-server-port 7000
end
```

**4.** Allow the speed test on the underlay:

```
  config system interface
     edit "port1"
         set ip 172.16.200.1 255.255.255.0
         set allowaccess ping https ssh snmp http telnet fgfm radius-acct probe-response fabric
  speed-test
         ...
    next
end
```

<!-- page 1211 -->
**5.** Allow the speed test on the overlay and use the shaping profile in the interface: In this example, speed tests are allowed on the overlay, and the shaping profile (profile_1) is used on the hub phase1 interface (port1).

```
config system interface
    edit "hub-
phase1"
        set ip 10.10.15.253 255.255.255.255
        set allowaccess ping speed-test
        set egress-shaping-profile "profile_1"
        ...
        set interface "port1"
    next
end
```

**To configure the first spoke FortiGate (FGT_B) as a speed test client:**

**1.** Configure `system speed-test-schedule`: The protocol mode is set to UDP. The custom controller port used for authentication is set to 6000, and the custom port used to run the speed tests is set to 7000. The shaping profile is set to remote.

```
config system speed-test-schedule
    edit "spoke11-p1"
        set mode UDP
        set schedules "1"
        set dynamic-server enable
        set ctrl-port 6000
        set server-port 7000
        set update-shaper remote
    next
end
```

**2.** Configure a recurring schedule for the speed tests: Schedule 1 is set to start at 08:37 every day of the week.

```
config firewall schedule recurring
    edit "1"
        set start 08:37
        set day sunday monday tuesday wednesday thursday friday saturday
    next
end
```

<!-- page 1212 -->
**To configure the second spoke FortiGate (FGT_D) as a speed test client:**

**1.** Configure a speed test schedule: The protocol mode is set to UDP. The custom controller port used for authentication is set to 6000, and the custom port used to run the speed tests is set to 7000. The shaping profile is set to remote.

```
config system speed-test-schedule
    edit "spoke21-p1"
        set mode UDP
        set schedules "1"
        set dynamic-server enable
        set ctrl-port 6000
        set server-port 7000
        set update-shaper remote
    next
end
```

**2.** Configure a recurring schedule for the speed tests: Schedule 1 is set to start at 08:37 every day of the week.

```
config firewall schedule recurring
    edit "1"
        set start 08:37
        set day sunday monday tuesday wednesday thursday friday saturday
    next
end
```

**To view the speed test results:**

**1.** After the speed test schedule runs, view the result on spoke FGT_B: On spoke FGT_B, authentication succeeds through port 6000, and the test runs on port 7000. UDP mode is used, and the test is successful.

```
# diagnose debug application speedtest -1
......
fcron_speedtest_ipsec_request_init()-464: root: spoke11-p1(spoke11-p1) id=003900d5 fd=24, init
request=0.0.0.0:0 -> 10.10.15.253:6000, test=172.16.200.2:0 -> 172.16.200.1:7000: succeed.
......
[speedtest(2181)] start uploading test.
[speedtest(2181)] Connecting to host 172.16.200.1, port 7000
[speedtest(2181)] [ 26] local 172.16.200.2 port 17553 connected to 172.16.200.1 port 7000
[speedtest(2181)] [ ID] Interval
                                           Transfer
                                                       Bitrate
                                                                       Total Datagrams
[speedtest(2181)] [ 26]
                          0.00-1.00
                                      sec
                                            150 MBytes
                                                       1.26 Gbits/sec
                                                                       107570
[speedtest(2181)] [ 26]
                          1.00-2.00
                                      sec
                                            149 MBytes
                                                       1.25 Gbits/sec
                                                                       107120
[speedtest(2181)] [ 26]
                          2.00-3.00
                                      sec
                                            149 MBytes
                                                       1.25 Gbits/sec
                                                                       107030
[speedtest(2181)] [ 26]
                          3.00-4.00
                                      sec
                                            149 MBytes
                                                       1.25 Gbits/sec
                                                                       107210
[speedtest(2181)] [ 26]
                          4.00-5.00
                                      sec
                                            149 MBytes
                                                       1.25 Gbits/sec
                                                                       107260
[speedtest(2181)] [ ID] Interval
                                           Transfer
                                                       Bitrate
                                                                       Jitter
                                                                                 Lost/Total
Datagrams
[speedtest(2181)] [ 26]
                          0.00-5.00
                                      sec
                                            747 MBytes
                                                       1.25 Gbits/sec
                                                                       0.000 ms
                                                                                 0/536190
(0%)
      sender
[speedtest(2181)] [ 26]
                          0.00-5.00
                                      sec
                                            271 MBytes
                                                        454 Mbits/sec
                                                                       0.000 ms
 341627/535995 (64%)
                      receiver
[speedtest(2181)] client(sender): bytes_recv=283777280, bytes_sent=782837400, sender_
time=5.000, recver_time=5.000
[speedtest(2181)] client(sender): up_speed:
                                             454 Mbits/sec
[speedtest(2181)]
[speedtest(2181)] speed test Done.
[speedtest(2181)] start downloading test.
[speedtest(2181)] Connecting to host 172.16.200.1, port 7000
[speedtest(2181)] Reverse mode, remote host 172.16.200.1 is sending
[speedtest(2181)] [ 26] local 172.16.200.2 port 7998 connected to 172.16.200.1 port 7000
[speedtest(2181)] [ ID] Interval
                                           Transfer
                                                       Bitrate
                                                                       Jitter
                                                                                 Lost/Total
Datagrams
[speedtest(2181)] [ 26]
                          0.00-1.00
                                      sec
                                           54.6 MBytes
                                                        458 Mbits/sec
                                                                       0.007 ms
                                                                                 70745/109978
(64%)
[speedtest(2181)] [ 26]
                          1.00-2.00
                                      sec
                                           54.8 MBytes
                                                        460 Mbits/sec
                                                                       0.008 ms
                                                                                 67547/106917
(63%)
[speedtest(2181)] [ 26]
                          2.00-3.00
                                      sec
                                           54.9 MBytes
                                                        460 Mbits/sec
                                                                       0.010 ms
                                                                                 67543/106940
(63%)
[speedtest(2181)] [ 26]
                          3.00-4.00
                                      sec
                                           54.8 MBytes
                                                        460 Mbits/sec
                                                                       0.006 ms
                                                                                 67636/107024
(63%)
[speedtest(2181)] [ 26]
                          4.00-5.00
                                      sec
                                           54.9 MBytes
                                                        460 Mbits/sec
                                                                       0.004 ms
                                                                                 67421/106842
(63%)
[speedtest(2181)] [ ID] Interval
                                           Transfer
                                                       Bitrate
                                                                       Jitter
                                                                                 Lost/Total
Datagrams
[speedtest(2181)] [ 26]
                          0.00-5.00
                                      sec
                                            750 MBytes
                                                       1.26 Gbits/sec
                                                                       0.000 ms
                                                                                 0/538540
(0%)
      sender
[speedtest(2181)] [ 26]
                          0.00-5.00
                                      sec
                                            274 MBytes
                                                        460 Mbits/sec
                                                                       0.004 ms
 340892/537701 (63%)
                      receiver
[speedtest(2181)] client(recver): bytes_recv=287341140, bytes_sent=786268400, sender_
time=5.000, recver_time=5.001
[speedtest(2181)] client(recver): down_speed:
                                               460 Mbits/sec
[speedtest(2181)]
[speedtest(2181)] speed test Done.
fcron_speedtest_notify_func()-1275: Speed test pid=2181 done
fcron_speedtest_on_test_finish()-1211: Test 3900d5 for 'spoke11-p1' succeed with up=454043,
down=459694
fcron_speedtest_save_results()-1144: Write logs to disk: succ=1, fail=0
fcron_speedtest_sync_results()-1172: Sync cached results to secondary devices.
```

<!-- page 1213 -->
**2.** After the speed test schedule runs, view the result on the spoke FGT_D: On spoke FGT_D, authentication succeeds through port 6000, and the test runs on port 7000. UDP mode is used, and the test is successful.

```
# diagnose debug application speedtest -1
......
fcron_speedtest_ipsec_request_init()-464: root: spoke21-p1(spoke21-p1) id=00380011 fd=25, init
request=0.0.0.0:0 -> 10.10.15.253:6000, test=172.16.200.4:0 -> 172.16.200.1:7000: succeed.
......
[speedtest(4309)] start uploading test.
[speedtest(4309)] Connecting to host 172.16.200.1, port 7000
[speedtest(4309)] [ 27] local 172.16.200.4 port 15349 connected to 172.16.200.1 port 7000
[speedtest(4309)] [ ID] Interval
                                           Transfer
                                                       Bitrate
                                                                       Total Datagrams
[speedtest(4309)] [ 27]
                          0.00-1.00
                                      sec
                                            148 MBytes
                                                       1.24 Gbits/sec
                                                                       105940
[speedtest(4309)] [ 27]
                          1.00-2.00
                                      sec
                                            148 MBytes
                                                       1.24 Gbits/sec
                                                                       105990
[speedtest(4309)] [ 27]
                          2.00-3.00
                                      sec
                                            147 MBytes
                                                       1.24 Gbits/sec
                                                                       105860
[speedtest(4309)] [ 27]
                          3.00-4.00
                                      sec
                                            148 MBytes
                                                       1.24 Gbits/sec
                                                                       105960
[speedtest(4309)] [ 27]
                          4.00-5.00
                                      sec
                                            148 MBytes
                                                       1.24 Gbits/sec
                                                                       106090
[speedtest(4309)] [ ID] Interval
                                           Transfer
                                                       Bitrate
                                                                       Jitter
                                                                                 Lost/Total
Datagrams
[speedtest(4309)] [ 27]
                          0.00-5.00
                                      sec
                                            738 MBytes
                                                       1.24 Gbits/sec
                                                                       0.000 ms
                                                                                 0/529840
(0%)
      sender
[speedtest(4309)] [ 27]
                          0.00-5.00
                                      sec
                                            271 MBytes
                                                        454 Mbits/sec
                                                                       0.000 ms
 335130/529650 (63%)
                      receiver
[speedtest(4309)] client(sender): bytes_recv=283999200, bytes_sent=773566400, sender_
time=5.000, recver_time=5.000
[speedtest(4309)] client(sender): up_speed:
                                             454 Mbits/sec
[speedtest(4309)]
[speedtest(4309)] speed test Done.
[speedtest(4309)] start downloading test.
[speedtest(4309)] Connecting to host 172.16.200.1, port 7000
[speedtest(4309)] Reverse mode, remote host 172.16.200.1 is sending
[speedtest(4309)] [ 27] local 172.16.200.4 port 19586 connected to 172.16.200.1 port 7000
[speedtest(4309)] [ ID] Interval
                                           Transfer
                                                       Bitrate
                                                                       Jitter
                                                                                 Lost/Total
Datagrams
[speedtest(4309)] [ 27]
                          0.00-1.00
                                      sec
                                           56.1 MBytes
                                                        471 Mbits/sec
                                                                       0.005 ms
                                                                                 70258/110574
(64%)
[speedtest(4309)] [ 27]
                          1.00-2.00
                                      sec
                                           56.0 MBytes
                                                        470 Mbits/sec
                                                                       0.006 ms
                                                                                 66496/106740
(62%)
[speedtest(4309)] [ 27]
                          2.00-3.00
                                      sec
                                           56.0 MBytes
                                                        470 Mbits/sec
                                                                       0.005 ms
                                                                                 66481/106736
(62%)
[speedtest(4309)] [ 27]
                          3.00-4.00
                                      sec
                                           56.1 MBytes
                                                        471 Mbits/sec
                                                                       0.007 ms
                                                                                 66403/106690
(62%)
[speedtest(4309)] [ 27]
                          4.00-5.00
                                      sec
                                           56.3 MBytes
                                                        473 Mbits/sec
                                                                       0.008 ms
                                                                                 65991/106454
(62%)
[speedtest(4309)] [ ID] Interval
                                           Transfer
                                                       Bitrate
                                                                       Jitter
                                                                                 Lost/Total
Datagrams
[speedtest(4309)] [ 27]
                          0.00-5.00
                                      sec
                                            749 MBytes
                                                       1.26 Gbits/sec
                                                                       0.000 ms
                                                                                 0/538110
(0%)
      sender
[speedtest(4309)] [ 27]
                          0.00-5.00
                                      sec
                                            281 MBytes
                                                        471 Mbits/sec
                                                                       0.008 ms
 335629/537194 (62%)
                      receiver
[speedtest(4309)] client(recver): bytes_recv=294284900, bytes_sent=785640600, sender_
time=5.000, recver_time=5.001
[speedtest(4309)] client(recver): down_speed:
                                               471 Mbits/sec
[speedtest(4309)]
[speedtest(4309)] speed test Done.
fcron_speedtest_notify_func()-1275: Speed test pid=4309 done
fcron_speedtest_on_test_finish()-1211: Test 380011 for 'spoke21-p1' succeed with up=454398,
down=470794
fcron_speedtest_save_results()-1144: Write logs to disk: succ=1, fail=0
fcron_speedtest_sync_results()-1172: Sync cached results to secondary devices.
```

<!-- page 1215 -->
**3.** After the speed test schedule runs, view the result on the hub (FGT_A):

The server side uses `speedtestd`, while the client side uses `speedtest`.

The speed test results are applied on hub-phase1_0 and hub_phase1_1 as egress traffic shaping.

```
# diagnose debug application speedtestd -1
......
[speedtest(2771)] [  7] local 172.16.200.1 port 7000 connected to 172.16.200.2 port 17553
......
[speedtest(2771)] [  7] local 172.16.200.1 port 7000 connected to 172.16.200.2 port 7998
......
[sptestd::ctrl(0377):root] set shaper: if=hub-phase1, tun=hub-phase1_0, sp=profile_1,
bw=459745
......
[speedtest(2771)] [  7] local 172.16.200.1 port 7000 connected to 172.16.200.4 port 15349
......
[speedtest(2771)] [  7] local 172.16.200.1 port 7000 connected to 172.16.200.4 port 19586
......
[sptestd::ctrl(0377):root] set shaper: if=hub-phase1, tun=hub-phase1_1, sp=profile_1,
bw=470855
......
```

**4.** Verify the result is cached on the spokes.

- On FGT_B, the speed test results are cached:

```
#
   diagnose test application forticron 10
Speed test results:
1: vdom=root, phase1intf=spoke11-p1, peer-id='172.16.200.1', up=454043, dw=459694,
time=12/13 12:32:19
```

- On FGT_D, the speed test results are cached:

```
#
    diagnose test application forticron 10
Speed test results:
1: vdom=root, phase1intf=spoke21-p1, peer-id='172.16.200.1', up=454398, dw=470794,
time=12/12 16:33:18
```

**5.** On the hub (FGT_A), verify the speed test results are applied to the hub's IPsec tunnels as egress traffic shaping: On hub-phase1_0 and hub-phase1_1, the correct traffic control is displayed.

<!-- page 1216 -->

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
......
------------------------------------------------------
name=hub-phase1_0 ver=2 serial=16 172.16.200.1:0->172.16.200.2:0 tun_id=10.10.15.1 tun_
id6=2000:10:10:15::1 dst_mtu=1500 dpd-link=on weight=1
bound_if=11 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none/74408 options[122a8]=npu rgwy-
chg frag-rfc
              run_state=0 role=primary accept_traffic=1 overlay_id=10
parent=hub-phase1 index=0
......
egress traffic control:
        bandwidth=459745(kbps) lock_hit=0 default_class=2 n_active_class=3
        class-id=2
                        allocated-bandwidth=45974(kbps)
                                                               guaranteed-bandwidth=45974
(kbps)
                        max-bandwidth=45974(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=low
                                        forwarded_bytes=86K
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=3
                        allocated-bandwidth=137923(kbps)
                                                               guaranteed-bandwidth=137923
(kbps)
                        max-bandwidth=183897(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=medium
                                                forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=4
                        allocated-bandwidth=275846(kbps)
                                                               guaranteed-bandwidth=91948
(kbps)
                        max-bandwidth=275846(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=high
                                        forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
------------------------------------------------------
name=hub-phase1_1 ver=2 serial=17 172.16.200.1:0->172.16.200.4:0 tun_id=10.10.15.2 tun_
id6=2000:10:10:15::2 dst_mtu=1500 dpd-link=on weight=1
bound_if=11 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none/74408 options[122a8]=npu rgwy-
chg frag-rfc
              run_state=0 role=primary accept_traffic=1 overlay_id=10
parent=hub-phase1 index=1
......
egress traffic control:
        bandwidth=470855(kbps) lock_hit=0 default_class=2 n_active_class=3
        class-id=2
                        allocated-bandwidth=47085(kbps)
                                                               guaranteed-bandwidth=47085
(kbps)
                        max-bandwidth=47085(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=low
                                        forwarded_bytes=81K
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=3
                        allocated-bandwidth=141256(kbps)
                                                               guaranteed-bandwidth=141256
(kbps)
                        max-bandwidth=188341(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=medium
                                                forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=4
                        allocated-bandwidth=282512(kbps)
                                                               guaranteed-bandwidth=94170
(kbps)
                        max-bandwidth=282512(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=high
                                        forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
```

<!-- page 1217 -->
### Hub learns egress shaping value from spoke over IKE

With peer egress shaping for IPsec tunnels enabled, IKE bandwidth negotiation is used for traffic shaping. This configuration is useful for large-scale SD-WAN deployments with thousands of sites using diverse connections (4G/5G, satellite, broadband).

A static configuration of per-tunnel egress shaping values on spokes is automatically communicated to hubs during IKEv2 negotiation. The hub then immediately applies persistent policing based on these spoke-defined values, ensuring consistent QoS for variable-connectivity scenarios.

```
config vpn ipsec phase1-interface
    edit <tunnel_name>
        set ike-version 2
        set peer-egress-shaping {enable | disable}
        set peer-egress-shaping-value <integer>
    next
end
```

| **Command** | **Description** |
|---|---|
| `peer-egress-shaping {enable` `\| disable}` | Enable/disable peer egress shaping. |
| `peer-egress-shaping-value` `<integer>` | Configure outbound bandwidth to use for peer egress shaping, in kbps (0 - 80000000, default = 0). |

NPU offloading for egress traffic shaping is not supported and must be disabled on the FortiGate that applies the shaping (the hub). Disabling NPU offloading affects throughput on the shaped tunnels.

### Example

In this hub-and-spoke SD-WAN example, a peer-egress-shaping-value is configured on the spoke, and the hub learns the value through IKE negotiations. Subsequently, the hub applies the shaping value to its shaping profile, which enforces egress traffic policing on the overlay tunnel to the spoke.

The IP addresses are:

<!-- page 1218 -->

| **FortiGate** | **Interface** | **IP Address** |
|---|---|---|
| Spoke | Port2 | 10.1.100.1 |

| Port1 | 172.16.200.1 |
|---|---|

| Hub | Port1 | 172.16.200.4 |
|---|---|---|

| Port2 | 192.168.5.4 |
|---|---|

This example assumes that routing between the hub and spoke LANs over the overlay is already configured, such as with BGP. For more information, see Routing overview on page 1386.

The basic configuration steps are:

**1.** Configure the hub: **a.** Configure IPsec VPN **b.** Configure SD-WAN **c.** Configure firewall policies **d.** Configure the shaping class **e.** Configure the shaping profile **f.** Apply the shaping profile to the hub's tunnel interface **2.** Configure the spoke: **a.** Configure IPsec VPN **b.** Configure SD-WAN **c.** Configure firewall policies

**Configure the hub**

**To configure IPsec VPN on the hub:**

```
config vpn ipsec phase1-interface
    edit "tospokes"
        set type dynamic
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set peer-egress-shaping enable
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set dpd on-idle
        set npu-offload disable
        set auto-discovery-sender enable
        set transport auto
        set ipv4-start-ip 100.100.100.10
        set ipv4-end-ip 100.100.100.20
        set ipv4-netmask 255.255.255.0
        set psksecret ******
        set dpd-retryinterval 60
    next
end
config vpn ipsec phase2-interface
    edit "tospokes"
        set phase1name "tospokes"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
end
```

<!-- page 1219 -->
**To configure SD-WAN on the hub:**

Add the hub-side overlay tunnel as an SD-WAN member in a zone.

```
config system sdwan
    set status enable
    config zone
        edit "overlay"
        next
    end
    config members
        edit 1
            set interface "tospokes"
            set zone "overlay"
        next
    end
end
```

**To configure firewall policies on the hub:**

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "overlay"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set srcintf "overlay"
        set dstintf "port2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 1220 -->
**To configure the shaping class on the hub:**

```
config firewall traffic-class
    edit 2
        set class-name "class_id_2"
    next
end
```

**To configure the shaping profile on the hub:**

```
config firewall shaping-profile
    edit "hub_spoke"
        set type policing
        set default-class-id 2
        config shaping-entries
            edit 1
                set class-id 2
                set guaranteed-bandwidth-percentage 100
                set maximum-bandwidth-percentage 100
            next
        end
    next
end
```

**To apply the shaping profile to the hub's tunnel interface:**

```
config system interface
    edit "tospokes"
        set egress-shaping-profile "hub_spoke"
        set outbandwidth 0
    next
end
```

When `peer-egress-shaping` is enabled in the phase 1 configuration, do not manually set the `outbandwidth` value on the tunnel interface. It is dynamically obtained from the `PEER_EGRESS_SHAPING_VALUE` for each tunnel, overrides any manually set value, and should be left at its default value of `0`.

**Configure the spoke**

**To configure IPsec VPN on the spoke:**

```
config vpn ipsec phase1-interface
    edit "tohub-d"
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device enable
        set peer-egress-shaping enable
        set peer-egress-shaping-value 500
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set auto-discovery-receiver enable
        set auto-discovery-shortcuts dependent
        set transport auto
        set remote-gw 172.16.200.4
        set psksecret ******
    next
end
config vpn ipsec phase2-interface
    edit "tohub-d"
        set phase1name "tohub-d"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set auto-negotiate enable
    next
end
```

<!-- page 1221 -->
**To configure SD-WAN on the spoke:**

Add the spoke-side overlay tunnel as an SD-WAN member in a zone.

```
config system sdwan
    set status enable
    config zone
        edit "overlay"
        next
    end
    config members
        edit 1
            set interface "tohub-d"
            set zone "overlay"
        next
    end
end
```

**To configure firewall policies on the spoke:**

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "overlay"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set srcintf "overlay"
        set dstintf "port2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 1222 -->
**Verification**

**1.** Verify that traffic can be sent from the spoke LAN to the hub LAN:

```
# ping 192.168.5.55
Pinging 192.168.5.55 with 32 bytes of data:
Reply from 192.168.5.55: bytes=32 time=2ms TTL=62
Reply from 192.168.5.55: bytes=32 time=2ms TTL=62
Reply from 192.168.5.55: bytes=32 time=1ms TTL=62
Reply from 192.168.5.55: bytes=32 time<1ms TTL=62
Ping statistics for 192.168.5.55:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 2ms, Average = 1ms
```

**2.** Check the hub tunnel shaping:

```
# diagnose vpn tunnel list | grep -A 5 "egress traffic control"
egress traffic control:
        bandwidth=500(kbps) lock_hit=0 default_class=2 n_active_class=1
        class-id=2
                        allocated-bandwidth=500(kbps)
                                                       guaranteed-bandwidth=500(kbps)
                        max-bandwidth=500(kbps)
                                                       current-bandwidth=1(kbps)
                        priority=high
                                        forwarded_bytes=1512
                        dropped_packets=0
                                                dropped_bytes=0
```

**3.** Confirm IKE negotiation on the hub:

```
# diagnose debug application ike -1
ike V=root:0:ac59d6f4e4dc005e/0000000000000000:6: responder received SA_INIT msg
ike V=root:0:ac59d6f4e4dc005e/0000000000000000:6: received notify type NAT_DETECTION_SOURCE_IP
ike V=root:0:ac59d6f4e4dc005e/0000000000000000:6: received notify type NAT_DETECTION_
DESTINATION_IP
ike V=root:0:ac59d6f4e4dc005e/0000000000000000:6: received notify type FRAGMENTATION_SUPPORTED
ike V=root:0:ac59d6f4e4dc005e/0000000000000000:6: received notify type AUTO_DISCOVERY_RECEIVER
ike V=root:0:ac59d6f4e4dc005e/0000000000000000:6: received notify type PEER_EGRESS_SHAPING
ike V=root:0:ac59d6f4e4dc005e/0000000000000000:6: incoming proposal:
ike V=root:0:ac59d6f4e4dc005e/0000000000000000:6: proposal id = 1:
...
ike V=root:0:tospokes:6: processing notify type NAT_DETECTION_SOURCE_IP
ike V=root:0:tospokes:6: processing NAT-D payload
ike V=root:0:tospokes:6: NAT not detected
ike V=root:0:tospokes:6: process NAT-D ike V=root:0:tospokes:6: processing notify type NAT_
DETECTION_DESTINATION_IP
ike V=root:0:tospokes:6: processing NAT-D payload
ike V=root:0:tospokes:6: NAT not detected ike V=root:0:tospokes:6: process NAT-D
ike V=root:0:tospokes:6: processing notify type FRAGMENTATION_SUPPORTED
ike V=root:0:tospokes:6: processing notify type AUTO_DISCOVERY_RECEIVER
ike V=root:0:tospokes:6: processing notify type PEER_EGRESS_SHAPING
ike V=root:0:tospokes:6: received peer egress shaping
ike V=root:0:tospokes:6: responder preparing SA_INIT msg
...
ike V=root:0:tospokes:6: processing notify type INITIAL_CONTACT
ike V=root:0:tospokes:6: processing notify type MESSAGE_ID_SYNC_SUPPORTED
ike V=root:0:tospokes:6: processing notify type PEER_EGRESS_SHAPING_VALUE
ike V=root:0:tospokes:6: received peer egress shaping value=500
ike V=root:0:tospokes:6: peer identifier IPV4_ADDR 172.16.200.1
ike V=root:0:tospokes:6: re-validate gw ID
ike V=root:0:tospokes:6: gw validation OK
...
```

<!-- page 1223 -->
**4.** Confirm IKE negotiation on the spoke:

```
# diagnose debug application ike -1
ike V=root:0:tohub-d:3: processing notify type FRAGMENTATION_SUPPORTED
ike V=root:0:tohub-d:3: processing notify type AUTO_DISCOVERY_SENDER
ike V=root:0:tohub-d:3: processing notify type PEER_EGRESS_SHAPING
ike V=root:0:tohub-d:3: received peer egress shaping
ike V=root:0:tohub-d:3: incoming proposal: ike V=root:0:tohub-d:3: proposal id = 1:
...
ike V=root:0:tohub-d:3: authentication succeeded
ike V=root:0:tohub-d:3: processing notify type MESSAGE_ID_SYNC_SUPPORTED
ike V=root:0:tohub-d:3: processing notify type INTERFACE_ADDR4
ike V=root:0:tohub-d:3: INTERFACE-ADDR4 100.100.100.4
ike V=root:0:tohub-d:3: processing notify type PEER_EGRESS_SHAPING_VALUE
ike V=root:0:tohub-d:3: received peer egress shaping value=0
ike V=root:0:tohub-d:3: processing notify type ADVPN_EXT_IP4
ike V=root:0:tohub-d:3: ext IP = 172.16.200.1
```

### Spoke learns egress shaping value from other spoke over ADVPN shortcut

With peer egress shaping for IPsec tunnels enabled, IKE bandwidth negotiation is used for traffic shaping. This configuration is useful for speed tests of large-scale SD-WAN deployments with thousands of sites using diverse connections (4G/5G, satellite, broadband).

ADVPN spoke-to-spoke shaping evaluates both the local and remote peers' egress shaping values and applies the lower of the two to optimize traffic flow. Additionally, this update enables the synchronization of the `peer-egress-shaping-value` during ADVPN shortcut reply messages sent to the shortcut initiator. Subsequently,

<!-- page 1224 -->

during the regular IPsec negotiation, the initiator shares its shaping value with the responder, allowing shaping to be applied accordingly.

```
config vpn ipsec phase1-interface
    edit <tunnel_name>
        set ike-version 2
        set peer-egress-shaping {enable | disable}
        set peer-egress-shaping-value <integer>
    next
end
```

| **Command** | **Description** |
|---|---|
| `peer-egress-shaping {enable` `\| disable}` | Enable/disable peer egress shaping. |
| `peer-egress-shaping-value` `<integer>` | Configure outbound bandwidth to use for peer egress shaping, in kbps (0 - 80000000, default = 0). |

NPU offloading for egress traffic shaping is not supported and must be disabled on the FortiGate applying the shaping.

### Example

This example shows the configuration of a hub with two spokes.

A peer-egress-shaping-value is configured on both Spoke 1 and Spoke 2, and the peer spoke learns the value through ADVPN's shortcut-reply. Subsequently, each spoke applies the egress bandwidth limit to their overlay tunnel.

The IP addresses are as follows:

<!-- page 1225 -->

| **FortiGate** | **Interface** | **IP adress** |
|---|---|---|
| Spoke1 | Port1 | 172.16.200.1 |
| Spoke1 PC | Port2 | 10.1.100.1 |
| Spoke2 | Port1 | 172.16.200.3 |
| Spoke2 PC | Port2 | 192.168.4.3 |
| Hub | Port1 | 172.16.200.4 |
| Hub PC | Port2 | 192.168.5.4 |

The configuration steps are:

**1.** Configure the Hub: **a.** Configure the IPsec VPN **b.** Configure the static route **c.** Configure the firewall policies **2.** Configure Spoke1: **a.** Configure the IPsec VPN **b.** Configure the static route **c.** Configure the firewall policies **d.** Configure the shaping class **e.** Configure the shaping profile **f.** Apply shaping profile to Spoke1’s tunnel interface **3.** Configure Spoke2: **a.** Configure the IPsec VPN **b.** Configure the static route **c.** Configure the firewall policies **d.** Configure the shaping class **e.** Configure the shaping profile **f.** Apply shaping profile to Spoke2’s tunnel interface

**To configure the hub:**

**1.** Configure the IPsec VPN:

```
config vpn ipsec phase1-interface
    edit "tospokes"
        set type dynamic
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set dpd on-idle
        set npu-offload disable
        set auto-discovery-sender enable
        set transport auto
        set ipv4-start-ip 100.100.100.10
        set ipv4-end-ip 100.100.100.20
        set ipv4-netmask 255.255.255.0
        set psksecret ******
        set dpd-retryinterval 60
    next
end
config vpn ipsec phase2-interface
    edit "tospokes"
        set phase1name "tospokes"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
end
```

<!-- page 1226 -->
**2.** Configure the static route:

```
config router static
    edit 1
        set device "tospokes"
    next
end
```

**3.** Configure the firewall policies:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "tospokes"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set srcintf "tospokes"
        set dstintf "port2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 3
        set srcintf "tospokes"
        set dstintf "tospokes"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 1227 -->
**To configure spoke1:**

**1.** Configure the IPsec VPN:

```
config vpn ipsec phase1-interface
    edit "tohub-d"
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set peer-egress-shaping enable
        set peer-egress-shaping-value 500
        set npu-offload disable
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set auto-discovery-shortcuts enable
        set auto-discovery-receiver enable
        set transport auto
        set remote-gw 172.16.200.4
        set psksecret ******
    next
end
config vpn ipsec phase2-interface
    edit "tohub-d"
        set phase1name "tohub-d"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set auto-negotiate enable
    next
end
```

**2.** Configure the static route:

```
config router static
    edit 1
        set device "tohub-d"
    next
end
```

**3.** Configure the firewall policies:

<!-- page 1228 -->

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "tohub-d"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set srcintf "tohub-d"
        set dstintf "port2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
end
```

**4.** Configure the shaping class:

```
config firewall traffic-class
    edit 2
        set class-name "class_id_2"
    next
end
```

**5.** Configure the shaping profile:

```
config firewall shaping-profile
    edit "spoke_spoke"
        set type policing
        set default-class-id 2
        config shaping-entries
            edit 1
                set class-id 2
                set guaranteed-bandwidth-percentage 100
                set maximum-bandwidth-percentage 100
            next
        end
    next
end
```

**6.** Apply shaping profile to Spoke1’s tunnel interface:

```
config system interface
    edit "tospokes"
        set egress-shaping-profile "hub_spoke"
    next
end
```

<!-- page 1229 -->
When configuring egress shaping on a tunnel interface, do not manually set the `outbandwidth` value. This value is dynamically obtained from the PEER_EGRESS_ SHAPING_VALUE for each tunnel and should be left at its default value of 0.

**To configure spoke2:**

**1.** Configure the IPsec VPN:

```
config vpn ipsec phase1-interface
    edit "tohub-d"
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set peer-egress-shaping enable
        set peer-egress-shaping-value 500
        set npu-offload disable
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set auto-discovery-receiver enable
        set auto-discovery-shortcuts dependent
        set transport auto
        set remote-gw 172.16.200.4
        set psksecret ******
    next
end
config vpn ipsec phase2-interface
    edit "tohub-d"
        set phase1name "tohub-d"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set auto-negotiate enable
    next
end
```

**2.** Configure the static route:

```
config router static
    edit 1
        set device "tohub-d"
    next
end
```

**3.** Configure the firewall policies:

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "tohub-d"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set srcintf "tohub-d"
        set dstintf "port2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 1230 -->
**4.** Configure the shaping class:

```
config firewall traffic-class
    edit 2
        set class-name "class_id_2"
    next
end
```

**5.** Configure the shaping profile:

```
config firewall shaping-profile
    edit "spoke_spoke"
        set type policing
        set default-class-id 2
        config shaping-entries
            edit 1
                set class-id 2
                set guaranteed-bandwidth-percentage 100
                set maximum-bandwidth-percentage 100
            next
        end
    next
end
```

**6.** Apply shaping profile to Spoke2’s tunnel interface:

```
config system interface
    edit "tospokes"
        set egress-shaping-profile "hub_spoke"
    next
end
```

<!-- page 1231 -->
**To verify the configuration:**

**1.** Verify that traffic can be send from Spoke1 to Spoke2:

```
# ping 192.168.4.3
Pinging 192.168.4.3 with 32 bytes of data:
Reply from 192.168.4.3: bytes=32 time=2ms TTL=62
Reply from 192.168.4.3: bytes=32 time=2ms TTL=62
Reply from 192.168.4.3: bytes=32 time=1ms TTL=62
Reply from 192.168.4.3: bytes=32 time<1ms TTL=62
Ping statistics for 192.168.4.3:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 2ms, Average = 1ms
```

**2.** Check Spoke1 tunnel shaping:

```
# diagnose vpn tunnel list | grep -A 5 "egress traffic control"
egress traffic control:
        bandwidth=500(kbps) lock_hit=1 default_class=2 n_active_class=1
        class-id=2
                        allocated-bandwidth=500(kbps)
                                                       guaranteed-bandwidth=500(kbps)
                        max-bandwidth=500(kbps)
                                                       current-bandwidth=1(kbps)
                        priority=high
                                        forwarded_bytes=84
                        dropped_packets=0
                                                dropped_bytes=0
```

**3.** Check Spoke2 tunnel shaping:

```
# diagnose vpn tunnel list | grep -A 5 "egress traffic control"
egress traffic control:
        bandwidth=500(kbps) lock_hit=0 default_class=2 n_active_class=1
        class-id=2
                        allocated-bandwidth=500(kbps)
                                                       guaranteed-bandwidth=500(kbps)
                        max-bandwidth=500(kbps)
                                                       current-bandwidth=1(kbps)
                        priority=high
                                        forwarded_bytes=824
                        dropped_packets=0
                                                dropped_bytes=0
```

**4.** Confirm IKE negotiation on Spoke1:

```
# diagnose debug application ike -1
ike V=root:0:tohub-d:7: received informational request
ike V=root:0:tohub-d:7: processing notify type SHORTCUT_REPLY
ike V=root:0:tohub-d: recv shortcut-reply 3150081142027665143
6cb78f05ef0079bc/11b6b9160e729839 172.16.200.3 to 10.1.100.11 0 psk 64 ppk 0 ver 2 mode 0 ext-
mapping 172.16.200.3:0, network-id 0/0 shaping=500
ike V=root:0:tohub-d: iif 48 192.168.4.33->10.1.100.11 0 route lookup oif 8 port2 gwy 0.0.0.0
ike V=root:0:tohub-d: shortcut-reply received from 172.16.200.3:500, local-nat=no, peer-nat=no
ike V=root:0:tohub-d:tohub-d: created connection: 0x55c5c21d3860 7 172.16.200.1-
>172.16.200.3:500. ike V=root:0:tohub-d: adding new dynamic tunnel for 172.16.200.3:500
ike V=root:0:tohub-d_0: tunnel created tun_id 172.16.200.3/::172.16.200.3 remote_location
0.0.0.0
ike V=root:0:tohub-d_0: added new dynamic tunnel for 172.16.200.3:500
ike V=root:0:tohub-d_0: shortcut selector added new 1 a203
...
ike V=root:0:tohub-d_0:10: initiator received AUTH msg
ike V=root:0:tohub-d_0:10: peer identifier IPV4_ADDR 172.16.200.3
ike V=root:0:tohub-d_0:10: auth verify done
ike V=root:0:tohub-d_0:10: initiator AUTH continuation
ike V=root:0:tohub-d_0:10: authentication succeeded
ike V=root:0:tohub-d_0:10: processing notify type MESSAGE_ID_SYNC_SUPPORTED
ike V=root:0:tohub-d_0:10: processing notify type INTERFACE_ADDR4
ike V=root:0:tohub-d_0:10: INTERFACE-ADDR4 100.100.100.11
ike V=root:0:tohub-d_0:10: processing notify type PEER_EGRESS_SHAPING_VALUE
ike V=root:0:tohub-d_0:10: received peer egress shaping value=500
ike V=root:0:tohub-d_0:10: established IKE SA 6cb78f05ef0079bc/11b6b9160e729839
ike V=root:0:tohub-d_0:10: auto-discovery receiver
ike V=root:0:tohub-d_0:10: auto-discovery 2
ike V=root:0:tohub-d_0:10: check peer route: if_addr4_rcvd=1, if_addr6_rcvd=0, mode_cfg=0
ike V=root:0:tohub-d_0:10: update peer route 0.0.0.0 -> 100.100.100.11
ike V=root:0:tohub-d_0: add peer static route 100.100.100.11 via 172.16.200.3 dev tohub-d_0
ike V=root:0:tohub-d: schedule auto-negotiate
...
```

<!-- page 1232 -->
**5.** Confirm IKE negotiation on Spoke2:

```
# diagnose debug application ike -1
ike V=root:0:tohub-d:7: processing notify type SHORTCUT_QUERY
ike V=root:0:tohub-d: recv shortcut-query 3150081142027665143
6cb78f05ef0079bc/0000000000000000 172.16.200.1 10.1.100.11:2048->192.168.4.33:0 0 psk 64 ppk 0
ttl 31 nat 0 ver 2 mode 0 network-id 0 ike V=root:0:tohub-d: iif 46 10.1.100.11->192.168.4.33
0 route lookup oif 8 port2 gwy 0.0.0.0 ike V=root:0:tohub-d: shortcut-query received from
172.16.200.1:500, local-nat=no, peer-nat=no
ike 0:6cb78f05ef0079bc/11b6b9160e729839:8: out FF
ike V=root:0:ff00000000000000/2100000000000000:f32a0000:8: sent
IKE msg (keepalive): 172.16.200.3:500->172.16.200.1:500, len=1, vrf=0,
id=ff00000000000000/2100000000000000:f32a0000, oif=7
ike V=root:0:tohub-d: send vwl advpn-info request (0x763f04e2) for intf tohub-d ike
V=root:0:tohub-d: send vwl request error: No such file or directory
ike V=root:0:tohub-d: send shortcut-reply 3150081142027665143
6cb78f05ef0079bc/11b6b9160e729839 172.16.200.3 to 10.1.100.11 0 psk 64 ppk 0 ver 2 mode 0
network-id 0/0 shaping=500
...
ike V=root:0:tohub-d:8: responder received AUTH msg
ike V=root:0:tohub-d:8: processing notify type INITIAL_CONTACT
ike V=root:0:tohub-d:8: processing notify type INTERFACE_ADDR4
ike V=root:0:tohub-d:8: INTERFACE-ADDR4 100.100.100.10
ike V=root:0:tohub-d:8: processing notify type MESSAGE_ID_SYNC_SUPPORTED
ike V=root:0:tohub-d:8: processing notify type PEER_EGRESS_SHAPING_VALUE
ike V=root:0:tohub-d:8: received peer egress shaping value=500
ike V=root:0:tohub-d:8: peer identifier IPV4_ADDR 172.16.200.1
ike V=root:0:tohub-d:8: auth verify done
ike V=root:0:tohub-d:8: responder AUTH continuation
ike V=root:0:tohub-d:8: authentication succeeded
ike V=root:0:tohub-d:8: responder creating new child
...
```

<!-- page 1233 -->
### Speed test usage

### Using speed test results with SD-WAN

The interface speed test can be used to populate the bandwidth values based on the results.

**To manually configure the upstream and downstream interface bandwidth values in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Edit a WAN interface. **3.** Input the results from the speed test in the *Estimated bandwidth* section, specifically into the appropriate *kbps Upstream* or *kbps Downstream* fields. **4.** Click *OK*.

Alternatively, use the GUI speed test on page 1197 to add the speed test results to the interface's estimated bandwidth with one click.

**To manually configure the upstream and downstream interface bandwidth values in the CLI:**

```
config system interface
    edit <interface>
        set estimated-upstream-bandwidth <speed in kbps>
        set estimated-downstream-bandwidth <speed in kbps>
    next
end
```

The populated bandwidth values can be employed in conjunction with various WAN intelligence strategies such as load balancing without SLA targets, load balancing with SLA targets, and best quality. These strategies are used to select an SD-WAN interface in SD-WAN service rules.

**Example**

In this example, SD-WAN interfaces, wan1 and wan2, are connected to two different internet service providers (ISPs), both providing access to the public internet. The preference is for Gmail services to use the link with the highest bandwidth.

<!-- page 1234 -->

**To apply speed test results to a best quality SD-WAN rule:**

**1.** Run theGUI speed test on page 1197 on wan1 and wan2: **a.** When the test is complete, click *OK* in the *Confirm* pane to apply the results to the estimated bandwidth. **2.** Add wan1 and wan2 as SD-WAN members, then add a policy and static route. See SD-WAN quick start on page 986 for more information. **3.** Configure the health check: **a.** Go to *Network > SD-WAN*, select the *Performance SLAs* tab, and click *Create New*. **b.** Enter a name for the performance SLA, such as *google*, and set the *Server* to *google.com*. See Health checks for more information. **c.** Click *OK*. **4.** Configure an SD-WAN rule to use best quality with bandwidth set as the quality criteria: **a.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **b.** Enter a name for the rule, such as *gmail*. **c.** Configure the following settings:

| **Internet service** | *Google-Gmail* |
|---|---|
| **Interface** **selection** **strategy** | *Best quality* |
| **Interface** **preference** | *wan1* and *wan2* |
| **Measured SLA** | *google* |
| **Quality criteria** | *Bandwidth* |

**d.** Click *OK*. **5.** Verify that the *Estimated bandwidth* values are used to select an SD-WAN interface in SD-WAN service rules. **a.** Verify the health check status:

```
# diagnose sys sdwan health-check status
Health Check(google):
Seq(1 wan1): state(alive), packet-loss(0.000%) latency(4.996), jitter(0.824), mos(4.401),
bandwidth-up(414400), bandwidth-dw(405115), bandwidth-bi(819515) sla_map=0x0
Seq(2 wan2): state(alive), packet-loss(0.000%) latency(4.634), jitter(0.340), mos(4.402),
bandwidth-up(443975), bandwidth-dw(699264), bandwidth-bi(1143239) sla_map=0x0
```

**b.** Verify the service rule 1 diagnostics:

```
# diagnose sys sdwan service4 1
Service(1): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
  Gen(1), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(priority), link-
cost-factor(bibandwidth), link-cost-threshold(10), health-check(google)
  Members(2):
    1: Seq_num(2 wan2 virtual-wan-link), alive, bibandwidth: 1143239Kbps, selected
    2: Seq_num(1 wan1 virtual-wan-link), alive, bibandwidth: 819506Kbps, selected
  Internet Service(1): Google-Gmail(65646,0,0,0,0)
```

<!-- page 1235 -->
Since wan2 has superior bandwidth, SD-WAN will prioritize Seq_num(2) over Seq_num(1), and wan2 will be utilized to route Gmail traffic. The bandwidth is automatically determined by the *Estimated bandwidth* values, which were populated by running a speed test in the GUI.

### Using speed test results with traffic shaping

The interface speed test can be used to populate the bandwidth values based on the results.

**To configure the outbandwidth value in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Edit an interface. **3.** In the *Traffic Shaping* section, enable *Outbound bandwidth* and enter the result obtained from the speed test’s uploading mode. **4.** Click *OK*.

**To configure the outbandwidth and inbandwidth values in the CLI:**

```
config system interface
    edit <interface>
        set outbandwidth <speed_in_kbps>
        set inbandwidth <speed_in_kbps>
    next
end
```

The populated bandwidth values can be used in conjunction with either an egress or ingress traffic shaping profile.

### Speed test examples

This topic includes examples that show various tests based on different modes (auto, TCP, UDP), latency thresholds, and test servers. Some test protocols and servers are manually configured, while others are chosen by the FortiGate.

<!-- page 1236 -->

These examples assume the FortiGate is connected to the internet, has a valid SD-WAN Underlay and Application Monitoring license, and has downloaded the server list of speed tests from FortiCloud. See CLI speed test on page 1196 for more information.

- Example 1: executing a speed test without specifying the interface, server, and mode

- Example 2: executing a speed test with a lower latency threshold setting

- Example 3: executing the speed test with diagnose netlink interface speed-test

- Example 4: executing the speed test according to the schedule

- Example 5: executing multiple speed tests with TCP and UDP connections

- Example 6: executing a manual speed test for debugging

### Example 1: executing a speed test without specifying the interface, server, and mode

Geographically, the Vancouver server (154.52.20.6) has the smallest latency (around 7 ms) to FGT_A, so it will be automatically selected for the speed test because the latency 7 ms to 154.52.20.6 is less than the default `latency-threshold` of 60 ms. Meanwhile, four TCP connections will be initiated to perform the test since the default `multiple-tcp-stream` is 4.

**To execute the speed test without specifying parameters:**

**1.** Configure the speed test settings:

```
config system speed-test-setting
    set latency-threshold 60
    set multiple-tcp-stream 4
end
```

**2.** Execute a ping to the closest test server, 154.52.20.6, to learn the latency for the connection:

```
# execute ping 154.52.20.6
PING 154.52.20.6 (154.52.20.6): 56 data bytes
64 bytes from 154.52.20.6: icmp_seq=0 ttl=50 time=7.5 ms
64 bytes from 154.52.20.6: icmp_seq=1 ttl=50 time=7.2 ms
64 bytes from 154.52.20.6: icmp_seq=2 ttl=50 time=7.1 ms
64 bytes from 154.52.20.6: icmp_seq=3 ttl=50 time=7.1 ms
64 bytes from 154.52.20.6: icmp_seq=4 ttl=50 time=9.1 ms
--- 154.52.20.6 ping statistics ---
5 packets transmitted, 5 packets received, 0% packet loss
round-trip min/avg/max = 7.1/7.6/9.1 ms
```

<!-- page 1237 -->
**3.** Run the speed test with no parameters:

```
# execute speed-test
Initializing speed test.
current vdom=root
Run in uploading mode.
Connecting to host 154.52.20.6, port 5203
[  7] local 172.16.200.1 port 21219 connected to 154.52.20.6 port 5203
[  9] local 172.16.200.1 port 21220 connected to 154.52.20.6 port 5203
[ 11] local 172.16.200.1 port 21221 connected to 154.52.20.6 port 5203
[ 13] local 172.16.200.1 port 21222 connected to 154.52.20.6 port 5203
[ ID] Interval
                         Transfer
                                      Bitrate
                                                     Retr
                                                           Cwnd
[  7]
        0.00-1.00
                    sec
                         22.4 MBytes
                                       188 Mbits/sec
                                                      17
                                                            140 KBytes
[  9]
        0.00-1.00
                    sec
                         9.71 MBytes
                                      81.4 Mbits/sec
                                                       6
                                                           73.5 KBytes
[ 11]
        0.00-1.00
                    sec
                         18.5 MBytes
                                       155 Mbits/sec
                                                      12
                                                            117 KBytes
...
[SUM]
        0.00-5.02
                    sec
                          321 MBytes
                                       536 Mbits/sec
                                                                     receiver
speed test Done.
Run in reverse downloading mode.
Connecting to host 154.52.20.6, port 5203
Reverse mode, remote host 154.52.20.6 is sending
[  7] local 172.16.200.1 port 21228 connected to 154.52.20.6 port 5203
[ 11] local 172.16.200.1 port 21229 connected to 154.52.20.6 port 5203
...
[SUM]
        0.00-5.00
                    sec
                          331 MBytes
                                       555 Mbits/sec
                                                                     receiver
speed test Done.
```

The tested upload/download speed for port1 is 536 Mbps/555 Mbps when connecting to the closest server with four TCP connections.

### Example 2: executing a speed test with a lower latency threshold setting

The `latency-threshold` setting is changed to 5 ms, which is less than the latency 7 ms to 154.52.20.6. When executing the speed test, one UDP connection will be initiated as expected.

**To execute the speed test with a lower latency threshold setting:**

**1.** Edit the speed test settings:

```
config system speed-test-setting
    set latency-threshold 5
end
```

**2.** Run the speed test:

<!-- page 1238 -->

```
# execute speed-test
Speed test quota for 7/19 is 4
current vdom=root
Run in uploading mode.
Connecting to host 154.52.20.6, port 5202
[  7] local 172.16.200.1 port 5315 connected to 154.52.20.6 port 5202
[ ID] Interval
                         Transfer
                                      Bitrate
                                                     Total Datagrams
[  7]
        0.00-1.00
                    sec
                          111 MBytes
                                       931 Mbits/sec
                                                     80337
[  7]
        1.00-2.00
                    sec
                          111 MBytes
                                       932 Mbits/sec
                                                     80476
[  7]
        2.00-3.00
                    sec
                          111 MBytes
                                       932 Mbits/sec
                                                     80451
[  7]
        3.00-4.00
                    sec
                          111 MBytes
                                       932 Mbits/sec
                                                     80460
[  7]
        4.00-5.00
                    sec
                          111 MBytes
                                       934 Mbits/sec
                                                     80640
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval
                         Transfer
                                      Bitrate
                                                     Jitter
                                                               Lost/Total Datagrams
[  7]
        0.00-5.00
                    sec
                          556 MBytes
                                       932 Mbits/sec
                                                     0.000 ms
                                                               0/402364 (0%)
                                                                              sender
[  7]
        0.00-5.04
                    sec
                          550 MBytes
                                       917 Mbits/sec
                                                     0.017 ms
                                                               3787/402339 (0.94%)
                                                                                    receiver
speed test Done.
Run in reverse downloading mode.
Connecting to host 154.52.20.6, port 5202
Reverse mode, remote host 154.52.20.6 is sending
[  7] local 172.16.200.1 port 19940 connected to 154.52.20.6 port 5202
[ ID] Interval
                         Transfer
                                      Bitrate
                                                     Jitter
                                                               Lost/Total Datagrams
[  7]
        0.00-1.00
                    sec
                         72.4 MBytes
                                       607 Mbits/sec
                                                     0.013 ms
                                                               59813/112240 (53%)
[  7]
        1.00-2.00
                    sec
                         70.9 MBytes
                                       595 Mbits/sec
                                                     0.015 ms
                                                               58130/109486 (53%)
[  7]
        2.00-3.00
                    sec
                         69.2 MBytes
                                       581 Mbits/sec
                                                     0.012 ms
                                                               60192/110329 (55%)
[  7]
        3.00-4.00
                    sec
                         71.3 MBytes
                                       598 Mbits/sec
                                                     0.012 ms
                                                               58107/109710 (53%)
[  7]
        4.00-5.00
                    sec
                         71.1 MBytes
                                       596 Mbits/sec
                                                     0.014 ms
                                                               58786/110260 (53%)
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval
                         Transfer
                                      Bitrate
                                                     Jitter
                                                               Lost/Total Datagrams
[  7]
        0.00-5.04
                    sec
                          764 MBytes
                                      1.27 Gbits/sec
                                                     0.000 ms
                                                               0/553023 (0%)
                                                                              sender
[SUM]
       0.0- 5.0 sec
                     2 datagrams received out-of-order
[  7]
        0.00-5.00
                    sec
                          355 MBytes
                                       595 Mbits/sec
                                                     0.014 ms
                                                               295028/552025 (53%)
                                                                                    receiver
speed test Done.
```

The tested upload/download speed for port1 is 917 Mbps/595 Mbps when connecting to the closest server with one UDP connection.

### Example 3: executing the speed test with diagnose netlink interface speed-test

After running this diagnose command, the results are recorded in the interface settings for reference as `measured-upstream-bandwidth` and `measured-downstream-bandwidth`.

**To execute the speed test:**

```
# diagnose netlink interface speed-test port1 FTNT_CA_Vancouver TCP
speed-test test ID is b0066
...
```

<!-- page 1239 -->
**To view the interface settings:**

```
show system interface port1
config system interface
    edit "port1"
        ...
        set measured-upstream-bandwidth 735682
        set measured-downstream-bandwidth 746573
        set bandwidth-measure-time 1689811319
        ...
    next
end
```

### Example 4: executing the speed test according to the schedule

In this example, a speed test is configure to occur within a three hour window, with a specific server group selected to prioritize that server (the default is `FTNT_Auto`). A retry mechanism is configured for failed speed tests, and minimum in and out bandwidths are specified for the speed test results. The results of the speed test are then applied to the in and out bandwidths in memory so that QoS can use them.

**To execute the speed test according to the schedule:**

**1.** Configure the recurring schedule:

```
config firewall schedule recurring
    edit "speedtest_recurring"
        set day sunday monday tuesday wednesday thursday friday saturday
        set label-day midday
    next
end
```

Midday is configured as the three hour window to run the speed test. The test will be initiated between 10 AM and 1 PM. **2.** Configure the speed test schedule:

```
config system speed-test-schedule
    edit "port1"
        set server-name “FTNT_CA_Burnaby”
        set schedules "speedtest_recurring"
        set retries 2
        set retry-pause 60
        set update-interface-shaping enable
        set update-inbandwidth-minimum 80000
        set update-outbandwidth-minimum 400000
    next
end
```

The speed test server `FTNT_CA_Burnaby` is configured as the first server that the speed test will be performed against.

<!-- page 1240 -->

Use the `diagnose test app forticron 9` command to display the list of speed-test servers and the order in which they will be tested.

The speed test will attempt 2 connections (`retries`), then wait 60 seconds (`retry-pause`). This repeats 3 times for a total of 6 connection attempts. If all 6 connections fail, select the next server from the list and repeat the 6 attempts, then continue to the next server if that server fails all tests. **3.** Check the results of the speed test applied to the interface:

```
# show sys interface port1
config system interface
    edit "port1"
       ...
        set measured-upstream-bandwidth 425252
        set measured-downstream-bandwidth 97319
        set bandwidth-measure-time 1689811759
        ...
    next
end
```

The interface reflects the results of the speed test. The actual test results are applied because they are more than the minimum considered downloading/uploading bandwidth. **4.** Verify that the bandwidth is applied in memory so that QoS can utilize the values:

```
# diagnose netlink interface list port1
...
inbandwidth=97319(kbps)
                                total_bytes=587645K
                                                       drop_bytes=522341K
outbandwidth=425252(kbps)
        priority=0
                        allocated-bandwidth=13(kbps)
                                                       total_bytes=517765K
                                                                               drop_
bytes=235786K
        priority=1
                        allocated-bandwidth=0(kbps)
                                                       total_bytes=0
                                                                       drop_bytes=0
        priority=2
                        allocated-bandwidth=0(kbps)
                                                       total_bytes=0
                                                                       drop_bytes=0
        priority=3
                        allocated-bandwidth=0(kbps)
                                                       total_bytes=1330
                                                                               drop_bytes=0
        priority=4
                        allocated-bandwidth=425238(kbps)
                                                               total_bytes=0
                                                                               drop_bytes=0
...
```

### Example 5: executing multiple speed tests with TCP and UDP connections

A speed test is executed to the closest server using 64 TCP connections and another speed test is executed using one UDP connection. The results can be checked with a third-party platform (such as Ookla), which returns comparable results.

<!-- page 1241 -->

**To execute multiple speed tests with TCP and UDP connections:**

**1.** Edit the speed test settings:

```
config system speed-test-setting
    set multiple-tcp-stream 64
end
```

**2.** Run the TCP speed test:

```
# execute speed-test port1 FTNT_CA_Vancouver TCP
...
Run in uploading mode.
...
[SUM]
        0.00-5.00
                    sec
                          559 MBytes
                                       938 Mbits/sec
                                                     2165
                                                                      sender
[SUM]
        0.00-5.01
                    sec
                          558 MBytes
                                       933 Mbits/sec
                                                                     receiver
speed test Done.
Run in reverse downloading mode.
...
[SUM]
        0.00-5.01
                    sec
                          505 MBytes
                                       846 Mbits/sec
                                                     9329
                                                                      sender
[SUM]
        0.00-5.00
                    sec
                          491 MBytes
                                       823 Mbits/sec
                                                                     receiver
```

**3.** Run the UDP speed test:

```
# execute speed-test port1 FTNT_CA_Vancouver UDP
...
Run in uploading mode.
...
[  7]
        0.00-5.00
                    sec
                          556 MBytes
                                       933 Mbits/sec
                                                     0.000 ms
                                                               0/402727 (0%)
                                                                              sender
[  7]
        0.00-5.04
                    sec
                          556 MBytes
                                       925 Mbits/sec
                                                     0.020 ms
                                                               393/402717 (0.098%)
                                                                                    receiver
...
Run in reverse downloading mode.
...
[  7]
        0.00-5.04
                    sec
                          869 MBytes
                                      1.45 Gbits/sec
                                                     0.000 ms
                                                               0/629383 (0%)
                                                                              sender
[SUM]
       0.0- 5.0 sec
                     2 datagrams received out-of-order
[  7]
        0.00-5.00
                    sec
                          489 MBytes
                                       821 Mbits/sec
                                                     0.005 ms
                                                               274103/628393 (44%)
                                                                                    receiver
speed test Done.
```

<!-- page 1242 -->
### Example 6: executing a manual speed test for debugging

This example provides the steps to enable debug output and manually initiate a speed-test. The debug process is reset to avoid debug output from other applications.

**To execute a manual speed test with debugging:**

**1.** Enable debug for speed test:

```
# diagnose debug reset
# diagnose debug application speedtest -1
# diagnose debug enable
```

**2.** Execute a manual speed test and review the debug output:

```
# diagnose netlink interface speed-test port1 FTNT_US_Miami UDP
speed-test test ID is 630000
[speedtest(8798)] [ 26]
                          1.00-2.00
                                      sec
                                           96.2 MBytes
                                                        807 Mbits/sec
                                                                       69680
[speedtest(8798)] [ 26]
                          2.00-3.00
                                      sec
                                           96.5 MBytes
                                                        809 Mbits/sec
                                                                       69848
[speedtest(8798)] [ 26]
                          3.00-4.00
                                      sec
                                           96.2 MBytes
                                                        807 Mbits/sec
                                                                       69670
[speedtest(8798)] [ 26]
                          4.00-5.00
                                      sec
                                           96.4 MBytes
                                                        809 Mbits/sec
                                                                       69830
[speedtest(8798)] [ ID] Interval
                                           Transfer
                                                       Bitrate
                                                                       Jitter
                                                                                 Lost/Total
Datagrams
[speedtest(8798)] [ 26]
                          0.00-5.00
                                      sec
                                            480 MBytes
                                                        804 Mbits/sec
                                                                       0.000 ms
                                                                                 0/347479
(0%)
      sender
[speedtest(8798)] [ 26]
                          0.00-5.13
                                      sec
                                            260 MBytes
                                                        425 Mbits/sec
                                                                       0.015 ms
159066/347240 (46%)
                     receiver
[speedtest(8798)] client(sender): bytes_recv=272475952, bytes_sent=503149592, sender_
time=5.004, recver_time=5.126
[speedtest(8798)] client(sender): up_speed:
                                             425 Mbits/sec
[speedtest(8798)]
[speedtest(8798)] speed test Done.
[speedtest(8798)] Run in reverse downloading mode.
[speedtest(8798)] Connecting to host 208.97.222.31, port 5200
[speedtest(8798)] Reverse mode, remote host 208.97.222.31 is sending
[speedtest(8798)] [ 26] local 172.16.206.1 port 17904 connected to 208.97.222.31 port 5200
[speedtest(8798)] [ ID] Interval
                                           Transfer
                                                       Bitrate
                                                                       Jitter
                                                                                 Lost/Total
Datagrams
[speedtest(8798)] [ 26]
                          0.00-1.00
                                      sec
                                           11.7 MBytes
                                                       97.4 Mbits/sec
                                                                       0.071 ms
                                                                                 56797/65238
(87%)
[speedtest(8798)] [ 26]
                          1.00-2.00
                                      sec
                                           11.4 MBytes
                                                       95.8 Mbits/sec
                                                                       0.057 ms
100853/109121 (92%)
[speedtest(8798)] [ 26]
                          2.00-3.00
                                      sec
                                           11.6 MBytes
                                                       97.7 Mbits/sec
                                                                       0.077 ms
104724/113158 (93%)
[speedtest(8798)] [ 26]
                          3.00-4.00
                                      sec
                                           11.7 MBytes
                                                       97.8 Mbits/sec
                                                                       0.064 ms
106371/114809 (93%)
[speedtest(8798)] [ 26]
                          4.00-5.00
                                      sec
                                           11.7 MBytes
                                                       98.0 Mbits/sec
                                                                       0.013 ms
108068/116528 (93%)
[speedtest(8798)] [ ID] Interval
                                           Transfer
                                                       Bitrate
                                                                       Jitter
                                                                                 Lost/Total
Datagrams
[speedtest(8798)] [ 26]
                          0.00-5.12
                                      sec
                                            731 MBytes
                                                       1.20 Gbits/sec
                                                                       0.000 ms
                                                                                 0/529586
(0%)
      sender
[speedtest(8798)] [SUM]
                         0.0- 5.1 sec
                                       1 datagrams received out-of-order
[speedtest(8798)] [ 26]
                          0.00-5.00
                                      sec
                                           58.1 MBytes
                                                       97.3 Mbits/sec
                                                                       0.013 ms
476813/518854 (92%)
                     receiver
[speedtest(8798)] client(recver): bytes_recv=60875368, bytes_sent=766840528, sender_
time=5.121, recver_time=5.004
[speedtest(8798)] client(recver): down_speed: 97.3 Mbits/sec
[speedtest(8798)]
[speedtest(8798)] speed test Done.
fcron_speedtest_notify_func()-1592: Speed test pid=8798 done
fcron_speedtest_on_test_finish()-1519: Test 630000 for 'port1' succeed with up=425252,
down=97319
```

<!-- page 1243 -->
**3.** Disable and reset the debug once finished:

```
# diagnose debug reset
# diagnose debug disable
```
