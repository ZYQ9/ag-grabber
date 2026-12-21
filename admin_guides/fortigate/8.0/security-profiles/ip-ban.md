---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Security Profiles"
title: "IP ban"
pages: [3135, 3141]
---

# IP ban

<!-- page 3135 -->

The FortiGate IP ban feature is a powerful tool for network security. It allows the system to block traffic originating from specific IP addresses that are deemed potentially harmful by the system administrator.

When an IP address is banned, any active connections originating from the banned IP address are immediately terminated. Any subsequent connection attempts are rejected by the Kernel’s packet filter, further fortifying the network’s security.

Checks for IP bans are carried out only if there is a corresponding firewall policy with an ACCEPT action. If a match is found, the action is then altered to DENY. In scenarios where there is no matching policy, the connection is refused due to the implicit deny rule that is in effect.

Several methods can be used to ban IP addresses:

- FortiView Source: This method allows you to ban an IP address directly from the *FortiView Sources* monitor. See To ban an IP address for more information.

- IP ban: Administrators can configure an automation stitch with the *IP Ban* action, using a trigger such as a *Compromised Host* or an *Incoming Webhook*. When the automation is triggered, the client PC is quarantined. See Actions on page 5125 and Incoming Webhook Quarantine stitch on page 5091 for more information. The Automation Stitch feature can also be used to configure IP bans from other fabric devices.

- Command line interface (CLI): For those who prefer using command line, IP ban can be added with the CLI. See IP ban using the CLI on page 3136 for more information.

- Security profiles: Most security profiles include a mechanism to ban a source IP address. See IP ban using security profiles on page 3137 for more information.

<!-- page 3136 -->

- DoS policy: A Denial of Service (DoS) policy can be used to block any further traffic from a source IP address that is considered a malicious actor. See DoS policy on page 2168 for more information.

Additionally, administrators can control whether the banned IP list remains intact through a power cycle. See Configuring the persistency for a banned IP list on page 3139 for more information.

## IP ban using the CLI

Administrators can use the following command to manage the banned IP address list:

```
# diagnose user banned-ip {list | add | delete | clear | stat}
```

| **Option** | **Description** |
|---|---|
| `list` | List banned IPs. |
| `add` | Add banned IP address. |
| `delete` | Delete banned IP address. |
| `clear` | Clear all banned IP addresses. |
| `stat` | Statistics |

**To add an IP address to the ban list:**

```
# diagnose user banned-ip add <src4 | src6> <src-ipv4 | src-ipv6> <expiry> <admin | dlp | ips | av
| dos | app>
```

Setting the expiry time to `0` results in an indefinite expiry time. If this is combined with the `banned-ip-persistency` (either `permanent-only` or `all`), the ban becomes permanent.

### Example

In this example, a client PC is configured with the IP address 172.16.200.55, and an administrator adds the IP address to the IP ban list.

**To add an IP address to the ban list:**

```
# diagnose user banned-ip add src4 172.16.200.55 2 admin
```

<!-- page 3137 -->
**To view the banned IP list:**

```
# diagnose user banned-ip list
src-ip-addr
                  created
                                           expires
                                                                   cause
172.16.200.55
                    Tue Jan 16 14:46:00 2024 Tue Jan 16 14:56:00 2024 Administrative
```

**To verify that the banned IP list is working:**

**1.** From the client with the banned IP address of 172.16.200.55, send a DNS query for a domain that is configured on the Central DNS server. **2.** Go to *Log & Report > Forward Traffic*, and search for IP address *172.16.200.55*. **3.** View the log details in the GUI, or download the log file. In the following log file example, action is deny for source IP 172.16.200.55.

```
date=2024-01-16 time=14:48:43 eventtime=1705445143824107713 tz="+1200" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=172.16.200.55
srcname="DESKTOP-644U0A1" srcport=55619 srcintf="port2" srcintfrole="undefined" dstip=8.8.8.8
dstport=53 dstintf="port1" dstintfrole="undefined" srccountry="United States"
dstcountry="United States" sessionid=259700 proto=17 action="deny" policyid=1
policytype="policy" poluuid="f4fe48a4-938c-51ee-8856-3e84e3b24af4" policyname="client_yt_v4"
service="DNS" trandisp="noop" duration=0 sentbyte=0 rcvdbyte=0 sentpkt=0 rcvdpkt=0
appcat="unscanned" crscore=30 craction=131072 crlevel="high" srchwvendor="VMware"
devtype="Server" srcfamily="Virtual Machine" osname="Windows" srcswversion="10"
mastersrcmac="00:0c:29:a6:5a:94" srcmac="00:0c:29:a6:5a:94" srcserver=0
```

## IP ban using security profiles

Configure one or all of the security profiles to quarantine all traffic originating from the infected host’s IP address for a configurable duration. The IP address of the attacker is also incorporated into the list of banned users. The address of the target remains unaffected.

The following types of security profiles can be used to ban IP addresses:

- Antivirus on page 3137

- Application control on page 3138

- DLP on page 3138

- IPS on page 3139

### Antivirus

**To ban IP addresses using an antivirus profile:**

**1.** Configure an antivirus profile:

```
config antivirus profile
    edit <name>
    config nac-quar
    set infected quar-src-ip
    set expiry <duration>
 end
```

<!-- page 3138 -->
**2.** View the banned IP address:

```
# diagnose user banned-ip list
src-ip-addr
                  created
                                           expires
                                                                   cause
172.16.200.55
                    Wed Jan 17 13:06:05 2024 Wed Jan 17 13:08:05 2024 AV
```

### Application control

Quarantine is available as one of the action types when the application matches this application control profile. See Basic category filters and overrides on page 2759 for more information.

**To ban IP addresses using an application control profile:**

**1.** Configure the application control profile:

```
config application list
    edit <name>
        config entries
            edit <id>
                set quarantine attacker
                set quarantine-expiry <duration>
            next
        end
    next
end
```

**2.** View the banned IP address:

```
# diagnose user banned-ip list
src-ip-addr
                  created
                                           expires
                                                                   cause
                                                                             172.16.200.55
   Thu Jan 18 07:17:13 2024 Thu Jan 18 07:22:13 2024 APP
```

### DLP

Quarantine is available as one of the action types when the content matches this DLP profile. See Basic DLP settings on page 2967 for more information

**To ban IP addresses using a DLP profile:**

**1.** Configure the DLP profile:

```
config dlp profile
    edit <name>
        config rule
            edit <id>
                set proto <protocols>
                set action quarantine-ip
                set expiry <duration>
            next
        end
    next
end
```

<!-- page 3139 -->
**2.** View the banned IP address:

```
# diagnose user banned-ip list
src-ip-addr
                  created
                                           expires
                                                                   cause
                                                                             172.16.200.55
   Thu Jan 18 07:03:03 2024 Thu Jan 18 07:05:03 2024 DLP
```

### IPS

Quarantine is available as one of the action types when the signature matches this IPS profile. A protocol must also be set. See Configuring an IPS sensor on page 2832 for more information.

**To ban IP addresses using an IPS profile:**

**1.** Configure the IPS profile:

```
config ips sensor
    edit <name>
        config entries
            edit <id>
                set quarantine attacker
                set quarantine-expiry <duration>
            next
        end
end
```

**2.** View the banned IP address:

```
# diagnose user banned-ip list
src-ip-addr
                  created
                                           expires
                                                                   cause
172.16.200.55
                   Thu Jan 18 06:42:06 2024 Thu Jan 18 06:44:06 2024 IPS
```

## Configuring the persistency for a banned IP list

The `banned-ip-persistency` option configures whether the banned IP list persists through a power cycle.

```
config firewall global
    set banned-ip-persistency {disabled | permanent-only | all}
end
```

<!-- page 3140 -->
| `banned-ip-persistency` `{disabled \| permanent-` `only \| all}` | Set the persistency of banned IPs across power cycling: • `disabled`: no entries are kept across power cycling (default). • `permanent-only`: only permanent IP bans are kept across power cycling. • `all`: all IP bans are kept across power cycling. |
|---|---|

The banned IP list is created from quarantining. For example, when quarantining is enabled for IPS, application control, and DDoS. Permanent quarantining can be added manually using `diagnose user banned-ip add src4`.

The `diagnose user quarantine <parameter>` command has changed to `diagnose user banned-ip` `<parameter>`.

### Example 1: keep all banned IPs across power cycling

When `banned-ip-persistency` is set to `all`, all the banned IPs are saved after a reboot. In this example, an application control security profile with quarantining is already configured. After traffic is generated that triggers the quarantine rule, a quarantine list is generated.

**To view the list of banned IPs:**

```
# diagnose user banned-ip list
src-ip-addr
                  created
                                           expires
                                                                   cause
10.1.100.12
                  Tue Jul
                           5 18:01:05 2022 Tue Jul
                                                   5 18:21:05 2022 APP
```

After a reboot, the banned IP list is the same:

```
# diagnose user banned-ip list
src-ip-addr
                  created
                                           expires
                                                                   cause
10.1.100.12
                  Tue Jul
                           5 18:01:05 2022 Tue Jul
                                                   5 18:21:05 2022 APP
```

### Example 2: keep only permanent banned IPs across power cycling

When `banned-ip-persistency` is set to `permanent-only`, only banned IPs with an indefinite expiry time are saved after a reboot. The permanent IP ban was already configured for 10.1.100.11 using `diagnose user` `banned-ip add src4 10.1.100.11 0 ips`.

**To view the list of banned IPs:**

```
# diagnose user banned-ip list
src-ip-addr
                  created
                                           expires
                                                                   cause
10.1.100.12
                  Tue Jul
                           5 18:01:05 2022 Tue Jul
                                                   5 18:21:05 2022 APP
10.1.100.11
                  Tue Jul
                           5 18:06:35 2022 indefinite
                                                                   IPS
```

After a reboot, only 10.1.100.11 remains in the banned IP list:

```
# diagnose user banned-ip list
src-ip-addr
                  created
                                           expires
                                                                   cause
10.1.100.11
                  Tue Jul
                           5 18:06:35 2022 indefinite
                                                                   IPS
```

<!-- page 3141 -->
