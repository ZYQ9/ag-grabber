---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "System"
title: "Settings"
pages: [3661, 3696]
---

# Settings

<!-- page 3661 -->

The default administrator password should be configured immediately after the FortiGate is installed, see Default administrator password on page 3662.

After that, there are several system settings that should also be configured in *System > Settings*:

<!-- page 3662 -->

- Changing the host name on page 3664

- Setting the system time on page 3664

- Configuring ports on page 3673

- Setting the idle timeout time on page 3674

- Setting the password policy on page 3674

- Changing the view settings on page 3675

- Setting the administrator password retries and lockout time on page 3675

- TLS configuration on page 3676

- Controlling return path with auxiliary session on page 3677

- Email alerts on page 3681

- Using configuration save mode on page 3686

- Trusted platform module support on page 3687

- Using the default certificate for HTTPS administrative access on page 3690

- Configure TCP NPU session delay globally on page 3694

## Default administrator password

By default, your FortiGate has an administrator account set up with the username `admin` and no password.

Starting in FortiOS 7.6.5, the password policy is enabled by default and enforced, and your password must meet the policy requirements. If not, you are prompted to change your password when you log in to FortiOS. See Password policy on page 3585 for more information.

Adding a password to the *admin* administrator is mandatory. You will be prompted to configure it the first time you log in to the FortiGate using that account, after a factory reset, and after a new image installation.

**To change the default password in the GUI:**

**1.** Go to *System > Administrators*. **2.** Edit the *admin* account. **3.** Click *Change Password*. **4.** Enter a password in the *New Password* field, then enter it again in the *Confirm Password* field. If the password does not conform to the password policy, an error is shown:

<!-- page 3663 -->

If the password conforms to the password policy, no error message is shown:

**5.** Click *OK*.

**To change the default password in the CLI:**

```
config system admin
    edit admin
        set password <new password>
        Please enter current administrator password: <your password>
    next
end
```

It is also recommended that you change the user name of this account; however, since you cannot change the user name of an account that is currently in use, a second administrator account must be created in order to do this.

<!-- page 3664 -->

## Changing the host name

The FortiGate host name is shown in the *Hostname* field in the *System Information* widget on a dashboard, as the command prompt in the CLI, as the SNMP system name, as the device name on FortiGate Cloud, and other places. If the FortiGate is in an HA cluster, use a unique host name to distinguish it from the other devices in the cluster.

An administrator requires *System > Configuration* read/write access to edit the host name. See Administrator profiles on page 3600 for details.

**To change the host name in the GUI:**

**1.** Go to *System > Settings*. **2.** In the *Host name* field, enter a new name. **3.** Click *Apply*.

**To change the host name in the CLI:**

```
config system global
    set hostname <hostname>
end
```

## Setting the system time

You can either manually set the FortiOS system time, or configure the device to automatically keep its system time correct by synchronizing with a Network Time Protocol (NTP) or Precision Time Protocol (PTP) server.

For many features to work, including scheduling, logging, and SSL-dependent features, the FortiOS system time must be accurate.

**To configure the date and time in the GUI:**

**1.** Go to *System > Settings*. **2.** In the *System Time* section, configure the following settings to either manually set the time or use an NTP server:

| **Time Zone** | Select a time zone from the list. This should be the time zone that the FortiGate is in. |
|---|---|
| **Set Time** | Select either *NTP*, *PTP*, or *Manual settings*. |

| **NTP** | To use an NTP server other than FortiGuard, the CLI must be used. In the *Sync interval* field, enter how often, in minutes, that the device synchronizes its time with the NTP server. |
|---|---|

<!-- page 3665 -->

| **PTP** | • Set the *Mode* to *Multicast* or *Hybrid*. • Select the *Delay mechanism*: *E2E* or *P2P*. • Set the *Request interval*, in seconds. • Select the *Interface*. For more information, see PTPv2 on page 3667. |
|---|---|
| **Manual settings** | Manually enter the *Date*, and *Time*. |

| **Setup device as local NTP** **server** | Enable to configure the FortiGate as a local NTP server. This option is not available if *Set Time* is *PTP*. In the *Listen on Interfaces* field, set the interface or interfaces that the FortiGate will listen for NTP requests on. |
|---|---|

**3.** Click *Apply*.

**To configure the date and time in the CLI:**

**1.** Configure the timezone:

```
config system global
    set timezone <string>
end
```

**2.** Either manually configure the date and time, or configure an NTP or PTP server:

- Manual:

```
execute date <yyyy-mm-dd>
execute time <hh:mm:ss>
```

- NTP server:

```
config system ntp
    set ntpsync enable
    set type {fortiguard | custom}
    set syncinterval <integer>
    set source-ip <ip_address>
    set source-ip6 <ip6_address>
    set server-mode {enable | disable}
    set interface <interface>
    set authentication {enable | disable}
    set key-type {MD5 | SHA1}
    set key <password>
    set key-id <integer>
    config ntpserver
        edit <server_id>
            set server <ip_address or hostname>
            set ntpv3 {enable | disable}
            set authentication {enable | disable}
            set interface-select-method {auto | sdwan | specify}
            set key <password>
            set key-id <integer>
        next
    end
end
```

<!-- page 3666 -->
- PTP server:

```
config system ptp
    set status enable
    set mode {multicast | hybrid}
    set delay-mechanism {E2E | P2P}
    set request-interval <integer>
    set interface <string>
end
```

### Cryptographic hash function authentication support

Cryptographic hash function authentication support allows the NTP client to verify that severs are known and trusted and not intruders masquerading (accidentally or intentionally) as legitimate servers.

The supported cryptographic hash functions include:

- MD5: Supported by NTPv3 for authentication.

- MD5, SHA-1, and SHA-256: Supported by NTPv4, providing stronger security and greater flexibility.

Cryptographic hash function authentication support is only available for NTP clients, not NTP servers.

**To configure authentication on a FortiGate NTP client:**

```
config system ntp
    set ntpsync enable
    set type custom
    set syncinterval 1
    config ntpserver
        edit "883502"
            set server "10.1.100.11"
            set authentication enable
            set key-type MD5
            set key **********
            set key-id 1
        next
    end
end
```

| **Command** | **Description** |
|---|---|
| `authentication <enable \|` `disable>` | Enable/disable MD5/SHA1/SHA256 authentication (default = disable). |
| **Command** | **Description** |
| `key-type` | Select NTP authentication type (default = MD5): • `MD5`: Enable MD5(NTPv3) authentication. • `SHA1`: Enable SHA1(NTPv4) authentication. • `SHA256`: Enable SHA256(NTPv4) authentication. |
| `key <passwd>` | Key for MD5(NTPv3)/SHA1(NTPv4)/SHA256(NTPv4) authentication. Enter a password value. |
| `key-id <integer>` | Key ID for authentication. Enter an integer value from 0 to 4294967295. |

<!-- page 3667 -->

**To confirm that NTP authentication is set up correctly:**

```
# diagnose sys ntp status
synchronized: yes, ntpsync: enabled, server-mode: disabled
ipv4 server(10.1.100.11) 10.1.100.11 -- reachable(0xff) S:4 T:6 selected
server-version=4, stratum=3
```

If NTP authentication is set up correctly, the server version is equal to 4.

### PTPv2

Precision Time Protocol (PTP) enables sub-microsecond clock synchronization across packet networks, far exceeding the accuracy achievable with NTP. FortiGate implements PTPv2 (IEEE 1588-2008), allowing it to synchronize its system clock to an upstream timeTransmitter or to act as a timing relay for downstream, timeReceiver devices. This is essential in deployments where high-precision time is required, such as financial trading networks, industrial automation, and telecommunications infrastructure.

### Background

Prior to PTP support, FortiGate relied on NTP for clock synchronization, which provides accuracy in the millisecond range. PTPv2 support was introduced in FortiOS 6.2, adding hardware-timestamped, sub-microsecond synchronization as an alternative for time-sensitive environments. PTP and NTP are mutually exclusive on FortiGate and cannot run simultaneously.

### How it works

FortiGate implements PTPv2 as defined in IEEE 1588-2008, using IP/UDP multicast transport (UDP ports 319 and 320). The protocol exchanges timestamped `Announce`, `Sync`, `Follow_Up`, `Delay_Req`, and `Delay_Resp` messages between the timeTransmitter and the timeReceiver to compute and correct the time offset. FortiGate supports two path delay mechanisms:

- End-to-End (E2E): measures total path delay between the timeTransmitter and the timeReceiver using `Delay_Req` and `Delay_Resp` messages.

- Peer-to-Peer (P2P): measures delay per link segment using `PDelay_Req` and `PDelay_Resp` messages exchanged between adjacent nodes; requires P2P Transparent Clock (TC) support on intermediate devices.

<!-- page 3668 -->

PTP is configured exclusively in the management VDOM. FortiGate synchronizes a single shared system clock; per-VDOM PTP configuration is not supported, as multiple sources competing to control the same clock would cause instability.

### CLI syntax

**Disable NTP (required before enabling PTP)**

```
config system ntp
    set ntpsync disable
end
```

| **Command** | **Description** |
|---|---|
| `ntpsync {enable \| disable}` | Enable/disable NTP synchronization (default = disable). |

**Basic Syntax**

```
config system ptp
    set status {enable | disable}
    set mode {multicast | hybrid}
    set delay-mechanism {E2E | P2P}
    set request-interval <integer>
    set interface <interface>
end
```

| **Command** | **Description** |
|---|---|
| `status {enable \| disable}` | Enable/disable the FortiGate system time by synchronizing with a PTP server (default = disable). |
| `mode {multicast \| hybrid}` | Use multicast or hybrid transmission (default = multicast). |
| `delay-mechanism {E2E \| P2P}` | Use end-to-end (E2E) or peer-to-peer (P2P) delay detection (default = E2E). |
| `request-interval <integer>` | The logarithmic mean interval between the delay request messages sent by the client to the server in seconds (default = 1). |
| `interface <interface>` | The interface that the PTP client will reply through. |

**Configure PTP — Ordinary Clock (OC)**

```
config system ptp
    set status enable
    set interface "port1"
end
```

<!-- page 3669 -->
| **Command** | **Description** |
|---|---|
| `status {enable \| disable}` | Enable/disable the PTP daemon (default = disable). |
| `interface <port>` | Interface receiving PTP messages from the timeTransmitter; must have a valid IP address assigned. |

**Configure PTP — Boundary Clock (BC)**

```
config system ptp
    set status enable
    set interface "port1"
    set server-mode enable
    config server-interface
        edit 1
            set server-interface-name "port2" "port3"
        next
    end
end
```

| **Command** | **Description** |
|---|---|
| `status {enable \| disable}` | Enable/disable the PTP daemon (default = disable). |
| `interface <port>` | Interface receiving PTP messages from the timeTransmitter; must have a valid IP address assigned. |
| `server-mode {enable \|` `disable}` | Enable BC mode; FortiGate regenerates PTP messages on downstream server interfaces (default = disable). |
| `server-interface-name <port>` `[<port> ...]` | One or more downstream interfaces on which PTP Announce/Sync/Follow_ Up are generated. |

### Scope and limitations

- PTP must be configured in the management VDOM only. Per-VDOM PTP is not supported.

- Transport: IP/UDP multicast only (UDP 319/320). L2 Ethernet multicast transport is not supported.

- PTP domain: Fixed to 0. No other domain value is configurable.

- NTP conflict: PTP and NTP cannot run simultaneously. NTP must be disabled before enabling PTP.

- The client interface defined under `set interface` must have a valid IP address assigned; the PTP daemon will not start without one.

- In P2P delay mode, all intermediate switching devices must support and have enabled P2P TC. Non-TC-aware devices will not update the Correction Field, resulting in incorrect offset calculation.

### Example 1: FortiGate as an Ordinary Clock

FortiGate acts as a timeReceiver. It receives timing from an upstream timeTransmitter on port1, measures path delay via E2E (Delay_Req / Delay_Resp), and disciplines its system clock. No PTP messages are generated toward downstream devices.

<!-- page 3670 -->

**Topology**

**Pre-requisites**

- port1 must have a valid IP address assigned.

- NTP synchronization must be disabled.

- Upstream timeTransmitter configured for PTP domain 0, IP/UDP multicast transport.

**Configuration**

```
config system ntp
    set ntpsync disable
end
config system ptp
    set status enable
    set interface "port1"
end
```

### Example 2: FortiGate as a Boundary Clock

FortiGate Synchronizes to the upstream timeTransmitter on port1 and regenerates PTP Announce and Sync/Follow_Up messages on port2 and port3 toward downstream Ordinary Clock devices. This role maintains PTP continuity across network segments.

<!-- page 3671 -->

**Topology**

**Pre-requisites**

- port1 (upstream), port2, port3 (downstream) must be correctly cabled.

- port1 must have a valid IP address assigned.

- NTP synchronization must be disabled.

- Firewall policies must permit PTP multicast (UDP 319/320) on all relevant interfaces.

- Downstream OCs must be configured for IP/UDP multicast transport.

**Configuration**

```
config system ntp
    set ntpsync disable
end
config system ptp
    set status enable
    set interface "port1"
    set server-mode enable
    config server-interface
        edit 1
            set server-interface-name "port2" "port3"
        next
    end
end
```

<!-- page 3672 -->
### Troubleshooting and debugging

**Diagnostic commands**

Check current PTP state, selected timeTransmitter identity, and measured offset from the timeTransmitter:

```
diagnose sys ptp status
```

Enable real-time debug output from the PTP daemon:

```
diagnose debug application ptpd -1
diagnose debug enable
```

Disable debug output once the issue is identified:

```
diagnose debug disable
```

Capture PTP multicast traffic on a specific interface:

```
diagnose sniffer packet port1 "udp port 319 or udp port 320" 4
```

**FortiGate does not synchronize to the timeTransmitter**

**NTP is still enabled**

PTP and NTP cannot control the system clock simultaneously. Verify that NTP is off:

```
config system ntp
    set ntpsync disable
end
```

**No IP address on the client interface**

The PTP daemon requires an IP address on the interface defined under `set interface`.

Verify the interface has a valid IP assigned.

**PTP multicast traffic is blocked**

Verify that UDP 319 and 320 are not blocked by a firewall policy on the upstream path.

**Wrong PTP domain on the timeTransmitter**

FortiGate only supports domain 0. Confirm the timeTransmitteris configured for PTP domain 0.

**PTP is configured but the system clock remains incorrect**

**Delay mechanism mismatch**

The delay mechanism on FortiGate (E2E or P2P) must match the mechanism used by the timeTransmitter and all intermediate network devices. A mismatch causes failed delay calculations and incorrect offset correction.

**P2P: non-TC-aware intermediate device**

<!-- page 3673 -->

In P2P mode, all intermediate switching devices must support and have enabled P2P Transparent Clock. A device that does not update the Correction Field will cause the OC to compute an incorrect offset.

**Upstream interface unreachable or not receiving PTP traffic**

Confirm the interface defined under `set interface` is reachable and receiving PTP multicast. Use a packet capture to verify:

```
diagnose sniffer packet port1 "udp port 319 or udp port 320" 4
```

**BC mode: downstream OCs do not synchronize**

- Verify that `server-mode enable` is set.

- Confirm that the correct downstream interfaces are listed under `server-interface`.

- Confirm that firewall policies permit PTP multicast (UDP 319/320) on the downstream server interfaces.

- Confirm that downstream OCs are configured for IP/UDP multicast transport. FortiGate does not emit L2 Ethernet multicast PTP frames.

## Configuring ports

To improve security, the default ports for administrative connections to the FortiGate can be changed. Port numbers must be unique. If a conflict exists with a particular port, a warning message is shown.

When connecting to the FortiGate after a port has been changed, the port number be included, for example: `https://192.168.1.99:100`.

Be aware of port conflicts with the IKE/IPsec TCP port. In 7.6.1 and later, the default IKE/IPsec TCP port is 443. If IPsec and GUI Management access are configured on the same interface, then IPsec access will take precedence. See GUI warnings for IKE-TCP port conflicts on page 2782 for more details.

**To configure the ports in the GUI:**

**1.** Go to *System > Settings*. **2.** In the *Administration Settings* section, set the HTTP, HTTPS, SSH, and Telnet ports. **3.** Enable *Redirect to HTTPS* to prevent HTTP from being used by administrators. **4.** Click *Apply*.

**To configure the ports in the CLI:**

```
config system global
    set admin-port <port>
    set admin-sport <port>
    set admin-https-redirect {enable | disable}
    set admin-ssh-port <port>
    set admin-telnet-port <port>
end
```

<!-- page 3674 -->
### Custom default service port range

The default service port range can be customized using the following CLI command:

```
config system global
    set default-service-source-port <port range>
end
```

Where `<port range>` is the new default service port range, that can have a minimum value of 0 and a maximum value up to 65535. The default value is 1 to 65535.

This change effects the TCP/UDP protocol.

## Setting the idle timeout time

The idle timeout period is the amount of time that an administrator will stay logged in to the GUI without any activity. This is to prevent someone from accessing the FortiGate if the management PC is left unattended. By default, it is set to five minutes.

A setting of higher than 15 minutes will have a negative effect on a security rating score. See Security rating on page 4317 for more information.

**To change the idle timeout in the GUI:**

**1.** Go to *System > Settings*. **2.** In the *Administration Settings* section, set the *Idle timeout* to up to 480 minutes. **3.** Click *Apply*.

**To change the idle timeout in the CLI:**

```
config system global
    set admintimeout <1-480>
end
```

## Setting the password policy

Starting in FortiOS 7.6.5, the password policy is enabled by default and enforced for administrators, and your password must meet the policy requirements. See Password policy on page 3585 for information. You can edit the password policy and also enable a policy for IPsec pre-shared keys.

<!-- page 3675 -->

## Changing the view settings

The view settings change the look and language of the FortiOS GUI.

**To change the view settings in the GUI:**

**1.** Go to *System > Settings*. **2.** In the *View Settings* section, configure the following settings:

| **Language** | Set the GUI language: *English*, *French*, *Spanish*, *Portuguese*, *Japanese*, *Traditional Chinese*, *Simplifies Chinese*, *Korean*. |
|---|---|
| **Theme** | Set the theme color: *Jade*, *Neutrino*, *Mariner*, *Graphite*, *Melongene*, *Retro*, *Dark Matter*, *Onyx*, or *Eclipse*. |
| **Date/Time Display** | Set the date and time to display using the FortiGate's or the browser's timezone. |
| **NGFW Mode** | Set the NGFW mode to either *Profile-based* (default) or *Policy-based*. |
| **Central SNAT** | Optionally, enable central SNAT. This option is only available in *Profile-* *based* mode. |

**3.** Click *Apply*.

**To change the view settings in the CLI:**

```
config system global
    set language {english | french | spanish | portuguese | japanese | trach | simch | korean}
    set gui-theme {jade | neutrino | mariner | graphite | melongene | retro | dark-matter | onyx |
eclipse}
    set gui-date-time-source {system | browser}
end
config system settings
    set ngfw-mode {profile-based | policy-based}
    set central-nat {enable | disable}
end
```

## Setting the administrator password retries and lockout time

By default, the number password retry attempts is set to three, allowing the administrator a maximum of three attempts at logging in to their account before they are locked out for a set amount of time (by default, 60 seconds).

The number of attempts and the default wait time before the administrator can try to enter a password again can be configured using the CLI.

<!-- page 3676 -->

A maximum of ten retry attempts can be configured, and the lockout period can be 1 to 2147483647 seconds (over 68 years). The higher the retry attempts, the higher the risk that someone might be able to guess the password.

**To configure the lockout options:**

```
config system global
    set admin-lockout-threshold <failed_attempts>
    set admin-lockout-duration <seconds>
end
```

For example, to set the number of retry attempts to 1, and the lockout time to 5 minutes:

```
config system global
    set admin-lockout-threshold 1
    set admin-lockout-duration 300
end
```

If the time span between the first failed log in attempt and the lockout threshold failed attempt is less than lockout time, the lockout will be triggered.

## TLS configuration

The minimum TLS version that is used for local out connections from the FortiGate can be configured in the CLI:

```
config system global
    set ssl-min-proto-version {SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2 | TLSv1-3}
end
```

By default, the minimum version is TLSv1.2. The FortiGate will try to negotiate a connection using the configured version or higher. If the server that FortiGate is connecting to does not support the version, then the connection will not be made. Some FortiCloud and FortiGuard services do not support TLSv1.3.

Minimum SSL/TLS versions can also be configured individually for the following settings, not all of which support TLSv1.3:

| **Setting** | **CLI** |
|---|---|
| Email server | `config system email-server` |
| Certificate | `config vpn certificate setting` |
| FortiSandbox | `config system fortisandbox` |
| FortiCloud | `config log fortiguard setting` |
| FortiAnalyzer | `config log fortianalyzer setting` |
| Syslog | `config log syslogd setting` |
| **Setting** | **CLI** |
| User Authentication | `config user setting` |
| LDAP server | `config user ldap` |
| POP3 server | `config user pop3` |
| Exchange server | `config user exchange` |

<!-- page 3677 -->

A minimum (`ssl-min-proto-ver`) and a maximum (`ssl-max-proto-ver`) version can be configured for Agentless VPN. See TLS 1.3 support on page 3229

## Controlling return path with auxiliary session

When multiple incoming or outgoing interfaces are used in ECMP or for load balancing, changes to routing, incoming, or return traffic interfaces impacts how an existing sessions handles the traffic. Auxiliary sessions can be used to handle these changes to traffic patterns.

- In FortiOS 6.0 and earlier, the auxiliary session feature is not supported.

- In FortiOS 6.2.0 to 6.2.2, the auxiliary session feature is permanently enabled.

- In FortiOS 6.2.3 and later, the auxiliary session feature is disabled by default, and can be enabled if required.

**To enable or disable the auxiliary session feature:**

```
config system settings
    set auxiliary-session {enable | disable*}
end
```

When enabling auxiliary sessions, consider the impact of routing in both traffic directions. In topologies such as SD-WAN hub and spoke or ADVPN deployments, the symmetry of the return traffic is important for maintaining the stability of the session. It is expected that the spoke selects the outbound interface and path, and the other nodes obey and reply symmetrically. It is recommended to disable auxiliary in these scenarios, and others where incoming and return traffic symmetry is expected.

### Scenarios

Incoming traffic is from the client to the server. Return traffic is from the server to the client.

<!-- page 3678 -->

### Scenario 1 - Return traffic returns on the original outgoing interface

In this scenario, a session is established between port1 and port3. When the return traffic hits port3:

**Auxiliary sessions disabled:**

The reply to the client egresses on the original incoming interface, port1. If policy routes or SD-WAN rules are configured, the next hop gateway is applied if the output device is the same as the original incoming interface.

**Auxiliary sessions enabled:**

The reply to the client egresses on the best route in the routing table:

- If the best route is port1, then it will egress on port1.

- If the best route is port2, then it will egress on port2.

If policy routes or SD-WAN rules are configured, they must be matched to determine the egress interface. If both are configured, policy routes have higher priority.

### Scenario 2 - Return traffic returns on an interfaces other than the original outgoing interfaces

In this scenario, a session is established between port1 and port3. When the return traffic hits port4:

**Auxiliary sessions disabled:**

- The session is dirtied and then gets refreshed, and interfaces on the session are updated. This continuous state change to dirty prevents the session from being offloaded.

- If there is a high traffic volume or flapping between the interfaces, the CPU usage increases.

**Auxiliary sessions enabled:**

An auxiliary session is created for the existing session, and traffic returns to the client as normal on the auxiliary session.

### Scenario 3 - Incoming traffic enters on an interfaces other than the original incoming interfaces

In this scenario, a session is established between port1 and port3. When the incoming traffic hits port2:

**Auxiliary sessions disabled:**

The session is dirtied and then gets refreshed, and interfaces on the session are updated. This continuous state change to dirty prevents the session from being offloaded.

**Auxiliary sessions enabled:**

An auxiliary session is created for the existing session, and traffic is forwarded to the server as normal on the auxiliary session.

<!-- page 3679 -->

### Scenario 4 - the routing table is changed

In this scenario, a session has been established between port1 and port3, when a new route on port4 is updated as the route to the server.

**Auxiliary sessions disabled:**

As long as there is a route to the destination, the session will not be dirtied or refreshed. Even though there is a better route, traffic continues on the original path between port1 and port3.

**Auxiliary sessions enabled:**

The session is dirtied and then gets refreshed, and interfaces on the session are updated. This continuous state change to dirty prevents the session from being offloaded.

### Effect on NPU offloading sessions

When the auxiliary session feature is disabled, there is always one session. If the incoming or return interface changes, the FortiGate marks the session as dirty and updates the session's interfaces. This cannot be done by the NPU, so the session is not offloaded to the NPU, and is processed by the CPU instead. If Equal-Cost Multi-Path (ECMP) causes the interface to keep changing, then it will use significant CPU resources.

When the auxiliary session feature is enabled and the incoming or return interface changes, it creates an auxiliary session, and all traffic can continue to be processed by the NPU.

### Verification

When an auxiliary, or reflect, session is created, it will appear as a reflect session below the existing session:

```
# diagnose sys session list
session info: proto=17 proto_state=00 duration=111 expire=175 timeout=0 flags=00000000 socktype=0
sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty npu
statistic(bytes/packets/allow_err): org=131/4/1 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=36->38/38->36 gwy=10.1.2.3/0.0.0.0
hook=pre dir=org act=noop 10.1.100.22:51926->172.16.204.44:5001(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.204.44:5001->10.1.100.22:51926(0.0.0.0:0)
src_mac=90:6c:ac:19:19:58
misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=2
serial=00002b11 tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x000400
npu info: flag=0x91/0x00, offload=8/0, ips_offload=0/0, epid=129/0, ipid=142/0, vlan=0x0016/0x0000
vlifid=142/0, vtag_in=0x0016/0x0000 in_npu=1/0, out_npu=1/0, fwd_en=0/0, qid=4/0
no_ofld_reason:
reflect info 0:
dev=37->38/38->37
npu_state=0x000400
npu info: flag=0x91/0x00, offload=8/0, ips_offload=0/0, epid=129/0, ipid=142/0, vlan=0x0017/0x0000
vlifid=142/0, vtag_in=0x0017/0x0000 in_npu=1/0, out_npu=1/0, fwd_en=0/0, qid=4/0
total reflect session num: 1
total session 1
```

<!-- page 3680 -->
When a session is dirtied, a dirty flag is added to it:

```
# diagnose sys session list
session info: proto=17 proto_state=00 duration=28 expire=152 timeout=0 flags=00000000 socktype=0
sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=dirty may_dirty npu
statistic(bytes/packets/allow_err): org=68/2/1 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 2/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=0->0/0->0 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 10.1.100.22:51926->172.16.204.44:5001(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.204.44:5001->10.1.100.22:51926(0.0.0.0:0)
src_mac=90:6c:ac:19:19:58
                           dst_mac=02:6c:ac:5c:c6:f9
misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=2
serial=00002b2c tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x000400
npu info: flag=0x00/0x00, offload=0/0, ips_offload=0/0, epid=0/0, ipid=0/0, vlan=0x0000/0x0000
vlifid=0/0, vtag_in=0x0000/0x0000 in_npu=0/0, out_npu=0/0, fwd_en=0/0, qid=0/0
no_ofld_reason:
total session 1
```

When an auxiliary session is created, NPU offloading will continue in the reflect session:

```
# diagnose sys session list
session info: proto=17 proto_state=01 duration=169 expire=129 timeout=0 flags=00000000 socktype=0
sockport=0 av_idx=0 use=4
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty npu
statistic(bytes/packets/allow_err): org=131/4/1 reply=66/2/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=36->38/38->36 gwy=10.1.2.3/172.17.2.1
hook=pre dir=org act=noop 10.1.100.22:51926->172.16.204.44:5001(0.0.0.0:0)
hook=post dir=reply act=noop 172.16.204.44:5001->10.1.100.22:51926(0.0.0.0:0)
src_mac=90:6c:ac:19:19:58
misc=0 policy_id=1 auth_info=0 chk_client_info=0 vd=2
serial=00002b11 tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=0 sdwan_service_id=0
rpdb_link_id=00000000 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x000c00
npu info: flag=0x91/0x81, offload=8/8, ips_offload=0/0, epid=129/142, ipid=142/128,
vlan=0x0016/0x0016
vlifid=142/128, vtag_in=0x0016/0x0016 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=4/4
reflect info 0:
dev=37->38/38->37
npu_state=0x000400
npu info: flag=0x91/0x00, offload=8/0, ips_offload=0/0, epid=129/0, ipid=142/0, vlan=0x0017/0x0000
vlifid=142/0, vtag_in=0x0017/0x0000 in_npu=1/0, out_npu=1/0, fwd_en=0/0, qid=4/0
total reflect session num: 1
total session 1
```

<!-- page 3681 -->
## Email alerts

Alert emails are used to notify administrators about events on the FortiGate device, allowing a quick response to any issues.

There are two methods that can be used to configure email alerts:

- Automation stitches on page 3682

- Alert emails on page 3685

The FortiGate has a default SMTP server, *fortinet-notifications.com*, that provides secure mail service with SMTPS. It is used for all emails that are sent by the FortiGate, including alert emails, automation stitch emails, and FortiToken Mobile activations. You can also configure a custom email service.

**To configure a custom email service in the GUI:**

**1.** Go to *System > Settings*. **2.** In the *Email Service* section, enable *Use custom settings*. **3.** Configure the following settings:

| **SMTP Server** | If required, change the address or name of the SMTP server, such as *smtp.example.com*. |
|---|---|

<!-- page 3682 -->

| **Port** | If required, select *Specify* and enter a specific port number. The default is port depends on the selected security mode: *None* and *STARTTLS* default to port 25 and *SMTPS* defaults to 465. |
|---|---|
| **Authentication** | If required by the email server, enable authentication. If enabled, enter the *Username* and *Password*. |
| **Security Mode** | Set the security mode: *None*, *SMTPS*, or *STARTTLS*. |

**4.** Click *Apply*.

**To configure a custom email service in the CLI:**

```
config system email-server
    set server "smtp.example.com"
    set port 465
    set authenticate enable
    set username "fortigate"
    set password *********
    set security smtps
end
```

The reply-to address for the source email is automatically set to *DoNotReply@fortinet-* *notifications.com* for all servers, including custom servers. For custom servers, if a username is configured, then MAIL FROM is set to the username, but if no username is configured, then MAIL FROM is the same as MAIL TO. You cannot customize the address when configuring a custom email server in the GUI or CLI. No test button is available in the GUI for the SMTP server settings. To verify that the FortiGate can send email, use the `diagnose log alertmail test` command in the CLI as described in Alert emails on page 3685

### Automation stitches

Automation stitches can be configured to send emails based on a variety of triggers, giving you control over the events that cause an alert, and who gets alerted. For more information, see Automation stitches on page 4333.

In this example, the default mail service sends an email to two recipients when an Admin login failed event occurs or there is a configuration change.

**To configure the automation stitch in the GUI:**

**1.** On the root FortiGate, go to *Security Fabric > Automation* and, on the *Stitch* tab, click *Create New*. **2.** Enter a name for the stitch, such as *Admin Fail*. **3.** Configure the trigger: **a.** Click *Add Trigger*. **b.** Click *Create* and select *FortiOS Event Log*. **c.** Enter a name for the trigger, such as *Admin Fail*. **d.** Click in the *Event* field, and in the slide out pane, search for and select *Admin login failed*.

<!-- page 3683 -->

**e.** Click *OK*. **f.** Select the trigger in the list and click *Apply*. **4.** Configure the action: **a.** Click *Add Action*. **b.** Click *Create* and select *Email*. **c.** Configure the following settings:

| **Name** | Enter a name for the action, such as *Admin Fail_email*. |
|---|---|
| **To** | Enter the two email recipients' addresses, such as *admin@example.com* and *manager@example.com*. |
| **Subject** | Enter an subject, such as *Admin log in failed*. |
| **Body** | Edit as required. By default, the email body will include all the fields from the log event that triggered the stitch. |

<!-- page 3684 -->

**d.** Click *OK*. **e.** Select the action in the list and click *Apply*. **5.** Click *OK*. **6.** Create a second stitch with *Configuration Change* as the trigger, and an email action with a different subject line (such as *Configuration Change Detected*).

**To configure the automation stitch in the CLI:**

**1.** Create the automation triggers:

```
config system automation-trigger
    edit "Admin Fail"
        set event-type event-log
        set logid 32002
    next
    edit "Config Change"
        set event-type config-change
    next
end
```

**2.** Create automation actions to send the email messages:

```
config system automation-action
    edit "Admin Fail_email"
        set action-type email
        set email-to "admin@example.com" "manager@example.com"
        set email-subject "Admin log in failed"
    next
    edit "Config Change_email"
        set action-type email
        set email-to "admin@example.com" "manager@example.com"
        set email-subject "Configuration Change Detected"
    next
end
```

**3.** Create the automation stitches:

```
config system automation-stitch
    edit "Admin Fail"
        set trigger "Admin Fail"
        config actions
            edit 1
                set action "Admin Fail_email"
                set required enable
            next
        end
    next
    edit "Config Change"
        set trigger "Config Change"
        config actions
            edit 1
                set action "Config Change_email"
                set required enable
            next
        end
    next
end
```

<!-- page 3685 -->
### Alert emails

When configuring an alert email, you can define the threshold when an issue becomes critical and requires attention. When the threshold is reached, an email is sent to up to three recipients on the configured schedule to notify them of the issue.

Alert email messages can be configured in the CLI. For more information on the available CLI commands, see Configure alert email settings.

Alert email messages (under `config alertemail setting`) cannot monitor and notify users of the current logging status or the status of the miglogd daemon. In the event that the miglogd daemon is unresponsive, alert email messages cannot be triggered.

IPS, SSH, violation traffic, antivirus, and web filter logs are supported as triggers in automation stitches. For more information, see Event log category triggers on page 4369.

In this example, the FortiGate is configured to send email messages to two addresses, admin@example.com and manager@example.com, every two minutes when multiple intrusions, administrator log in or out events, or configuration changes occur.

**To configure an alert email:**

```
config alertemail setting
    set username fortigate@example.com
    set mailto1 admin@example.com
    set mailto2 manager@example.com
    set filter-mode category
    set email-interval 2
    set IPS-logs enable
    set configuration-changes-logs enable
    set admin-login-logs enable
end
```

**To test the email settings:**

There is no test option in the GUI for the SMTP server settings or the alert email settings. You can test them from the CLI with the `diagnose log alertmail test` command. This command sends a test alert mail to the recipients configured under `config alertemail setting`.

A minimal configuration is a username and at least one recipient. The username is used as the sender of the test email.

<!-- page 3686 -->

```
config alertemail setting
    set username "fortigate@example.com"
    set mailto1 "admin@example.com"
end
```

Run the test command. The first parameter is the log level number and the second parameter is the number of messages to send.

```
diagnose log alertmail test 1 1
```

To troubleshoot the delivery, enable debug output before running the test.

```
diagnose debug app alertmail -1
diagnose debug enable
```

The debug output shows the connection to the SMTP server, the TLS handshake, and each SMTP reply code. A successful test ends with `send mail success` and the recipient receives an email with the subject *Alert Mail* *Test*.

## Using configuration save mode

Administrators can use configuration save mode set to *Manual* to implement strict change control by requiring changes to be manually committed to the flash. To configure the setting in the GUI, go to *System > Settings*.

When *Configuration save mode* is set to *Automatic* (default), configuration changes are automatically saved to both memory and flash.

When *Configuration save mode* is set to *Manual*, configuration changes are saved to memory, but not to flash. The changes take effect immediately, but must be manually saved to flash. Unsaved changes are reverted when the device is rebooted. If *Revert upon timeout* is enabled, the system might be unresponsive for a short time after the configured timeout while it reverts the changes back to the previous save point. Prior to the timeout expiring, a pop-up warning gives you the option to postpone reverting the configuration by one minute, revert the configuration immediately, or save the configuration changes.

<!-- page 3687 -->

In *Manual* mode, a warning is shown in the banner when there are unsaved changes. Click the warning to save, view, or revert the changes. When *Reboot and revert changes* is clicked, the system might be unresponsive for a short time while it reverts the changes back to the previous save point.

Clicking *View Unsaved Changes* opens a pane highlighting the changes that have not been committed.

This feature is also available in the CLI:

```
config system global
    set cfg-save {automatic | manual | revert}
    set cfg-revert-timeout <integer>
end
# execute cfg {reload | save}
```

## Trusted platform module support

On supported FortiGate hardware devices, the Trusted Platform Module (TPM) can be used to protect your password and key against malicious software and phishing attacks. The dedicated module hardens the FortiGate by generating, storing, and authenticating cryptographic keys. To help prevent tampering, the chip is soldered on the motherboard to reduce the risk of data transaction interceptions from attackers.

By default, the TPM is disabled. When enabling private data encryption, the FortiGate will generate a random master-encryption-password that encrypts sensitive data on the FortiGate using AES128-CBC. With the password, TPM generates a 2048-bit primary key to secure the master-encryption-password through RSA-2048 encryption. The master-encryption-password protects the data. The primary key protects the master-encryption-password.

<!-- page 3688 -->

The TPM module does not encrypt the disk drive of eligible FortiGates.

The primary key binds the encrypted configuration file to a specific FortiGate unit and never leaves the TPM. When backing up the configuration, the TPM uses the primary key to encrypt the master-encryption-password in the configuration file. When restoring a configuration that includes a TPM protected master-encryption-password:

- If TPM is disabled, then the configuration cannot be restored.

- If TPM is enabled but has a different master-encryption-password than the configuration file, then the configuration cannot be restored.

- If TPM is enabled and the master-encryption-password is the same in the configuration file, then the configuration can be restored.

For information on backing up and restoring the configuration, see Configuration backups and reset on page 4129.

Passwords and keys that can be encrypted by the master-encryption-key include:

- Alert email user's password

- BGP and other routing related configurations

- External resource

- FortiGuard proxy password

- FortiToken/FortiToken Mobile’s seed

- HA password

- IPsec pre-shared key

- Link Monitor, server side password

- Local certificate's private key

- Local, LDAP. RADIUS, FSSO, and other user category related passwords

- Modem/PPPoE

- NST password

- NTP Password

- SDN connector, server side password

- SNMP

- Wireless Security related password

**To check if your FortiGate device has a TPM:**

Verify all the following commands exist. Otherwise, the platform does not support it.

```
# diagnose hardware test info
List of test cases:
    bios: sysid
    bios: checksum
    bios: license
    bios: detect
# diagnose hardware deviceinfo tpm
TPM capability information of fixed properties:
=========================================================
TPM_PT_FAMILY_INDICATOR: 2.0
TPM_PT_LEVEL: 0
TPM_PT_REVISION: 138
TPM_PT_DAY_OF_YEAR: 8
TPM_PT_YEAR: 2018
TPM_PT_MANUFACTURER: NTC
# diagnose hardware test tpm
=========== Fortinet Hardware Test Report ===================
TPM
TPM Device Detection.......................................... PASS
================= Fortinet Hardware Test PASSED ==============
# diagnose tpm
get-property Get TPM properties. [Take 0-1 arg(s)]
get-var-property Get TPM var properties.
read-clock Read TPM internal clock.
shutdown-prepare Prepare for TPM power cycle.
selftest Perform self tests.
generate-random-number Generate a 4-byte random number
SHA-1 HASH a sequence of num with SHA-1 algo
SHA-256 HASH a sequence of num with SHA-256 algo
```

<!-- page 3689 -->
**To enable TPM and input the master-encryption-password:**

```
config system global
    set private-data-encryption enable
end
This operation will generate a random private data encryption key!
Previous config files encrypted with the system default key cannot be restored after this
operation!
Do you want to continue? (y/n)y
Private data encryption key generation succeeded!
```

When enabling private-data-encryption the FortiGate will generate a random password itself. This increases security as the master-encryption-password is not known and cannot be stolen or leaked. As such, a configuration that is backed up while private-data-encryption is enabled cannot be restored when private-data-encryption is disabled or when private-data-encryption is re-enabled with a different random key. For FortiGates managed by FortiManager, refer to Verifying devices with private data encryption enabled in the FortiManager Administration Guide for steps on managing the FortiGate.

<!-- page 3690 -->

### HA behavior

HA will form when both units have the basic matching HA required settings, including the HA group and HA password, regardless of whether private-data-encryption is enabled on both units before or after forming HA.

If private-data-encryption is enabled separately before forming HA, the FortiGates will first form HA and then synchronize the private-data-encryption key after. Once both devices have the same private-data-encryption key, configurations are synchronized from the primary to the secondary.

If private-data-encryption is enabled after the HA cluster is formed, then the primary unit will generate the random master-encryption-password. The password is synchronized from the primary to the secondary immediately after it is created.

## Using the default certificate for HTTPS administrative access

By default, the FortiGate uses the certificate named Fortinet_GUI_Server for HTTPS administrative access. This certificate is generated and signed by the built-in Fortinet_CA_SSL certificate, which dynamically updates the SAN field of the Fortinet_GUI_Server certificate with the IP addresses of all interfaces enabled for HTTPS. After installing the Fortinet_CA_SSL CA certificate on a PC, administrators can access the FortiGate GUI through a browser without any warnings.

### How the certificate works

The Fortinet_GUI_Server certificate is generated by the built-in certificate authority (CA) with the Fortinet_CA_ SSL certificate, which is unique to each FortiGate. This CA certificate is also used in SSL deep inspection. When the Fortinet_GUI_Server certificate is generated, the SAN (Subject Alternative Name) extension field is populated with the IP addresses of all physical and logical (VLAN, loopback, and so on) interfaces enabled for HTTPS. It is also populated with the management IP address whenever this field is an IP address and not an FQDN. If there are any changes to the IP addresses on the interface or management IP, the Fortinet_GUI_Server certificate is updated and regenerated with the new IP. If the Fortinet_CA_SSL certificate itself is updated, the Fortinet_GUI_Server certificate is regenerated.

Because the root CA is not a public CA, the Fortinet_CA_SSL CA certificate must be installed in the trusted certificate store on the client PC in order for the trusted certificate chain to be recognized by a browser. This certificate can be downloaded from the FortiGate in several ways.

The Fortinet_GUI_Server certificate can only be used for HTTPS administrative access. It cannot be used anywhere else.

### Example

The HTTPS server certificate can be configured in the GUI or CLI.

<!-- page 3691 -->

**To configure the HTTPS server certificate in the GUI:**

**1.** On an administrative PC, log in to the FortiGate GUI and go to *System > Settings*. **2.** In the *Administration Settings* section, set the *HTTPS server certificate* to *Fortinet_GUI_Server*. **3.** Download the Fortinet_CA_SSL certificate using one of the following methods:

- On the *System > Settings* page, click *Download HTTPS CA certificate* (below the *HTTPS server* *certificate* option).

- Go to *System > Certificates*. In the *Local CA Certificate* section, select *Fortinet_CA_SSL*, and click *Download*.

- Go to *Dashboard > Status*. In the *Administrator* widget, click *Download HTTPS CA certificate*. **4.** Install the certificate in the PC’s trusted certificate store. Refer to your OS documentation if needed. **5.** Reload the FortiGate GUI. The browser now trusts the certificate and does not display a certificate warning. **6.** If you are connecting to the FortiGate over DNAT or port forwarding, the certificate needs to add the NATed management IP into the SAN field so that the browser does not display a warning about an invalid CN. Configure the management IP in the global settings:

```
config system global
    set management-ip <IP_address>
end
```

**To configure the HTTPS server certificate in the CLI:**

**1.** Configure the HTTPS server certificate:

```
config system global
    set admin-server-cert Fortinet_GUI_Server
end
```

**2.** Download the Fortinet_CA_SSL certificate on the administrative PC through TFTP:

```
# execute vpn certificate local export tftp Fortinet_CA_SSL cer <file_name> <server_IP>
Done.
```

**To verify the connection:**

**1.** Access the FortiGate from a browser and verify the certificate information. For example, in Chrome: **a.** In the left side of the address bar, click the icon to view the site information. **b.** Click *Certificate*. **c.** Click the *Details* tab. **d.** Locate the *Subject Alternative Name* (SAN) field, and note the IP addresses that are listed (*1.1.1.1*).

<!-- page 3692 -->

**e.** Click *OK*. **2.** In FortiOS, change one of the interface addresses. In this example, the port11 address is changed from 1.1.1.1 to 3.3.3.3. **3.** Reload the browser and review the certificate information again. The IP 1.1.1.1 in the SAN field is updated to *3.3.3.3*.

<!-- page 3693 -->

**4.** In FortiOS, go to *System > Certificates* and double-click *Fortinet_GUI_Server* to view the *Certificate Details*. **5.** At the bottom of the pane, the *X509v3 Subject Alternative Name* field displays the IP addresses from the certificate. **6.** Verify the logs when the certificate is regenerated:

```
# execute log filter category 1
# execute log display
12 logs found.
10 logs returned.
1: date=2022-06-23 time=09:11:44 eventtime=1656000704674434910 tz="-0700" logid="0100022205"
type="event" subtype="system" level="information" vd="root" logdesc="Certificate succeed to
auto-generate" user="system" action="certificate-generate" status="successful" name="Fortinet_
GUI_Server" msg="Successfully generated GUI management cert"
2: date=2022-06-23 time=09:11:44 eventtime=1656000704674432668 tz="-0700" logid="0101041986"
type="event" subtype="vpn" level="information" vd="root" logdesc="Certificate regenerated"
action="info" user="N/A" ui="forticron" name="Fortinet_GUI_Server" msg="A certificate is
regenerated" cert-type="Local" status="success"
3: date=2022-06-23 time=09:11:31 eventtime=1656000691825397831 tz="-0700" logid="0100044547"
type="event" subtype="system" level="information" vd="root" logdesc="Object attribute
configured" user="admin" ui="ssh(172.16.200.254)" action="Edit" cfgtid=35782662
cfgpath="system.interface" cfgobj="port11" cfgattr="ip[1.1.1.1 255.255.255.0->3.3.3.3
255.255.255.0]" msg="Edit system.interface port11"
```

<!-- page 3694 -->
## Configure TCP NPU session delay globally

The TCP NPU session delay can be applied globally, eliminating the need to set this command for each firewall policy.

```
config system global
    set delay-tcp-npu-session {enable | disable}
end
```

This global setting is disabled by default. When it is disabled, if the host interface is busy, it is possible that the third TCP session establishment ACK received from the client is transmitted to the server after the data packets. When it is enabled, the packet order of the three-way handshake is guaranteed.

A sniffer trace will display the following when the setting is disabled:

```
  # diagnose sniffer packet port1 'tcp' 6 0 a
  interfaces=[port1]
  filters=[tcp]
  2024-04-17 20:42:48.920621 port1 -- 172.16.200.55.45028 -> 10.1.100.11.80: syn 1844864123
  0x0000
          8439 8ff2 9c30 000c 2960 1955 0800 4500
                                                         .9...0..)`.U..E.
  0x0010
          003c 868a 4000 4006 d1dd ac10 c837 0a01
                                                         .<..@.@......7..
  0x0020
          640b afe4 0050 6df6 647b 0000 0000 a002
                                                         d....Pm.d{......
  0x0030
          70bc 3f42 0000 0204 05a3 0402 080a 5026
                                                         p.?B..........P&
  0x0040
          e2f1 0000 0000 0103 0307
                                                         ..........
  2024-04-17 20:42:48.921391 port1 -- 10.1.100.11.80 -> 172.16.200.55.45028: syn 2427492278 ack
  1844864124
  0x0000
          000c 2960 1955 8439 8ff2 9c30 0800 4500
                                                         ..)`.U.9...0..E.
  0x0010
          003c 0000 4000 3e06 5a68 0a01 640b ac10
                                                         .<..@.>.Zh..d...
  0x0020
          c837 0050 afe4 90b0 97b6 6df6 647c a012
                                                         .7.P......m.d|..
  0x0030
          7120 d861 0000 0204 0576 0402 080a 5029
                                                         q..a.....v....P)
  0x0040
          ee07 5026 e2f1 0103 0307
                                                         ..P&......
  2024-04-17 20:42:48.921586 port1 -- 172.16.200.55.45028 -> 10.1.100.11.80: ack 2427492279
  0x0000
          8439 8ff2 9c30 000c 2960 1955 0800 4500
                                                         .9...0..)`.U..E.
  0x0010
          0034 868b 4000 4006 d1e4 ac10 c837 0a01
                                                         .4..@.@......7..
  0x0020
          640b afe4 0050 6df6 647c 90b0 97b7 8010
                                                         d....Pm.d|......
  0x0030
          00e2 772e 0000 0101 080a 5026 e2f1 5029
                                                         ..w.......P&..P)
  0x0040
          ee07
                                                         ..
  2024-04-17 20:42:48.922499 port1 -- 10.1.100.11.80 -> 172.16.200.55.45028: ack 1844864277
  0x0000
          000c 2960 1955 8439 8ff2 9c30 0800 4500
                                                         ..)`.U.9...0..E.
  0x0010
          0034 79b0 4000 3e06 e0bf 0a01 640b ac10
                                                         .4y.@.>.....d...
  0x0020
          c837 0050 afe4 90b0 97b7 6df6 6515 8010
                                                         .7.P......m.e...
0x0030
         00eb 768c 0000 0101 080a 5029 ee07 5026
                                                       ..v.......P)..P&
0x0040
         e2f1
```

<!-- page 3695 -->
A sniffer trace will display the following when the setting is enabled:

```
# diagnose sniffer packet port1 'tcp' 6 0 a
interfaces=[port1]
filters=[tcp]
2024-04-17 20:37:11.440240 port1 -- 172.16.200.55.43672 -> 10.1.100.11.80: syn 780932462
0x0000
         8439 8ff2 9c30 000c 2960 1955 0800 4500
                                                       .9...0..)`.U..E.
0x0010
         003c 8c31 4000 4006 cc36 ac10 c837 0a01
                                                       .<.1@.@..6...7..
0x0020
         640b aa98 0050 2e8c 156e 0000 0000 a002
                                                       d....P...n......
0x0030
         70bc 1c99 0000 0204 05a3 0402 080a 5025
                                                       p.............P%
0x0040
         995f 0000 0000 0103 0307
                                                       ._........
2024-04-17 20:37:11.440925 port1 -- 10.1.100.11.80 -> 172.16.200.55.43672: syn 3325091396 ack
780932463
0x0000
         000c 2960 1955 8439 8ff2 9c30 0800 4500
                                                       ..)`.U.9...0..E.
0x0010
         003c 0000 4000 3e06 5a68 0a01 640b ac10
                                                       .<..@.>.Zh..d...
0x0020
         c837 0050 aa98 c630 de44 2e8c 156f a012
                                                       .7.P...0.D...o..
0x0030
         7120 833c 0000 0204 0576 0402 080a 5028
                                                       q..<.....v....P(
0x0040
         a476 5025 995f 0103 0307
                                                       .vP%._....
2024-04-17 20:37:11.441126 port1 -- 172.16.200.55.43672 -> 10.1.100.11.80: ack 3325091397
0x0000
         8439 8ff2 9c30 000c 2960 1955 0800 4500
                                                       .9...0..)`.U..E.
0x0010
         0034 8c32 4000 4006 cc3d ac10 c837 0a01
                                                       .4.2@.@..=...7..
0x0020
         640b aa98 0050 2e8c 156f c630 de45 8010
                                                       d....P...o.0.E..
0x0030
         00e2 2209 0000 0101 080a 5025 995f 5028
                                                       ..".......P%._P(
0x0040
         a476
                                                       .v
2024-04-17 20:37:11.441518 port1 -- 172.16.200.55.43672 -> 10.1.100.11.80: psh 780932463 ack
3325091397
0x0000
         8439 8ff2 9c30 000c 2960 1955 0800 4500
                                                       .9...0..)`.U..E.
0x0010
         00cd 8c33 4000 4006 cba3 ac10 c837 0a01
                                                       ...3@.@......7..
0x0020
         640b aa98 0050 2e8c 156f c630 de45 8018
                                                       d....P...o.0.E..
0x0030
         00e2 feba 0000 0101 080a 5025 995f 5028
                                                       ..........P%._P(
0x0040
         a476 4745 5420 2f76 6972 7573 2f69 6d61
                                                       .vGET./virus/ima
0x0050
         6765 2e6f 7574 2048 5454 502f 312e 310d
                                                       ge.out.HTTP/1.1.
0x0060
         0a55 7365 722d 4167 656e 743a 2057 6765
                                                       .User-Agent:.Wge
0x0070
         742f 312e 3137 2e31 2028 6c69 6e75 782d
                                                       t/1.17.1.(linux-
0x0080
         676e 7529 0d0a 4163 6365 7074 3a20 2a2f
                                                       gnu)..Accept:.*/
0x0090
         2a0d 0a41 6363 6570 742d 456e 636f 6469
                                                       *..Accept-Encodi
0x00a0
         6e67 3a20 6964 656e 7469 7479 0d0a 486f
                                                       ng:.identity..Ho
0x00b0
         7374 3a20 3130 2e31 2e31 3030 2e31 310d
                                                       st:.10.1.100.11.
0x00c0
         0a43 6f6e 6e65 6374 696f 6e3a 204b 6565
                                                       .Connection:.Kee
0x00d0
         702d 416c 6976 650d 0a0d 0a
                                                       p-Alive....
2024-04-17 20:37:11.441883 port1 -- 10.1.100.11.80 -> 172.16.200.55.43672: ack 780932616
0x0000
         000c 2960 1955 8439 8ff2 9c30 0800 4500
                                                       ..)`.U.9...0..E.
0x0010
         0034 7a33 4000 3e06 e03c 0a01 640b ac10
                                                       .4z3@.>..<..d...
0x0020
         c837 0050 aa98 c630 de45 2e8c 1608 8010
                                                       .7.P...0.E......
0x0030
         00eb 2167 0000 0101 080a 5028 a476 5025
                                                       ..!g......P(.vP%
0x0040
         995f
```

<!-- page 3696 -->
