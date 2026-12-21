---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "IPsec VPN"
title: "VPN IPsec troubleshooting"
pages: [3770, 3788]
---

# VPN IPsec troubleshooting

<!-- page 3770 -->

See the following IPsec troubleshooting examples:

- Understanding VPN related logs

- IPsec related diagnose commands on page 3775

## Understanding VPN related logs

This section provides some IPsec log samples. IPsec event logs for negotiation failures and tunnel-down events can also include a `reason=` field. No new log IDs are introduced for the `reason` field.

<!-- page 3771 -->

**IPsec phase1 negotiating**

```
logid="0101037127" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544132571
logdesc="Progress IPsec phase 1" msg="progress IPsec phase 1" action="negotiate" remip=11.101.1.1
locip=173.1.1.1 remport=500 locport=500 outintf="port13"
cookies="e41eeecb2c92b337/0000000000000000" user="N/A" group="N/A" xauthuser="N/A"
xauthgroup="N/A" assignip=N/A vpntunnel="to_HQ" status="success" init="local" mode="aggressive"
dir="outbound" stage=1 role="initiator" result="OK"
```

**IPsec phase1 negotiated**

```
logid="0101037127" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544132571
logdesc="Progress IPsec phase 1" msg="progress IPsec phase 1" action="negotiate" remip=11.101.1.1
locip=173.1.1.1 remport=500 locport=500 outintf="port13"
cookies="e41eeecb2c92b337/1230131a28eb4e73" user="N/A" group="N/A" xauthuser="N/A"
xauthgroup="N/A" assignip=N/A vpntunnel="to_HQ" status="success" init="local" mode="aggressive"
dir="outbound" stage=2 role="initiator" result="DONE"
```

**IPsec phase1 tunnel up**

```
logid="0101037138" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544132604
logdesc="IPsec connection status changed" msg="IPsec connection status change" action="tunnel-up"
remip=11.101.1.1 locip=173.1.1.1 remport=500 locport=500 outintf="port13"
cookies="5b1c59fab2029e43/bf517e686d3943d2" user="N/A" group="N/A" xauthuser="N/A"
xauthgroup="N/A" assignip=11.11.11.1 vpntunnel="to_HQ" tunnelip=N/A tunnelid=1530910918
tunneltype="ipsec" duration=0 sentbyte=0 rcvdbyte=0 nextstat=0
```

**IPsec phase2 negotiate**

```
logid="0101037129" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544132604
logdesc="Progress IPsec phase 2" msg="progress IPsec phase 2" action="negotiate" remip=11.101.1.1
locip=173.1.1.1 remport=500 locport=500 outintf="port13"
cookies="5b1c59fab2029e43/bf517e686d3943d2" user="N/A" group="N/A" xauthuser="N/A"
xauthgroup="N/A" assignip=11.11.11.1 vpntunnel="to_HQ" status="success" init="local" mode="quick"
dir="outbound" stage=1 role="initiator" result="OK"
```

**IPsec phase2 tunnel up**

```
logid="0101037139" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544132604
logdesc="IPsec phase 2 status changed" msg="IPsec phase 2 status change" action="phase2-up"
remip=11.101.1.1 locip=173.1.1.1 remport=500 locport=500 outintf="port13"
cookies="5b1c59fab2029e43/bf517e686d3943d2" user="N/A" group="N/A" xauthuser="N/A"
xauthgroup="N/A" assignip=11.11.11.1 vpntunnel="to_HQ" phase2_name="to_HQ"
```

**IPsec phase2 sa install**

```
logid="0101037133" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544132604
logdesc="IPsec SA installed" msg="install IPsec SA" action="install_sa" remip=11.101.1.1
locip=173.1.1.1 remport=500 locport=500 outintf="port13"
cookies="5b1c59fab2029e43/bf517e686d3943d2" user="N/A" group="N/A" xauthuser="N/A"
xauthgroup="N/A" assignip=11.11.11.1 vpntunnel="to_HQ" role="initiator" in_spi="ca646448" out_
spi="747c10c6"
```

<!-- page 3772 -->
**IPsec tunnel statistics**

```
logid="0101037141" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544131118
logdesc="IPsec tunnel statistics" msg="IPsec tunnel statistics" action="tunnel-stats"
remip=10.1.100.15 locip=172.16.200.4 remport=500 locport=500 outintf="mgmt1"
cookies="3539884dbd8f3567/c32e4c1beca91b36" user="N/A" group="N/A" xauthuser="N/A"
xauthgroup="N/A" assignip=N/A vpntunnel="L2tpoIPsec_0" tunnelip=10.1.100.15 tunnelid=1530910802
tunneltype="ipsec" duration=6231 sentbyte=57343 rcvdbyte=142640 nextstat=60
```

**IPsec phase2 tunnel down**

```
logid="0101037138" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544132571
logdesc="IPsec connection status changed" msg="IPsec connection status change" action="tunnel-
down" remip=11.101.1.1 locip=173.1.1.1 remport=500 locport=500 outintf="port13"
cookies="30820aa390687e39/886e72bf5461fb8d" user="N/A" group="N/A" xauthuser="N/A"
xauthgroup="N/A" assignip=11.11.11.1 vpntunnel="to_HQ" tunnelip=N/A tunnelid=1530910786
tunneltype="ipsec" duration=6425 sentbyte=504 rcvdbyte=152 nextstat=0
```

This log can include a `reason=` field that reports why the tunnel went down. See the IPsec failure and tunnel-down logs with reason on page 3772.

**IPsec phase1 sa deleted**

```
logid="0101037134" type="event" subtype="vpn" level="notice" vd="root" eventtime=1544132571
logdesc="IPsec phase 1 SA deleted" msg="delete IPsec phase 1 SA" action="delete_phase1_sa"
remip=11.101.1.1 locip=173.1.1.1 remport=500 locport=500 outintf="port13"
cookies="30820aa390687e39/886e72bf5461fb8d" user="N/A" group="N/A" xauthuser="N/A"
xauthgroup="N/A" assignip=11.11.11.1 vpntunnel="to_HQ"
```

**IPsec failure and tunnel-down logs with** `reason`

The `reason` field appears in the existing IPsec event log types rather than in new log IDs. The following logs can include `reason=`:

| **Log ID** | **Log type** | **Typical context** | **Example reason values** |
|---|---|---|---|
| `0101037124` | `IPsec phase 1 error` | Phase 1 failure | PSK mismatch values, `authentication failed`, `no` `proposal chosen` |
| `0101037125` | `IPsec phase 2 error` | Phase 2 failure | `TS_UNACCEPTABLE received` / `selectors mismatch` values |
| **Log ID** | **Log type** | **Typical context** | **Example reason values** |
| `0101037128` | `Progress IPsec phase 1` | Phase 1 progress failure | `no proposal chosen`, `authentication failed`, PSK mismatch values |
| `0101037130` | `Progress IPsec phase 2` | Phase 2 progress failure | `TS_UNACCEPTABLE received` / `selectors mismatch` values |
| `0101037138` | `IPsec connection status` `changed` | Tunnel-down | `DPD timeout`, `retransmission` `timeout`, `disconnected by` `peer`, `gw flush`, `tunnel flush` |

<!-- page 3773 -->

For full walkthroughs and sanitized examples, see Logging for tunnel down on page 5498.

**DPD timeout**

```
date=2026-02-27 time=12:23:10 eventtime=1772223789900054807 tz="+0000" logid="0101037138"
type="event" subtype="vpn" level="notice" vd="root" logdesc="IPsec connection status changed"
msg="IPsec connection status change" action="tunnel-down" reason="DPD timeout" remip=203.0.113.10
locip=192.0.2.1 remport=500 locport=500 outintf="port2" srccountry="Reserved"
cookies="0000000000000000/0000000000000000" user="203.0.113.10" group="N/A" useralt="N/A"
eapuser="N/A" eapauthgroup="N/A" assignip=N/A vpntunnel="to_HQ" tunnelip=192.0.2.1
tunnelid=1996225444 tunneltype="ipsec" duration=130 sentbyte=0 rcvdbyte=0 nextstat=0 fctuid="N/A"
advpnsc=0
```

**Retransmission timeout (IKE failure)**

```
date=2026-03-03 time=15:06:02 eventtime=1772546761494254484 tz="+0000" logid="0101037138"
type="event" subtype="vpn" level="notice" vd="root" logdesc="IPsec connection status changed"
msg="IPsec connection status change" action="tunnel-down" reason="retransmission timeout"
remip=203.0.113.20 locip=192.0.2.1 remport=500 locport=500 outintf="N/A" srccountry="Reserved"
cookies="0000000000000000/0000000000000000" user="203.0.113.20" group="N/A" useralt="N/A"
eapuser="N/A" eapauthgroup="N/A" assignip=N/A vpntunnel="branch_vpn" tunnelip=198.51.100.1
tunnelid=4101570722 tunneltype="ipsec" duration=153 sentbyte=0 rcvdbyte=0 nextstat=0 fctuid="N/A"
advpnsc=0
```

**Disconnected by peer (client flush)**

```
date=2026-03-23 time=20:23:31 eventtime=1774293811408426938 tz="+0000" logid="0101037138"
type="event" subtype="vpn" level="notice" vd="root" logdesc="IPsec connection status changed"
msg="IPsec connection status change" action="tunnel-down" reason="disconnected by peer"
remip=203.0.113.20 locip=192.0.2.1 remport=500 locport=500 outintf="N/A" srccountry="Reserved"
cookies="N/A" user="N/A" group="N/A" useralt="N/A" eapuser="N/A" eapauthgroup="N/A" assignip=N/A
vpntunnel="branch_vpn" tunnelip=198.51.100.1 tunnelid=1498627168 tunneltype="ipsec" duration=116
sentbyte=0 rcvdbyte=0 nextstat=0 fctuid="N/A" advpnsc=0
```

<!-- page 3774 -->
**Gateway flush (**`diagnose vpn ike gateway clear`**)**

```
date=2026-02-27 time=15:49:44 eventtime=1772236183925336185 tz="+0000" logid="0101037138"
type="event" subtype="vpn" level="notice" vd="root" logdesc="IPsec connection status changed"
msg="IPsec connection status change" action="tunnel-down" reason="gw flush" remip=203.0.113.30
locip=192.0.2.2 remport=500 locport=500 outintf="port1" srccountry="Reserved"
cookies="0000000000000000/0000000000000000" user="203.0.113.30" group="N/A" useralt="N/A"
eapuser="N/A" eapauthgroup="N/A" assignip=N/A vpntunnel="dialup_vpn" tunnelip=N/A
tunnelid=2225409144 tunneltype="ipsec" duration=476 sentbyte=0 rcvdbyte=0 nextstat=0 fctuid="N/A"
advpnsc=0
```

**Tunnel flush (**`diagnose vpn tunnel flush`**)**

```
date=2026-03-03 time=15:27:21 eventtime=1772548041504102635 tz="+0000" logid="0101037138"
type="event" subtype="vpn" level="notice" vd="root" logdesc="IPsec connection status changed"
msg="IPsec connection status change" action="tunnel-down" reason="tunnel flush" remip=203.0.113.20
locip=192.0.2.1 remport=500 locport=500 outintf="N/A" srccountry="Reserved"
cookies="0000000000000000/0000000000000000" user="203.0.113.20" group="N/A" useralt="N/A"
eapuser="N/A" eapauthgroup="N/A" assignip=N/A vpntunnel="branch_vpn" tunnelip=198.51.100.1
tunnelid=4101570746 tunneltype="ipsec" duration=41 sentbyte=0 rcvdbyte=0 nextstat=0 fctuid="N/A"
advpnsc=0
```

**Selectors mismatch (phase 2, CREATE_CHILD exchange)**

```
date=2026-02-27 time=12:12:14 eventtime=1772223134424930354 tz="+0000" logid="0101037130"
type="event" subtype="vpn" level="error" vd="root" logdesc="Progress IPsec phase 2" msg="progress
IPsec phase 2" action="negotiate" remip=203.0.113.10 locip=192.0.2.1 remport=500 locport=500
outintf="port2" srccountry="Reserved" cookies="0000000000000000/0000000000000000"
user="203.0.113.10" group="N/A" useralt="N/A" eapuser="N/A" eapauthgroup="N/A" assignip=N/A
vpntunnel="to_HQ" status="failure" reason="selectors mismatch" init="remote" exch="CREATE_CHILD"
dir="outbound" role="responder" result="ERROR" version="IKEv2" fctuid="N/A" advpnsc=0
```

**Selectors mismatch (phase 2, IKE AUTH exchange)**

```
date=2026-03-23 time=20:24:53 eventtime=1774293893456072836 tz="+0000" logid="0101037130"
type="event" subtype="vpn" level="error" vd="root" logdesc="Progress IPsec phase 2" msg="progress
IPsec phase 2" action="negotiate" remip=203.0.113.20 locip=192.0.2.1 remport=500 locport=500
outintf="N/A" srccountry="Reserved" cookies="0000000000000000/0000000000000000"
user="203.0.113.20" group="N/A" useralt="N/A" eapuser="N/A" eapauthgroup="N/A" assignip=N/A
vpntunnel="branch_vpn" status="failure" reason="selectors mismatch" init="remote" exch="AUTH"
dir="outbound" role="responder" result="ERROR" version="IKEv2" fctuid="N/A" advpnsc=0
```

**No proposal chosen (phase 1, SA_INIT)**

```
date=2026-02-27 time=11:55:45 eventtime=1772222144729122801 tz="+0000" logid="0101037128"
type="event" subtype="vpn" level="error" vd="root" logdesc="Progress IPsec phase 1" msg="progress
IPsec phase 1" action="negotiate" remip=203.0.113.10 locip=192.0.2.1 remport=500 locport=500
outintf="port2" srccountry="Reserved" cookies="0000000000000000/0000000000000000" user="N/A"
group="N/A" useralt="N/A" eapuser="N/A" eapauthgroup="N/A" assignip=N/A vpntunnel="N/A"
status="failure" reason="no proposal chosen" init="remote" exch="SA_INIT" dir="inbound"
role="responder" result="ERROR" version="IKEv2" fctuid="N/A" advpnsc=0
```

<!-- page 3775 -->
**Authentication failed (phase 1, IKE AUTH)**

```
date=2026-02-27 time=11:50:42 eventtime=1772221841938732743 tz="+0000" logid="0101037128"
type="event" subtype="vpn" level="error" vd="root" logdesc="Progress IPsec phase 1" msg="progress
IPsec phase 1" action="negotiate" remip=203.0.113.10 locip=192.0.2.1 remport=500 locport=500
outintf="port2" srccountry="Reserved" cookies="0000000000000000/0000000000000000"
user="203.0.113.10" group="N/A" useralt="N/A" eapuser="N/A" eapauthgroup="N/A" assignip=N/A
vpntunnel="to_HQ" status="failure" reason="authentication failed" init="remote" exch="AUTH"
dir="inbound" role="responder" result="ERROR" version="IKEv2" fctuid="N/A" advpnsc=0
```

## IPsec related diagnose commands

This section provides IPsec related diagnose commands.

To make VPN tunnels and interfaces easier to identify during troubleshooting, an interface alias can be displayed in various command outputs, including:

- `diagnose vpn tunnel list`

- `diagnose vpn ike gateway list`

- `diagnose netlink interface list [interface-name]`

- `diagnose sniffer packet [interface-name] '' 4`

- `get vpn ipsec tunnel summary`

- `get vpn ike gateway`

**To configure an interface alias in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Click *Create New* or *Edit > Interface*. **3.** Enter an alternate name in the *Alias* field. The maximum length of the alias is 25 characters. **4.** Click *OK*.

**To configure an interface alias in the CLI:**

```
config system interface
    edit "fic_fac"
        set alias "inter_alias_25_characters"
    next
end
```

<!-- page 3776 -->
### Command examples

- Daemon IKE summary information list: `diagnose vpn ike status`

```
connection: 2/50
IKE SA: created 2/51
                      established 2/9
                                       times 0/13/40 ms
IPsec SA: created 1/13
                        established 1/7
                                         times 0/8/30 ms
```

- IPsec phase1 interface status: `diagnose vpn ike gateway list`

```
# diagnose vpn ike gateway list
vd: root/0
name: fic_fac_0/inter_alias_25_characters
version: 2
interface:
            0
addr: 15.1.1.1:4500 -> 172.16.200.242:65224
tun_id: 10.122.1.2/::10.0.0.5
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 1763s ago
eap-user: u2
2FA: no
peer-id: 172.16.200.242
peer-id-auth: no
FortiClient UID: 6108A9179A5C40D7BD57504E15114C1F
assigned IPv4 address: 10.122.1.2/255.255.255.255
nat: me peer
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 90/90/90 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 4 b371bacfe004baad/a942a5382b39098f
  direction: responder
  status: established 1763-1763s ago = 90ms
  proposal: aes256-sha256
  child: no
  SK_ei: ddddf2d839bfc32c-0d887c0894914c60-2af3b45f28e79dd2-122b5635e1f3f1c0
  SK_er: 733f7137bd59743b-e3b1d2d75c30b5d2-1b8fb35a330664b2-1481e361e223f64c
  SK_ai: b34c5ac2ae945046-ba98de12b9aec6f5-979f920d656daddf-eb702b094145ae54
  SK_ar: d64e726824012f32-e331aa4c58b509e8-c763084ab2bc2f01-81bd2b12fed10bb5
  PPK: no
  message-id sent/recv: 1/94
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/84366
  DPD sent/recv: 00000001/00000001
  peer-id: 172.16.200.242
```

- IPsec phase2 tunnel status: `diagnose vpn tunnel list`

<!-- page 3777 -->

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=fic_fac ver=2 serial=3 15.1.1.1:0->0.0.0.0:0 nexthop= tun_id=10.0.0.2 tun_id6=::10.0.0.3
status=up dst_mtu=0 weight=1
bound_if=0 real_if=0 lgwy=static/1 tun=intf mode=dialup/2 encap=none options[0x228]=npu frag-
rfc
     role=primary accept_traffic=1 overlay_id=0
alias=inter_alias_25_characters
proxyid_num=0 child_num=1 refcnt=3 ilast=42954707 olast=42954707 ad=/0
stat: rxp=9972 txp=16780 rxb=2056148 txb=19407385
dpd: mode=on-demand on=0 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
------------------------------------------------------
name=fic_fac_0 ver=2 serial=5 15.1.1.1:4500->172.16.200.242:65224 nexthop=0.0.0.0 tun_
id=10.122.1.2 tun_id6=::10.0.0.5 status=up dst_mtu=1500 weight=1 country=ZZ
bound_if=0 real_if=7 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none options[0x23a8]=npu
rgwy-chg rport-chg frag-rfc
                             run_state=0 role=primary accept_traffic=1 overlay_id=0
parent=fic_fac index=0 alias=inter_alias_25_characters
proxyid_num=1 child_num=0 refcnt=6 ilast=4 olast=4 ad=/0
stat: rxp=9508 txp=16439 rxb=1923368 txb=19262090
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=15
natt: mode=keepalive draft=0 interval=10 remote_port=65224
fec: egress=0 ingress=0
proxyid=fic_fac proto=0 sa=1 ref=3 serial=1 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.122.1.2-10.122.1.2:0
  SA:
       ref=6 options=6a6 type=00 soft=0 mtu=1422 expire=41436/0B replaywin=2048
       seqno=4410 esn=0 replaywin_lastseq=00002400 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=43187/43200
  dec: spi=7e0b8dec esp=aes key=32
999d2cdafd2740f2bc75701137a0e697957c031e8fc688f196f43447a5eb0444
       ah=sha256 key=32 4dce873c9c54efd53231b4f21f08f75ae52e3bbbe2c7a9a8e5b0a73d0372f6df
  enc: spi=406f058f esp=aes key=32
7f3406a641764e3f0b8bb2a978ee9663bf1a5ea3afa47877cf3ca0d2d4b509a3
       ah=sha256 key=32 0e63fb90879d0fde12c1503644a944679b044b92ff96be24acca15c14fc24b1f
  dec:pkts/bytes=9508/1923368, enc:pkts/bytes=16439/19262090
  npu_flag=03 npu_rgwy=172.16.200.242:65224 npu_lgwy=15.1.1.1:4500npu_selid=2
  dec_npuid=1 enc_npuid=1 dec_engid=-1 enc_engid=-1 dec_saidx=5 enc_saidx=2
```

- Packets encrypted/decrypted counter: `diagnose vpn ipsec status`

```
All ipsec crypto devices in use:
NP6_0:
    Encryption (encrypted/decrypted)
        null
                         : 0
                                             1.
        des
                         : 0
                                             1.
        3des
                         : 0
                                             1.
        aes
                         : 0
                                             1.
        aes-gcm
                         : 0
                                             1.
        aria
                         : 0
                                             1.
        seed
                         : 0
                                             1.
        chacha20poly1305 : 0
                                             1.
    Integrity (generated/validated)
        null
                         : 0
                                             1.
        md5
                         : 0
                                             1.
        sha1
                         : 0
                                             1.
        sha256
                         : 0
                                             1.
        sha384
                         : 0
                                             1.
        sha512
                         : 0
                                             1.
NP6_1:
    Encryption (encrypted/decrypted)
        null
                         : 0
                                             1.
        des
                         : 0
                                             1.
        3des
                         : 0
                                             1.
        aes
                         : 337152
                                            46069
        aes-gcm
                         : 0
                                             1.
        aria
                         : 0
                                             1.
        seed
                         : 0
                                             1.
        chacha20poly1305 : 0
                                             1.
    Integrity (generated/validated)
        null
                         : 0
                                             1.
        md5
                         : 0
                                             1.
        sha1
                         : 337152
                                            46069
        sha256
                         : 0
                                             1.
        sha384
                         : 0
                                             1.
        sha512
                         : 0
                                             1.
NPU Host Offloading:
    Encryption (encrypted/decrypted)
        null
                         : 0
                                             1.
        des
                         : 0
                                             1.
        3des
                         : 0
                                             1.
        aes
                         : 38
                                             1.
        aes-gcm
                         : 0
                                             1.
        aria
                         : 0
                                             1.
        seed
                         : 0
                                             1.
        chacha20poly1305 : 0
                                             1.
    Integrity (generated/validated)
        null
                         : 0
                                             1.
        md5
                         : 0
                                             1.
        sha1
                         : 38
                                             1.
        sha256
                         : 0
                                             1.
        sha384
                         : 0
                                             1.
        sha512
                         : 0
                                             1.
CP8:
    Encryption (encrypted/decrypted)
        null
                         : 0
                                             1.
        des
                         : 0
                                             1.
        3des
                         : 1337
                                            1582
        aes
                         : 71
                                            11426
        aes-gcm
                         : 0
                                             1.
        aria
                         : 0
                                             1.
        seed
                         : 0
                                             1.
        chacha20poly1305 : 0
                                             1.
    Integrity (generated/validated)
        null
                         : 0
                                             1.
        md5
                         : 48
                                            28
        sha1
                         : 1360
                                            12980
        sha256
                         : 0
                                             1.
        sha384
                         : 0
                                             1.
        sha512
                         : 0
                                             1.
SOFTWARE:
    Encryption (encrypted/decrypted)
        null
                         : 0
                                             1.
        des
                         : 0
                                             1.
        3des
                         : 0
                                             1.
        aes
                         : 0
                                             1.
        aes-gcm
                         : 0
                                             1.
        aria
                         : 0
                                             1.
        seed
                         : 0
                                             1.
        chacha20poly1305 : 0
                                             1.
    Integrity (generated/validated)
        null
                         : 0
                                             1.
        md5
                         : 0
                                             1.
        sha1
                         : 0
                                             1.
        sha256
                         : 0
                                             1.
        sha384
                         : 0
                                             1.
        sha512
                         : 0
                                             1.
```

<!-- page 3779 -->
- `diagnose debug application ike -1`

- `diagnose vpn ike log filter rem-addr4 11.101.1.1`

- `diagnose vpn ike log filter loc-addr4 173.1.1.1`

```
# ike 0:to_HQ:101: initiator: aggressive mode is sending 1st message...
ike 0:to_HQ:101: cookie dff03f1d4820222a/0000000000000000
ike 0:to_HQ:101: sent IKE msg (agg_i1send): 173.1.1.1:500->11.101.1.1:500, len=912,
id=dff03f1d4820222a/0000000000000000
ike 0: comes 11.101.1.1:500->173.1.1.1:500,ifindex=42....
ike 0: IKEv1 exchange=Aggressive id=dff03f1d4820222a/6c2caf4dcf5bab75 len=624
ike 0:to_HQ:101: initiator: aggressive mode get 1st response...
ike 0:to_HQ:101: VID RFC 3947 4A131C81070358455C5728F20E95452F
ike 0:to_HQ:101: VID DPD AFCAD71368A1F1C96B8696FC77570100
ike 0:to_HQ:101: DPD negotiated
ike 0:to_HQ:101: VID draft-ietf-ipsra-isakmp-xauth-06.txt 09002689DFD6B712
ike 0:to_HQ:101: VID CISCO-UNITY 12F5F28C457168A9702D9FE274CC0204
ike 0:to_HQ:101: peer supports UNITY
ike 0:to_HQ:101: VID FORTIGATE 8299031757A36082C6A621DE00000000
ike 0:to_HQ:101: peer is [[QualityAssurance62/FortiGate]]/FortiOS (v0 b0)
ike 0:to_HQ:101: VID FRAGMENTATION 4048B7D56EBCE88525E7DE7F00D6C2D3
ike 0:to_HQ:101: VID FRAGMENTATION 4048B7D56EBCE88525E7DE7F00D6C2D3C0000000
ike 0:to_HQ:101: peer identifier IPV4_ADDR 11.101.1.1
ike 0:to_HQ:101: negotiation result
ike 0:to_HQ:101: proposal id = 1:
ike 0:to_HQ:101:
                   protocol id = ISAKMP:
ike 0:to_HQ:101:
                      trans_id = KEY_IKE.
ike 0:to_HQ:101:
                      encapsulation = IKE/none
ike 0:to_HQ:101:
                         type=OAKLEY_ENCRYPT_ALG, val=AES_CBC, key-len=128
ike 0:to_HQ:101:
                         type=OAKLEY_HASH_ALG, val=SHA2_256.
ike 0:to_HQ:101:
                         type=AUTH_METHOD, val=PRESHARED_KEY_XAUTH_I.
ike 0:to_HQ:101:
                         type=OAKLEY_GROUP, val=MODP2048.
ike 0:to_HQ:101: ISAKMP SA lifetime=86400
ike 0:to_HQ:101: received NAT-D payload type 20
ike 0:to_HQ:101: received NAT-D payload type 20
ike 0:to_HQ:101: selected NAT-T version: RFC 3947
ike 0:to_HQ:101: NAT not detected
ike 0:to_HQ:101: ISAKMP SA dff03f1d4820222a/6c2caf4dcf5bab75 key
16:D81CAE6B2500435BFF195491E80148F3
ike 0:to_HQ:101: PSK authentication succeeded
ike 0:to_HQ:101: authentication OK
ike 0:to_HQ:101: add INITIAL-CONTACT
ike 0:to_HQ:101: sent IKE msg (agg_i2send): 173.1.1.1:500->11.101.1.1:500, len=172,
id=dff03f1d4820222a/6c2caf4dcf5bab75
ike 0:to_HQ:101: established IKE SA dff03f1d4820222a/6c2caf4dcf5bab75
ike 0: comes 11.101.1.1:500->173.1.1.1:500,ifindex=42....
ike 0: IKEv1 exchange=Mode config id=dff03f1d4820222a/6c2caf4dcf5bab75:97d88fb4 len=92
ike 0:to_HQ:101: mode-cfg type 16521 request 0:
ike 0:to_HQ:101: mode-cfg type 16522 request 0:
ike 0:to_HQ:101: sent IKE msg (cfg_send): 173.1.1.1:500->11.101.1.1:500, len=108,
id=dff03f1d4820222a/6c2caf4dcf5bab75:97d88fb4
ike 0: comes 11.101.1.1:500->173.1.1.1:500,ifindex=42....
ike 0: IKEv1 exchange=Mode config id=dff03f1d4820222a/6c2caf4dcf5bab75:3724f295 len=92
ike 0:to_HQ:101: sent IKE msg (cfg_send): 173.1.1.1:500->11.101.1.1:500, len=92,
id=dff03f1d4820222a/6c2caf4dcf5bab75:3724f295
ike 0:to_HQ:101: initiating mode-cfg pull from peer
ike 0:to_HQ:101: mode-cfg request APPLICATION_VERSION
ike 0:to_HQ:101: mode-cfg request INTERNAL_IP4_ADDRESS
ike 0:to_HQ:101: mode-cfg request INTERNAL_IP4_NETMASK
ike 0:to_HQ:101: mode-cfg request UNITY_SPLIT_INCLUDE
ike 0:to_HQ:101: mode-cfg request UNITY_PFS
ike 0:to_HQ:101: sent IKE msg (cfg_send): 173.1.1.1:500->11.101.1.1:500, len=140,
id=dff03f1d4820222a/6c2caf4dcf5bab75:3bca961f
ike 0: comes 11.101.1.1:500->173.1.1.1:500,ifindex=42....
ike 0: IKEv1 exchange=Mode config id=dff03f1d4820222a/6c2caf4dcf5bab75:3bca961f len=172
ike 0:to_HQ:101: mode-cfg type 1 response 4:0B0B0B01
ike 0:to_HQ:101: mode-cfg received INTERNAL_IP4_ADDRESS 11.11.11.1
ike 0:to_HQ:101: mode-cfg type 2 response 4:FFFFFFFC
ike 0:to_HQ:101: mode-cfg received INTERNAL_IP4_NETMASK 255.255.255.252
ike 0:to_HQ:101: mode-cfg received UNITY_PFS 1
ike 0:to_HQ:101: mode-cfg type 28676 response
28:0A016400FFFFFF000000000000000A016500FFFFFF00000000000000
ike 0:to_HQ:101: mode-cfg received UNITY_SPLIT_INCLUDE 0 10.1.100.0/255.255.255.0:0 local port
0
ike 0:to_HQ:101: mode-cfg received UNITY_SPLIT_INCLUDE 0 10.1.101.0/255.255.255.0:0 local port
0
ike 0:to_HQ:101: mode-cfg received APPLICATION_VERSION 'FortiGate-100D v6.0.3,build0200,181009
(GA)'
ike 0:to_HQ: mode-cfg add 11.11.11.1/255.255.255.252 to 'to_HQ'/58
ike 0:to_HQ: set oper up
ike 0:to_HQ: schedule auto-negotiate
ike 0:to_HQ:101: no pending Quick-Mode negotiations
ike shrank heap by 159744 bytes
ike 0:to_HQ:to_HQ: IPsec SA connect 42 173.1.1.1->11.101.1.1:0
ike 0:to_HQ:to_HQ: using existing connection
# ike 0:to_HQ:to_HQ: config found
ike 0:to_HQ:to_HQ: IPsec SA connect 42 173.1.1.1->11.101.1.1:500 negotiating
ike 0:to_HQ:101: cookie dff03f1d4820222a/6c2caf4dcf5bab75:32f4cc01
ike 0:to_HQ:101:to_HQ:259: initiator selectors 0 0:0.0.0.0/0.0.0.0:0:0->0:0.0.0.0/0.0.0.0:0:0
ike 0:to_HQ:101: sent IKE msg (quick_i1send): 173.1.1.1:500->11.101.1.1:500, len=620,
id=dff03f1d4820222a/6c2caf4dcf5bab75:32f4cc01
ike 0: comes 11.101.1.1:500->173.1.1.1:500,ifindex=42....
ike 0: IKEv1 exchange=Quick id=dff03f1d4820222a/6c2caf4dcf5bab75:32f4cc01 len=444
ike 0:to_HQ:101:to_HQ:259: responder selectors 0:0.0.0.0/0.0.0.0:0->0:0.0.0.0/0.0.0.0:0
ike 0:to_HQ:101:to_HQ:259: my proposal:
ike 0:to_HQ:101:to_HQ:259: proposal id = 1:
ike 0:to_HQ:101:to_HQ:259:
                             protocol id = IPSEC_ESP:
ike 0:to_HQ:101:to_HQ:259:
                             PFS DH group = 14
ike 0:to_HQ:101:to_HQ:259:
                                trans_id = ESP_AES_CBC (key_len = 128)
ike 0:to_HQ:101:to_HQ:259:
                                encapsulation = ENCAPSULATION_MODE_TUNNEL
ike 0:to_HQ:101:to_HQ:259:
                                   type = AUTH_ALG, val=SHA1
ike 0:to_HQ:101:to_HQ:259:
                                trans_id = ESP_AES_CBC (key_len = 256)
ike 0:to_HQ:101:to_HQ:259:
                                encapsulation = ENCAPSULATION_MODE_TUNNEL
ike 0:to_HQ:101:to_HQ:259:
                                   type = AUTH_ALG, val=SHA1
ike 0:to_HQ:101:to_HQ:259:
                                trans_id = ESP_AES_CBC (key_len = 128)
ike 0:to_HQ:101:to_HQ:259:
                                encapsulation = ENCAPSULATION_MODE_TUNNEL
ike 0:to_HQ:101:to_HQ:259:
                                   type = AUTH_ALG, val=SHA2_256
ike 0:to_HQ:101:to_HQ:259:
                                trans_id = ESP_AES_CBC (key_len = 256)
ike 0:to_HQ:101:to_HQ:259:
                                encapsulation = ENCAPSULATION_MODE_TUNNEL
ike 0:to_HQ:101:to_HQ:259:
                                   type = AUTH_ALG, val=SHA2_256
ike 0:to_HQ:101:to_HQ:259:
                                trans_id = ESP_AES_GCM_16 (key_len = 128)
ike 0:to_HQ:101:to_HQ:259:
                                encapsulation = ENCAPSULATION_MODE_TUNNEL
ike 0:to_HQ:101:to_HQ:259:
                                   type = AUTH_ALG, val=NULL
ike 0:to_HQ:101:to_HQ:259:
                                trans_id = ESP_AES_GCM_16 (key_len = 256)
ike 0:to_HQ:101:to_HQ:259:
                                encapsulation = ENCAPSULATION_MODE_TUNNEL
ike 0:to_HQ:101:to_HQ:259:
                                   type = AUTH_ALG, val=NULL
ike 0:to_HQ:101:to_HQ:259:
                                trans_id = ESP_CHACHA20_POLY1305 (key_len = 256)
ike 0:to_HQ:101:to_HQ:259:
                                encapsulation = ENCAPSULATION_MODE_TUNNEL
ike 0:to_HQ:101:to_HQ:259:
                                   type = AUTH_ALG, val=NULL
ike 0:to_HQ:101:to_HQ:259: incoming proposal:
ike 0:to_HQ:101:to_HQ:259: proposal id = 1:
ike 0:to_HQ:101:to_HQ:259:
                             protocol id = IPSEC_ESP:
ike 0:to_HQ:101:to_HQ:259:
                             PFS DH group = 14
ike 0:to_HQ:101:to_HQ:259:
                                trans_id = ESP_AES_CBC (key_len = 128)
ike 0:to_HQ:101:to_HQ:259:
                                encapsulation = ENCAPSULATION_MODE_TUNNEL
ike 0:to_HQ:101:to_HQ:259:
                                   type = AUTH_ALG, val=SHA1
ike 0:to_HQ: schedule auto-negotiate
ike 0:to_HQ:101:to_HQ:259: replay protection enabled
ike 0:to_HQ:101:to_HQ:259: SA life soft seconds=42902.
ike 0:to_HQ:101:to_HQ:259: SA life hard seconds=43200.
ike 0:to_HQ:101:to_HQ:259: IPsec SA selectors #src=1 #dst=1
ike 0:to_HQ:101:to_HQ:259: src 0 4 0:0.0.0.0/0.0.0.0:0
ike 0:to_HQ:101:to_HQ:259: dst 0 4 0:0.0.0.0/0.0.0.0:0
ike 0:to_HQ:101:to_HQ:259: add IPsec SA: SPIs=ca64644b/747c10c9
ike 0:to_HQ:101:to_HQ:259: IPsec SA dec spi ca64644b key 16:D5C60F1A3951B288CE4DEC7E04D2119D
auth 20:F872A7A26964208A9AA368A31AEFA3DB3F3780BC
ike 0:to_HQ:101:to_HQ:259: IPsec SA enc spi 747c10c9 key 16:97952E1594F718128D9D7B09400856EA
auth 20:4D5E5BC45A9D5A9A4631E911932F5650A4639A37
ike 0:to_HQ:101:to_HQ:259: added IPsec SA: SPIs=ca64644b/747c10c9
ike 0:to_HQ:101:to_HQ:259: sending SNMP tunnel UP trap
ike 0:to_HQ:101: sent IKE msg (quick_i2send): 173.1.1.1:500->11.101.1.1:500, len=76,
id=dff03f1d4820222a/6c2caf4dcf5bab75:32f4cc01
```

<!-- page 3782 -->
- Flush a Phase2 tunnel security association (SA) by name:

- List the tunnels: `diagnose vpn tunnel list`

- Pick and flush the specific tunnel or tunnels: `diagnose vpn tunnel flush <name> [<name>] ...` `[<name>]`

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=ng-vpn-access_0 ver=2 serial=3 203.0.113.2:4500->198.51.100.2:57245
nexthop=203.0.113.3 tun_id=10.100.66.10 tun_id6=::10.0.0.3 status=up dst_mtu=1500 weight=1
bound_if=5 real_if=5 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none/74664 options
[123a8]=npu rgwy-chg rport-chg frag-rfc
                                         run_state=0 role=primary accept_traffic=1
 overlay_id=0
parent=ng-vpn-access index=0
proxyid_num=1 child_num=0 refcnt=6 ilast=2 olast=44301916 ad=/0
stat: rxp=212 txp=0 rxb=16883 txb=0
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=keepalive draft=0 interval=10 remote_port=57245
fec: egress=0 ingress=0
proxyid=ng-vpn-access proto=0 sa=1 ref=2 serial=1 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.100.66.10-10.100.66.10:0
  SA:
       ref=3 options=20682 type=00 soft=0 mtu=1422 expire=42922/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=000000d4 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=43188/43200
  dec: spi=c595e5cb esp=aes key=16 25f56b4270d642a53b3286c776568ad3
       ah=sha1 key=20 ee4b56346a0ea6d307110281a4fbb245a610230c
  enc: spi=7c9076c5 esp=aes key=16 3b57c313c14532d7bea2a5bd4a0f4788
       ah=sha1 key=20 1f8cf4a88dd78a7bf2b0db25910d42b7a6a9b30a
  dec:pkts/bytes=212/16883, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=198.51.100.2 npu_lgwy=203.0.113.2 npu_selid=1 dec_npuid=0 enc_
npuid=0
------------------------------------------------------
name=ng-vpn-access_1 ver=2 serial=4 203.0.113.2:4500->198.51.100.3:49205
nexthop=203.0.113.3 tun_id=10.100.66.11 tun_id6=::10.0.0.4 status=up dst_mtu=0 weight=1
bound_if=5 real_if=0 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none/74664 options
[123a8]=npu rgwy-chg rport-chg frag-rfc
                                         run_state=0 role=primary accept_traffic=1
 overlay_id=0
parent=ng-vpn-access index=1
proxyid_num=1 child_num=0 refcnt=6 ilast=0 olast=44301916 ad=/0
stat: rxp=29 txp=0 rxb=2507 txb=0
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=keepalive draft=0 interval=10 remote_port=49205
fec: egress=0 ingress=0
proxyid=ng-vpn-access proto=0 sa=1 ref=2 serial=1 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.100.66.11-10.100.66.11:0
  SA:
       ref=3 options=20682 type=00 soft=0 mtu=1280 expire=43178/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=0000001d qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=43188/43200
  dec: spi=c595e5cc esp=aes key=16 4a1c4602a540bb31f4a01f8bd5b9fc58
       ah=sha1 key=20 de95405ff86798ef1c9856a2b059ce04d8ceb3ce
  enc: spi=218a9591 esp=aes key=16 29038591b7a6d67ea92d4035609f3178
       ah=sha1 key=20 b11fb40a319f57a948c86d3bb30f9a69f9f0c9ea
  dec:pkts/bytes=29/2507, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=198.51.100.3 npu_lgwy=203.0.113.2 npu_selid=2 dec_npuid=0 enc_
npuid=0
------------------------------------------------------
name=ng-vpn-access ver=2 serial=1 203.0.113.2:0->0.0.0.0:0 nexthop=203.0.113.3 tun_
id=10.0.0.1 tun_id6=::10.0.0.1 status=up dst_mtu=0 weight=1
bound_if=5 real_if=0 lgwy=static/1 tun=intf mode=dialup/2 encap=none/552 options[0228]=npu
frag-rfc
          role=primary accept_traffic=1 overlay_id=0
proxyid_num=0 child_num=2 refcnt=4 ilast=44301916 olast=44301916 ad=/0
stat: rxp=357 txp=0 rxb=28890 txb=0
dpd: mode=on-demand on=0 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
# diagnose vpn tunnel flush ng-vpn-access_0
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=ng-vpn-access_1 ver=2 serial=4 203.0.113.2:4500->198.51.100.3:49205 nexthop= tun_
id=10.100.66.11 tun_id6=::10.0.0.4 status=up dst_mtu=0 weight=1
bound_if=5 real_if=0 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none/74664 options
[123a8]=npu rgwy-chg rport-chg frag-rfc
                                         run_state=0 role=primary accept_traffic=1
 overlay_id=0
parent=ng-vpn-access index=1
proxyid_num=1 child_num=0 refcnt=6 ilast=0 olast=44301940 ad=/0
stat: rxp=74 txp=0 rxb=5784 txb=0
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=keepalive draft=0 interval=10 remote_port=49205
fec: egress=0 ingress=0
proxyid=ng-vpn-access proto=0 sa=1 ref=2 serial=1 add-route
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.100.66.11-10.100.66.11:0
  SA:
       ref=3 options=20682 type=00 soft=0 mtu=1280 expire=43155/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=0000004a qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=43188/43200
  dec: spi=c595e5cc esp=aes key=16 4a1c4602a540bb31f4a01f8bd5b9fc58
       ah=sha1 key=20 de95405ff86798ef1c9856a2b059ce04d8ceb3ce
  enc: spi=218a9591 esp=aes key=16 29038591b7a6d67ea92d4035609f3178
       ah=sha1 key=20 b11fb40a319f57a948c86d3bb30f9a69f9f0c9ea
  dec:pkts/bytes=74/5784, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=198.51.100.3 npu_lgwy=203.0.113.2 npu_selid=2 dec_npuid=0 enc_
npuid=0
------------------------------------------------------
name=ng-vpn-access ver=2 serial=1 203.0.113.2:0->0.0.0.0:0 nexthop= tun_id=10.0.0.1 tun_
id6=::10.0.0.1 status=up dst_mtu=0 weight=1
bound_if=5 real_if=0 lgwy=static/1 tun=intf mode=dialup/2 encap=none/552 options[0228]=npu
frag-rfc
          role=primary accept_traffic=1 overlay_id=0
proxyid_num=0 child_num=1 refcnt=3 ilast=44301940 olast=44301940 ad=/0
stat: rxp=412 txp=0 rxb=32977 txb=0
dpd: mode=on-demand on=0 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
                                       fec: egress=0 ingress=0
```

<!-- page 3784 -->
- See debug messages while the tunnel is being flushed:

- `diagnose debug application ike -1`

- `diagnose debug enable`

```
# diagnose vpn tunnel flush ng-vpn-access_0
ike V=root:0:ng-vpn-access_0: admin flush IPsec SAs
ike V=root:0:ng-vpn-access_0: going to be deleted
ike V=root:0:ng-vpn-access_0: sent tunnel-down message to EMS: (fct-
uid=9A016B5A6E914B42AD4168C066EB04CA, intf=ng-vpn-access_0, addr=10.100.66.10, vdom=root)
ike V=root:0:ng-vpn-access_0: flushing
ike V=root:0:ng-vpn-access_0: deleting IPsec SA with SPI 4c04e46a
ike V=root:0:ng-vpn-access_0:ng-vpn-access: deleted IPsec SA with SPI 4c04e46a, SA count:
0
ike V=root:ng-vpn-access_0: ng-vpn-access:0: del route 10.100.66.10/255.255.255.255 tunnel
10.100.66.10 oif ng-vpn-access(16) metric 15 priority 1
ike V=root:0:ng-vpn-access_0: sending SNMP tunnel DOWN trap for ng-vpn-access
ike V=root:0:ng-vpn-access_0: remote selector down event 10.100.66.10 (devidx=16)
ike V=root:0:ng-vpn-access_0: user 'tsmith' 10.100.66.10 del
ike V=root:0:ng-vpn-access_0:ng-vpn-access: delete
ike V=root:0:ng-vpn-access_0: flushed
ike V=root:0:ng-vpn-access_0:0:1: send informational
ike 0:ng-vpn-access_0:0: enc 00000008010000000706050403020107
ike 0:ng-vpn-access_0:0: out
D2AC0DCA7ACF1905BD68AE1C9065DEF72E20250000000000000000502A00003408EDAD27D533547E17DB2EB3A9
DC7C5DF2151C08B8E99D56D78075056233ABBB6CCC2E1566
104FFF6C0996E5209103C5
ike V=root:0:ng-vpn-access_0:0: sent IKE msg (INFORMATIONAL): 203.0.113.2:4500-
>198.51.100.2:61368, len=80, vrf=0, id=d2ac0dca7acf1905/bd68ae1c9065def7, oif=5
ike V=root:0:ng-vpn-access_0: mode-cfg release 10.100.66.10/255.255.255.255
ike V=root:0:ng-vpn-access_0: delete dynamic
```

<!-- page 3785 -->
- Flush all Phase2 tunnel SAs without specifying a name: `diagnose vpn tunnel flush`

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=ng-vpn-access ver=2 serial=1 203.0.113.2:0->0.0.0.0:0 nexthop= tun_id=10.0.0.1 tun_
id6=::10.0.0.1 status=up dst_mtu=0 weight=1
bound_if=5 real_if=0 lgwy=static/1 tun=intf mode=dialup/2 encap=none/552 options[0228]=npu
frag-rfc
          role=primary accept_traffic=1 overlay_id=0
proxyid_num=0 child_num=0 refcnt=2 ilast=44301952 olast=44301952 ad=/0
stat: rxp=430 txp=0 rxb=34189 txb=0
dpd: mode=on-demand on=0 status=ok idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
```

- View the Phase1 gateway: `diagnose vpn ike gateway list`

```
vd: root/0
name: ng-vpn-access_0
version: 2
interface: port3 5
addr: 203.0.113.2:4500 -> 198.51.100.2:52368
tun_id: 10.100.66.10/::10.0.0.5
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 188s ago
eap-user: tsmith
2FA: no
groups:
  LDAP-Administrator 4
peer-id: 198.51.100.2
peer-id-auth: no
FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA
assigned IPv4 address: 10.100.66.10/255.255.255.255
nat: me peer
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 5130/5130/5130 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 7 e05dcbd4346e9e3f/cf853d169817be83
  direction: responder
  status: established 188-183s ago = 5130ms
  proposal: aes256-sha256
  child: no
  SK_ei: 41dd4ed657a5588d-8cd005291374945a-251931ff73ebba0f-738b3651faaa843a
  SK_er: 65bfcdf70d63f4e2-08c7f995aae55c0f-04c98ee186246de3-18c3ddfa159ba747
  SK_ai: 96bb92713a04f6c5-6371892639daa541-b07a706cc4b180f9-d3fa04772efc16fd
  SK_ar: d465e491b24362e0-454f3670cb8dc264-3bad9d1c7f890d90-e9047b00a5ebd7f1
  PPK: no
  message-id sent/recv: 0/29
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/85946
  DPD sent/recv: 00000000/00000000
  peer-id: 198.51.100.2
vd: root/0
name: ng-vpn-access_1
version: 2
interface: port3 5
addr: 203.0.113.2:4500 -> 198.51.100.3:59702
tun_id: 10.100.66.11/::10.0.0.6
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 138s ago
eap-user: tsmith
2FA: no
groups:
  LDAP-Administrator 4
peer-id: 198.51.100.3
peer-id-auth: no
FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA
assigned IPv4 address: 10.100.66.11/255.255.255.255
nat: me peer
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 5130/5130/5130 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 8 6d9d6fc4a5f65a09/c02126815c1931cd
  direction: responder
  status: established 138-133s ago = 5130ms
  proposal: aes256-sha256
  child: no
  SK_ei: 888bb8b6ca8a387a-61487120a2243997-e6e7b227ae06600a-e77a9b89fe0158e0
  SK_er: 1099088559585d0f-f30e1ffe23a7ac03-3ae7d65a8b8f178f-fc17ad65c018dd99
  SK_ai: 55a06b7336ca937f-25d5cc8583e8688a-18b9cddbbdb60336-9f412fd9c5baafa5
  SK_ar: e30739bcfc070e6a-e7ef36a3857eb0c6-7d6b4d1acc6d960b-9c72889da9fa93bb
  PPK: no
  message-id sent/recv: 0/24
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/85996
  DPD sent/recv: 00000000/00000000
  peer-id: 198.51.100.3
```

<!-- page 3787 -->
- Filter a gateway by its local address, and then flush it:

- `diagnose vpn ike gateway filter loc-addr4 203.0.113.2 203.0.113.8`

- `diagnose vpn ike gateway clear`

<!-- page 3788 -->
