---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "SD-WAN"
title: "SD-WAN performance SLA"
pages: [1013, 1056]
---

# SD-WAN performance SLA

<!-- page 1013 -->

Performance SLAs are used to measure the health of links that are connected to SD-WAN member interfaces by either sending probing signals through each link to a server, or using session information that is captured by firewall policies (see Passive WAN health measurement on page 1032 for information), and measuring the link quality based on latency, jitter, and packet loss. If a link fails all of the health checks, the routes on that link are removed from the SD-WAN link load balancing group, and traffic is routed through other links. When the link passes SLA, the routes are reestablished. This prevents traffic from being sent to a broken link and getting lost.

The following topics provide instructions on configuring performance SLA:

- Performance SLA overview on page 1013

- SD-WAN transition timers on page 1019

- Link health monitor on page 1024

- Monitoring performance SLA on page 1027

- Passive WAN health measurement on page 1032

- Passive health-check measurement by internet service and application on page 1038

- Mean opinion score calculation and logging in performance SLA health checks on page 1043

- SD-WAN application monitor using FortiMonitor on page 1046

- Classifying SLA probes for traffic prioritization on page 1050

## Performance SLA overview

Performance SLAs consist of three parts:

- Health checks

- SLA targets

- Link status

### Health checks

A health check is defined by a probe mode, protocol, and server. These three options specify what resource is being evaluated and how the evaluation is done. Each health check should be configured specifically for that

<!-- page 1014 -->

resource, so the probe mode, protocol and server should be tailored for the particular service. For example, the health check for a VoIP service will differ than one for a database replication service.

Performance SLA participants are the interfaces that will be evaluated for a given health check. They must be SD-WAN member interfaces, but do not have to belong to the same zone. When selecting participants, only select participants that you expect the service communications to use. For example, a health check for a corporate resource might only use the overlay to access the service. Therefore, you would only add the VPN interfaces as participants.

There are five predefined performance SLA profiles for newly created VDOMs or factory reset FortiGate devices: DNS, FortiGuard, Gmail, Google Search, and Office 365. These performance SLA profiles provide Fortinet recommended settings for common services. To complete the performance SLA configuration, add the participants for the service. You can adjust the default settings to suit your needs.

Bandwidth limits and traffic prioritization can be enabled using SLA probe classification. The `class-id` command can be used to assign a class ID to SLA probes. Class IDs then guarantee that assigned bandwidth is honored when traffic congestion occurs. See Classifying SLA probes for traffic prioritization on page 1050.

### Probe mode

The probe mode can be set to active, passive, or prefer passive.

In active mode, the FortiGate sends a packet of the type specified by the protocol setting towards the defined server. This allows you to evaluate the path to the destination server using the protocol that matches the service provided by the server. Active probing does add some overhead in the form of health check probes (and additional configurations to define the probe type and server), but it has the benefit of constantly measuring the performance of the path to the server. This can be beneficial when reviewing historical data.

In passive mode, session information captured by firewall policies is used to determine latency, jitter, and packet loss. This has the added benefit of not generating additional traffic, and does not require the performance SLA to define a specific server for measurement. Instead, the SD-WAN rule must define the traffic to evaluate, and the firewall policy permitting the traffic must have a setting enabled. See Passive WAN health measurement on page 1032 and Passive health-check measurement by internet service and application on page 1038 for more information.

Prefer passive mode is a combination of active and passive modes. Health is measured using traffic when there is traffic, and using probes when there is no traffic. A protocol and server must be configured.

### Protocol

Health checks support a variety of protocols and protocol specific options. The most commonly used protocols (ping, HTTP, and DNS) can be configured in the GUI when creating a new performance SLA on the *Network* *> SD-WAN > Performance SLAs* page. The following protocols and options can be configured in the CLI using the `set protocol <option>` parameter:

| `ping` | Use PING to test the link with the server. |
|---|---|
| `tcp-echo` | Use TCP echo to test the link with the server. |
| `udp-echo` | Use UDP echo to test the link with the server. |
| `http` | Use HTTP-GET to test the link with the server. |
| `https` | Use HTTPS-GET to test the link with the server. |
| `twamp` | Use TWAMP to test the link with the server. |
| `dns` | Use DNS query to test the link with the server. The FortiGate sends a DNS query for an A Record and the response matches the expected IP address. |
| `tcp-connect` | Use a full TCP connection to test the link with the server. The method to measure the quality of the TCP connection can be: • `half-open`: FortiGate sends SYN and gets SYN-ACK. The latency is based on the round trip between SYN and SYN-ACK (default). • `half-close`: FortiGate sends FIN and gets FIN-ACK. The latency is based on the round trip between FIN and FIN-ACK. |
| `ftp` | Use FTP to test the link with the server. The FTP mode can be: • `passive`: The FTP health-check initiates and establishes the data connection (default). • `port`: The FTP server initiates and establishes the data connection. |

<!-- page 1015 -->

SD-WAN health checks can generate traffic that becomes quite high as deployments grow. Take this into consideration when setting DoS policy thresholds. For details on setting DoS policy thresholds, refer to DoS policy on page 1855.

The default FortiGuard, Google Search, and Office 365 performance SLA profiles use HTTPS.

**To use UDP-echo and TCP-echo as health checks:**

```
config system sdwan
    set status enable
    config health-check
        edit "h4_udp1"
            set protocol udp-echo
            set port 7
            set server <server>
        next
        edit "h4_tcp1"
            set protocol tcp-echo
            set port 7
            set server <server>
        next
        edit "h6_udp1"
            set addr-mode ipv6
            set server "2032::12"
            set protocol udp-echo
            set port 7
        next
    end
end
```

<!-- page 1016 -->
**To use DNS as a health check, and define the IP address that the response must match:**

```
config system sdwan
    set status enable
    config health-check
        edit "h4_dns1"
            set protocol dns
            set dns-request-domain "ip41.forti2.com"
            set dns-match-ip 1.1.1.1
        next
        edit "h6_dns1"
            set addr-mode ipv6
            set server "2000::15.1.1.4"
            set protocol dns
            set port 53
            set dns-request-domain "ip61.xxx.com"
        next
    end
end
```

**To use TCP Open (SYN/SYN-ACK) and TCP Close (FIN/FIN-ACK) to verify connections:**

```
config system sdwan
    set status enable
    config health-check
        edit "h4_tcpconnect1"
            set protocol tcp-connect
            set port 443
            set quality-measured-method {half-open | half-close}
            set server <server>
        next
        edit "h6_tcpconnect1"
            set addr-mode ipv6
            set server "2032::13"
            set protocol tcp-connect
            set port 444
            set quality-measured-method {half-open | half-close}
        next
    end
end
```

<!-- page 1017 -->
**To use active or passive mode FTP to verify connections:**

```
config system sdwan
    set status enable
    config health-check
        edit "h4_ftp1"
            set protocol ftp
            set port 21
            set user "root"
            set password ***********
            set ftp-mode {passive | port}
            set ftp-file "1.txt"
            set server <server>
        next
        edit "h6_ftp1"
            set addr-mode ipv6
            set server "2032::11"
            set protocol ftp
            set port 21
            set user "root"
            set password ***********
            set ftp-mode {passive | port}
            set ftp-file "2.txt"
        next
    end
end
```

Health check probe packets support DSCP markers for accurate link performance evaluation for high priority applications. This allows the probe packet to match the real traffic it is providing measurements for, including how that traffic is shaped by upstream devices based on the DSCP markers.

**To mark health check packets with DSCP:**

```
config system sdwan
    config health-check
        edit <name>
            set diffservcode <6-bits_binary, 000000-111111>
            set protocol <option>
        next
    end
end
```

### Server

An IP address or FQDN can be defined as the server that the probe packets will be sent to. Up to two servers can be defined this way. When two servers are provided, both must fail in order for the health check to fail. This is to avoid a scenario where one remote server is down and causes a false positive that the link is down. The FortiGate can still use the interface associated with this health check to reach the remaining healthy server.

The purpose of the server is not simply to measure the health of the link, but rather the health of the path to a resource. It is highly recommended to use an IP address or FQDN that reflects the resource so the traffic path is considered.

<!-- page 1018 -->

A server can only be used in one performance SLA at any given time.

### SLA targets

SLA targets are a set of constraints that are used in SD-WAN rules to control the paths that traffic takes. The constraints are:

- Latency threshold: latency for SLA to make a decision, in milliseconds (0 - 10000000, default = 5).

- Jitter threshold: jitter for SLA to make a decision, in milliseconds (0 - 10000000, default = 5).

- Packet loss threshold: packet loss for SLA to make a decision, in percentage (0 - 100, default = 0).

These settings should be specific to the service whose performance is being considered. You should attempt to configure the constraints to be just under the maximum values for the application or service to function well. For example, if your application requires less than 100 ms latency, then you should configure the SLA target to be 90 ms. Misconfiguring these settings will cause the performance SLA to lose value. If the values are too tight, then you may have traffic flipping between links before necessary. If the values are too loose, then performance may be impacted and the FortiGate will do nothing about it.

In the GUI, one SLA target can be configured, but additional targets can be configured in the CLI. Once a second target is configured in the CLI, additional targets can be configured from the GUI. Multiple SLA targets can be configured where a server provides multiple services that have different values for acceptable performance. For example, Google provides a DNS service and entertainment services (YouTube), so it is necessary to configure multiple SLA targets in this case since you can only configure a server in one performance SLA.

**To configure multiple SLA targets for a server that provides multiple services:**

```
config system sdwan
    config health-check
        edit "Google"
            set server "8.8.8.8"
            set protocol ping
            config sla
                edit 1
                    set latency-threshold 20
                    set jitter-threshold 5
                    set packetloss-threshold 1
                next
                edit 2
                    set latency-threshold 100
                    set jitter-threshold 30
                    set packetloss-threshold 5
                next
            end
        next
    end
end
```

<!-- page 1019 -->
In this example, SLA target 1 defines the tighter constraints appropriate for the DNS service, and SLA target 2 defines the more relaxed constraints appropriate for streaming video from YouTube. SD-WAN rules can then reference the target that matches the service whose traffic they steer. Adjust the thresholds to the requirements of your applications.

### Link status

The *Link Status* section of the performance SLA configuration consists of three settings that determine the frequency that the link is evaluated, and the requirements to be considered valid or invalid:

- *Check interval*: the interval in which the FortiGate checks the interface, in milliseconds (20 - 3600000, default = 500). If the protocol type is set to HTTP or HTTPS, the check interval is automatically increased to 120,000.

- *Failures before inactive*: the number of failed status checks before the interface shows as inactive (1 -3600, default =5). This setting helps prevent flapping, where the system continuously transfers traffic back and forth between links.

- *Restore link after*: the number of successful status checks before the interface shows as active (1 - 3600, default = 5). This setting also helps prevent flapping.

When a participant becomes inactive, the performance SLA causes the FortiGate to withdraw all static routes associated with that interface. If there are multiple static routes using the same interface, they will all be withdrawn when the link monitor is failing.

## SD-WAN transition timers

SD-WAN Performance SLAs (health checks) evaluate each SD-WAN member interface using two independent sets of states: Dead or Alive and Out-of-SLA or In-SLA. Both sets are derived from the same health-check probes, but they are evaluated by separate mechanisms and can change independently. These states determine whether an SD-WAN member is eligible to forward outgoing traffic and how much time must pass before a recovered link is actually utilized.

The Dead/Alive state reflects basic upstream network connectivity. If the health-check probes receive no responses for several consecutive intervals, the member is marked *Dead*; otherwise it is considered *Alive*. Dead members are not used for forwarding, only Alive members are.

The Out-of-SLA/In-SLA state reflects whether the member is exceeding the acceptable performance thresholds configured for latency, jitter, and packet-loss. If any measured metric exceeds its SLA threshold, the member is considered *Out-of-SLA*; when all metrics are within their thresholds, it is *In-SLA*. An interface can be both Alive and Out-of-SLA simultaneously — for example, when the health-check server is reachable (Alive) but the measured latency exceeds the configured threshold (Out-of-SLA). Dead members are always considered Out-of-SLA as well; a Dead + In-SLA combination is not possible.

The way SD-WAN rules consume these states depends on the rule type. Lowest Cost (SLA) rules prefer Alive + In-SLA interfaces over Alive + Out-of-SLA interfaces. Manual and Best Quality rules consider only the Dead/Alive status and do not take SLA state into account.

The time required for each state transition is calculated from three Performance SLA parameters: `interval`, `failtime`, and `recoverytime`, combined in different ways depending on the transition. There is no transition timer for Dead to Alive: once the member is Alive and all SLA metrics are below their thresholds, it is immediately marked In-SLA.

<!-- page 1020 -->

### CLI syntax

```
config system sdwan
    config health-check
        edit <name>
            set server <IP/FQDN>
            set interval <20 - 3600, default = 500 milliseconds>
            set failtime <1 - 3600, default = 5>
            set recoverytime <1 - 3600, default = 5>
            config sla
                edit 1
                    set link-cost-factor packet-loss
                    set packetloss-threshold <0 - 100, default = 0>
                next
            end
        next
    end
end
```

**Performance SLA health-check parameters**

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `server` | Health-check target server specified by IP address or FQDN. | IP or FQDN |
| `interval` | Time interval in milliseconds between sending probes to the health-check target. | 20–3600; default = 500 ms |
| `failtime` | Number of consecutive probe failures required before a server is considered lost (Alive to Dead). | 1–3600; default = 5 |
| `recoverytime` | Number of consecutive successful probe responses required before a server is considered recovered (Dead to Alive). | 1–3600; default = 5 |

**SLA threshold parameters**

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `link-cost-factor` | Metric used to evaluate the SLA. | latency, jitter, packet-loss, or a combination |
| `packetloss-` `threshold` | Packet-loss percentage threshold. The member is Out-of-SLA when measured packet-loss meets or exceeds this value. | 0–100; default = 0 |

The `probe-count` option in the Performance SLA settings adjusts the sliding-window size for latency and jitter measurements (default = 30 probes). Packet-loss is always calculated over a fixed window of the most recent 100 probes and is not affected by `probe-count`.

<!-- page 1021 -->

### State transition timer calculations

The following table summarizes the four state transitions and how each timer is calculated from the Performance SLA parameters:

| **Transition** | **Timer formula (seconds)** | **Applies to** |
|---|---|---|
| Alive to Dead | `failtime × interval / 1000` | Dead/Alive state |
| Dead to Alive | `recoverytime × interval / 1000` | Dead/Alive state |
| In-SLA to Out-of-SLA (threshold- exceeded) | `failtime × interval / 1000` | SLA state |
| Out-of-SLA to In-SLA delay | None — immediate once metrics are below threshold | SLA state |

### Scope and limitations

- Manual and Best Quality SD-WAN rules do not take SLA state (In-SLA/Out-of-SLA) into account — only Dead/Alive status is used.

- Dead members are always considered Out-of-SLA; a Dead + In-SLA state combination is not possible.

- Packet-loss is always measured over a fixed window of the most recent 100 health-check probes, regardless of the `probe-count` setting (which affects latency and jitter only).

- Probes are sent continuously regardless of whether the interface is Alive or Dead, so measured packet-loss can begin decreasing even while the interface is in the Dead state.

### Example: Full recovery cycle

Alive →Dead →Alive + Out-of-SLA →Alive + In-SLA

This example demonstrates the complete sequence of timers involved when an SD-WAN member interface loses upstream connectivity and then fully recovers to an Alive + In-SLA state. It uses a Performance SLA that measures packet-loss, and assumes packet-loss reaches 100% during the initial Alive to Dead transition.

### Topology

### Pre-requisites

- FortiGate running FortiOS 7.6.3 or earlier (to observe the Out-of-SLA to In-SLA delay timer).

- An SD-WAN zone with at least one member interface.

<!-- page 1022 -->

### Configuration

Configure a Performance SLA health check configured with `interval` 2000 ms, `failtime` 2, `recoverytime` 60, and `packetloss-threshold` 15.

```
config system sdwan
    config health-check
        edit 'Example_SLA'
            set server '8.8.8.8'
            set interval 2000
            set failtime 2
            set recoverytime 60
            config sla
                edit 1
                    set link-cost-factor packet-loss
                    set packetloss-threshold 15
                next
            end
        next
    end
end
```

### Transition 1: Alive to Dead

With a `failtime` of 2 and an `interval` of 2000 ms, the interface is marked Dead after 2 consecutive probe failures within a 4-second period.

```
Alive to Dead Timer (seconds) = failtime × interval / 1000 = 2 × 2000 / 1000 = 4 seconds
```

### Transition 2: Dead to Alive + Out-of-SLA

With a `recoverytime` of 60 and an `interval` of 2000 ms, it takes 60 consecutive successful probes within a 120-second period for the interface to transition from Dead to Alive + Out-of-SLA.

```
Dead to Alive Timer (seconds) = recoverytime × interval / 1000 = 60 × 2000 / 1000 = 120 seconds
```

### Transition 3: Alive + Out-of-SLA to Alive + In-SLA

To transition to In-SLA, the measured packet-loss must fall below the configured threshold of 15%. The packet-loss counter is always being measured — even while the interface is in the Dead state — so packet-loss ticks downward during the previous step and may already be below threshold by the time the interface becomes Alive.

With a `failtime` of 2, an `interval` of 2000 ms, and a `packetloss-threshold` of 15, it requires 85 consecutive successful probes (170 seconds total) for packet-loss to drop from 100% to below 15%:

```
Time to reach packet-loss threshold (seconds) = |packetloss-threshold - CPL| × interval / 1000
                                                = |15 - 100| × 2000 / 1000
                                                = 85 × 2
                                                = 170 seconds
```

<!-- page 1023 -->
Once the measured packet-loss falls below the SLA threshold, the Out-of-SLA to In-SLA delay timer is triggered.

### Results

The interface transitions from Alive to Dead within 4 seconds, and recovers from Dead to Alive + Out-of-SLA in roughly 120 seconds. Manual and Best Quality rules may use the interface as soon as it is Alive, but Lowest Cost (SLA) rules do not, because the interface is still Out-of-SLA until the packet-loss drops below the SLA threshold and the Out-of-SLA to In-SLA delay timer has elapsed.

### Troubleshooting and debugging

The following CLI commands can be used to verify SD-WAN member states, Performance SLA results, and transition timer behavior.

### Verify SD-WAN member states and SLA results

```
diagnose sys sdwan health-check
```

This command displays the current state (Dead/Alive) and SLA status (In-SLA/Out-of-SLA) for each member under each health check, along with the measured latency, jitter, and packet-loss values.

### View detailed SLA metrics per member

```
diagnose sys sdwan health-check <health-check-name>
```

Adding the health-check name shows per-member details including the packet-loss counter, the probe sequence, and the current SLA pass/fail status.

### View SD-WAN rule hit counters

```
diagnose sys sdwan service
```

<!-- page 1024 -->
This command shows which SD-WAN rule is active and which member interfaces are being selected, confirming whether a Lowest Cost (SLA) rule has moved traffic away from an Out-of-SLA member.

### Debug health-check probe behavior

```
diagnose debug application sdwan-health-checks -1
diagnose debug enable
```

This debug traces the health-check probe process, including probe send/receive events, SLA metric updates, and state transitions. Use `diagnose debug disable` to stop the output.

### Common issues

| **Symptom** | **Possible cause** | **Verification** |
|---|---|---|
| Member stays Out-of-SLA longer than expected after recovery | `recoverytime` set high; Out-of-SLA to In-SLA delay timer active (v7.6.3 and earlier) | Check `recoverytime` and `interval` values in the health-check configuration; verify the measured metric is below threshold. |
| Lowest Cost rule does not use a recovered member | Member is Alive but still Out-of-SLA | Run `diagnose sys sdwan health-` `check` to confirm SLA status. |
| Member marked Out-of-SLA despite low average packet- loss | Packet-loss measured over fixed 100-probe window; a burst of loss still affects the average until aged out | Check the per-member packet-loss counter; allow time for the window to age the lossy probes. |
| Interface recovers to In-SLA faster than expected after upgrade | Out-of-SLA to In-SLA delay timer removed on Dead→Alive path in FortiOS v7.6.4 and later | Confirm the FortiOS version and review Change #1142171. |

## Link health monitor

Performance SLA link health monitoring measures the health of links that are connected to SD-WAN member interfaces by either sending probing signals through each link to a server, or using session information that is captured on firewall policies (see Passive WAN health measurement on page 1032 for information), and measuring the link quality based on latency, jitter, and packet loss. If a link fails all of the health checks, the routes on that link are removed from the SD-WAN link load balancing group, and traffic is routed through other links. When the link is working again the routes are reestablished. This prevents traffic being sent to a broken link and lost.

When an SD-WAN member has multiple health checks configured, all of the checks must fail for the routes on that link to be removed from the SD-WAN link load balancing group.

Two health check servers can be configured to ensure that, if there is a connectivity issue, the interface is at fault and not the server. A server can only be used in one health check.

The FortiGate uses the first server configured in the health check server list to perform the health check. If the first server is unavailable, then the second server is used. The second server continues to be used until it

<!-- page 1025 -->

becomes unavailable, and then the FortiGate returns to the first server, if it is available. If both servers are unavailable, then the health check fails.

You can configure the protocol that is used for status checks, including: Ping, HTTP, HTTPS. DNS, TCP echo, UDP echo, two-way active measurement protocol (TWAMP), TCP connect, and FTP. In the GUI, only Ping, HTTP, and DNS are available.

You can view link quality measurements by going to *Network > SD-WAN* and selecting the *Performance SLAs* tab. The table shows the default health checks, the health checks that you configured, and information about each health check. The values shown in the *Packet Loss*, *Latency*, and *Jitter* columns are for the health check server that the FortiGate is currently using. The green up arrows indicate that the server is responding, and does not indicate if the health checks are being met. See Results on page 992 for more information.

**To configure a link health monitor in the GUI:**

**1.** Go to *Network > SD-WAN*, select the *Performance SLAs* tab, and click *Create New*. **2.** Set a *Name* for the SLA. **3.** If enabled in Feature Visibility, set the *IP Version*. *IPv6* does not support all of the protocols. **4.** Set the *Probe mode*:

- *Active*: Send probes to determine link quality.

- *Passive*: Use traffic to determine link quality. Enable passive health checks in policies to allow measurement.

- *Prefer Passive*: Same as passive mode, but send probes when there is no traffic. **5.** Set the *Protocol* that you need to use for status checks: *Ping*, *HTTP*, or *DNS*. **6.** Set *Server* to the IP addresses of up to two servers that all of the SD-WAN members in the performance SLA can reach. If the *Protocol* is *DNS*, set the *DNS Server* to either the same as the system DNS, or specify the primary and secondary DNS servers. **7.** Set *Participants* to *All SD-WAN Members*, or select *Specify* to choose specific SD-WAN members. **8.** Set *Enable probe packets* to enable or disable sending probe packets. **9.** Configure *SLA Target*: If the health check is used in an SD-WAN rule that uses *Manual* or *Best Quality* strategies, enabling *SLA* *Target* is optional. If the health check is used in an SD-WAN rule that uses *Lowest Cost (SLA)* or *Maximum* *Bandwidth (SLA)* strategies, then *SLA Target* is enabled. When *SLA Target* is enabled, configure the following:

- *Latency threshold*: Calculated based on last 30 probes (default = 5ms).

- *Jitter threshold*: Calculated based on last 30 probes (default = 5ms).

- *Packet Loss threshold*: Calculated based on last 100 probes (default = 0%). **10.** In the *Link Status* section configure the following:

- *Check interval*: the interval in which the FortiGate checks the interface, in milliseconds (20 - 3600000, default = 500).

- *Failures before inactive*: The number of failed status checks before the interface shows as inactive (1 -3600, default =5). This setting helps prevent flapping, where the system continuously transfers traffic back and forth between links

- *Restore link after*: The number of successful status checks before the interface shows as active (1 -3600, default = 5). This setting helps prevent flapping, where the system continuously transfers traffic back and forth between links

<!-- page 1026 -->

**11.** In the *Actions when Inactive* section, enable *Update static route* to disable static routes for inactive interfaces and restore routes when interfaces recover.

When a performance SLA is inactive or out-of-SLA, SD-WAN will not send traffic through the link that the performance SLA is evaluating. Enabling *Update static* *route* applies the SD-WAN logic to every traffic flow, whether or not it is steered by SD-WAN. When you enable *Update static route*, you must carefully consider the consequence for overlay tunnels.

**12.** Click *OK*.

**To configure a link health monitor in the CLI:**

```
config system sdwan
    config health-check
        edit "PingSLA"
            set addr-mode {ipv4 | ipv6}
            set server <server1_IP_address> <server2_IP_address>
            set detect-mode {active | passive | prefer-passive | remote | agent-based}
            set protocol {ping | tcp-echo | udp-echo | http | https| twamp | dns | tcp-connect |
ftp}
            set ha-priority <integer>
            set probe-count <integer>
            set probe-packets {enable | disable}
            set probe-timeout <integer>
            set agent-probe-timeout <integer>
            set remote-probe-timeout <integer>
            set interval <integer>
            set failtime <integer>
            set recoverytime <integer>
            set diffservcode <binary>
            set update-static-route {enable | disable}
            set update-cascade-interface {enable | disable}
            set sla-fail-log-period <integer>
            set sla-pass-log-period <integer>
            set threshold-warning-packetloss <integer>
            set threshold-alert-packetloss <integer>
            set threshold-warning-latency <integer>
            set threshold-alert-latency <integer>
            set threshold-warning-jitter <integer>
            set threshold-alert-jitter <integer>
            set vrf <integer>
            set source <ip address>
            set members <member_number> ... <member_number>
            config sla
                edit 1
                    set link-cost-factor {latency jitter packet-loss}
                    set latency-threshold <integer>
                    set jitter-threshold <integer>
                    set packetloss-threshold <integer>
                next
            end
        next
    end
end
```

<!-- page 1027 -->
Additional settings are available for some of the protocols:

| **Protocol** | **Additional options** |
|---|---|
| http, https | `port <port_number>` `http-get <url>` `http-agent <string>` `http-match <response_string>` |
| twamp | `port <port_number>` `security mode {none \| authentication}` `password <password>` `packet-size <size>` |
| ftp | `ftp-mode {passive \| port}` `ftp-file <path>` |

For more examples see Protocol.

## Monitoring performance SLA

SD-WAN diagnostics can be used to help maintain your SD-WAN solution.

<!-- page 1028 -->

### Monitoring SD-WAN link quality status

Link quality plays a significant role in link selection for SD-WAN. Investigate any prolonged issues with packet loss, latency, or jitter to ensure that your network does not experience degraded performance or an outage.

You can monitor the link quality status of SD-WAN interface members by going to *Network > SD-WAN* and selecting the *Performance SLAs* tab.

The live charts show the packet loss, latency, or jitter for the selected health check. Hover the cursor over a line in the chart to see the specific value for that interface at that specific time.

The table shows information about each health check, including the configured servers, link quality data, and thresholds. The colored arrow indicates the status of the interface when the last status check was performed: green means that the interface was active, and red means that the interface was inactive. Hover the cursor over the arrow for additional information.

### Monitoring system event logs

The features adds an SD-WAN daemon function to keep a short, 10 minute history of SLA that can be viewed in the CLI.

Performance SLA results related to interface selection, session failover, and other information, can be logged. These logs can then be used for long-term monitoring of traffic issues at remote sites, and for reports and views in FortiAnalyzer.

The time intervals that Performance SLA fail and pass logs are generated in can be configured.

**To configure the fail and pass logs' generation time interval:**

```
config system sdwan
    config health-check
        edit "PingSLA"
            set sla-fail-log-period 30
            set sla-pass-log-period 60
        next
    end
end
```

<!-- page 1029 -->
**To view the 10 minute Performance SLA link status history:**

```
FGDocs # diagnose sys sdwan sla-log PingSLA 1
Timestamp: Fri Sep
                    4 10:32:37 2020, vdom root, health-check PingSLA, interface: wan2, status: up,
latency: 4.455, jitter: 0.430, packet loss: 0.000%.
Timestamp: Fri Sep
                    4 10:32:37 2020, vdom root, health-check PingSLA, interface: wan2, status: up,
latency: 4.461, jitter: 0.436, packet loss: 0.000%.
Timestamp: Fri Sep
                    4 10:32:38 2020, vdom root, health-check PingSLA, interface: wan2, status: up,
latency: 4.488, jitter: 0.415, packet loss: 0.000%.
...
Timestamp: Fri Sep
                    4 10:42:36 2020, vdom root, health-check PingSLA, interface: wan2, status: up,
latency: 6.280, jitter: 0.302, packet loss: 0.000%.
Timestamp: Fri Sep
                    4 10:42:37 2020, vdom root, health-check PingSLA, interface: wan2, status: up,
latency: 6.261, jitter: 0.257, packet loss: 0.000%.
Timestamp: Fri Sep
                    4 10:42:37 2020, vdom root, health-check PingSLA, interface: wan2, status: up,
latency: 6.229, jitter: 0.245, packet loss: 0.000%.
```

### SLA pass logs

The FortiGate generates Performance SLA logs at the specified pass log interval (`sla-pass-log-period`) when SLA passes.

```
date="2021-04-15" time="10:04:56" id=6951431609690095758 bid=52507 dvid=1047 itime=1618506296
euid=3 epid=3 dsteuid=3 dstepid=3 logver=700000066 logid="0113022925" type="event" subtype="sdwan"
level="information" msg="Health Check SLA status." logdesc="SDWAN SLA information" status="up"
interface="port1" eventtime=1618506296222639301 tz="-0700" eventtype="SLA" jitter="0.277"
inbandwidthavailable="10.00Gbps" outbandwidthavailable="10.00Gbps"
bibandwidthavailable="20.00Gbps" packetloss="1.000%" latency="186.071" slamap="0x1"
healthcheck="BusinessCritical_CloudApps" slatargetid=1 outbandwidthused="40kbps"
inbandwidthused="24kbps" bibandwidthused="64kbps" devid="FGVM02TM20000000" vd="root"
devname="Branch_Office_01" csf="fabric"
date="2021-04-15" time="10:04:56" id=6951431609690095759 bid=52507 dvid=1047 itime=1618506296
euid=3 epid=3 dsteuid=3 dstepid=3 logver=700000066 logid="0113022925" type="event" subtype="sdwan"
level="information" msg="Health Check SLA status." logdesc="SDWAN SLA information" status="up"
interface="port2" eventtime=1618506296223163068 tz="-0700" eventtype="SLA" jitter="0.204"
inbandwidthavailable="10.00Gbps" outbandwidthavailable="10.00Gbps"
bibandwidthavailable="20.00Gbps" packetloss="0.000%" latency="185.939" slamap="0x1"
healthcheck="BusinessCritical_CloudApps" slatargetid=1 outbandwidthused="142kbps"
inbandwidthused="23kbps" bibandwidthused="165kbps" devid="FGVM02TM20000000" vd="root"
devname="Branch_Office_01" csf="fabric"
```

In the FortiAnalyzer GUI:

<!-- page 1030 -->

### SLA fail logs

The FortiGate generates Performance SLA logs at the specified fail log interval (`sla-fail-log-period`) when SLA fails.

```
date="2021-04-15" time="10:04:59" id=6951431618280030243 bid=52507 dvid=1047 itime=1618506298
euid=3 epid=3 dsteuid=3 dstepid=3 logver=700000066 logid="0113022925" type="event" subtype="sdwan"
level="notice" msg="Health Check SLA status. SLA failed due to being over the performance metric
threshold." logdesc="SDWAN SLA information" status="down" interface="To-HQ-MPLS"
eventtime=1618506299718862835 tz="-0700" eventtype="SLA" jitter="0.000"
inbandwidthavailable="10.00Gbps" outbandwidthavailable="10.00Gbps"
bibandwidthavailable="20.00Gbps" packetloss="100.000%" latency="0.000" slamap="0x0"
healthcheck="BusinessCritical_CloudApps" slatargetid=1 metric="packetloss"
outbandwidthused="0kbps" inbandwidthused="0kbps" bibandwidthused="0kbps" devid="FGVM02TM20000000"
vd="root" devname="Branch_Office_01" csf="fabric"
date="2021-04-15" time="10:05:03" id=6951431639754866704 bid=52514 dvid=1046 itime=1618506303
euid=3 epid=3 dsteuid=3 dstepid=3 logver=700000066 logid="0113022925" type="event" subtype="sdwan"
level="notice" msg="Health Check SLA status. SLA failed due to being over the performance metric
threshold." logdesc="SDWAN SLA information" status="down" interface="To-HQ-MPLS"
eventtime=1618506304085863643 tz="-0700" eventtype="SLA" jitter="0.000"
inbandwidthavailable="10.00Gbps" outbandwidthavailable="10.00Gbps"
bibandwidthavailable="20.00Gbps" packetloss="100.000%" latency="0.000" slamap="0x0"
healthcheck="BusinessCritical_CloudApps" slatargetid=1 metric="packetloss"
outbandwidthused="6kbps" inbandwidthused="3kbps" bibandwidthused="9kbps" devid="FGVM02TM20000000"
vd="root" devname="Branch_Office_02" csf="fabric"
```

In the FortiAnalyzer GUI:

<!-- page 1031 -->

### Monitoring using the REST API

SLA log and interface information can be monitored using the REST API. This feature is also used by FortiManager as part of its detailed SLA monitoring and drilldown features.

| **API call** | **URL** |
|---|---|
| Interface log | `https://172.172.172.9/api/v2/monitor/virtual-wan/interface-log` |
| SLA log | `https://172.172.172.9/api/v2/monitor/virtual-wan/sla-log` |
| Health check log | `https://172.172.172.9/api/v2/monitor/virtual-wan/health-check` |

A comprehensive list of API calls with sample output is available on the Fortinet KYC Network.

**CLI diagnose commands:**

```
# diagnose sys sdwan intf-sla-log port13
    Timestamp: Wed Jan 9 18:33:49 2019, used inbandwidth: 3208bps, used outbandwidth: 3453bps,
used bibandwidth: 6661bps, tx bytes: 947234bytes, rx bytes: 898622bytes.
    Timestamp: Wed Jan 9 18:33:59 2019, used inbandwidth: 3317bps, used outbandwidth: 3450bps,
used bibandwidth: 6767bps, tx bytes: 951284bytes, rx bytes: 902937bytes.
    Timestamp: Wed Jan 9 18:34:09 2019, used inbandwidth: 3302bps, used outbandwidth: 3389bps,
used bibandwidth: 6691bps, tx bytes: 956268bytes, rx bytes: 907114bytes.
    Timestamp: Wed Jan 9 18:34:19 2019, used inbandwidth: 3279bps, used outbandwidth: 3352bps,
used bibandwidth: 6631bps, tx bytes: 958920bytes, rx bytes: 910793bytes.
    Timestamp: Wed Jan 9 18:34:29 2019, used inbandwidth: 3233bps, used outbandwidth: 3371bps,
used bibandwidth: 6604bps, tx bytes: 964374bytes, rx bytes: 914854bytes.
    Timestamp: Wed Jan 9 18:34:39 2019, used inbandwidth: 3235bps, used outbandwidth: 3362bps,
used bibandwidth: 6597bps, tx bytes: 968250bytes, rx bytes: 918846bytes.
    Timestamp: Wed Jan 9 18:34:49 2019, used inbandwidth: 3165bps, used outbandwidth: 3362bps,
used bibandwidth: 6527bps, tx bytes: 972298bytes, rx bytes: 922724bytes.
    Timestamp: Wed Jan 9 18:34:59 2019, used inbandwidth: 3184bps, used outbandwidth: 3362bps,
used bibandwidth: 6546bps, tx bytes: 977282bytes, rx bytes: 927019bytes.
# diagnose sys sdwan sla-log ping 1 spoke11-p1_0
    Timestamp: Wed Mar
                        3 15:35:20 2021, vdom root, health-check ping, interface: spoke11-p1_0,
status: up, latency: 0.135, jitter: 0.029, packet loss: 0.000%.
# diagnose sys sdwan sla-log ping 2 spoke12-p1_0
    Timestamp: Wed Mar
                        3 15:36:08 2021, vdom root, health-check ping, interface: spoke12-p1_0,
status: up, latency: 0.095, jitter: 0.010, packet loss: 0.000%.
# diagnose sys sdwan health-check
    Health Check(ping):
    Seq(1 spoke11-p1): state(alive), packet-loss(0.000%) latency(0.156), jitter(0.043) sla_map=0x1
    Seq(1 spoke11-p1_0): state(alive), packet-loss(0.000%) latency(0.128), jitter(0.024) sla_
map=0x1
    Seq(2 spoke12-p1): state(alive), packet-loss(0.000%) latency(0.125), jitter(0.028) sla_map=0x1
    Seq(2 spoke12-p1_0): state(alive), packet-loss(0.000%) latency(0.093), jitter(0.008) sla_
map=0x1
```

<!-- page 1032 -->
## Passive WAN health measurement

SD-WAN passive WAN health measurement determines the health check measurements (jitter, latency, and packet loss) using session information captured from the firewall policies that have *Passive Health Check* (`passive-wan-health-measurement`) enabled. Passive measurements analyze session information that is gathered from various TCP sessions can be viewed using the command `diagnose sys link-monitor-passive` `admin list by-interface`.

Using passive WAN health measurement reduces the amount of configuration required and decreases the traffic that is produced by health check monitor probes doing active measurements. Passive WAN health measurement analyzes real-life traffic; active WAN health measurement using a detection server might not reflect the real-life traffic.

By default, active WAN health measurement is enabled when a new health check is created. It can be changed to passive or prefer passive:

| **passive** | Health is measured using live traffic passing through an SD-WAN link to determine link metrics (jitter, latency, and packet loss) of participating SD- WAN links. No link health monitor needs to be configured. |
|---|---|
| **prefer-passive** | Health is measured using live traffic when there is traffic passing though an SD-WAN link to determine link metrics (jitter, latency, and packet loss). If there is no live traffic flowing through an SD-WAN link for three continuous minutes, then the FortiGate sends out active probes to the configured health check server (`set server`) to calculate the link metrics. A link health monitor must be configured, see Link health monitor for details. |

When `passive-wan-health-measurement` is enabled, `auto-asic-offload` will be disabled.

<!-- page 1033 -->

### Example

In this example, the FortiGate is configured to load-balance between two WAN interfaces, port15 and port16. A health check is configured in passive mode, and SLA thresholds are set. Passive WAN health measurement is enabled on the SD-WAN policy.

Measurements are taken from YouTube traffic generated by the PC. When latency is introduced to the traffic on port15, the passive health check trigger threshold is exceeded and traffic is rerouted to port16.

**To configure the SD-WAN in the GUI:**

**1.** Create the SD-WAN zone: **a.** Go to *Network > SD-WAN* and select the *SD-WAN Zones* tab. **b.** Click *Create New > SD-WAN Zone*. **c.** Enter a name for the zone, such as *SD-WAN*. **d.** Click *OK*. **2.** Create the SD-WAN members: **a.** Go to *Network > SD-WAN* and select the *SD-WAN Zones* tab. **b.** Click *Create New > SD-WAN Member*. **c.** Set *Interface* to *port15*, *SD-WAN Zone* to *SD-WAN*, and *Gateway* set to *172.16.209.2*. **d.** Click *OK*. **e.** Click *Create New > SD-WAN Member* again. **f.** Set *Interface* to *port16*, *SD-WAN Zone* to *SD-WAN*, and *Gateway* set to *172.16.210.2*. **g.** Click *OK*. **3.** Create a performance SLA: **a.** Go to *Network > SD-WAN* and select the *Performance SLAs* tab. **b.** Edit an existing health check, or create a new one. **c.** Set *Probe mode* to *Passive*. **d.** Set *Participants* to *Specify* and add *port15* and *port16*. **e.** Configure two SLA targets. Note that the second SLA target must be configured in the CLI.

<!-- page 1034 -->

**f.** Configure the remaining settings as needed. **g.** Click *OK*. The SLA list shows the probe mode in the *Detect Server* column, if the probe mode is passive or prefer passive.

Probe packets can only be disabled in the CLI and when the probe mode is not passive.

**4.** Create SD-WAN rules: **a.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **b.** Configure the first rule:

| **Name** | Background_Traffic |
|---|---|
| **Source address** | 172.16.205.0 |
| **Application** | Click in the field, and in the *Select Entries* pane search for *YouTube* and select all of the entries |
| **Strategy** | Maximize Bandwidth (SLA) |
| **Interface preference** | port15 and port16 |
| **Required SLA target** | Passive_Check#2 |

**c.** Click *OK*. **d.** Click *Create New* again and configure the second rule:

| **Name** | Foreground_Traffic |
|---|---|
| **Source address** | 172.16.205.0 |
| **Address** | all |
| **Protocol number** | Specify - 1 |
| **Strategy** | Lowest Cost (SLA) |
| **Interface preference** | port15 and port16 |
| **Required SLA target** | Passive_Check#1 |

<!-- page 1035 -->

**e.** Click *OK*.

**To configure the firewall policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Configure the policy:

| **Name** | SD-WAN-HC-policy |
|---|---|
| **Incoming Interface** | port5 |
| **Outgoing Interface** | SD-WAN |
| **Source** | all |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |
| **Passive Health Check** | Enabled Passive health check can only be enabled in a policy when the outgoing interface is an SD-WAN zone. |

**3.** Click *OK*.

**To configure the SD-WAN in the CLI:**

```
config system sdwan
    set status enable
    config zone
        edit "SD-WAN"
        next
    end
    config members
        edit 1
            set zone "SD-WAN"
            set interface "port15"
            set gateway 172.16.209.2
        next
        edit 2
            set zone "SD-WAN"
            set interface "port16"
            set gateway 172.16.210.2
        next
    end
    config health-check
        edit "Passive_Check"
            set detect-mode passive
            set members 1 2
            config sla
                edit 1
                    set latency-threshold 500
                    set jitter-threshold 500
                    set packetloss-threshold 10
                next
                edit 2
                    set latency-threshold 1000
                    set jitter-threshold 1000
                    set packetloss-threshold 10
                next
            end
        next
    end
    config service
        edit 1
            set name "Background_Traffic"
            set mode sla
            set load-balance enable
            set src "172.16.205.0"
            set internet-service enable
            set internet-service-app-ctrl 31077 33321 41598 31076 33104 23397 30201 16420 17396
38569 25564
            config sla
                edit "Passive_Check"
                    set id 2
                next
            end
            set priority-member 1 2
        next
        edit 2
            set name "Foreground_Traffic"
            set mode sla
            set src "172.16.205.0"
            set protocol 1
            set dst "all"
            config sla
                edit "Passive_Check"
                    set id 1
                next
            end
            set priority-member 1 2
        next
    end
end
```

<!-- page 1037 -->
**To configure the firewall policy in the CLI:**

```
config firewall policy
    edit 1
        set name "SD-WAN-HC-policy"
        set srcintf "port5"
        set dstintf "SD-WAN"
        set nat enable
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set passive-wan-health-measurement enable
        set auto-asic-offload disable
    next
end
```

### Results

**When both links pass the SLA:**

```
# diagnose sys link-monitor-passive admin list by-interface
Interface port16 (28):
  Default(0x00000000): latency=10.0
                                       15:46:36, jitter=5.0
                                                              15:46:37, pktloss=0.0
                                                                                     % 10:09:21
Interface port15 (27):
  Default(0x00000000): latency=60.0
                                       15:46:36, jitter=0.0
                                                              15:46:37, pktloss=0.0
                                                                                     % 10:39:24
# diagnose sys sdwan health-check
Health Check(Passive_Check):
Seq(1 port15): state(alive), packet-loss(0.000%) latency(60.000), jitter(0.750) sla_map=0x3
Seq(2 port16): state(alive), packet-loss(0.000%) latency(10.000), jitter(5.000) sla_map=0x3
# diagnose sys sdwan service4 2
Service(2): Address Mode(IPV4) flags=0x200
  Gen(1), TOS(0x0/0x0), Protocol(1: 1->65535), Mode(sla), sla-compare-order
  Members(2):
    1: Seq_num(1 port15), alive, sla(0x1), gid(0), cfg_order(0), cost(0), selected
    2: Seq_num(2 port16), alive, sla(0x1), gid(0), cfg_order(1), cost(0), selected
  Src address(1):
        172.16.205.0-172.16.205.255
  Dst address(1):
        8.8.8.8-8.8.8.8
```

<!-- page 1038 -->
**When the latency is increased to 610ms on port15, the SLA is broken and pings are sent on port16:**

```
# diagnose sys sdwan health-check
Health Check(Passive_Check):
Seq(1 port15): state(alive), packet-loss(0.000%) latency(610.000), jitter(2.500) sla_map=0x3
Seq(2 port16): state(alive), packet-loss(0.000%) latency(50.000), jitter(21.000) sla_map=0x3
# diagnose sys sdwan service4 2
Service(2): Address Mode(IPV4) flags=0x200
  Gen(6), TOS(0x0/0x0), Protocol(1: 1->65535), Mode(sla), sla-compare-order
  Members(2):
    1: Seq_num(2 port16), alive, sla(0x1), gid(1), cfg_order(1), cost(0), selected
    2: Seq_num(1 port15), alive, sla(0x0), gid(2), cfg_order(0), cost(0), selected
  Src address(1):
        172.16.205.0-172.16.205.255
  Dst address(1):
        8.8.8.8-8.8.8.8
```

### Passive measurement

Passive measurement allows SLA information per internet service/application to be differentiated and collected when internet services/applications are defined in an SD-WAN rule that uses passive or prefer passive SLA. The SLA metrics (jitter, latency, and packet loss) on each SD-WAN member in the rule are calculated based on the relevant internet services/applications SLA information. These metrics help analyze the performance of different applications using the same WAN link. See Passive health-check measurement by internet service and application on page 1038 for more information.

## Passive health-check measurement by internet service and application

Active probing relies on checking the performance metrics of underlying infrastructure using layer 3 probes (ping) and layer 4 probes (tcp-echo, http, dns, and others) to provide limited information about an application's true performance.

Passive WAN health measurement uses passive probing to provide more realistic application performance information by collecting the performance metrics (jitter, latency, and packet loss) of live traffic that is passing through the firewall policies. See Passive WAN health measurement on page 1032.

Different applications can have different performance on the same WAN link, depending on the application's implementation. Passive measurement can be used to measure the performance of different internet services/applications that use the same WAN link.

The following is required:

<!-- page 1039 -->

**1.** Firewall policy configuration:

- Enable passive WAN health measurement (`set passive-wan-health-measurement enable`).

- Disable hardware offloading (`set auto-asic-offload disable`).

- Use an application control security profile to identify applications. **2.** SD-WAN rule configuration:

- Use passive or prefer passive performance SLA.

- Use ISDB/application signatures or ISDB/application signature groups to identify applications.

- Enable passive measurement (`set passive-measurement enable`).

If internet services or applications are defined in an SD-WAN rule with passive or prefer passive performance SLA , SLA information for each service or application will be differentiated and collected. SLA metrics (jitter, latency, and packet loss) on each SD-WAN member in the rule are then calculated based on the relevant internet service's or application's SLA information.

In this example, three SD-WAN rules are created:

- Rule 1: Best quality (latency) using passive SLA for the internet services Alibaba and Amazon.

- Rule 2: Best quality (latency) using passive SLA for the applications Netflix and YouTube.

- Rule 3: Best quality (latency) using passive SLA for all other traffic.

After passive application measurement is enabled for rules one and two, the SLA metric of rule one is the average latency of the internet services Alibaba and Amazon, and the SLA metric of rule two is the average latency of the applications Netflix and YouTube.

**To configure the SD-WAN:**

**1.** Configure the SD-WAN members:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "dmz"
            set gateway 172.16.208.2
        next
        edit 2
            set interface "port15"
            set gateway 172.16.209.2
        next
    end
end
```

**2.** Configure the passive mode health check:

<!-- page 1040 -->

```
config health-check
    edit "Passive_HC"
        set detect-mode passive
        set members 1 2
    next
end
```

**3.** Configure SD-WAN service rules:

```
config service
    edit 1
        set name "1"
        set mode priority
        set src "172.16.205.0"
        set internet-service enable
        set internet-service-name "Alibaba-Web" "Amazon-Web"
        set health-check "Passive_HC"
        set priority-members 1 2
        set passive-measurement enable
                                          //Enable "passive application measurement", it is a
new command which is introduced in this project.
    next
    edit 2
        set name "2"
        set mode priority
        set src "172.16.205.0"
        set internet-service enable
        set internet-service-app-ctrl 18155 31077
        set health-check "Passive_HC"
        set priority-members 1 2
        set passive-measurement enable
                                          ////Enable "passive application measurement"
    next
    edit 3
        set name "3"
        set mode priority
        set dst "all"
        set src "172.16.205.0"
        set health-check "Passive_HC"
        set priority-members 1 2
    next
end
```

**4.** Configure SD-WAN routes:

```
config router static
    edit 1
        set distance 1
        set sdwan-zone "virtual-wan-link"
    next
end
```

**5.** Configure the firewall policy with passive WAN health measurement enabled:

<!-- page 1041 -->

```
config firewall policy
    edit 1
        set uuid 972345c6-1595-51ec-66c5-d705d266f712
        set srcintf "port5"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr "172.16.205.0"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set passive-wan-health-measurement enable
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set application-list "g-default"
        set auto-asic-offload disable
    next
end
```

**To verify the results:**

**1.** On the PC, open the browser and visit the internet services and applications. **2.** On the FortiGate, check the collected SLA information to confirm that each server or application on the SD-WAN members was measured individually:

```
# diagnose sys link-monitor-passive admin list by-interface
Interface dmz (5):
       Default(0x00000000): latency=3080.0
                                            11:57:54, jitter=5.0
                                                                    11:58:08, pktloss=0.0
                                                                                           %
NA
   Alibaba-Web(0x00690001): latency=30.0
                                            11:30:06, jitter=25.0
                                                                    11:29:13, pktloss=0.0
                                                                                           %
NA
       YouTube(0x00007965): latency=100.0
                                            12:00:35, jitter=2.5
                                                                    12:00:30, pktloss=0.0
                                                                                           %
NA
       Netflix(0x000046eb): latency=10.0
                                            11:31:24, jitter=10.0
                                                                    11:30:30, pktloss=0.0
                                                                                           %
NA
    Amazon-Web(0x00060001): latency=80.0
                                            11:31:52, jitter=35.0
                                                                    11:32:07, pktloss=0.0
                                                                                           %
NA
Interface port15 (27):
       Default(0x00000000): latency=100.0
                                            12:00:42, jitter=0.0
                                                                    12:00:42, pktloss=0.0
                                                                                           %
NA
    Amazon-Web(0x00060001): latency=30.0
                                            11:56:05, jitter=0.0
                                                                    11:55:21, pktloss=0.0
                                                                                           %
NA
   Alibaba-Web(0x00690001): latency=0.0
                                            11:26:08, jitter=35.0
                                                                    11:27:08, pktloss=0.0
                                                                                           %
NA
       YouTube(0x00007965): latency=100.0
                                            11:33:34, jitter=0.0
                                                                    11:33:50, pktloss=0.0
                                                                                           %
NA
       Netflix(0x000046eb): latency=0.0
                                            11:26:29, jitter=0.0
                                                                    11:29:03, pktloss=0.0
                                                                                           %
NA
```

<!-- page 1042 -->
The `Default(0x00000000)` applications are other, unidentified applications that do not have ISDB or application signatures configured in SD-WAN rules. The latency of default/application is taken into account in per SD-WAN rule calculations only if `passive-measurement` is disabled in any one of the SD-WAN rules.

**3.** Verify that the SLA metrics on the members are calculated as expected:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x600 use-shortcut-sla
  Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(priority), link-cost-factor(latency),
link-cost-threshold(10), health-check(Passive_HC)
  Members(2):
    1: Seq_num(2 port15), alive, latency: 15.000, selected
                                                                    // Average latency of
"Alibaba-Web" and "Amazon-Web" on port15:
                                              15.000 = (0.0+30.0)/2
    2: Seq_num(1 dmz), alive, latency: 55.000, selected
                                                                    // Average latency of
"Alibaba-Web" and "Amazon-Web" on dmz:
                                               55.000 = (30.0+80.0)/2
  Internet Service(2): Alibaba-Web(6881281,0,0,0) Amazon-Web(393217,0,0,0)
  Src address(1):
        172.16.205.0-172.16.205.255
Service(2): Address Mode(IPV4) flags=0x600 use-shortcut-sla
  Gen(2), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(priority), link-cost-factor(latency),
link-cost-threshold(10), heatlh-check(Passive_HC)
  Members(2):
    1: Seq_num(1 dmz), alive, latency: 55.000, selected
                                                                     // Average latency of
"Netflix" and "YouTube" on dmz:
                                       55.000 = (10.0+100.0)/2
    2: Seq_num(2 port15), alive, latency: 50.000, selected
                                                                    // Average latency of
"Netflix" and "YouTube" on port15:
                                       50.000 = (0.0+100.0)/2
  Internet Service(2): Netflix(4294837427,0,0,0 18155) YouTube(4294838283,0,0,0 31077)
  Src address(1):
        172.16.205.0-172.16.205.255
Service(3): Address Mode(IPV4) flags=0x200 use-shortcut-sla
  Gen(9), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(priority), link-cost-factor(latency),
link-cost-threshold(10), health-check(Passive_HC)
  Members(2):
    1: Seq_num(2 port15), alive, latency: 46.000, selected
                                                                   // Average latency of all
TCP traffic on port15:
                             46
                                  = (100.0+30.0+0.0+100.0+0.0)/5
    2: Seq_num(1 dmz), alive, latency: 660.000, selected
                                                                  // Average latency of all
TCP traffic on dmz:
                              660 = (3080.0+30.0+100.0+10.0+80.0)/5
  Src address(1):
        172.16.205.0-172.16.205.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

<!-- page 1043 -->
The latency on each member interface per SD-WAN rule is the average of the latency of the application identified by respective SD-WAN rules. The SLA metrics listed for each member interface per SD-WAN rule shown by the `diagnose sys sdwan service4` and `diagnose sys sdwan service6` commands are derived from the output of the SLA information for the applications shown in the output of the `diagnose sys link-monitor-passive admin list by-interface` command. Until the applications are identified, their SLA metrics are not used to calculate SLA metrics for each member per SD-WAN rule. Applications are identified only when there is (or was) any application traffic passing through a member interface.

## Mean opinion score calculation and logging in performance SLA health checks

The mean opinion score (MOS) is a method of measuring voice quality using a formula that takes latency, jitter, packet loss, and the codec into account to produce a score from one to five (1 - 5). The G.711, G.729, and G.722 codecs can be selected in the health check configurations, and an MOS threshold can be entered to indicate the minimum MOS score for the SLA to pass. The maximum MOS score will depend on which codec is used, since each codec has a theoretical maximum limit.

```
config system sdwan
    config health-check
          edit <name>
            set mos-codec {g711 | g729 | g722}
            config sla
                edit <id>
                    set link-cost-factor {latency jitter packet-loss mos}
                    set mos-threshold <value>
                next
            end
        next
    end
end
```

| `mos-codec {g711 \| g729 \|` `g722}` | Set the VoIP codec to use for the MOS calculation (default = g711). |
|---|---|
| `link-cost-factor {latency` `jitter packet-loss` `mos}` | Set the criteria to base the link selection on. |
| `mos-threshold <value>` | Set the minimum MOS for the SLA to be marked as pass (1.0 - 5.0, default = 3.6). |

**To configure a health check to calculate the MOS:**

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "dmz"
            set gateway 172.16.208.2
        next
        edit 2
            set interface "port15"
            set gateway 172.16.209.2
        next
    end
    config health-check
        edit "Test_MOS"
            set server "2.2.2.2"
            set sla-fail-log-period 30
            set sla-pass-log-period 30
            set members 0
            set mos-codec g729
            config sla
                edit 1
                    set link-cost-factor mos
                    set mos-threshold "4.0"
                next
            end
        next
    end
end
```

<!-- page 1044 -->
**To use an MOS SLA to steer traffic in an SD-WAN rule:**

```
config system sdwan
    config service
        edit 1
            set name "MOS_traffic_steering"
            set mode sla
            set dst "HQ_LAN"
            set src "Branch_LAN"
            config sla
                edit "Test_MOS"
                    set id 1
                next
            end
            set priority-members 0
        next
    end
end
```

The MOS currently cannot be used to steer traffic when the `mode` is set to `priority`.

<!-- page 1045 -->

**To verify the MOS calculation results:**

**1.** Verify the health check diagnostics:

```
# diagnose sys sdwan health-check
Health Check(Test_MOS):
Seq(1 dmz): state(alive), packet-loss(0.000%) latency(0.114), jitter(0.026), mos(4.123),
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1
Seq(2 port15): state(alive), packet-loss(0.000%) latency(0.100), jitter(0.008), mos(4.123),
bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1
# diagnose sys sdwan sla-log Test_MOS 1
Timestamp: Tue Jan
                    4 11:23:06 2022, vdom root, health-check Test_MOS, interface: dmz, status:
up, latency: 0.151, jitter: 0.040, packet loss: 0.000%, mos: 4.123.
Timestamp: Tue Jan
                    4 11:23:07 2022, vdom root, health-check Test_MOS, interface: dmz, status:
up, latency: 0.149, jitter: 0.041, packet loss: 0.000%, mos: 4.123.
# diagnose sys sdwan sla-log Test_MOS 2
Timestamp: Tue Jan
                    4 11:25:09 2022, vdom root, health-check Test_MOS, interface: port15,
status: up, latency: 0.097, jitter: 0.009, packet loss: 0.000%, mos: 4.123.
Timestamp: Tue Jan
                    4 11:25:10 2022, vdom root, health-check Test_MOS, interface: port15,
status: up, latency: 0.097, jitter: 0.008, packet loss: 0.000%, mos: 4.123.
```

**2.** Change the `mos-codec` to `g722`. The diagnostics will now display different MOS values:

```
# diagnose sys sdwan health-check
Health Check(Test_MOS):
Seq(1 dmz): state(alive), packet-loss(0.000%) latency(0.150), jitter(0.031), mos(4.453),
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1
Seq(2 port15): state(alive), packet-loss(0.000%) latency(0.104), jitter(0.008), mos(4.453),
bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1
```

**3.** Increase the latency on the link in port15. The calculated MOS value will decrease accordingly. In this example, port15 is out of SLA since its MOS value is now less than the 4.0 minimum:

```
# diagnose sys sdwan
                      health-check
Health Check(Test_MOS):
Seq(1 dmz): state(alive), packet-loss(0.000%) latency(0.106), jitter(0.022), mos(4.453),
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1
Seq(2 port15): state(alive), packet-loss(0.000%) latency(300.119), jitter(0.012), mos(3.905),
bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x0
```

**Sample logs**

```
date=2022-01-04 time=11:57:54 eventtime=1641326274876828300 tz="-0800" logid="0113022933"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN SLA notification"
eventtype="SLA" healthcheck="Test_MOS" slatargetid=1 interface="port15" status="up"
latency="300.118" jitter="0.013" packetloss="0.000" mos="3.905" inbandwidthavailable="1000.00Mbps"
outbandwidthavailable="1000.00Mbps" bibandwidthavailable="2.00Gbps" inbandwidthused="0kbps"
outbandwidthused="0kbps" bibandwidthused="0kbps" slamap="0x0" metric="mos" msg="Health Check SLA
status. SLA failed due to being over the performance metric threshold."
date=2022-01-04 time=11:57:24 eventtime=1641326244286635920 tz="-0800" logid="0113022923"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status" eventtype="Health
Check" healthcheck="Test_MOS" slatargetid=1 oldvalue="2" newvalue="1" msg="Number of pass member
changed."
date=2022-01-04 time=11:57:24 eventtime=1641326244286627260 tz="-0800" logid="0113022923"
type="event" subtype="sdwan" level="notice" vd="root" logdesc="SDWAN status" eventtype="Health
Check" healthcheck="Test_MOS" slatargetid=1 member="2" msg="Member status changed. Member out-of-
sla."
date=2022-01-04 time=11:57:02 eventtime=1641326222516756500 tz="-0800" logid="0113022925"
type="event" subtype="sdwan" level="information" vd="root" logdesc="SDWAN SLA information"
eventtype="SLA" healthcheck="Test_MOS" slatargetid=1 interface="port15" status="up"
latency="0.106" jitter="0.007" packetloss="0.000" mos="4.453" inbandwidthavailable="1000.00Mbps"
outbandwidthavailable="1000.00Mbps" bibandwidthavailable="2.00Gbps" inbandwidthused="0kbps"
outbandwidthused="0kbps" bibandwidthused="0kbps" slamap="0x1" msg="Health Check SLA status."
```

<!-- page 1046 -->
## SD-WAN application monitor using FortiMonitor

The agent-based health check detection mode works with FortiMonitor to provide more accurate user level performance statistics. FortiMonitor acts as an agent and sends health check probes on behalf of the monitored FortiGate interface. FortiMonitor mimics a real user, and the probes return a more accurate application level performance. The SLA information collected from FortiMonitor is sent back to the FortiGate as the monitored interface's SLA information. These statistics can be used to gain a deeper insight into the SD-WAN traffic performance.

FortiGate can log statistics when using FortiMonitor to detect advanced SD-WAN application performance metrics. These logs may also be sent to FortiAnalyzer and FortiManager for review and reporting.

```
config system sdwan
    config health-check
        edit <name>
            set detect-mode agent-based
        next
    end
    config service
        edit <id>
            set agent-exclusive {enable | disable}
        next
    end
    set app-perf-log-period <time in seconds>
end
```

The following diagnostic commands can be used to view agent related metrics:

```
# diagnose sys link-monitor-passive agent <option>
```

| `list` | List all the collected reports. |
|---|---|

<!-- page 1047 -->

| `list-app` | List the details of each application. |
|---|---|
| `flush` | Flush all the collected reports. |
| `flush-app` | Flush the details of all the applications. |
| `agent-oif-map` | List the agent and interface maps. |

### Example

In this example, routing is achieved through SD-WAN rules. The agent-based health check detection mode creates the FortiMonitor IP address and FortiGate SD-WAN interface map.

This example assumes that the FortiMonitor has already been added to the Security Fabric (see Configuring FortiMonitor on page 4237 for detailed instructions). The FortiMonitor OnSight (client) can be configured for two or more IP addresses, and each IP address is capable of sending application probes to user-specified applications.

Specific routing is implemented on the FortiGate to ensure each FortiMonitor client collects performance statistics for only one SD-WAN member interface. The FortiMonitor is configured to send application-specific probes to measure that application’s performance on a given SD-WAN member. The FortiGate uses the FortiMonitor performance statistics to determine link quality based on application performance by mapping the health check. The link quality for a given application can then be used to steer the matching application traffic with greater accuracy.

**To configure the FortiGate:**

**1.** Configure the address objects for each FortiMonitor client:

```
config firewall address
    edit "FMR_OnSight1"
        set subnet 10.2.1.80 255.255.255.255
    next
    edit "MR_OnSight2"
        set subnet 10.2.1.81 255.255.255.255
    next
end
```

**2.** Set the logging frequency:

<!-- page 1048 -->

```
config system sdwan
    set status enable
    set app-perf-log-period 60
end
```

**3.** Configure the SD-WAN zone and members:

```
config system sdwan
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "v1236"
            set gateway 10.12.36.2
        next
        edit 2
            set interface "v1237"
            set gateway 10.12.37.20
        next
    end
end
```

**4.** Configure the SD-WAN rules to ensure each OnSight client uses only one SD-WAN member, and map the FortiMonitor IP to an SD-WAN member (interface):

```
config system sdwan
    config service
        edit 1
            set dst "all"
            set src "FMR_OnSight1"
            set priority-members 1
            set agent-exclusive enable
        next
        edit 2
            set dst "all"
            set src "FMR_OnSight2"
            set priority-members 2
            set agent-exclusive enable
        next
    end
end
```

**5.** Configure the SD-WAN health check:

```
config health-check
    edit "FMR"
        set detect-mode agent-based
        set members 1 2
        config sla
            edit 1
            next
        end
    next
end
```

<!-- page 1049 -->
**To verify the SD-WAN member performance:**

**1.** Verify the health check diagnostics:

```
# diagnose sys sdwan health-check
Health Check(FMR):
Seq(1 v1236): state(alive), packet-loss(0.000%) latency(183.214), jitter(0.124), mos(4.225),
bandwidth-up(999992), bandwidth-dw(999976), bandwidth-bi(1999968) sla_map=0x0
Seq(2 v1237): state(alive), packet-loss(0.000%) latency(182.946), jitter(0.100), mos(4.226),
bandwidth-up(999998), bandwidth-dw(999993), bandwidth-bi(1999991) sla_map=0x0
```

**2.** Verify the collected reports:

```
# diagnose sys link-monitor-passive agent list
       v1236( 23) | src=10.2.1.80 | latency=183.2
                                                   20:27:24 | jitter=0.1
                                                                             20:27:24 |
pktloss=0.0
             % 20:27:24
       v1237( 24) | src=10.2.1.81 | latency=182.9
                                                   20:27:24 | jitter=0.1
                                                                             20:27:24 |
pktloss=0.0
             % 20:27:24
```

**3.** Verify the details of each application:

```
# diagnose sys link-monitor-passive agent list-app
app_id=0x00000000, app=fortinet.com, dev=v1236(23)
        latency=183.2, jitter=0.1, pktloss=0.0,ntt=99.2,srt=384.8,app_err=0.0, 20:28:25
app_id=0x00000000, app=fortinet.com, dev=v1237(24)
        latency=183.1, jitter=0.5, pktloss=0.0,ntt=104.4,srt=377.8,app_err=0.0, 20:28:25
```

**4.** Verify the agent and interface maps:

```
# diagnose sys link-monitor-passive agent agent-oif-map
oif=v1236(23), src=10.2.1.80
oif=v1237(24), src=10.2.1.81
```

**5.** Review the SD-WAN logs:

**6.**

```
# execute log filter category event
# execute log filter field subtype sdwan
# execute log display
1: date=2023-01-27 time=16:32:15 eventtime=1674865935918381398 tz="-0800" logid="0113022937"
type="event" subtype="sdwan" level="information" vd="root" logdesc="Virtuan WAN Link
application performance metrics via FortiMonitor" eventtype="Application Performance Metrics"
app="fortinet.com" appid=0 interface="v1237" latency="200.2" jitter="0.6" packetloss="0.0"
serverresponsetime="827.7" networktransfertime="107.7" apperror="0.0" timestamp="01-28
00:31:59" msg="Application Performance Metrics via FortiMonitor"
2: date=2023-01-27 time=16:32:15 eventtime=1674865935918367770 tz="-0800" logid="0113022937"
type="event" subtype="sdwan" level="information" vd="root" logdesc="Virtuan WAN Link
application performance metrics via FortiMonitor" eventtype="Application Performance Metrics"
app="fortinet.com" appid=0 interface="v1236" latency="200.0" jitter="0.3" packetloss="0.0"
serverresponsetime="870.6" networktransfertime="130.4" apperror="0.0" timestamp="01-28
00:31:59" msg="Application Performance Metrics via FortiMonitor"
3: date=2023-01-27 time=16:31:15 eventtime=1674865875917685437 tz="-0800" logid="0113022937"
type="event" subtype="sdwan" level="information" vd="root" logdesc="Virtuan WAN Link
application performance metrics via FortiMonitor" eventtype="Application Performance Metrics"
app="fortinet.com" appid=0 interface="v1237" latency="200.5" jitter="0.7" packetloss="0.0"
serverresponsetime="1008.9" networktransfertime="129.8" apperror="0.0" timestamp="01-28
00:31:02" msg="Application Performance Metrics via FortiMonitor"
4: date=2023-01-27 time=16:31:15 eventtime=1674865875917672824 tz="-0800" logid="0113022937"
type="event" subtype="sdwan" level="information" vd="root" logdesc="Virtuan WAN Link
application performance metrics via FortiMonitor" eventtype="Application Performance Metrics"
app="fortinet.com" appid=0 interface="v1236" latency="200.3" jitter="0.8" packetloss="0.0"
serverresponsetime="825.4" networktransfertime="106.4" apperror="0.0" timestamp="01-28
00:31:02" msg="Application Performance Metrics via FortiMonitor"
5: date=2023-01-27 time=16:30:15 eventtime=1674865815912801725 tz="-0800" logid="0113022937"
type="event" subtype="sdwan" level="information" vd="root" logdesc="Virtuan WAN Link
application performance metrics via FortiMonitor" eventtype="Application Performance Metrics"
app="fortinet.com" appid=0 interface="v1237" latency="200.1" jitter="0.4" packetloss="0.0"
serverresponsetime="845.4" networktransfertime="116.0" apperror="0.0" timestamp="01-28
00:30:01" msg="Application Performance Metrics via FortiMonitor"
6: date=2023-01-27 time=16:30:15 eventtime=1674865815912786458 tz="-0800" logid="0113022937"
type="event" subtype="sdwan" level="information" vd="root" logdesc="Virtuan WAN Link
application performance metrics via FortiMonitor" eventtype="Application Performance Metrics"
app="fortinet.com" appid=0 interface="v1236" latency="200.0" jitter="0.3" packetloss="0.0"
serverresponsetime="1032.0" networktransfertime="138.9" apperror="0.0" timestamp="01-28
00:30:01" msg="Application Performance Metrics via FortiMonitor"
```

<!-- page 1050 -->
## Classifying SLA probes for traffic prioritization

Traffic classification on SLA probes helps to ensure that they are prioritized in times of congestion. This prevents SD-WAN link flapping and unexpected routing behaviors, and stabilizes SD-WAN from unnecessary failovers.

SLA probes can be classified into a specific class ID so that SLA probes assigned to a class ID with higher priority are prioritized over other traffic. SLA probes are assigned using the `class-id` command:

```
config system sdwan
    config health-check
        edit <health-check name>
            set class-id <class name>
        next
    end
end
```

<!-- page 1051 -->
For more information on traffic shaping, see Traffic shaping on page 2047.

### Example

In this example, SLA probes are assigned into different class ID. The interfaces dmz and vd1-01 both have outbandwidth of 1000000 Kbps (1 Gbps) configured. Three traffic shaping classes are defined:

| **Class ID** | **Name** | **Definition** |
|---|---|---|
| 2 | sla_probe | High priority with a guaranteed 10% of bandwidth (100 Mbps) |
| 3 | default | Low priority with a guaranteed 80% of bandwidth (800 Mbps) |
| 4 | sla_probe_2 | Medium priority with a guaranteed 10% of bandwidth (100 Mbps) |

Under this scheme, when congestion occurs, traffic in each class will have their guaranteed bandwidth honored. If there is remaining bandwidth, higher priority traffic will get the bandwidth. On the SD-WAN health check, probes to server 2.2.2.2 are assigned to class 2 (sla_probe). This means it has a guaranteed bandwidth and has the highest priority to use unused bandwidth. This allows SD-WAN health check to function properly even during times of congestion.

**To classify SLA probes for traffic prioritization:**

**1.** Configure the firewall traffic class:

```
config firewall traffic-class
    edit 2
        set class-name "sla_probe"
    next
    edit 3
        set class-name "default"
    next
    edit 4
        set class-name "sla_probe_2"
    next
end
```

**2.** Configure the class ID priority and guaranteed bandwidth:

```
config firewall shaping-profile
    edit "profile-1"
        set default-class-id 3
        config shaping-entries
            edit 2
                set class-id 2
                set priority high
                set guaranteed-bandwidth-percentage 10
                set maximum-bandwidth-percentage 100
            next
            edit 3
                set class-id 3
                set priority low
                set guaranteed-bandwidth-percentage 80
                set maximum-bandwidth-percentage 100
            next
            edit 4
                set class-id 4
                set priority medium
                set guaranteed-bandwidth-percentage 10
                set maximum-bandwidth-percentage 100
            next
        end
    next
end
```

<!-- page 1052 -->
**3.** Configure the interfaces:

```
config system interface
    edit "dmz"
        set outbandwidth 1000000
        set egress-shaping-profile "profile-1"
        ...
    next
    edit "vd1-p1"
        set outbandwidth 1000000
        set egress-shaping-profile "profile-1"
        ...
    next
end
```

**4.** Configure the SD-WAN health check and assign the SLA probes into class 2:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "dmz"
            set gateway 172.16.208.2
        next
        edit 2
            set interface "vd1-p1"
        next
    end
    config health-check
        edit "1"
            set server "2.2.2.2"
            set members 1 2
            set class-id 2
            config sla
                edit 1
                next
            end
        next
    end
end
```

<!-- page 1053 -->
**To verify the SLA probe assignment:**

**1.** Verify the health check diagnostics:

```
# diagnose sys sdwan health-check
Health Check(1):
Seq(1 dmz): state(alive), packet-loss(0.000%) latency(0.247), jitter(0.022), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1
Seq(2 vd1-p1): state(alive), packet-loss(0.000%) latency(0.247), jitter(0.018), mos(4.404),
bandwidth-up(999999), bandwidth-dw(1000000), bandwidth-bi(1999999) sla_map=0x1
```

**2.** Verify the SLA probes are assigned into class 2:

```
  # diagnose netlink interface list dmz
  if=dmz family=00 type=1 index=5 mtu=1500 link=0 master=0
  ref=36 state=start present fw_flags=10018000 flags=up broadcast run multicast
  Qdisc=mq hw_addr=e0:23:ff:9d:f9:9e broadcast_addr=ff:ff:ff:ff:ff:ff
  egress traffic control:
         bandwidth=1000000(kbps) lock_hit=0 default_class=3 n_active_class=3
         class-id=3
                         allocated-bandwidth=800000(kbps)
                                                                 guaranteed-bandwidth=800000
  (kbps)
                             max-bandwidth=1000000(kbps)
                                                             current-bandwidth=1(kbps)
                             priority=low
                                             forwarded_bytes=1446
                             dropped_packets=0
                                                     dropped_bytes=0
         class-id=4
                         allocated-bandwidth=100000(kbps)
                                                                 guaranteed-bandwidth=100000
  (kbps)
                             max-bandwidth=1000000(kbps)
                                                             current-bandwidth=0(kbps)
                             priority=medium
                                                     forwarded_bytes=0
                             dropped_packets=0
                                                     dropped_bytes=0
         class-id=2
                         allocated-bandwidth=100000(kbps)
                                                                 guaranteed-bandwidth=100000
  (kbps)
                             max-bandwidth=1000000(kbps)
                                                             current-bandwidth=1(kbps)
                             priority=high
                                             forwarded_bytes=1404
                             dropped_packets=0
                                                     dropped_bytes=0
  stat: rxp=19502 txp=14844 rxb=2233923 txb=802522 rxe=0 txe=0 rxd=0 txd=0 mc=0
                                                                                   collision=0
  @ time=1675121675
  re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0
  te: txa=0 txc=0 txfi=0 txh=0 txw=0
misc rxc=0 txc=0
input_type=0 state=3 arp_entry=0 refcnt=36
  # diagnose netlink interface list vd1-p1
  if=vd1-p1 family=00 type=768 index=99 mtu=1420 link=0 master=0
  ref=20 state=start present fw_flags=10010000 flags=up p2p run noarp multicast
  Qdisc=noqueue
  egress traffic control:
         bandwidth=1000000(kbps) lock_hit=0 default_class=3 n_active_class=3
         class-id=3
                         allocated-bandwidth=800000(kbps)
                                                                 guaranteed-bandwidth=800000
  (kbps)
                             max-bandwidth=1000000(kbps)
                                                             current-bandwidth=0(kbps)
                             priority=low
                                             forwarded_bytes=0
                             dropped_packets=0
                                                     dropped_bytes=0
         class-id=4
                         allocated-bandwidth=100000(kbps)
                                                                 guaranteed-bandwidth=100000
  (kbps)
                             max-bandwidth=1000000(kbps)
                                                             current-bandwidth=0(kbps)
                             priority=medium
                                                     forwarded_bytes=0
                             dropped_packets=0
                                                     dropped_bytes=0
         class-id=2
                         allocated-bandwidth=100000(kbps)
                                                                 guaranteed-bandwidth=100000
  (kbps)
                             max-bandwidth=1000000(kbps)
                                                             current-bandwidth=1(kbps)
                             priority=high
                                             forwarded_bytes=1120
                             dropped_packets=0
                                                     dropped_bytes=0
  stat: rxp=4097 txp=4586 rxb=540622 txb=221500 rxe=0 txe=19 rxd=0 txd=0 mc=0
                                                                                 collision=0 @
  time=1675121742
  re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0
  te: txa=0 txc=0 txfi=0 txh=0 txw=0
  misc rxc=0 txc=0
  input_type=0 state=3 arp_entry=0 refcnt=20
```

<!-- page 1054 -->
When verifying the class assignment, the counter value should increase.

The example also demonstrates assigning SLA probes to class 4 (sla_probe_2), in which case the probes get medium priority.

**To assign the SLA probe to medium priority:**

**1.** Assign SLA probes into class 4:

```
config sys sdwan
    config health-check
        edit 1
            set class-id 4
        next
    end
    set status disable
end
config sys sdwan
    set status enable
end
```

<!-- page 1055 -->
**2.** Verify the SLA probes are assigned into class 4.

```
# diagnose netlink interface list dmz
if=dmz family=00 type=1 index=5 mtu=1500 link=0 master=0
ref=34 state=start present fw_flags=10018000 flags=up broadcast run multicast
Qdisc=mq hw_addr=e0:23:ff:9d:f9:9e broadcast_addr=ff:ff:ff:ff:ff:ff
egress traffic control:
        bandwidth=1000000(kbps) lock_hit=0 default_class=3 n_active_class=3
        class-id=3
                        allocated-bandwidth=800000(kbps)
                                                               guaranteed-bandwidth=800000
(kbps)
                            max-bandwidth=1000000(kbps)
                                                           current-bandwidth=1(kbps)
                            priority=low
                                            forwarded_bytes=24K
                            dropped_packets=0
                                                   dropped_bytes=0
        class-id=4
                        allocated-bandwidth=100000(kbps)
                                                               guaranteed-bandwidth=100000
(kbps)
                            max-bandwidth=1000000(kbps)
                                                           current-bandwidth=1(kbps)
                            priority=medium
                                                   forwarded_bytes=1674
                            dropped_packets=0
                                                   dropped_bytes=0
        class-id=2
                        allocated-bandwidth=100000(kbps)
                                                               guaranteed-bandwidth=100000
(kbps)
                            max-bandwidth=1000000(kbps)
                                                           current-bandwidth=0(kbps)
                            priority=high
                                            forwarded_bytes=0
                            dropped_packets=0
                                                   dropped_bytes=0
stat: rxp=20818 txp=15874 rxb=2382789 txb=857674 rxe=0 txe=0 rxd=0 txd=0 mc=0 collision=0 @
time=1675122057
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0
te: txa=0 txc=0 txfi=0 txh=0 txw=0
misc rxc=0 txc=0
input_type=0 state=3 arp_entry=0 refcnt=34
# diagnose netlink interface list vd1-p1
if=vd1-p1 family=00 type=768 index=99 mtu=1420 link=0 master=0
ref=20 state=start present fw_flags=10010000 flags=up p2p run noarp multicast
Qdisc=noqueue
egress traffic control:
        bandwidth=1000000(kbps) lock_hit=0 default_class=3 n_active_class=3
        class-id=3
                        allocated-bandwidth=800000(kbps)
                                                               guaranteed-bandwidth=800000
(kbps)
                            max-bandwidth=1000000(kbps)
                                                           current-bandwidth=0(kbps)
                            priority=low
                                            forwarded_bytes=0
                            dropped_packets=0
                                                   dropped_bytes=0
        class-id=4
                        allocated-bandwidth=100000(kbps)
                                                               guaranteed-bandwidth=100000
(kbps)
                            max-bandwidth=1000000(kbps)
                                                           current-bandwidth=1(kbps)
                            priority=medium
                                                   forwarded_bytes=1280
                            dropped_packets=0
                                                   dropped_bytes=0
        class-id=2
                        allocated-bandwidth=100000(kbps)
                                                               guaranteed-bandwidth=100000
(kbps)
                            max-bandwidth=1000000(kbps)
                                                           current-bandwidth=0(kbps)
                            priority=high
                                            forwarded_bytes=0
                            dropped_packets=0
                                                   dropped_bytes=0
stat: rxp=4097 txp=4703 rxb=540622 txb=226180 rxe=0 txe=19 rxd=0 txd=0 mc=0 collision=0 @
time=1675122058
re: rxl=0 rxo=0 rxc=0 rxf=0 rxfi=0 rxm=0
te: txa=0 txc=0 txfi=0 txh=0 txw=0
misc rxc=0 txc=0
input_type=0 state=3 arp_entry=0 refcnt=20
```

<!-- page 1056 -->
