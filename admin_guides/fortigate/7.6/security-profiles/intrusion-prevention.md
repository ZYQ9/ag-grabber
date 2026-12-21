---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Security Profiles"
title: "Intrusion prevention"
pages: [2422, 2463]
---

# Intrusion prevention

<!-- page 2422 -->

Intrusion Prevention System (IPS) detects network attacks and prevents threats from compromising the network, including protected devices. IPS can be in the form of a standalone appliance, or part of the feature set of a Next Generation Firewall (NGFW), such as FortiGate. IPS utilizes signatures, protocol decoders, heuristics (or behavioral monitoring), threat intelligence (such as FortiGuard Labs), and advanced threat detection in order to prevent exploitation of known and unknown zero-day threats. FortiGate IPS is even capable of performing deep packet inspection to scan encrypted payloads in order to detect and prevent threats from attackers.

When implementing IPS profiles, Fortinet recommends tuning the sensor to reflect the environment that it is protecting. This involves selecting only signatures that match the services and devices that it is meant to protect, and adjusting thresholds for selected anomalies to suit your environment.

<!-- page 2423 -->

Networks and devices are often exploited through vulnerabilities. Software vulnerabilities are one such example where a bug or inherent weakness in the code provides attackers an opportunity to gain access to the software. More severe vulnerabilities allow unauthorized access, data loss, and execution of malicious code. Exploitation of these vulnerabilities can cause damage to the machine and infect others. While the best solution is to patch vulnerabilities as soon as patches are available, IPS signatures offer a solution to detect and block exploitation of many vulnerabilities before they enter the network.

**IPS signatures**

In order to download updated IPS definitions, at least 1 policy with a security profile that has IPS scanning must be enabled.

Fortinet’s solution combines industry-leading threat intelligence from FortiGuard Labs with the FortiGate NGFW to identify the latest threats and prevent them from entering your network. IPS signatures are one such method for delivering the latest protection. FortiGuard Labs uses AI and Machine Learning (ML) to analyze billions of events every day. The FortiGuard Labs research team also proactively performs threat research to discover new vulnerabilities and exploitation, and produces signatures to identify such threats. These IPS signatures are delivered to each FortiGate daily, so that the IPS engine is armed with the latest databases to match the latest threats.

**IPS sensors**

A FortiGate IPS sensor is a collection of IPS signatures and filters that define the scope of what the IPS engine will scan when the IPS sensor is applied. An IPS sensor can have multiple sets of signatures and/or filters. A set of IPS signatures consists of manually selected signatures, while a set of IPS filters consists of filters based on signature attributes like target, severity, protocol, OS, and application. Each signature has predefined attributes and an action, such as block, allow, monitor (pass), quarantine, and reset. It is also possible to create custom IPS signatures to apply to an IPS sensor.

From the *Security Profiles > Intrusion Prevention* pane, you can create new IPS sensors and view a list of predefined sensors.

FortiOS includes the following predefined IPS sensors with associated predefined signatures:

| **Predefined IPS sensors** | **Description** |
|---|---|
| all_default | Filters all predefined signatures, and sets action to the signature’s default action. |
| all_default_pass | Filters all predefined signatures, and sets action to pass/monitor. |
| default | Filters all predefined signatures with severity of Critical/High/Medium. Sets action to signature’s default action. |
| high_security | Filters all predefined signatures with severity of Critical/High/Medium, and sets action to Block. For Low severity signatures, sets action to signature’s default action. |
| protect_client | Protects against client-side vulnerabilities by filtering on `Target=Client`. Sets action to signature’s default action. |
| **Predefined IPS sensors** | **Description** |
| protect_email_server | Protects against email server-side vulnerabilities by filtering on `Target=Server` and `Protocol=IMAP`, `POP3` or `SMTP`. Sets action to signature’s default action. |
| protect_http_server | Protects against HTTP server-side vulnerabilities by filtering on `Target=Server` and `Protocol=HTTP`. Sets action to signature’s default action. |
| wifi-default | Filters all predefined signatures with severity of Critical/High/Medium. Sets action to signature’s default action. Used in profile for offloading WiFi traffic. |

<!-- page 2424 -->

**New signatures**

When new vulnerabilities are discovered and the FortiGuard team creates signatures to match them, the priority is to match the malicious traffic and release the signature as quickly as possible. As a result, the signatures are more broad at the start and become refined over time, incidentally causing some false positives. For this reason, the signatures are often released with an action of pass.

You must decide on the tradeoff between protection and usability with potential false positives. The high_ security IPS sensor (or any custom sensor which overwrites the default action of Medium/High/Critical) should be used when false positives are acceptable to provide a higher level of security.

**DDoS attacks**

Besides protecting against threats and exploitation of vulnerabilities, the IPS engine is also responsible for mitigating Denial of Service (DoS) attacks where attackers attempt to bring a service down by flooding the target with traffic from distributed systems. Using anomaly-based defense, FortiGate can detect a variety of L3 and L4 anomalies and take action against these attacks. This can be configured under IPv4 and IPv6 DoS Policies, which is discussed in detail under DoS policy on page 1855.

This section contains the following topics:

- Signature-based defense on page 2425

- Configuring an IPS sensor on page 2428

- IPS configuration options on page 2431

- IPS signature filter options on page 2443

- SCTP filtering capabilities on page 2437

- Diameter protocol inspection on page 2439

This section also provides the following examples about IPS sensors:

- IPS with botnet C&C IP blocking on page 2447

- IPS signatures for the operational technology security service on page 2451

- IPS sensor for IEC 61850 MMS protocol on page 2453

- IPS Modbus TCP decoder on page 2454

- AI and ML-based IPS detection on page 2456

- Support Ethernet layer protocols in the IPS engine on page 2459

<!-- page 2425 -->

## Signature-based defense

Signature-based defense is used against known attacks or vulnerability exploits. These often involve an attacker attempting to gain access to your network. The attacker must communicate with the host in an attempt to gain access, and this communication includes commands or sequences of commands and variables. The IPS signatures include these command sequences, allowing the FortiGate unit to detect and stop the attack.

This section describes the following components used in signature-based defense:

- IPS signatures on page 2425

- Protocol decoders on page 2425

- IPS engine on page 2425

- IPS sensors on page 2425

- IPS filters on page 2426

- Custom and predefined signature entries on page 2427

- Policies on page 2428

### IPS signatures

IPS signatures are the basis of signature-based intrusion prevention. Every attack can be reduced to a particular string of commands or a sequence of commands and variables. Signatures include this information, and FortiGate uses the information to detect and stop attacks.

Signatures also include characteristics about the attack they describe. These characteristics include the network protocol associated with the attack, the vulnerable operating system, and the vulnerable application.

To view the complete list of signatures, go to *Security Profiles > IPS Signatures*. The list of signatures includes predefined and custom signatures. You can hover over the name of the IPS signature to display a pop-up window that includes an ID number. You can click the ID number to display the FortiGuard page.

### Protocol decoders

Before examining network traffic for attacks, the IPS engine uses protocol decoders to identify each protocol appearing in the traffic. Attacks are protocol-specific, so your FortiGate unit conserves resources by looking for attacks only in the protocols used to transmit them. For example, the FortiGate unit will only examine HTTP traffic for the presence of a signature describing an HTTP attack.

### IPS engine

Once the protocol decoders separate the network traffic by protocol, the IPS engine examines the network traffic for the attack signatures by using IPS sensors.

### IPS sensors

The IPS engine does not examine network traffic for all signatures. The IPS engine examines network traffic for signatures specified in IPS sensors. You must first create an IPS sensor, and then you can specify what

<!-- page 2426 -->

signatures the IPS sensor will use. You can add individual signatures to IPS sensors, or you can add filters to IPS sensors, and the filters automatically include the applicable signatures.

To view IPS sensors, go to *Security Profiles > Intrusion Prevention*. To create a new sensor, click *Create New*.

An IPS sensor is composed of IPS signatures and filters. Under *IPS Signatures and Filters*, click *Create New* to create a set of IPS signatures or a set of IPS filters.

You can create IPS sensors for specific types of traffic, and then select the IPS sensors in firewall policies designed to handle the same type of traffic. For example, you can specify all of the web-server related signatures in an IPS sensor, and select the IPS sensor in a firewall policy that controls all traffic to and from a web server that is protected by the FortiGate unit.

The FortiGuard Service periodically adds new predefined signatures to counter new threats. New predefined signatures are automatically included in IPS sensors that are configured to use filters when the new signatures match existing filter specifications. For example, if you have an IPS sensor with a filter that includes all signatures for the Windows operating system, your filter will automatically incorporate new Windows signatures that the FortiGuard Service adds to the database.

IPS signature and filter entries are checked from top down. When a signature is found in a set of signatures or filters, the action defined for the signature is taken.

### IPS filters

IPS sensors can contain one or more IPS filters. A filter is a collection of signature attributes that you specify. The signatures that have all of the attributes specified in a filter are included in the IPS filter.

Following are the attribute groups:

<!-- page 2427 -->

- Target

- Severity

- Protocol

- OS

- Application

Starting in FortiOS 6.4.2, you can also filter by CVE ID or CVE pattern by using the CLI. See FortiOS 6.4 New Features > IPS signature filter options.

When selecting multiple attributes within the same group, the selections are combined by using a logical `OR`. When selecting multiple attributes between attribute groups, each attribute group is combined by using a logical `AND`.

Once you select filters in the GUI, the filtered list of IPS signatures are displayed. Adjust your filters accordingly to construct a suitable list for your needs.

For example, if your FortiGate unit protects a Linux server running the Apache web server software, you could create a new filter to protect it. By setting *OS* filter attribute to *Linux*, and the filter attribute *Application* to *Apache*, the filter will include only the signatures that apply to both Linux and Apache. If you wanted to scan for all the Linux signatures and all the Apache signatures, you would create two filters, one for each.

To view the filters in an IPS sensor, go to *Security Profiles > Intrusion Prevention*, select the IPS sensor, and click *Edit*.

### Custom and predefined signature entries

Signature entries allow you to add individual, custom or predefined IPS signatures to an IPS sensor. If you need only one signature, or you want to manually select multiple signatures that don’t fall into the criteria for an IPS filter, adding a signature entry to an IPS sensor is the easiest way. Signature entries are also the only way to include custom signatures in an IPS sensor.

To select an individual signature, click a signature, and select *Add Selected*. The signature moves to the *Selected* list.

To select multiple signatures, use the *Search* bar to perform a keyword search, and then click *Add All Results* to move all entries to the *Selected* list.

<!-- page 2428 -->

### Overriding the default action

Each IPS signature comes with a default action such as *Block* and *Pass*. In some scenarios, you may want to override this action. You can override a set of IPS filter or signatures. By default, a set of IPS filter or signatures has an action of *Default*, which applies a signature’s default action when the signature is matched. By changing the action, you can override the setting for all signatures within the filter or signature set.

### Policies

You must select an IPS sensor in a security policy or an interface policy to apply the IPS sensor to traffic. An IPS sensor that it not selected in a policy is not applied to network traffic.

## Configuring an IPS sensor

You can configure IPS sensors to be used in policies in the GUI.

**To configure an IPS sensor:**

**1.** Go to *Security Profiles > Intrusion Prevention*. **2.** Click *Create New*. **3.** Configure the following settings:

| *Name* | Enter a unique name for the sensor. |
|---|---|
| *Comments* | Enter a comment (optional). |
| *Block malicious URLS* | Enable to block malicious URLs based on a local malicious URL database on the FortiGate to assist in the detection of drive-by exploits. See Malicious URL database for drive-by exploits detection on page 2431. |
| *IPS Signature and Filters* | Select a signature or filter to assign to the sensor. See Configuring signatures and filters on page 2429. |

| *Botnet* *C&C* |  |  |
|---|---|---|
|  | *Scan Outgoing* *Connections to* *Botnet Sites* | Define the botnet scanning across traffic that matches the policy: • *Disable*: Do not scan connections to botnet servers. • *Block*: Block connections to botnet servers. • *Monitor*: Log connections to botnet servers. See IPS with botnet C&C IP blocking on page 2447. |

**4.** Click *OK*.

For information on configuring IPS sensors in the CLI, see IPS configuration options on page 2431.

<!-- page 2429 -->

### Configuring signatures and filters

Signatures and filters can be configured and added to IPS sensors. A filter is a collection of signature attributes. Any signatures that meet all of the attributes specified in a filter are automatically included in the IPS sensor. See IPS signature filter options on page 2443.

**To configure a Signature entry of type Filter:**

**1.** Go to *Security Profiles > Intrusion Prevention*. **2.** Click *Create New*. **3.** Configure the IPS sensor settings. **4.** In *IPS Signatures and Filters*, click *Create New*. The *Add Signatures* pane is displayed. **5.** Configure the settings as follows:

| *Type* | Select *Filter*. |
|---|---|
| *Action* | Click the dropdown menu and select the action when a signature is triggered: • *Allow*: Allow traffic to continue to its destination. • *Monitor*: Allow traffic to continue to its destination and log the activity. • *Block*: Drop traffic that matches the signature. • *Reset*: Reset the session whenever the signature is triggered. • *Default*: Use the default action of the signature. Search for the signature in the *IPS Signature* pane to view the default *Action*. • *Quarantine*: Block the matching traffic. Enable packet logging. Quarantine the attacker. |
| *Packet logging* | Enable packet logging to save a copy of the packets when they match the signature. Packet copies can be analyzed later. Packet logging is not supported on all FortiGate devices. FortiAnalyzer logging or a hard disk are required to support this feature; see the Feature Platform Matrix. |
| *Status* | Define the signature status: • *Enable*: Enable the signature. • *Disable*: Disable the signature. • *Default*: Use the default status of the signature. Search for the signature in the *IPS Signature* pane to view the default *Status*. |
| *Filter* | Select the *+* to open the *Select Entries* field and select filter entries. There are different entry categories: • *Target*: Refers to the type of device targeted by the attack. • *Severity*: Refers to the level of the threat posed by the attack. • *Protocol*: Refers to the protocol that is the vector for the attack. • *OS*: Refers to the Operating System affected by the attack. • *Application*: Refers to the application affected by the attack. |

**6.** Select one or more signatures from the *IPS Signatures* pane.

<!-- page 2430 -->

**7.** Click *OK*. The signature is added to the IPS sensor. **8.** Click *OK*.

Individual signatures, custom or predefined IPS signatures can be selected for an IPS sensor. If you need only one signature, or you want to manually select multiple signatures that don’t fall into the criteria for an IPS filter, adding a signature entry to an IPS sensor is the easiest way.

**To configure a Signature entry of type Signature:**

**1.** Go to *Security Profiles > Intrusion Prevention*. **2.** Click *Create New*. **3.** Configure the IPS sensor settings. **4.** In *IPS Signatures and Filters*, click *Create New*. The *Add Signatures* pane is displayed. **5.** Configure the settings as follows:

| *Type* | Select *Signature*. |
|---|---|
| *Action* | Click the dropdown menu and select the action when a signature is triggered: • *Allow*: Allow traffic to continue to its destination. • *Monitor*: Allow traffic to continue to its destination and log the activity. • *Block*: Drop traffic that matches the signature. • *Reset*: Reset the session whenever the signature is triggered. • *Default*: Use the default action of the signature. Search for the signature in the *IPS Signature* pane to view the default *Action*. • *Quarantine*: Block the matching traffic. Enable packet logging. Quarantine the attacker. |
| *Packet Logging* | Enable packet logging to save a copy of the packets when they match the signature. Packet copies can be analyzed later. Packet logging is not supported on all FortiGate devices. FortiAnalyzer logging or a hard disk are required to support this feature; see the Feature Platform Matrix. |
| *Status* | Define the signature status: • *Enable*: Enable the signature. • *Disable*: Disable the signature. • *Default*: Use the default status of the signature. Search for the signature in the *IPS Signature* pane to view the default *Status*. |
| *Rate-based settings* |  |

| *Default* | Use the default rate-based settings. |
|---|---|
| *Specify* | Specify the rate-based settings: • *Threshold*: Enter the threshold. See IPS signature rate count threshold on page 2432. • *Duration (seconds)*: Enter the duration in seconds. • *Track By*: Select the tracking method as *Any*, *Source IP*, or |

<!-- page 2431 -->

> *Destination IP*.

| *Exempt IPs* | Add IP addresses that are exempt from the signature rules. Click *Edit IP Exemptions* and click *Create New*. Edit the *Source* *IP/Netmask* and the *Destination IP/Netmask* to define the IP address for exemption. Click *OK* to add it to *Exempt IPs*. |
|---|---|

**6.** Select one or more signatures from the *IPS Signatures* pane. **7.** Click *OK*. The signature is added to the IPS sensor. **8.** Click *OK*.

## IPS configuration options

Besides configuring an IPS filter or selecting IPS signatures for an IPS sensor, you can configure additional IPS options for each sensor or globally for all sensors. This topic introduces the following available configuration options:

- Malicious URL database for drive-by exploits detection on page 2431

- IPS signature rate count threshold on page 2432

- Botnet C&C on page 2433

- Hardware acceleration for flow-based security profiles (NTurbo and IPSA) on page 2433

- Extended IPS database on page 2434

- IPS engine-count on page 2434

- OT threat definitions on page 2435

- Fail-open on page 2435

- IPS buffer size on page 2435

- Session count accuracy on page 2436

- Protocol decoders on page 2436

To configure IPS sensors, signatures, and filters in the GUI, see Configuring an IPS sensor on page 2428.

### Malicious URL database for drive-by exploits detection

This feature uses a local malicious URL database on the FortiGate to assist in detection of drive-by exploits, such as adware that allows automatic downloading of a malicious file when a page loads without the user's detection. The database contains all malicious URLs active in the last one month, and all drive-by exploit URLs active in the last three months. The number of URLs controlled are in the one million range.

This feature can be enabled from an IPS sensor in the GUI by going to *Security Profiles > Intrusion Prevention* and editing or creating an IPS Sensor, then enabling *Block malicious URLs*. See Configuring an IPS sensor on page 2428.

<!-- page 2432 -->

**To enable the blocking of malicious URLs in the CLI:**

```
config ips sensor
    edit <profile>
        set block-malicious-url {enable | disable}
    next
end
```

Blocking malicious URLs is not supported on some FortiGate models, such as FortiGate 51E, 50E, or 30E.

### IPS signature rate count threshold

You can use the IPS signature rate-based settings to specify a rate count threshold that must be met before the signature is triggered. A rate count threshold provides a more controlled recording of attack activity. For example, if multiple login attempts produce a failed result over a short period of time, then an alert would be sent and traffic might be blocked, which is a more manageable response than sending an alert every time a login fails.

This can be configured from the GUI by going to *Security Profiles > Intrusion Prevention*. Create or edit an IPS sensor. Within the sensor, edit the IPS signatures and filters. Only IPS signatures have the rate-based settings option. IPS filters do not. See Configuring an IPS sensor on page 2428.

Some settings are only available in the CLI.

**To configure the IPS signature rate-based settings in the CLI:**

```
config ips sensor
    edit <sensor>
        config entries
            edit <filter ID number>
                set rule <ids>
                set rate-count <integer>
                set rate-duration <integer>
                set rate-mode {continuous | periodical}
                set rate-track {none | src-ip | dest-ip | dhcp-client-mac
                                                                          | dns-domain}
            next
        end
    next
end
```

| `rule <ids>` | The predefined or custom IPS signatures to add to the sensor. |
|---|---|
| `rate-count <integer>` | The count of the rate (0 - 65535, default = 0). The rate-count must be configured before the other rate settings can be set. |
| `rate-duration <integer>` | Duration of the rate, in seconds (0 - 65535, default = 60) |
| `rate-mode {continuous \|` `periodical}` | How the count threshold is met. • `continuous`: If the action is set to block, the action is engaged as soon as the rate-count is reached. For example, if the count is 10, the traffic would be blocked as soon as the signature is triggered 10 times. This is the default. • `periodical`: The FortiGate allows up to the value of the rate-count incidents where the signature is triggered during the rate-duration. For example, if the rate count is 100 and the duration is 60, the signature would need to be triggered 100 times in 60 seconds for the action to be engaged. |
| `rate-track {none \| src-ip \|` `dest-ip \| dhcp-client-` `mac \| dns-domain}` | Track one of the protocol fields within the packet (default = none). |

<!-- page 2433 -->

### Botnet C&C

See IPS with botnet C&C IP blocking on page 2447 for information on configuring settings in the CLI.

### Hardware acceleration for flow-based security profiles (NTurbo and IPSA)

Some FortiGate models support a feature call NTurbo that can offload flow-based firewall sessions to network processors. See also NTurbo offloads flow-based processing in the Hardware Acceleration Guide. For IPSA enhanced pattern matching, see IPSA offloads flow-based advanced pattern matching in the Hardware Acceleration Guide.

Some FortiGate models also support offloading enhanced pattern matching for flow-based security profiles to CP8 or CP9 content processors.

**To configure NTurbo and IPSA:**

```
config ips global
    set np-accel-mode {none | basic}
    set cp-accel-mode {none | basic | advanced}
end
```

If the `np-accel-mode` option is available, your FortiGate supports NTurbo. The `none` option disables NTurbo, and `basic` (the default) enables NTurbo.

If the `cp-accel-mode` option is available, your FortiGate supports IPSA. The `none` option disables IPSA, and `basic` enables basic IPSA, and `advanced` enables enhanced IPSA, which can offload more types of pattern matching than basic IPSA. The `advanced` option is only available on FortiGate models with two or more CP8 processors, or one or more CP9 processors.

Starting in 7.6.5, memory usage for FortiGate models with 2 GB or 4 GB of RAM is optimized by:

- Reducing the memory reserved for Network Processors (NPs)

- Setting NTurbo max frame size to 1500. Interfaces with higher MTU will not offload to NTurbo.

<!-- page 2434 -->

### Extended IPS database

Some models have access to an extended IPS Database. Because the extended database may affect FortiGate performance, the extended database package may be disabled by default on some models, such as entry-level models.

You can only enable the extended IPS database by using the CLI.

**To enable the extended IPS database:**

```
config ips global
    set database extended
end
```

FortiGate models with the CP9 SPU receive the IPS full extended database, and the other physical FortiGate models receive a slim version of the extended database. The slim-extended DB is a smaller version of the full extended DB that contains top active IPS signatures. It is designed for customers who prefer performance.

Customers with non-CP9 SPU models need to upgrade to a CP9 SPU model (physical FortiGate) in order to get full IPS signature coverage. All FortiGate models 200 (E and F) and higher have a CP9 SPU. See Determining the content processor in your FortiGate unit in the FortiOS Hardware Acceleration Guide to check if your device has a CP9 SPU.

FortiGate VMs with eight or more vCPUs can be configured to have a minimum of eight cores to be eligible to run the full extended database. Any FortiGate VM with less than eight cores will receive a slim version of the extended database.

### IPS engine-count

FortiGate units with multiple processors can run one or more IPS engine concurrently. The `engine-count` CLI command allows you to specify how many IPS engines to use at the same time.

**To specify the number of concurrent IPS engines running:**

```
config ips global
    set engine-count <int>
end
```

The recommended and default setting is `0`, which allows the FortiGate unit to determine the optimum number of IPS engines.

<!-- page 2435 -->

### OT threat definitions

Operational Technology (OT) threat definitions are defined to protect Industrial Control Systems (ICS), Operational Technology (OT) and SCADA systems, which are critical infrastructure used by manufacturing industries. An OT Security Service license is required to use this signature database. These signatures are excluded by default, but can be configured in the CLI.

Enabling the OT threat definitions may impact IPS performance, since this increases the number of signatures to scan. To optimize IPS performance, enable only IPS signature packages that are needed.

**To configure OT signatures:**

```
config ips global
    set exclude-signatures {none | ot}
end
```

### Fail-open

A fail-open scenario is triggered when IPS raw socket buffer is full. Therefore IPS engine has no space in memory to create more sessions and needs to decide whether to drop the sessions or bypass the sessions without inspection.

**To enable fail-open mode:**

```
config ips global
    set fail-open {enable | disable}
end
```

The default setting is `disable`, so sessions are dropped by IPS engine when the system enters fail-open mode.

When enabled, the IPS engine fails open, and it affects all protocols inspected by FortiOS IPS protocol decoders, including but not limited to HTTP, HTTPS, FTP, SMTP, POP3, IMAP, and so on. When the IPS engine fails open, traffic continues to flow without IPS scanning.

Sessions offloaded to Nturbo do not support fail-open. When Nturbo data path is overloaded, traffic is dropped regardless of fail-open setting.

### IPS buffer size

If system enters fail-open mode frequently, it is possible to increase the IPS socket buffer size to allow more data buffering, which reduces the chances of overloading the IPS engine. You can set the size of the IPS buffer.

<!-- page 2436 -->

**To set the socket buffer size:**

```
config ips global
    set socket-size <int>
end
```

The default socket size and maximum configurable value varies by model. In short, socket-size determines how much data the kernel passes to the IPS engine each time the engine samples packets.

Take caution when modifying the default value. If the socket-size is too large, the higher memory used by the IPS engine may cause the system to enter conserve mode more frequently. If set too low, the system may enter IPS fail-open mode too frequently.

### Session count accuracy

The IPS engine can track the number of open session in two ways. An accurate count uses more resources than a less accurate heuristic count.

**To configure the IPS open session count mode:**

```
config ips global
    set session-limit-mode {accurate | heuristic}
end
```

The default is `heuristic`.

### Protocol decoders

The FortiGate Intrusion Prevention system uses protocol decoders to identify the abnormal traffic patterns that do not meet the protocol requirements and standards. For example, the HTTP decoder monitors traffic to identify any HTTP packets that do not meet the HTTP protocol standards.

To change the ports a decoder examines, you must use the CLI.

**To configure protocol decoder ports:**

```
config ips decoder dns_decoder
    config parameter "port_list"
        set value "100,200,300"
    end
end
```

In this example, the ports examined by the DNS decoder were changed from the default 53 to 100, 200, and 300.

You cannot assign specific ports to decoders that are set to *auto* by default. These decoders can detect their traffic on any port. Specifying individual ports is not necessary.

<!-- page 2437 -->

## SCTP filtering capabilities

A Stream Control Transmission Protocol (SCTP) dissector and Payload Protocol Identifier (PPID) filter can be used to either terminate the SCTP session, or replace the offending data chunk with zeros to keep the client and server sequence numbers synchronized. The SCTP filter action can also pass the data chunk.

**To configure and test an SCTP filter:**

**1.** Configure an SCTP filter profile that uses the reset action:

```
config sctp-filter profile
    edit "sctp"
        set comment "Demo profile"
        config ppid-filters
            edit 1
                set ppid 112233
                set action reset
                set comment "test chunk"
            next
        end
    next
end
```

**2.** Use the SCTP filter profile in a firewall policy:

```
config firewall policy
    edit 1
        set name "1"
        set srcintf "port38"
        set dstintf "port37"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "new-deep-inspection"
        set sctp-filter-profile "sctp"
        set logtraffic all
    next
end
```

**3.** On the SCTP client, confirm that the connection works and send a data chunk with PPID 112233.

<!-- page 2438 -->

**4.** The IPS engine detects the data chunk. The PPID matches the PPID filter, and the filter action is reset, so the data chunk is not received on the server, and the session is terminated.

**5.** Change the filter action to replace:

```
config sctp-filter profile
    edit "sctp"
        config ppid-filters
            edit 1
                set action replace
            next
        end
    next
end
```

**6.** Resend the data chunk. **7.** The IPS engine detects the data chunk. The PPID matches the PPID filter, and the filter action is replace, so the data chunk is replaced with zeros.

<!-- page 2439 -->

## Diameter protocol inspection

Diameter protocol inspection is supported on the FortiGate, which offers the following capabilities.

- Diameter-based packet forwarding and routing: the FortiGate can forward and route Diameter packets that match a firewall policy with an enabled and assigned `diameter-filter profile`. These diameter packets traverse over SCTP or TCP on the reserved port 3868.

- Packet sanity checking: this feature checks if the packet passing through the FortiGate conforms to the Diameter protocol standards as defined in RFC 3588.

- This includes checking the release version field, error command flags, message length, reserved command flag bits, command code, and tracking the request and answer of the Diameter-based packets.

- Logging: for network auditing purposes, the traffic for both dropped and forwarded Diameter-based packets of the supported commands can be logged. By default, these are disabled.

Diameter protocol is particularly important on interfaces that are used to exchange information with roaming partners, through the Internetwork Packet Exchange (IPX) network.

This feature requires a valid IPS license.

```
config diameter-filter profile
    edit <name>
        set monitor-all-messages {enable | disable}
        set log-packet {enable | disable}
        set track-requests-answers {enable | disable}
        set missing-request-action {allow | block | reset | monitor}
        set protocol-version-invalid {allow | block | reset | monitor}
        set message-length-invalid {allow | block | reset | monitor}
        set request-error-flag-set {allow | block | reset | monitor}
        set cmd-flags-reserve-set {allow | block | reset | monitor}
        set command-code-invalid {allow | block | reset | monitor}
        set command-code-range <min-max>
    next
end
```

<!-- page 2440 -->
| **Command** | **Description** |
|---|---|
| `monitor-all-messages {enable` `\| disable}` | Enable/disable logging for all User-Name and Result-Code AVP messages. |
| `log-packet {enable \|` `disable}` | Enable/disable packet log for triggered Diameter settings. |
| `track-requests-answers` `{enable \| disable}` | Enable/disable validation that each answer has a corresponding request. |
| `missing-request-action` `{allow \| block \| reset` `\| monitor}` | Set the action to be taken for answers without a corresponding request. • `allow`: allow or pass matching traffic. • `block`: block or drop matching traffic. • `reset`: reset sessions for matching traffic. • `monitor`: allow and log matching traffic. |
| `protocol-version-invalid` `{allow \| block \| reset` `\| monitor}` | Set the action to be taken for an invalid protocol version. • `allow`: allow or pass matching traffic. • `block`: block or drop matching traffic. • `reset`: reset sessions for matching traffic. • `monitor`: allow and log matching traffic. |
| `message-length-invalid` `{allow \| block \| reset` `\| monitor}` | Set the action to be taken for an invalid message length. • `allow`: allow or pass matching traffic. • `block`: block or drop matching traffic. • `reset`: reset sessions for matching traffic. • `monitor`: allow and log matching traffic. |
| `request-error-flag-set` `{allow \| block \| reset` `\| monitor}` | Set the action to be taken for request messages with an error flag set. • `allow`: allow or pass matching traffic. • `block`: block or drop matching traffic. • `reset`: reset sessions for matching traffic. • `monitor`: allow and log matching traffic. |
| `cmd-flags-reserve-set {allow` `\| block \| reset \|` `monitor}` | Set the action to be taken for messages with a command flag reserve bits set. • `allow`: allow or pass matching traffic. • `block`: block or drop matching traffic. • `reset`: reset sessions for matching traffic. • `monitor`: allow and log matching traffic. |
| `command-code-invalid {allow` `\| block \| reset \|` `monitor}` | Set the action to be taken for messages with an invalid command code. • `allow`: allow or pass matching traffic. • `block`: block or drop matching traffic. • `reset`: reset sessions for matching traffic. |
| **Command** | **Description** |
|  | • `monitor`: allow and log matching traffic. |
| `command-code-range <min-max>` | Set the valid range for command codes (min = 0, max = 16777215, default = 256-16777213). |

<!-- page 2441 -->

**To configure Diameter protocol inspection:**

**1.** Configure the Diameter filter profile:

```
config diameter-filter profile
    edit "diameter_profile"
        set monitor-all-messages disable
        set log-packet enable
        set track-requests-answers enable
        set missing-request-action block
        set protocol-version-invalid block
        set message-length-invalid block
        set request-error-flag-set block
        set cmd-flags-reserve-set block
        set command-code-invalid block
        set command-code-range 256-1677213
    next
end
```

**2.** Apply the Diameter filter to a firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port1"
        set dstintf "port3"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "deep-inspection"
        set diameter-filter-profile "diameter_profile"
        set logtraffic all
        set auto-asic-offload disable
    next
end
```

NTurbo does not fully support SCTP, so if the configuration includes Diameter-over-SCTP, the `auto-asic-offload` setting should be disabled in the firewall policy. Otherwise, IPS does not get the full session packets.

<!-- page 2442 -->

### Sample logs

**No matching request:**

```
1: date=2023-11-09 time=11:04:32 eventtime=1699556673071701052 logid="0419016386" type="utm"
subtype="ips" eventtype="signature" level="alert" vd="vdom1" severity="info" srcip=10.1.100.32
srccountry="Reserved" dstip=172.16.200.33 dstcountry="Reserved" srcintf="port1"
srcintfrole="undefined" dstintf="port3" dstintfrole="undefined" sessionid=163572 action="dropped"
proto=132 service="sctp/3868" policyid=1 poluuid="c17362a6-7a84-51ee-0025-80ce4c60ec49"
policytype="policy" attack="Diameter.Response.Message.No.Matching.Request.Found"
direction="outgoing" attackid=52234 ref="http://www.fortinet.com/ids/VID52234"
incidentserialno=60817776 msg="diameter_decoder:
Diameter.Response.Message.No.Matching.Request.Found, command_code=317"
```

**Invalid protocol version:**

```
1: date=2023-11-08 time=20:20:54 eventtime=1699503655386037801 logid="0419016386" type="utm"
subtype="ips" eventtype="signature" level="alert" vd="vdom1" severity="info" srcip=10.1.100.32
srccountry="Reserved" dstip=172.16.200.33 dstcountry="Reserved" srcintf="port1"
srcintfrole="undefined" dstintf="port3" dstintfrole="undefined" sessionid=117419 action="dropped"
proto=132 service="sctp/3868" policyid=1 poluuid="c17362a6-7a84-51ee-0025-80ce4c60ec49"
policytype="policy" attack="Diameter.Invalid.Version" direction="outgoing" attackid=52229
ref="http://www.fortinet.com/ids/VID52229" incidentserialno=60817657 msg="diameter_decoder:
Diameter.Invalid.Version, protocol_version=2"
```

**Incorrect message length:**

```
1: date=2023-11-08 time=19:18:10 eventtime=1699499890820325221 logid="0419016386" type="utm"
subtype="ips" eventtype="signature" level="alert" vd="vdom1" severity="info" srcip=10.1.100.32
srccountry="Reserved" dstip=172.16.200.33 dstcountry="Reserved" srcintf="port1"
srcintfrole="undefined" dstintf="port3" dstintfrole="undefined" sessionid=113487 action="dropped"
proto=132 service="sctp/3868" policyid=1 poluuid="c17362a6-7a84-51ee-0025-80ce4c60ec49"
policytype="policy" attack="Diameter.Incorrect.Message.Length" direction="outgoing" attackid=52230
ref="http://www.fortinet.com/ids/VID52230" incidentserialno=60817601 msg="diameter_decoder:
Diameter.Incorrect.Message.Length, message_length=174, packet_length=164"
```

**Request error flag:**

```
1: date=2023-11-08 time=19:27:29 eventtime=1699500449951027175 logid="0419016386" type="utm"
subtype="ips" eventtype="signature" level="alert" vd="vdom1" severity="info" srcip=10.1.100.32
srccountry="Reserved" dstip=172.16.200.33 dstcountry="Reserved" srcintf="port1"
srcintfrole="undefined" dstintf="port3" dstintfrole="undefined" sessionid=114134 action="dropped"
proto=132 service="sctp/3868" policyid=1 poluuid="c17362a6-7a84-51ee-0025-80ce4c60ec49"
policytype="policy" attack="Diameter.Request.Message.Error.Flag.Set" direction="outgoing"
attackid=52231 ref="http://www.fortinet.com/ids/VID52231" incidentserialno=60817619 msg="diameter_
decoder: Diameter.Request.Message.Error.Flag.Set, command_flags=A0"
```

<!-- page 2443 -->
**Incorrect reserved bits:**

```
1: date=2023-11-08 time=19:31:10 eventtime=1699500670891359990 logid="0419016386" type="utm"
subtype="ips" eventtype="signature" level="alert" vd="vdom1" severity="info" srcip=10.1.100.32
srccountry="Reserved" dstip=172.16.200.33 dstcountry="Reserved" srcintf="port1"
srcintfrole="undefined" dstintf="po/cdoc/ImplementationDoc5906/FGT_FileFilter_7-4_2512_
202311090951_correct config.confrt3" dstintfrole="undefined" sessionid=114400 action="dropped"
proto=132 service="sctp/3868" policyid=1 poluuid="c17362a6-7a84-51ee-0025-80ce4c60ec49"
policytype="policy" attack="Diameter.Incorrect.Reserved.Bits" direction="outgoing" attackid=52232
ref="http://www.fortinet.com/ids/VID52232" incidentserialno=60817626 msg="diameter_decoder:
Diameter.Incorrect.Reserved.Bits, command_flags=82"
```

**Out-of-range command code:**

```
2: date=2023-11-08 time=16:59:41 eventtime=1699491581561225681 logid="0419016386" type="utm"
subtype="ips" eventtype="signature" level="alert" vd="vdom1" severity="info" srcip=10.1.100.32
srccountry="Reserved" dstip=172.16.200.33 dstcountry="Reserved" srcintf="port1"
srcintfrole="undefined" dstintf="port3" dstintfrole="undefined" sessionid=106658 action="dropped"
proto=132 service="sctp/3868" policyid=1 poluuid="c17362a6-7a84-51ee-0025-80ce4c60ec49"
policytype="policy" attack="Diameter.Message.Command.Overlong" direction="outgoing" attackid=52233
ref="http://www.fortinet.com/ids/VID52233" incidentserialno=60817600 msg="diameter_decoder:
Diameter.Message.Command.Overlong, command_code=255, range_min=256, range_max=1677213"
```

## IPS signature filter options

IPS signature filter options include hold time, CVE pattern, and IPS sensor attributes.

### Hold time

The hold time option allows you to set the amount of time that signatures are held after a FortiGuard IPS signature update per VDOM. During the holding period, the signature's mode is monitor. The new signatures are enabled after the hold time to avoid false positives.

The hold time can be from 0 days and 0 hours (default) up to 21 days, in the format `##d##h`.

**To configure the amount of time to hold and monitor IPS signatures:**

```
config system ips
    set signature-hold-time 3d12h
    set override-signature-hold-by-id enable
end
```

When a signature that is on hold is matched, the log will include the message `signature is on hold`:

```
date=2010-07-06 time=00:00:57 logid="0419016384" type="utm" subtype="ips" eventtype="signature"
level="alert" vd="vd1" eventtime=1278399657778481842 tz="-0700" severity="info" srcip=10.1.100.22
srccountry="Reserved" dstip=172.16.200.55 srcintf="port13" srcintfrole="undefined"
dstintf="port14" dstintfrole="undefined" sessionid=3620 action="detected" proto=6 service="HTTP"
policyid=1 attack="Eicar.Virus.Test.File" srcport=52170 dstport=80 hostname="172.16.200.55"
url="/virus/eicar" direction="incoming" attackid=29844 profile="test"
ref="http://www.fortinet.com/ids/VID29844" incidentserialno=25165825 msg="file_transfer:
Eicar.Virus.Test.File, (signature is on hold)"
```

<!-- page 2444 -->
**To view signatures being held by rule ID 29844 on the VDOM:**

```
# diagnose ips signature on-hold vd1 29844
Rule: 29844, attack_id: 58886, last updated: 20170411
Rule: 29844, attack_id: 59517, last updated: 20170411
Rule: 29844, attack_id: 60105, last updated: 20170411
...
```

**To view all help signatures on the VDOM:**

```
# diagnose ips signature on-hold vd1
Rule: 17541, attack_id: 20899, last updated: 20140423
Rule: 17557, attack_id: 20934, last updated: 20140423
Rule: 17559, attack_id: 20932, last updated: 20140423
Rule: 17560, attack_id: 20933, last updated: 20140423
Rule: 17562, attack_id: 20928, last updated: 20170908
Rule: 17677, attack_id: 21187, last updated: 20171106
Rule: 17713, attack_id: 43756, last updated: 20140424
Rule: 17759, attack_id: 21298, last updated: 20140423
...
```

When diagnosing IPS signatures in the CLI, the `Rule` field corresponds to the `attackid` log field, the *ID* in the FortiGate GUI, as well as the IPS entry ID in the FortiGuard IPS encyclopedia.

### Viewing on hold information in the GUI

On hold signatures are grayed out in the GUI with an hourglass icon beside the signature name. A tooltip displays the on hold expiry time and other details.

On the *Security Profiles > IPS Signatures* page, for example, the *Adobe.Reader.Annots.api.setProps.Use.After.Free* signature is on hold. Hover over the grayed-out entry to view the tooltip, which includes the action and hold time expiry. On this page, all on hold signatures are displayed as on hold regardless of whether `override-signature-hold-by-id` is enabled.

<!-- page 2445 -->

The same tooltip is available on the *Edit IPS Sensor* (*Security Profiles > Intrusion Prevention*) page when creating or editing the IPS signatures. In the *Add Signatures* pane when the *Type* is *Signature*, signatures on hold are only displayed as on hold if `override-signature-hold-by-id` is enabled.

You can still use on hold signatures in an IPS sensor profile; however, the profile will not block matching traffic. It will monitor it instead (logging in effect) until the on hold time expires.

### CVE pattern

The CVE pattern option allows you to filter IPS signatures based on CVE IDs or with a CVE wildcard, ensuring that any signatures tagged with that CVE are automatically included.

**To configure CVE patterns for CVE-2010-0177 and all CVE-2017 CVEs:**

```
config ips sensor
    edit "cve"
        set comment "cve"
        config entries
            edit 1
                set cve "cve-2010-0177"
                set status enable
                set log-packet enable
                set action block
            next
            edit 2
                set cve "cve-2017"
                set action reset
            next
        end
    next
end
```

For example, the CVE of the IPS signature *Mozilla.Firefox.PluginArray.NsMimeType.Code.Execution* is CVE-2010-0177. This matches the CVE filter in the IPS sensor, so traffic is blocked and logged:

<!-- page 2446 -->

```
date=2020-07-13 time=15:44:56 logid="0419016384" type="utm" subtype="ips" eventtype="signature"
level="alert" vd="vd1" eventtime=1594593896666145871 tz="-0700" severity="critical"
srcip=10.1.100.22 srccountry="Reserved" dstip=172.16.200.55 srcintf="port2"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" sessionid=1638 action="dropped"
proto=6 service="HTTPS" policyid=1 attack="Mozilla.Firefox.PluginArray.NsMimeType.Code.Execution"
srcport=58298 dstport=443 hostname="172.16.200.55" url="/Mozilla" direction="incoming"
attackid=20853 profile="sensor-1" ref="http://www.fortinet.com/ids/VID20853"
incidentserialno=124780667 msg="web_client:
Mozilla.Firefox.PluginArray.NsMimeType.Code.Execution," crscore=50 craction=4096
crlevel="critical"
```

### IPS sensor attributes

When configuring IPS sensor profiles, IPS signatures can be filtered based on the attributes: default status, default action, vulnerability type, and the last update date. When monitoring the specific, filtered signatures, logs are not generated for other, irrelevant signatures.

This avoids generating a lot of false positives due to many signatures having the pass action, which is never logged.

**To configure filters in an IPS sensor profile:**

```
config ips sensor
    edit "test_default"
        config entries
            edit 1
                set default-action pass
                set default-status enable
                set vuln-type 12
                set last-modified before 2020/02/02
            next
        end
    next
end
```

| `default-action {pass \| block` `\| all}` | Filter by signatures' default actions (default = all). |
|---|---|
| `default-status {enable \|` `disable \| all}` | Filter by signatures' default statuses (default = all). |
| `vuln-type <integer> ...` `<integer>` | Filter by signatures' vulnerability types. |
| `last-modified {before \|` `after \| between}` `<date> [end-date]` | Filter by signatures' last modified date (default = before 00/00/00). The date format is `yyyy/mm/dd`. The year range is 2001 - 2050. |

When the IPS profile is used in a firewall profile and then the EICAR virus test file signature is triggered, the signature matches the values set in the filter and logs are generated:

```
1:date=2022-02-15 time=14:07:03 eventtime=1644962823303491048 tz="-0800" logid="0419016384"
type="utm" subtype="ips" eventtype="signature" level="alert" vd="vd1" severity="info"
srcip=10.1.100.11 srccountry="Reserved" dstip=172.16.200.55 dstcountry="Reserved" srcintf="port38"
srcintfrole="undefined" dstintf="port37" dstintfrole="undefined" sessionid=1171 action="detected"
proto=6 service="HTTP" policyid=1 poluuid="623d2d28-8ea7-51ec-00ef-7549685a77c2"
policytype="policy" attack="Eicar.Virus.Test.File" srcport=47230 dstport=80
hostname="172.16.200.55" url="/virus/eicar" direction="incoming" attackid=29844 profile="test_
default" ref="http://www.fortinet.com/ids/VID29844" incidentserialno=103809025 msg="file_transfer:
Eicar.Virus.Test.File"
# get ips rule status | grep Eicar.Virus.Test.File -A 18
rule-name: "Eicar.Virus.Test.File"
rule-id: 29844
rev: 10.111
date: 1491926400
action: pass
status: enable
log: disable
log-packet: disable
severity: 0.info
service: TCP, HTTP, FTP, SMTP, POP3, IMAP, NNTP
location: server, client
os: All
application: Other
rate-count: 0
rate-duration: 0
rate-track: none
rate-mode: continuous
vuln_type: Anomaly
```

<!-- page 2447 -->
## IPS with botnet C&C IP blocking

The *Botnet C&C* section consolidates multiple botnet options in the IPS profile. This allows you to enable botnet blocking across all traffic that matches the policy by configuring one setting in the GUI, or by the `scan-botnet-connections` option in the CLI.

**To configure botnet C&C IP blocking in the GUI:**

**1.** Go to *Security Profiles > Intrusion Prevention*, and click *Create New* to create a new IPS sensor, or double-click an existing IPS sensor to open it for editing. **2.** Navigate to the *Botnet C&C* section. **3.** For *Scan Outgoing Connections to Botnet Sites*, select *Block* or *Monitor*.

<!-- page 2448 -->

**4.** Configure the other settings as needed. **5.** Click *OK* to save the IPS sensor. **6.** Add the IPS sensor to a firewall policy. The IPS engine will scan outgoing connections to botnet sites. If you access a botnet IP address, an IPS log is generated for this attack. **7.** Go to *Log & Report > Security Events* and click the *Intrusion Prevention* card to view the log.

**To configure botnet C&C IP blocking in the CLI:**

```
config ips sensor
    edit "Demo"
        set scan-botnet-connections {disable | block | monitor}
    next
end
```

The `scan-botnet-connections` option is no longer available in the following CLI commands:

- `config firewall policy`

- `config firewall interface-policy`

- `config firewall proxy-policy`

- `config firewall sniffer`

**Sample log**

```
# execute log filter category 4
# execute log display
1 logs found.
1 logs returned.
1: date=2022-04-28 time=16:18:34 eventtime=1651187914585406621 tz="-0700" logid="0422016400"
type="utm" subtype="ips" eventtype="botnet" level="warning" vd="vd1" msg="Botnet C&C
Communication." severity="critical" srcip=10.1.100.11 srccountry="Reserved" dstip=2.58.149.169
srcintf="port13" srcintfrole="undefined" dstintf="port14" dstintfrole="undefined" sessionid=894198
action="dropped" srcport=41798 dstport=80 proto=6 service="HTTP" policyid=1 profile="sensor-1"
direction="outgoing" attack="Loki" attackid=7630239 ref="http://www.fortinet.com/be?bid=7630239"
crscore=50 craction=4 crlevel="critical"
```

<!-- page 2449 -->
### Botnet IPs and domains lists

**To view botnet IPs and domains lists:**

**1.** Go to *System > FortiGuard*. **2.** Go to the *Subscriptions > Licensed* tab. **3.** Expand *Advanced Malware Protection* to view *Botnet domain definitions* information.

**4.** Click the action.

### Botnet C&C domain blocking

**To block connections to botnet domains:**

**1.** Go to *Security Profiles > DNS Filter*, and click *Create New*, or double-click an existing filter to open it for editing. **2.** Enable *Redirect botnet C&C requests to Block Portal*.

<!-- page 2450 -->

**3.** Configure the other settings as needed. **4.** Click *OK*. **5.** Add the filter profile to a firewall policy.

### Botnet C&C URL blocking

**To block malicious URLs:**

**1.** Go to *Security Profiles > Intrusion Prevention*, and click *Create New*, or double-click an existing filter to open it for editing. **2.** Enable *Block malicious URLs*.

**3.** Configure the other settings as needed. **4.** Click *OK*.

<!-- page 2451 -->

**5.** Add the sensor to a firewall policy.

### Botnet C&C signature blocking

**To add IPS signatures to a sensor:**

**1.** Go to *Security Profiles > Intrusion Prevention*, and click *Create New*, or double-click an existing sensor to open it for editing. **2.** In the *IPS Signatures and Filters* section, click *Create New*. A list of available signatures appears. **3.** For *Type*, select *Signature*. Select the signatures you want to include from the list. **4.** Configure the other settings as needed. **5.** Click *Add Selected*.

**6.** Click *OK* to add the IPS signatures to the IPS sensor. **7.** Click *OK* to save the IPS sensor. **8.** Add the sensor to a firewall policy to detect or block attacks that match the IPS signatures.

## IPS signatures for the operational technology security service

The FortiGuard Operational Technology (OT) includes both application control and intrusion prevention signatures for industrial applications and protocols. The OT attack definitions are only updated if the FortiGate has a valid OT Security Services license and an IPS security profile is used in a policy.

By default, OT signatures are excluded from the signature lists in the GUI.

<!-- page 2452 -->

**To verify that the FortiGate has a valid OT Security Service license:**

**1.** Go to *System > FortiGuard > Subscriptions* tab. **2.** In the *Licensed* content, check the license status of *Operational Technology (OT) Security Service*. **3.** Expand the *Operational Technology (OT) Security Service* entry to see the current versions.

**To force the industrial DB attack definitions to update:**

**1.** Optionally, create an IPS profile: **a.** Go to *Security Profiles > Intrusion Prevention* and click *Create New*. **b.** Enter a name for the profile. **c.** In the *IPS Signatures and Filters* table click *Create New*. **d.** Click *OK*. **e.** Click *OK*. See Intrusion prevention on page 2422 for more information. **2.** Use the IPS profile in a policy: **a.** Go to *Policy & Objects > Firewall Policy*. **b.** Edit an existing policy, or click *Create New* to create a new policy. **c.** Under *Security Profiles*, enable *IPS* and select an IPS profile. **d.** Configure the remaining settings as needed, then click *OK*. **3.** Go to *System > FortiGuard* and either click *Update Licenses & Definitions Now*, or wait for the next automatic update. The update could take a few minutes. **4.** Refresh the page, then check the *Operational Technology (OT) Security Service* versions to confirm that they have been updated.

**To make OT IPS and application control signatures available in the GUI:**

```
config ips global
    set exclude-signatures none
end
```

**To view the signatures in the GUI:**

**1.** Go to *Security Profiles > Application Signatures* and to find signatures that identify OT protocols. **2.** Go to *Security Profiles > IPS Signatures* to find signatures that detect networks attacks that target OT assets.

**To see the entire list of OT IPS Rules and OT Application Control rules, go to the following links:**

- https://www.fortiguard.com/encyclopedia?type=otips

- https://www.fortiguard.com/encyclopedia?type=otapp

**To see the list of Industrial Application Control signatures, go to the following link:**

- https://www.fortiguard.com/appcontrol?category=Industrial

<!-- page 2453 -->

## IPS sensor for IEC 61850 MMS protocol

IEC 61850 is a SCADA protocol whose services are mapped to a number of protocols, including MMS services. MMS/ICCP detection is supported in IPS. The purpose of the MMS dissectors is to identify every IEC 61850 service to distinguish different MMS/ICCP messages. IPS engine 6.0.12 and later support MMS dissectors.

The following scenarios are also supported:

- Multiple MMS PDUs are transferred in one TCP payload, and the IPS engine identifies individuals.

- An MMS message is split over multiple TCP segments, where MMS runs over COTP segments.

- ICCP/TASE.2 that also uses MMS transport (ISO transport over TCP for ICCP) is detected.

OT signatures must be enabled in the global IPS settings to receive MMS/ICCP signatures. By default, OT signatures are excluded.

```
config ips global
    set exclude-signatures {none | ot}
end
```

Below are some OT signatures for MMS/ICCP messages that can be detected by the IPS engine. This is not an exhaustive list.

- MMS_GetNameList.Request

- MMS_GetNamedVariableListAttributes.Request

- MMS_GetVariableAccessAttributes.Request

- MMS_Identify.Request

- MMS_Initiate.Request

- MMS_Read.Request

- MMS_Reset.Request

- ICCP_Transfer.Reporting

- ICCP_Create.Dataset

- ICCP_Abort

- ICCP_Start.Transfer.DSTransferSet

- ICCP_Get.Dataset.Element.Values

- ICCP_Get.Next.DSTransfer.Set.Value

- ICCP_Delete.Dataset

- ICCP_Start.Transfer.IMTransferSet

<!-- page 2454 -->

### Diagnose command

The COTP dissector adds support for identifying every MMS PDU, and let the IPS engine separate them, like the Modbus and IEC-104 services for example.

```
# diagnose ips debug enable all
# diagnose debug enable
[284@78]ips_l7_dsct_processor: serial=8142 create: cotp
[284@78]ips_l7_dsct_processor: serial=8142 create: iec104
[284@78]ips_l7_dsct_processor: serial=8142 create: modbus
```

### Log samples

MMS dissectors can be triggered, and MMS/ICCP signatures can be monitored and logged.

**Log samples:**

```
date=2020-03-26 time=15:51:10 logid="1059028704" type="utm" subtype="app-ctrl"
eventtype="signature" level="information" vd="vd1" eventtime=1585263070836106492 tz="-0700"
appid=43699 srcip=10.1.100.242 dstip=172.16.200.106 srcport=50963 dstport=102 srcintf="port13"
srcintfrole="undefined" dstintf="port14" dstintfrole="undefined" proto=6 service="tcp/26112"
direction="outgoing" policyid=1 sessionid=2711 applist="test" action="pass"
appcat="Operational.Technology" app="MMS_Read.Request" incidentserialno=376610508
msg="Operational.Technology: MMS_Read.Request," apprisk="elevated"
date=2020-03-26 time=16:15:45 logid="1059028704" type="utm" subtype="app-ctrl"
eventtype="signature" level="information" vd="vd1" eventtime=1585091746264983273 tz="-0700"
appid=44684 srcip=10.1.100.242 dstip=172.16.200.106 srcport=41665 dstport=102 srcintf="port13"
srcintfrole="undefined" dstintf="port14" dstintfrole="undefined" proto=6 service="tcp/26112"
direction="incoming" policyid=1 sessionid=194463 applist="test" action="pass"
appcat="Operational.Technology" app="ICCP_Transfer.Reporting" incidentserialno=762763993
msg="Operational.Technology: ICCP_Transfer.Reporting," apprisk="elevated"
```

## IPS Modbus TCP decoder

Modbus TCP is a protocol used to facilitate communication between devices in the Operational Technology (OT) environment. By default, it uses TCP/502 port for communication.

The IPS engine supports the Modbus TCP decoder, allowing it to decode Modbus protocol messages and enable application control signatures for Modbus commands and parameters. See Matching multiple parameters on application control signatures on page 2392 for information about parameter-level application policies.

OT IPS signatures must be enabled in the global IPS settings to receive Modbus signatures for application control and vulnerability protection. OT IPS signatures are part of the FortiGuard OT security service, and are excluded by default.

<!-- page 2455 -->

**To include OT IPS signatures:**

```
config ips global
    set exclude-signatures none
end
```

Modbus application control signatures are listed on *Security Profiles > Application Signatures*. Search for *Modbus* to see the Modbus signatures, such as *Modbus_Diagnostics* and *Modbus_Read.Coils*.

Modbus vulnerability protection signatures are listed on *Security Profiles > IPS Signatures*. Search for *Modbus* to see the Modbus signatures.

By default, the Modbus decoder listens on TCP/502 port only, but can be configured to listen on additional TCP ports.

<!-- page 2456 -->

**To configure the Modbus decoder to listen on additional TCP ports:**

```
config ips decoder "modbus_decoder"
    config parameter "port_list"
        set value "502:505"
    end
end
```

## AI and ML-based IPS detection

As cyber threats become increasingly sophisticated, traditional signature-based detection is struggling to keep up. To improve it, AI and machine learning-based models are trained on features extracted during protocol decoding, such as HTTP traffic. These models act as classifiers, distinguishing exploits from clean traffic through supervised learning.

Instead of applying machine learning (ML) models blindly across all traffic, we will first use signatures for preliminary filtering, allowing AI-based detection to be more targeted and efficient. This hybrid approach will reduce false positives while maintaining high performance.

### CLI syntax

The setting is enabled by default at the IPS global setting level:

```
config ips global
    set machine-learning-detection {enable | disable}
end
```

The `AI/Machine Learning IPS Definitions` package is downloaded by FortiOS from FortiGuard through FortiGuard updates. Devices with active IPS subscription can download this package. The package can be viewing in the `diagnose autoupdate versions` output.

```
# diagnose autoupdate versions | grep -A 7 AI
AI/Machine Learning IPS Definitions
---------
Version: 2503.00100 signed
Contract Expiry Date: Thu Jan
                               1 2032
Last Updated using manual update on Thu Mar 13 18:01:37 2025
Last Update Attempt: Thu Mar 13 18:01:37 2025
Result: Updates Installed
```

The IPS machine learning database version is displayed in the output of `get system status` command.

```
  # get system status
  Version: FortiGate-1101E v7.6.3,build3495,250313 (interim)
  First GA patch build date: 240724
  Security Level: Low
  ...
IPS-MLDB: 2503.00100(2025-03-13 03:43)
...
```

<!-- page 2457 -->
The IPS machine learning rules can be displayed in the output of `get ips rule status` command. For example, looking up rule `57293` returns the following:

```
# get ips rule status | grep -B 2 -A 16
57293
rule-name: "Backdoor.Cobalt.Strike"
rule-id: 57293
rev: 0.000
date: 2025-03-12 09:00:00
action: pass
status: enable
log: disable
log-packet: disable
severity: 3.high
service: TCP, HTTP
location: client
os: All
application: All
rate-count: 0
rate-duration: 0
rate-track: none
rate-mode: continuous
```

### Example

In the following example, AI and ML-based IPS detection is implemented on a regular firewall policy. As the IPS machine learning detection runs alongside traditional IPS signature detection, the configuration of the IPS sensor remains the same.

**To add AI and ML-based IPS detection:**

**1.** Configure an IPS sensor with machine learning signature `Backdoor.Cobalt.Strike` set to `block`:

```
config ips sensor
    edit "MI-test"
        config entries
            edit 1
                set rule 57293
                set status enable
                set action block
            next
        end
    next
end
```

**2.** Apply the IPS sensory to a firewall policy:

<!-- page 2458 -->

```
config firewall policy
    edit 1
        set name "test"
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set ips-sensor "MI-test"
    next
end
```

**3.** Generate traffic from the client. **4.** Review the IPS event logs:

```
# execute log filter category 4
date=2025-03-14 time=11:46:12 eventtime=1741977972028174920 tz="-0700" logid="0419016384"
type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="high"
srcip=10.1.100.240 srccountry="Reserved" dstip=172.16.200.240 dstcountry="Reserved"
srcintf="port2" srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" sessionid=4012
action="dropped" proto=6 service="HTTP" policyid=1 poluuid="9d827014-00fa-51f0-e5af-
640cfd149b4a" policytype="policy" attack="Backdoor.Cobalt.Strike" srcport=52294 dstport=80
hostname="10.0.2.78" url="/understand/CYBERDOCS31/S4IR30UL" agent="Mozilla/5.0 (Windows NT
6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/52.0.2743.116 Safari/537.36"
httpmethod="GET" direction="incoming" attackid=57293 profile="MI-test"
ref="http://www.fortinet.com/ids/VID57293" incidentserialno=181403686 msg="backdoor:
Backdoor.Cobalt.Strike" forwardedfor="IK_
Z9RMF9GQECAZ5RZZ5CMHSUZZD4YTH6K8=\x07\x10Z%at=Icr>Gav=Jas?Nav?Coy?Lb<B`u?Baz=Jas<Bb~>Ga
{2Laz<Maz2Oaz>Fcz>G`t<M`}>Ca{>Fcr>F`r" crscore=30 craction=8192 crlevel="high"
```

**5.** Review the IPS debug logs:

```
# diagnose ips debug enable all
# diagnose debug enable
...
[699@214]ips_process_event: ctx 14: 6 => 2
[699@214]ips_process_event: ctx 14: 2 => 4
[699@214]ips_ml_classify_internal: model=0 labels=[0.9960013, 0.0]@0=0.9960013
[699@214]ips_match_rule: pattern matched 57293,99455: Backdoor.Cobalt.Strike
[699@214]ips_match_rule: matched rule 57293 99455 Backdoor.Cobalt.Strike (weight:0)
[699@214]ips_match_candidates: set best rule 57293 99455 Backdoor.Cobalt.Strike
[699@214]ips_set_pkt_verdict: action=DROP
[699@214]ips_set_pkt_verdict: turn tcp drop to DROP_SESSION
[699@214]ips_report_alert_va_internal: v_id=57293, a_id=99455, log=1, log_pkt=1
[699@214]ips_log: id=57293 conf=0x44, action=1
[699@214]ips_log_packet: aid=99455 log=0xb
[699@214]match_ips: disarm ftgd queries when request is to be blocked.
[699@214]ips_process_event: ctx 14: 4 => 3
[699@214]ips_handle_pkt_verdict: drop a session, size=296
[699@214]ips_session_sched_release: serial=7429 close session 0x7f8a84751018, reason 0
[699@214]ips_process_event: ctx 14: 3 => 5
[699@-1]ips_dsct_http_prep_release_sess: sess 214: http release proxy layer
```

<!-- page 2459 -->
To filter the debug logs to only display the bolded results, enter `diagnose ips` `debug enable ml` instead.

## Support Ethernet layer protocols in the IPS engine

The IPS engine has been enhanced to detect industrial Ethernet protocols such as LLDP, GOOSE, EtherCAT, and PROFINET RT. Device detection starts to detect and log the Ethernet devices through the L2 protocol. Additionally, the IPS sensor detects the Ethernet protocol and logs the traffic.

Custom signature rules have been enhanced with three new rule options for `ethertype`, `mac_src`, and `mac_dst`.

The L2 protocol to be detected by the custom signature is specified by the administrator through the Ethertype hexadecimal value for the `ethertype` option.

In Examples 2 and 3 below, the `ethertype` value of `0x88cc` is used to detect LLDP protocol traffic.

The following examples are explored:

- Example 1: Ethernet protocol device detection on the interface on page 2459

- Example 2: Ethernet protocol detection with custom IPS signatures on the interface policy on page 2460

- Example 3: Ethernet protocol detection with custom IPS signatures on the sniffer policy on page 2462

### Example 1: Ethernet protocol device detection on the interface

Device detection requires new signatures included in both the IoT Detection package and OT Detection package, which will be available in future FortiGuard updates.

In this example, the IPS engine detects Ethernet devices, such as those using the LLDP protocol, which contains device information.

**To apply Ethernet protocol device detection on the interface:**

**1.** Enable device detection and passive gathering of identity information about the host:

```
config system interface
    edit "port15"
        set vdom "root"
        set type physical
        set device-identification enable
        set snmp-index 17
    next
end
```

<!-- page 2460 -->
**2.** Apply the interface to the firewall interface policy:

```
config firewall interface-policy
    edit 1
        set interface "port15"
        set srcaddr "all"
        set dstaddr "all"
        set service "ALL"
    next
end
```

**3.** Generate traffic from the client. **4.** Review the application control log for device detection on Ethernet protocol LLDP:

```
# diagnose log filter category 4
# diagnose log display
1: date=2025-03-20 time=18:46:52 eventtime=1742521612517801102 tz="-0700" logid="1059028738"
type="utm" subtype="app-ctrl" eventtype="signature" level="warning" vd="root" ethertype=35020
srcmac="00:0c:29:c6:ae:bf" dstmac="e0:23:ff:83:2d:2d" appid=10008004 srcintf="port15"
srcintfrole="undefined" dstintf="port15" dstintfrole="undefined" policyid=1 poluuid="c5ed61a0-
0445-51f0-1e08-ea9d568326bd" policytype="interface-policy" action="pass" appcat="IoT"
app="LLDP.Device.Test" msg="IoT: LLDP.Device.Test" clouddevice="Vendor=HP, Product=ProCurve
Swtich, Model=ProCurve Swtich 2600-8-PWR, Version=H.08.89" apprisk="low"
```

The `ethertype` field has been added in the device detection log. The `src_mac` and `dst_mac` log fields have been added instead of the source and destination IP addresses. These three new fields are not included for regular application control logs.

### Example 2: Ethernet protocol detection with custom IPS signatures on the interface policy

In this example, the IPS sensor is able to detect Ethernet protocols by matching signatures in the NIDS database or by using custom-defined signatures.

**To apply Ethernet protocol detection with custom IPS signatures on the interface policy:**

**1.** Create a new custom signature for LLDP protocol with source MAC address and destination MAC address defined:

```
  config ips custom
     edit "LLDP-test"
         set signature "F-SBID( --attack_id 6312;
                                                   --name \"LLDP-test-mac\"; --default_action
  drop;
        --ethertype 0x88cc; --mac_src 00:0c:29:c6:ae:bf; --mac_dst e0:23:ff:83:2d:2d; --
  severity high; --status disable; )"
    next
end
```

<!-- page 2461 -->
**2.** Create a new IPS sensor and allow the new custom signatures to pass:

```
config ips sensor
    edit "l2-test"
        config entries
            edit 1
                set rule 6312
                set status enable
                set action
pass
            next
        end
    next
end
```

The rule identifies the IPS signatures to add to the sensor. **3.** Enable the IPS sensor in a firewall interface policy and apply the new IPS sensor:

```
config firewall interface-policy
    edit 1
        set interface "port15"
        set srcaddr "all"
        set dstaddr "all"
        set service "ALL"
        set ips-sensor-status enable
        set ips-sensor "l2-test"
    next
end
```

**4.** Generate traffic from the client. **5.** Review the IPS sensor log for the Ethernet protocol LLDP custom signature:

```
# diagnose log filter category 4
# diagnose log display
1: date=2025-03-21 time=10:16:03 eventtime=1742577362746522425 tz="-0700" logid="0419016402"
type="utm" subtype="ips" eventtype="signature" level="warning" vd="root" ethertype=35020
srcmac="00:0c:29:c6:ae:bf" dstmac="e0:23:ff:83:2d:2d" srcintf="port15" srcintfrole="undefined"
dstintf="port15" dstintfrole="undefined" policyid=1 poluuid="8fcb4bf0-0675-51f0-fa7a-
9fec94e8115c" policytype="interface-policy" action="dropped" attack="\"LLDP-test\""
attackid=6312 profile="l2-test" incidentserialno=75497498 msg="custom: \"LLDP-test\""
crscore=30 craction=8192 crlevel="high"
```

A new log ID has been created for the L2 detection logs. The `ethertype` field has been added in the device detection log. The `src_mac` and `dst_mac` log fields have been added instead of the source and destination IP addresses. These new fields are not included in a regular IPS sensor log.

<!-- page 2462 -->

### Example 3: Ethernet protocol detection with custom IPS signatures on the sniffer policy

Ethernet protocol detection is supported in sniffer policies. In this example, the software switch with spanning is set for the sniffer detection.

**To apply Ethernet protocol detection with custom IPS signatures on the sniffer policy:**

**1.** Create a new software switch with the destination and source ports for spanning configured:

```
config system switch-interface
    edit "test-sw"
        set vdom "root"
        set member "port2" "port15"
        set span enable
        set span-dest-port "port2"
        set span-source-port "port15"
    next
end
```

**2.** Enable one arm sniffer on the destination interface:

```
config system interface
    edit "port2"
        set vdom "root"
        set ips-sniffer-mode enable
        set type physical
        set snmp-index 4
    next
end
```

**3.** Create a new custom signature for LLDP protocol with source MAC address and destination MAC address defined:

```
config ips custom
    edit "LLDP-test"
        set signature "F-SBID( --attack_id 6312;
                                                 --name \"LLDP-test-mac\"; --default_action
drop;
       --ethertype 0x88cc; --mac_src 00:0c:29:c6:ae:bf; --mac_dst 01:80:c2:00:00:0e; --
severity high; --status disable; )"
    next
end
```

**4.** Configure the IPS sensor:

```
config ips sensor
    edit "g-sniffer-profile"
        set comment "Monitor IPS attacks."
        config entries
            edit 2
                set rule 29844
                set status enable
                set action block
            next
            edit 1
                set rule 6312
                set status enable
                set action pass
            next
        end
    next
end
```

<!-- page 2463 -->
**5.** Apply the interface to the firewall sniffer policy:

```
config firewall sniffer
    edit 1
        set non-ip enable
        set interface "port2"
        set ips-sensor-status enable
        set ips-sensor "g-sniffer-profile"
    next
end
```

Confirm that non-IP address packet sniffing is also enabled. If it is not enabled, L2 traffic will not be detected.

**6.** Generate Ethernet traffic and mirror it to the designated interface port. **7.** Review new log for sniffer policy Ethernet protocol detection:

```
# diagnose log filter category 4
# diagnose log display
1: date=2025-04-14 time=17:28:21 eventtime=1744676901127125507 tz="-0700" logid="0419016402"
type="utm" subtype="ips" eventtype="signature" level="warning" vd="root" ethertype=35020
srcmac="00:0c:29:c6:ae:bf" dstmac="01:80:c2:00:00:0e" srcintf="port2" srcintfrole="undefined"
dstintf="port2" dstintfrole="undefined" policyid=1 poluuid="39650ea6-011e-51f0-c237-
d19ed520eaf1" policytype="sniffer" action="detected" attack="LLDP-test-mac" attackid=6312
profile="g-sniffer-profile" incidentserialno=216006666 msg="custom: LLDP-test-mac" crscore=30
craction=8192 crlevel="high"
```

The Ethernet protocol detection does not support traffic logging; only an IPS log will be generated if the sniffer policy is matched.
