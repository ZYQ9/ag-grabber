---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "System"
title: "Session helpers"
pages: [4581, 4585]
---

# Session helpers

<!-- page 4581 -->

FortiOS can inspect most traffic by comparing packet header information — source/destination address, interface, protocol and port — against the configured security policies. This comparison determines whether to accept or deny each packet and the session it belongs to.

Some protocols carry information in the packet body (payload) that must be analyzed to process sessions for that protocol. For example, the SIP VoIP protocol uses control packets on a standard port (usually UDP 5060) to set up SIP calls. The packets that carry the actual conversation can use UDP with a variety of source and destination ports. The information about those protocols and ports is contained in the body of the SIP control packets. To successfully process SIP calls, FortiOS must extract information from the SIP packet body and use it to allow the voice-carrying packets through the firewall.

FortiOS uses session helpers to analyze the data in the packet bodies of these protocols and adjust firewall processing so those protocols can traverse the FortiGate. A session helper inspects the control channel, opens expectation sessions (pinholes) for the dynamically negotiated data channels, and translates embedded IP addresses and ports in packet bodies when NAT is in use.

Session helpers are not a substitute for deep inspection. They exist to make specific protocols work through the firewall and through NAT.

## Expectation sessions

A session helper parses the control-channel payload of protocols such as FTP, SIP, H.323, RTSP, PPTP and DCE-RPC. When the application negotiates the address and port of a related data channel, the helper records that mapping in the expectation session table. An expectation session is a pseudo-session created by the session helper for the ports negotiated by the upper-layer protocol. Once created, it acts as a pinhole on the firewall policy, typically in the direction opposite the control traffic. Traffic matching it is forwarded without matching a firewall policy, and is logged with the parent session's policy ID.

Expectation session lifetimes are helper-dependent. An entry with a strict timeout usually expires after 30 seconds, and related traffic arriving after that is denied. An entry with no strict timeout is removed when its parent session closes.

Expectation sessions appear in session diagnostics and are affected by session filter and clear commands. For example, `diagnose sys session clear` clears expectation sessions as well as active sessions.

## Viewing the session helper list

To view the session helpers configured on your FortiGate, use the CLI:

```
show system session-helper
```

The output lists each session helper entry with its ID, name, protocol, and port. For example:

<!-- page 4582 -->

```
config system session-helper
    edit 9
        set name ftp
        set port 21
        set protocol 6
    next
    ...
end
```

Protocol 6 is TCP and protocol 17 is UDP. Session helpers that listen on more than one port or protocol appear as multiple entries. For example, the pmap helper appears twice because it listens on both TCP port 111 and UDP port 111.

To see the builtin helper modules known to the system, including ones that are not configured:

```
diagnose sys session help list
```

## Default session helpers

SIP note: by default, SIP traffic is handled by the SIP ALG (VoIP profile) in proxy mode, not by the `sip` session helper. The `sip` kernel helper applies only when the VoIP mode is set to kernel-helper-based, for example with `set default-voip-alg-mode kernel-helper-based` under `config system settings`. See SIP ALG and SIP session helper on page 2923 for details.

The default configured helpers are:

| **Name** | **Protocol** | **Port** | **Purpose** |
|---|---|---|---|
| pptp | TCP | 1723 | PPTP control channel; translates the GRE Call ID |
| h323 | TCP | 1720 | H.323 VoIP call setup; opens the H.245 channel dynamically |
| ras | UDP | 1719 | H.323 Registration, Admission, and Status |
| tns | TCP | 1521 | Oracle TNS listener |
| tftp | UDP | 69 | TFTP; allows the server's reply from a new source port |
| rtsp | TCP | 554, 7070, 8554 | RTSP media control |
| ftp | TCP | 21 | FTP; handles PORT/PASV and NAT of embedded addresses |
| mms | TCP | 1863 | MMS helper |
| **Name** | **Protocol** | **Port** | **Purpose** |
| pmap | TCP/UDP | 111 | ONC-RPC (Sun RPC) portmapper |
| sip | UDP | 5060 | SIP VoIP call setup |
| dns-udp | UDP | 53 | DNS over UDP helper |
| rsh | TCP | 514, 512 | Remote shell (rsh) and remote exec (rexec) |
| dcerpc | TCP/UDP | 135 | DCE-RPC / MS-RPC endpoint mapper |
| mgcp | UDP | 2427, 2727 | Media Gateway Control Protocol |

<!-- page 4583 -->

Builtin helper modules that are present but not configured by default include dns-tcp and h245 (h245 carries the H.245 media channel dynamically). The gtp-c, gtp-u, gtp-b, and pfcp modules apply to FortiOS Carrier deployments. The `null` module is a placeholder and is not configurable.

## Changing a session helper

Normally you do not need to change the session helper list. You may need to if your environment uses a helper-dependent protocol on a non-standard port.

To change the port a helper listens on, edit its entry under `config system session-helper`. To add a helper on a new port, create a new entry:

```
config system session-helper
    edit 0
        set name rtsp
        set port 6677
        set protocol 6
    next
end
```

To disable a helper, delete its entries from the list. A helper with multiple entries is only fully disabled when all of its entries are deleted:

```
config system session-helper
    delete 19
    delete 20
end
```

This deletes both mgcp entries (UDP 2427 and UDP 2727), which fully disables the mgcp helper. Deleting only entry 19 disables mgcp on UDP 2427 only.

Disabling a helper means the firewall no longer inspects that protocol's control channel. Sessions that depend on the helper (for example, FTP passive mode or SIP calls with dynamic media ports) will fail unless the required ports are otherwise allowed.

<!-- page 4584 -->

## Session helper statistics

FortiOS 8.0.0 adds session helper statistics. Use the following commands to view statistics for all helpers or for a specific helper:

```
diagnose sys session help stats
diagnose sys session help stats ftp
diagnose sys session6 help stats
```

## Troubleshooting

- **Helper-dependent protocol fails through the firewall.** Confirm the helper is configured (`show system` `session-helper`) and that the security policy allows the control channel (for example, SIP on UDP 5060 or FTP on TCP 21). If the service runs on a non-standard port, add a session-helper entry for that port.

- **Passive FTP fails.** The control channel is allowed but the data channel is not. Verify the ftp helper is present in the list. On FortiOS 8.0.0 and later, check `diagnose sys session help stats ftp` for counters indicating the helper is processing traffic.

- **SIP media fails.** By default SIP is handled by the SIP ALG, not the `sip` session helper. Check the VoIP profile and `default-voip-alg-mode` first (see the SIP note above), then the policy allows UDP 5060. The `sip` helper and, on FortiOS 8.0.0 and later, its `diagnose sys session help stats sip` counters only apply in kernel-helper-based mode.

- **Helper appears to be ignored.** Check `diagnose sys session help list` to confirm the builtin module exists, and verify the entry's protocol and port match the traffic.

- **After an upgrade, previously working traffic breaks.** Compare `show system session-helper` against the defaults above. Custom entries from an earlier release may not have been migrated.

- **RPC traffic fails.** DCE-RPC fragmented packets are not supported. See the DCE-RPC notes in the protocol-specific topics.

<!-- page 4585 -->
