---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "IPsec VPN"
title: "Other VPN topics"
pages: [3723, 3770]
---

# Other VPN topics

<!-- page 3723 -->

The following topics provide instructions on configuring other VPN topics.

- VPN and ASIC offload on page 3723

- Configure DSCP for IPsec tunnels on page 3734

- IPsec IKE load balancing based on FortiSASE account information on page 3736

- Windows 11 native IKEv2 VPN with EAP-TTLS on page 3738

- IPsec SA key retrieval from a KMS server using KMIP on page 3752

- Multiple interface monitoring for IPsec on page 3764

## VPN and ASIC offload

This topic provides a brief introduction to VPN traffic offloading.

### IPsec traffic processed by NPU

**1.** Check the device ASIC information. For example, a FortiGate 900D has an NP6 and a CP8.

```
# get hardware status
Model name: [[QualityAssurance62/FortiGate]]-900D
ASIC version: CP8
ASIC SRAM: 64M
CPU: Intel(R) Xeon(R) CPU E3-1225 v3 @ 3.20GHz
Number of CPUs: 4
RAM: 16065 MB
Compact Flash: 1925 MB /dev/sda
Hard disk: 244198 MB /dev/sdb
USB Flash: not available
Network Card chipset: [[QualityAssurance62/FortiASIC]] NP6 Adapter (rev.)
```

**2.** Check port to NPU mapping.

```
# diagnose npu np6 port-list
Chip
       XAUI Ports
                             Max
                                   Cross-chip
                             Speed offloading
----
np6_0
       0
        1.
              port17
                               1G
                                     Yes
        1.
              port18
                               1G
                                     Yes
        1.
              port19
                               1G
                                     Yes
        1.
              port20
                               1G
                                     Yes
        1.
              port21
                               1G
                                     Yes
        1.
              port22
                               1G
                                     Yes
        1.
              port23
                               1G
                                     Yes
        1.
              port24
                               1G
                                     Yes
        1.
              port27
                               1G
                                     Yes
        1.
              port28
                               1G
                                     Yes
        1.
              port25
                               1G
                                     Yes
        1.
              port26
                               1G
                                     Yes
        1.
              port31
                               1G
                                     Yes
        1.
              port32
                               1G
                                     Yes
        1.
              port29
                               1G
                                     Yes
        1.
              port30
                               1G
                                     Yes
        1.
              portB
                               10G
                                     Yes
        1.
----
np6_1
       0
        1.
              port1
                               1G
                                     Yes
        1.
              port2
                               1G
                                     Yes
        1.
              port3
                               1G
                                     Yes
        1.
              port4
                               1G
                                     Yes
        1.
              port5
                               1G
                                     Yes
        1.
              port6
                               1G
                                     Yes
        1.
              port7
                               1G
                                     Yes
        1.
              port8
                               1G
                                     Yes
        1.
              port11
                               1G
                                     Yes
        1.
              port12
                               1G
                                     Yes
        1.
              port9
                               1G
                                     Yes
        1.
              port10
                               1G
                                     Yes
        1.
              port15
                               1G
                                     Yes
        1.
              port16
                               1G
                                     Yes
        1.
              port13
                               1G
                                     Yes
        1.
              port14
                               1G
                                     Yes
        1.
              portA
                               10G
                                     Yes
        1.
----
```

<!-- page 3724 -->
**3.** Configure the option in IPsec phase1 settings to control NPU encrypt/decrypt IPsec packets (enabled by default).

```
config vpn ipsec phase1/phase1-interface
    edit "vpn_name"
        set npu-offload enable/disable
    next
end
```

**4.** Check NPU offloading. The NPU encrypted/decrypted counter should tick. The `npu_flag 03` flag means that the traffic processed by the NPU is bi-directional.

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
----
name=test ver=2 serial=1 173.1.1.1:0->11.101.1.1:0 tun_id=11.101.1.1
bound_if=42 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/8 options[0008]=npu
proxyid_num=1 child_num=0 refcnt=14 ilast=2 olast=2 ad=/0
stat: rxp=12231 txp=12617 rxb=1316052 txb=674314
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=test proto=0 sa=1 ref=4 serial=7
  src: 0:0.0.0.0/0.0.0.0:0
  dst: 0:0.0.0.0/0.0.0.0:0
  SA:
       ref=6 options=10626 type=00 soft=0 mtu=1438 expire=42921/0B replaywin=2048
       seqno=802 esn=0 replaywin_lastseq=00000680 itn=0
  life: type=01 bytes=0/0 timeout=42930/43200
  dec: spi=e313ac46 esp=aes key=16 0dcb52642eed18b852b5c65a7dc62958
       ah=md5 key=16 c61d9fe60242b9a30e60b1d01da77660
  enc: spi=706ffe03 esp=aes key=16 6ad98c204fa70545dbf3d2e33fb7b529
       ah=md5 key=16 dcc3b866da155ef73c0aba15ec530e2e
  dec:pkts/bytes=1665/16352, enc:pkts/bytes=2051/16826
  npu_flag=03 npu_rgwy=11.101.1.1 npu_lgwy=173.1.1.1 npu_selid=6 dec_npuid=2 enc_npuid=2
FGT_900D # diagnose vpn ipsec st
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
                         : 14976
                                            15357
        des
                         : 0
                                             1.
        3des
                         : 0
                                             1.
        aes
                         : 1664
                                            2047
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
                         : 1664
                                            2047
        sha1
                         : 14976
                                            15357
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
                         : 3
                                             1.
        des
                         : 0
                                             1.
        3des
                         : 0
                                             1.
        aes
                         : 3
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
                         : 3
                                             1.
        sha1
                         : 3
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
                         : 1
                                             1.
        des
                         : 0
                                             1.
        3des
                         : 0
                                             1.
        aes
                         : 1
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
                         : 1
                                             1.
        sha1
                         : 1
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
                         : 29882
                                            29882
        aria
                         : 21688
                                            21688
        seed
                         : 153774
                                            153774
        chacha20poly1305 : 29521
                                            29521
    Integrity (generated/validated)
        null
                         : 59403
                                            59403
        md5
                         : 0
                                             1.
        sha1
                         : 175462
                                            175462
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

<!-- page 3727 -->
**5.** If traffic cannot be offloaded by the NPU, the CP will try to encrypt/decrypt the IPsec packets.

### IPsec traffic processed by CP

**1.** Check the NPU flag and CP counter.

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
----
name=test ver=2 serial=1 173.1.1.1:0->11.101.1.1:0 tun_id=11.101.1.1
bound_if=42 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/0
proxyid_num=1 child_num=0 refcnt=13 ilast=0 olast=0 ad=/0
stat: rxp=8418 txp=8418 rxb=1251248 txb=685896
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=test proto=0 sa=1 ref=3 serial=7
  src: 0:0.0.0.0/0.0.0.0:0
  dst: 0:0.0.0.0/0.0.0.0:0
  SA:
       ref=3 options=10226 type=00 soft=0 mtu=1438 expire=42037/0B replaywin=2048
       seqno=20e3 esn=0 replaywin_lastseq=000020e3 itn=0
  life: type=01 bytes=0/0 timeout=42928/43200
  dec: spi=e313ac48 esp=aes key=16 393770842f926266530db6e43e21c4f8
       ah=md5 key=16 b2e4e025e8910e95c1745e7855479cca
  enc: spi=706ffe05 esp=aes key=16 7ef749610335f9f50e252023926de29e
       ah=md5 key=16 0b81e4d835919ab2b8ba8edbd01aec9d
  dec:pkts/bytes=8418/685896, enc:pkts/bytes=8418/1251248
  npu_flag=00 npu_rgwy=11.101.1.1 npu_lgwy=173.1.1.1 npu_selid=6 dec_npuid=0 enc_npuid=0
FGT-D # diagnose vpn ipsec status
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
                         : 14976
                                            15357
        des
                         : 0
                                             1.
        3des
                         : 0
                                             1.
        aes
                         : 1664
                                            2047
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
                         : 1664
                                            2047
        sha1
                         : 14976
                                            15357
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
                         : 3
                                             1.
        des
                         : 0
                                             1.
        3des
                         : 0
                                             1.
        aes
                         : 3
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
                         : 3
                                             1.
        sha1
                         : 3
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
                         : 1
                                             1.
        des
                         : 0
                                             1.
        3des
                         : 0
                                             1.
        aes
                         : 8499
                                            8499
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
                         : 8499
                                            8499
        sha1
                         : 1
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
                         : 29882
                                            29882
        aria
                         : 21688
                                            21688
        seed
                         : 153774
                                            153774
        chacha20poly1305 : 29521
                                            29521
    Integrity (generated/validated)
        null
                         : 59403
                                            59403
        md5
                         : 0
                                             1.
        sha1
                         : 175462
                                            175462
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

<!-- page 3729 -->
**2.** Two options are used to control if the CP processes packets. If disabled, packets are processed by the CPU.

```
config system global
    set ipsec-asic-offload disable
    set ipsec-hmac-offload disable
end
```

### IPsec traffic processed by CPU

IPsec traffic might be processed by the CPU for the following reasons:

- Some entry-level models do not have NPUs.

- NPU offloading and CP IPsec traffic processing manually disabled.

- Some types of proposals - SEED, ARIA, chacha20poly1305 - are not supported by the NPU or CP.

- NPU flag set to 00 and software encrypt/decrypt counter ticked.

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
----
name=test ver=2 serial=1 173.1.1.1:0->11.101.1.1:0 tun_id=11.101.1.1
bound_if=42 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/0
proxyid_num=1 child_num=0 refcnt=14 ilast=0 olast=0 ad=/0
stat: rxp=12162 txp=12162 rxb=1691412 txb=1008216
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=test proto=0 sa=1 ref=4 serial=8
  src: 0:0.0.0.0/0.0.0.0:0
  dst: 0:0.0.0.0/0.0.0.0:0
  SA:
       ref=3 options=10602 type=00 soft=0 mtu=1453 expire=42903/0B replaywin=2048
       seqno=2d70 esn=0 replaywin_lastseq=00002d70 itn=0
  life: type=01 bytes=0/0 timeout=42931/43200
  dec: spi=e313ac4d esp=chacha20poly1305 key=36
812d1178784c1130d1586606e44e1b9ab157e31a09edbed583be1e9cc82e8c9f2655a2cf
       ah=null key=0
  enc: spi=706ffe0a esp=chacha20poly1305 key=36
f2727e001e2243549b140f1614ae3df82243adb070e60c33911f461b389b05a7a642e11a
       ah=null key=0
  dec:pkts/bytes=11631/976356, enc:pkts/bytes=11631/1627692
  npu_flag=00 npu_rgwy=11.101.1.1 npu_lgwy=173.1.1.1 npu_selid=7 dec_npuid=0 enc_npuid=0
FGT_900D # diagnose vpn ipsec status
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
                         : 14976
                                            15357
        des
                         : 0
                                             1.
        3des
                         : 0
                                             1.
        aes
                         : 1664
                                            2047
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
                         : 1664
                                            2047
        sha1
                         : 14976
                                            15357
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
                         : 3
                                             1.
        des
                         : 0
                                             1.
        3des
                         : 0
                                             1.
        aes
                         : 3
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
                         : 3
                                             1.
        sha1
                         : 3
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
                         : 1
                                             1.
        des
                         : 0
                                             1.
        3des
                         : 0
                                             1.
        aes
                         : 8865
                                            8865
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
                         : 8865
                                            8865
        sha1
                         : 1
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
                         : 531
                                            531
        aes-gcm
                         : 29882
                                            29882
        aria
                         : 21688
                                            21688
        seed
                         : 153774
                                            153774
        chacha20poly1305 : 41156
                                            41156
    Integrity (generated/validated)
        null
                         : 71038
                                            71038
        md5
                         : 531
                                            531
        sha1
                         : 175462
                                            175462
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

<!-- page 3732 -->
### Disable automatic ASIC offloading

When `auto-asic-offload` is set to `disable` in the firewall policy, traffic is not offloaded and the NPU hosting counter is ticked.

```
# diagnose vpn ipsec status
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
                         : 14976
                                            15357
        des
                         : 0
                                             1.
        3des
                         : 0
                                             1.
        aes
                         : 110080
                                            2175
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
                         : 110080
                                            2175
        sha1
                         : 14976
                                            15357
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
                         : 3
                                             1.
        des
                         : 0
                                             1.
        3des
                         : 0
                                             1.
        aes
                         : 111090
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
                         : 111090
                                             1.
        sha1
                         : 3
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
                         : 1
                                             1.
        des
                         : 0
                                             1.
        3des
                         : 0
                                             1.
        aes
                         : 8865
                                            8865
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
                         : 8865
                                            8865
        sha1
                         : 1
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
                         : 539
                                            539
        aes-gcm
                         : 29882
                                            29882
        aria
                         : 21688
                                            21688
        seed
                         : 153774
                                            153774
        chacha20poly1305 : 41259
                                            41259
    Integrity (generated/validated)
        null
                         : 71141
                                            71141
        md5
                         : 539
                                            539
        sha1
                         : 175462
                                            175462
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

<!-- page 3734 -->
## Configure DSCP for IPsec tunnels

Configuring the differentiated services (DiffServ) code in phase2 of an IPsec tunnel allows the tag to be applied to the outer IP header of the Encapsulating Security Payload (ESP) packet. This allows more control over the DSCP value of the ESP packet that can be used by the ISP for QoS controls.

This may be helpful when there is already a DSCP tag within the inner IP header of encapsulated payload. When the inner IP header has a DSCP tag:

- If `diffserv` is disabled in the IPsec phase2 configuration, then the ESP packets' DSCP value is copied from the DSCP value of the inner IP header.

- If `diffserv` is enabled in the IPsec phase2 configuration, then ESP packets' DSCP value is set to the configured value.

Offloading traffic to the NPU must be disabled for the tunnel in order for the configured DSCP value to be applied to the outer IP header of the ESP packet. If NPU offloading is enabled, and diffserv is enabled on the IPsec phase2 settings, then the DSCP value is copied from the inner IP header to the outer IP header.

In this example, NPU offloading is disabled, diffserv is enabled, and the diffserv code is set to 000111 on FGT-A. ESP packets egressing from FGT-A will have the DSCP tag which can be used by the ISP for QoS purpose. Only one side of the tunnel needs to have diffserv enabled.

**To configure IPsec on FGT-A:**

**1.** Configure the phase1-interface:

```
config vpn ipsec phase1-interface
    edit "s2s"
        set interface "wan1"
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set npu-offload disable
        set dhgrp 14 5
        set wizard-type static-fortigate
        set remote-gw 173.1.1.1
        set psksecret ***********
    next
end
```

**2.** Configure the phase2-interface:

<!-- page 3735 -->

```
config vpn ipsec phase2-interface
    edit "s2s"
        set phase1name "s2s"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set dhgrp 14 5
        set diffserv enable
        set diffservcode 000111
        set src-addr-type name
        set dst-addr-type name
        set src-name "s2s_local"
        set dst-name "s2s_remote"
    next
end
```

**3.** Check the state of the IPsec tunnel:

```
FGT-A # diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=s2s ver=1 serial=1 11.101.1.1:0->173.1.1.1:0 tun_id=173.1.1.1 dst_mtu=1500
bound_if=17 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/512 options[0200]=frag-rfc
                                                                                       run_
state=0 accept_traffic=1 overlay_id=0
proxyid_num=1 child_num=0 refcnt=11 ilast=12 olast=2978 ad=/0
stat: rxp=4 txp=4 rxb=608 txb=336
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=s2s proto=0 sa=1 ref=2 serial=2 dscp
  src: 0:10.1.100.0/255.255.255.0:0
  dst: 0:174.16.101.0/255.255.255.0:0
  SA:
       ref=3 options=110226 type=00 soft=0 mtu=1438 expire=39916/0B replaywin=2048
       seqno=5 esn=0 replaywin_lastseq=00000005 itn=0 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42899/43200
  dec: spi=a41f202e esp=aes key=16 8a02875b80b884d961af227fe8b5cdee
       ah=sha1 key=20 fc9760b79e79dbbeef630ec0c5dca74777976208
  enc: spi=431bce1e esp=aes key=16 851117af24212da89e466d8bea9632bb
       ah=sha1 key=20 0807cc0af2dc4ea049a6b1a4af410ccc71e2156d
  dec:pkts/bytes=4/336, enc:pkts/bytes=4/608
  npu_flag=00 npu_rgwy=173.1.1.1 npu_lgwy=11.101.1.1 npu_selid=1 dec_npuid=0 enc_npuid=0
run_tally=1
```

**4.** Use a packet analyzer, or sniffer, to check the ESP packets:

<!-- page 3736 -->

## IPsec IKE load balancing based on FortiSASE account information

The FortiGate device ID is carried by the IKEv2 message NOTIFY payload when it is configured.

```
config vpn ipsec phase1-interface
    edit <name>
        set dev-id-notification enable
        set dev-id <string>
    next
end
```

This device ID configuration is required when the FortiGate is configured as a secure edge LAN extension for FortiSASE. It allows FortiSASE to distribute IKE/IPsec traffic according to the FortiGate device ID to achieve load balancing.

### Example

In this example, a FortiGate SD-WAN is configured, which acts as a secure edge. FortiSASE ensures secure internet access for users in the local network behind the FortiGate and allows other FortiSASE remote users with secure private access to private resources behind the FortiGate.

<!-- page 3737 -->

**To configure FortiGate A (FGT-A):**

**1.** Configure the IPsec phase 1 settings:

```
config vpn ipsec phase1-interface
    edit "ul-port1"
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set localid "peerid-UNshTWcLQ22UNWqk0UwYtCQNtVhujrxAdyMG0qRsGVkx9mM8ksdaRZOF"
        set dpd on-idle
        set comments "[FGCONN] Do NOT edit. Automatically generated by extension controller."
        set dev-id-notification enable
        set dev-id "FGT_A"
        set remote-gw 172.16.200.2
        set psksecret ********
    next
end
```

**2.** Verify that the IPsec tunnel is established:

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 3
------------------------------------------------------
name=ul-port1 ver=2 serial=3 172.16.200.1:0->172.16.200.2:0 tun_id=172.16.200.2 tun_
id6=::172.16.200.2 dst_mtu=1500 dpd-link=on weight=1
bound_if=19 lgwy=static/1 tun=intf mode=auto/1 encap=none/552 options[0228]=npu frag-rfc
                                                                                         run_
state=0 role=primary accept_traffic=1 overlay_id=0
proxyid_num=1 child_num=0 refcnt=4 ilast=0 olast=0 ad=/0
stat: rxp=2689 txp=7115 rxb=278520 txb=617095
dpd: mode=on-idle on=1 idle=20000ms retry=3 count=0 seqno=1
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=ul-port1 proto=0 sa=1 ref=3 serial=1
  src: 0:10.252.0.2-10.252.0.2:0
  dst: 0:10.252.0.1-10.252.0.1:0
  SA:
       ref=6 options=10226 type=00 soft=0 mtu=1438 expire=41281/0B replaywin=2048
       seqno=1bca esn=0 replaywin_lastseq=00000a80 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42897/43200
  dec: spi=acf1f0fc esp=aes key=16 97d75ba10fbc904f14ce4a4caf8b4148
       ah=sha1 key=20 4ab706602068f9590314c4b16f53130a8011f410
  enc: spi=ca8de50b esp=aes key=16 8185ec9d2ecbb1d157663a6c199fc998
       ah=sha1 key=20 9430df55054152ab88e7372a322aad8f87688614
  dec:pkts/bytes=2690/278560, enc:pkts/bytes=14227/1632503
  npu_flag=03 npu_rgwy=172.16.200.2 npu_lgwy=172.16.200.1 npu_selid=2 dec_npuid=2 enc_npuid=2
run_tally=0
```

<!-- page 3738 -->
**3.** Perform a packet capture of IPsec traffic (Wireshark is used in this example) and locate the initiator request IKE packet's NOTIFY message (type 61699).

## Windows 11 native IKEv2 VPN with EAP-TTLS

This topic provides examples configurations for a Windows 11 native IKEv2 VPN using EAP-TTLS authentication against a FortiGate with local users. It allows Windows 11 clients to connect to a FortiGate VPN using the native client with EAP-TTLS. Authentication is performed against local users on the FortiGate.

<!-- page 3739 -->

The same results could be achieved using Active Directory users, but that requires a RADIUS server, such as a FortiAuthenticator.

### Prerequisites

- FortiOS 8.0.0 and later, 7.6.0 and later, or 7.4.9 and later.

- FortiToken: If using 2FA, users must concatenate their password and OTP, for example *password123456*.

- The VPN Gateway certificate must be trusted by the Windows 11 client.

### Windows 11 client configuration

**To create the VPN connection:**

**1.** Go to *Settings > Network & internet > VPN* and click *Add VPN*. **2.** Configure the following:

| **Option** | **Value** |
|---|---|
| VPN provider | Windows (built-in) |
| Connection name | vpn.demoforti.cloud |
| Server name or address | vpn.demoforti.cloud |
| VPN type | IKEv2 |
| Type of sign-in info | Microsoft: EAP-TTLS |

<!-- page 3740 -->

**3.** Click *Save*.

**To configure EAP-TTLS properties:**

**1.** Go to *Control Panel > Network and Internet > Network and Sharing Center* and click *Change adapter* *settings*. **2.** Right-click your new VPN connection and select *Properties*.

<!-- page 3741 -->

**3.** Go to the *Security* tab. **4.** Set *Data encryption* to *Maximum strength encryption (disconnect if server declines)*. **5.** Set *Authentication* to *Use Extensible Authentication Protocol (EAP)* and select *Microsoft: EAP-TTLS* *(encryption enabled)* in the drop-down. **6.** Click *Properties* and configure the *TTLS Properties*: **a.** Set *Connect to these servers* to the server name, such as *auth-cert.fortinet.com* or your custom CN. **b.** Under *Trusted Root Certification Authorities*, select the CA that signed the FortiGate certificate (such as *DigiCert Global Root G2*). **c.** Under *Client authentication*, enable *Select an EAP method for authentication* and select *Microsoft:* *Secured password (EAP-MSCHAP v2)* in the drop-down. **d.** Click *OK*. **7.** Click *OK*.

Windows default groups and algorithms are outdated. Changing them is only possible using the command line. Here is the command to change them to recommended values:

```
Set-VpnConnectionIPsecConfiguration -ConnectionName vpn.demoforti.cloud
                                                                        -
AuthenticationTransformConstants GCMAES256 -CipherTransformConstants GCMAES256 -DHGroup
ECP384 -EncryptionMethod GCMAES256 -IntegrityCheckMethod SHA384 -PfsGroup PFS2048 -Force
```

<!-- page 3742 -->
### FortiGate configuration

**To configure the EAP certificate:**

By default, FortiGate uses the *Fortinet_Wifi* certificate (CN: *auth-cert.fortinet.com*). To use a custom certificate for EAP authentication:

```
config system global
    set wifi-certificate "Fortinet_Wifi"
end
```

### IPsec VPN using Windows default values

**To configure IPsec VPN settings using the Windows default values in the GUI:**

**1.** Go to *VPN > VPN Tunnels* and click *Create new > Custom IPsec tunnel*. **2.** Enter a name for the VPN tunnel, such as *WindowsIKEv2*. **3.** Configure the *Network* settings:

| **Option** | **Value** |
|---|---|
| Remote Gateway | Dialup user |
| Interface | Select the incoming WAN interface, such as *port2*. |
| Mode config | IPv4 |
| Assign client IP | Range |
| IPv4 client IP range | 192.168.127.1-192.168.127.10 |
| IPv4 subnet mask | 255.255.255.0 |
| DNS | Specify |
| IPv4 DNS | 0.0.0.0 Specify an address if you need to change it on the VPN client. |
| IPv4 split tunnel | LOCAL_SUBNET |
| Dead peer detection | On Idle |

<!-- page 3743 -->

**4.** Configure the *Authentication* settings:

<!-- page 3744 -->

| **Option** | **Value** |
|---|---|
| Method | Signature |
| Certificate name | Select your server certificate, such as *vpn.demoforti.cloud* |
| IKE | Version 2 |
| EAP | EAP identity request |
| User group | Inherited from policy |

**5.** Configure the *Phase 1 proposal* settings:

| **Option** | **Value** |
|---|---|
| Encryption - authentication | AES256 - SHA256 |
| Diffie-Hellman groups | 2 |
| Key lifetime | 86400 |

<!-- page 3745 -->

<!-- page 3746 -->

**6.** In the *Phase 2 selectors* table, click *Create new* and configure the *Phase 2 Selector* settings then click *OK*:

| **Option** | **Value** |
|---|---|
| Name | WindowsIKEv2 |
| Local Address | Subnet Address 0.0.0.0 0.0.0.0 |
| Remote Address | Subnet Address 0.0.0.0 0.0.0.0 |
| Encryption - authentication | AES256 - SHA256 (match the Phase 1 proposal) |
| Replay detection | Enable |
| Perfect forward secrecy (PFS) | Disable |
| Key lifetime | 43200 |

<!-- page 3747 -->

**7.** Click *OK*.

<!-- page 3748 -->

**To configure IPsec VPN settings using the Windows default values in the CLI:**

**1.** Configure the Phase 1 interface:

```
config vpn ipsec phase1-interface
    edit "Tunnel-Laptop"
        set type dynamic
        set interface "port2"
        set ike-version 2
        set authmethod signature
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal aes256-sha256
        set dpd on-idle
        set dhgrp 2
        set eap enable
        set eap-identity send-request
        set nattraversal forced
        set certificate "vpn.demoforti.cloud"
        set ipv4-start-ip 192.168.67.1
        set ipv4-end-ip 192.168.67.10
        set ipv4-netmask 255.255.255.0
        set ipv4-split-include "LOCAL_SUBNET"
        set save-password enable
        set client-auto-negotiate enable
        set client-keep-alive enable
    next
end
```

**2.** Configure the Phase 2 interface:

```
config vpn ipsec phase2-interface
    edit "Tunnel-Laptop"
        set phase1name "Tunnel-Laptop"
        set proposal aes256-sha256 aes256-sha1
        set pfs disable
    next
end
```

### IPsec VPN using recommended values

**To configure IPsec VPN settings using the recommended values in the GUI:**

**1.** Go to *VPN > VPN Tunnels* and click *Create new > Custom IPsec tunnel*. **2.** Enter a name for the VPN tunnel, such as *WindowsIKEv2*. **3.** Configure the *Network* settings:

| **Option** | **Value** |
|---|---|
| Remote Gateway | Dialup user |
| **Option** | **Value** |
| Interface | Select the incoming WAN interface, such as *port2*. |
| Mode config | IPv4 |
| Assign client IP | Range |
| IPv4 client IP range | 192.168.127.1-192.168.127.10 |
| IPv4 subnet mask | 255.255.255.0 |
| DNS | Specify |
| IPv4 DNS | 0.0.0.0 Specify an address if you need to change it on the VPN client. |
| IPv4 split tunnel | LOCAL_SUBNET |
| Dead peer detection | On Idle |

<!-- page 3749 -->

**4.** Configure the *Authentication* settings:

| **Option** | **Value** |
|---|---|
| Method | Signature |
| Certificate name | Select your server certificate, such as *vpn.demoforti.cloud* |
| IKE | Version 2 |
| EAP | EAP identity request |
| User group | Inherited from policy |

**5.** Configure the *Phase 1 proposal* settings:

| **Option** | **Value** |
|---|---|
| Encryption - authentication | AES256GCM - PRFSHA384 |
| Diffie-Hellman groups | 20 |
| Key lifetime | 86400 |

<!-- page 3750 -->

**6.** In the *Phase 2 selectors* table, click *Create new* and configure the *Phase 2 Selector* settings then click *OK*:

| **Option** | **Value** |
|---|---|
| Name | WindowsIKEv2 |
| Local Address | Subnet Address 0.0.0.0 0.0.0.0 |
| Remote Address | Subnet Address 0.0.0.0 0.0.0.0 |
| Encryption - authentication | AES256GCM (match the Phase 1 proposal) |
| Replay detection | Enable |
| Perfect forward secrecy (PFS) | Disable |
| Diffie-Hellman groups | 20 |

<!-- page 3751 -->

**7.** Click *OK*.

**To configure IPsec VPN settings with the Windows default values in the CLI:**

**1.** Configure the Phase 1 interface:

```
config vpn ipsec phase1-interface
    edit "Tunnel-Laptop"
        set type dynamic
        set interface "port2"
        set ike-version 2
        set authmethod signature
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal aes256gcm-prfsha384
        set dpd on-idle
        set dhgrp 20
        set eap enable
        set eap-identity send-request
        set nattraversal forced
        set certificate "vpn.demoforti.cloud"
        set ipv4-start-ip 192.168.67.1
        set ipv4-end-ip 192.168.67.10
        set ipv4-netmask 255.255.255.0
        set ipv4-split-include "LOCAL_SUBNET"
        set save-password enable
        set client-auto-negotiate enable
        set client-keep-alive enable
    next
end
```

<!-- page 3752 -->
**2.** Configure the Phase 2 interface:

```
config vpn ipsec phase2-interface
    edit "Tunnel-Laptop"
        set proposal aes256gcm
        set pfs enable
        set dhgrp 20
    next
end
```

### Firewall policy

Make sure that the local user group is referenced in the firewall policy.

**1.** Create a Local User and add them to a Local User Group. See Users on page 3925 and User groups on page 3927 for more information. **2.** Create a policy from the VPN interface to the Internal interface, specifying the User Group as the source. See Firewall policy on page 2109 for more information.

### Connecting

When prompted for credentials, enter your FortiGate local user username and password.

If FortiToken is enabled, enter passwordOTP in the password field.

## IPsec SA key retrieval from a KMS server using KMIP

In environments that require centralized management of cryptographic keys where no key derivations or algorithmic operations are allowed on edge devices (such as the FortiGate), they will deploy a Key Management Services (KMS) server cluster to generate and manage all cryptographic keys. Then, the Key Management Interoperability Protocol (KMIP) is used on the edge devices to locate the KMS server, create keys if they do not exist, and retrieve keys to be used for securing these edge devices.

FortiGates have a KMIP client that sends KMIP requests to locate the Key Management Services (KMS) server, creates keys if they do not exist on the KMS server, and retrieves keys from the KMS server to use as IPsec security association (SA) keys for IKEv2 only.

<!-- page 3753 -->

This feature allows the FortiGate to offload the task of generating IPsec SA keys to a KMS server, regardless of specific IPsec VPN topologies with a FortiGate, when the administrator has the requirement to centralize cryptographic keys management in a KMS server.

The FortiGate's integrated KMIP client also supports the following:

- If the KMS server is unavailable, then the FortiGate continues to use the previous keys to avoid a network blackout.

- ADVPN configurations for the hub and spoke, so that shortcuts between two spokes will use their own encryption keys retrieved from the KMS server.

- Multiple tunnels between the same tunnel endpoints using multiple VRFs.

**To configure the KMIP server:**

```
config vpn kmip-server
    edit <KMS_server_ID>
        config server-list
            edit <ID>
                set server <server_IP>
                set cert <string>
            next
        end
        set username <username_defined_on_KMS_server>
        set password <password>
    next
end
```

**To apply the KMS server in the phase 1 interface settings:**

```
config vpn ipsec phase1-interface
    edit <name>
        set kms <KMS_server_ID>
    next
end
```

IPsec tunnels will not be established if a FortiGate VPN peer does not support KMS, or has not configured `kms <KMS_server_ID>` in `config vpn ipsec phase1-interface`.

The following diagnostic commands have been added:

- `get vpn ike kms-keys`

- `diagnose debug application kmipd -1`

- `execute kmip {create | destroy | get | locate | rekey} <parameter>`

### Example

In this example, there is a topology with an ADVPN hub FortiGate and two spoke FortiGates. There is a cluster or three KMS server VMs (172.16.200.221, 172.16.200.222, and 172.16.200.223) that operates in round-robin

<!-- page 3754 -->

mode. The `testuser1_Cert` certificate is issued by the KMS server, and the `testuser1` user is defined on the KMS server. Authentication to the KMS server by the KMIP client requires both a certificate and a password.

The Hub FortiGate acting as the responder will try to locate keys on the KMS server first. If they do not exist, the FortiGate requests to create new keys on KMS server. The responder sends the keys’ names to the Spoke1 and Spoke2 FortiGates acting as the initiators using IKE messages, and these initiators locate and retrieve keys from KMS server using the keys’ names. The `keylifeseconds` parameter in phase 2 defines how often the FortiGate will try to synchronize local keys to those on the KMS server.

The keys are retrieved from the KMS server and used as IPsec SA keys in IPsec tunnels. The key format used is: [IDi/r]-[IDr/i]-[phase2name]-ENC/AUTH-[keyalg]-[keylen].

First, this example focuses on the Hub FortiGate and the IPsec VPN connection between the Spoke1 and Hub FortiGate. Second, this example focuses on the spoke-to-spoke tunnel, also known as a shortcut tunnel or shortcut, which is established when traffic flows between the Spoke1 and Spoke2 FortiGates.

**To configure IPsec SA key retrieval from a KMS server on the Hub FortiGate:**

**1.** Configure the KMIP server:

```
  config vpn kmip-server
     edit "KMS_server"
         config server-list
             edit 1
                 set server "172.16.200.221"
                 set cert "testuser1_Cert"
             next
             edit 2
                 set server "172.16.200.222"
                 set cert "testuser1_Cert"
             next
             edit 3
                 set server "172.16.200.223"
                 set cert "testuser1_Cert"
             next
         end
         set username "testuser1"
         set password **********
    next
end
```

<!-- page 3755 -->
**2.** Configure the IPsec VPN phase 1 settings:

```
config vpn ipsec phase1-interface
    edit "hub"
        set type dynamic
        set interface "port2"
        set ike-version 2
        set authmethod signature
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set dpd on-idle
        set auto-discovery-sender enable
        set kms "KMS_server"
        set certificate "Fortinet_Factory_Backup"
        set dpd-retryinterval 60
    next
end
```

This feature is only supported in IKEv2. The `localid` is required in the phase 1 settings when using the PSK authentication method.

**3.** Configure the IPsec VPN phase 2 settings:

```
config vpn ipsec phase2-interface
    edit "hub"
        set phase1name "hub"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set keylifeseconds 7200
    next
end
```

**To verify the IPsec configuration and tunnel between the Hub and Spoke1 FortiGates:**

**1.** Verify the tunnel state on the Hub:

```
Hub # diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=hub ver=2 serial=1 172.16.200.4:0->0.0.0.0:0 tun_id=10.0.0.1 tun_id6=::10.0.0.1 dst_mtu=0
dpd-link=on weight=1
bound_if=10 lgwy=static/1 tun=intf mode=dialup/2 encap=none/552 options[0228]=npu frag-rfc
role=primary accept_traffic=1 overlay_id=0
proxyid_num=0 child_num=2 refcnt=4 ilast=42965007 olast=42965007 ad=/0
stat: rxp=980 txp=1980 rxb=125003 txb=123108
dpd: mode=on-idle on=0 idle=60000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
run_tally=0
------------------------------------------------------
name=hub_0 ver=2 serial=10 172.16.200.4:0->172.16.200.1:0 tun_id=10.10.10.2 tun_
id6=::10.0.0.16 dst_mtu=1500 dpd-link=on weight=1
bound_if=10 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none/74408 options[122a8]=npu rgwy-
chg frag-rfc
              run_state=0 role=primary accept_traffic=1 overlay_id=0
parent=hub index=0
proxyid_num=1 child_num=0 refcnt=5 ilast=6 olast=6 ad=s/1
stat: rxp=21 txp=39 rxb=2644 txb=2389
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=1
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=hub proto=0 sa=1 ref=3 serial=1 ads
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=6 options=826 type=00 soft=0 mtu=1438 expire=6673/0B replaywin=2048
       seqno=15 esn=0 replaywin_lastseq=00000002 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=7191/7200
  dec: spi=628d1814 esp=aes key=16 5dad0d8d3568eab7c3f259349dc64039
       ah=sha1 key=20 e660f491b80b2cfdcdb0d737942bea2e853dac8d
  enc: spi=471dfe2e esp=aes key=16 1de4b8e8accaa792e0934fbd9f933a6a
       ah=sha1 key=20 1fa244d3971b4d4df59b8d7b3655a1b77f8e65af
  dec:pkts/bytes=22/2696, enc:pkts/bytes=59/4949
  npu_flag=03 npu_rgwy=172.16.200.1 npu_lgwy=172.16.200.4 npu_selid=e dec_npuid=1 enc_npuid=0
------------------------------------------------------
name=hub_1 ver=2 serial=f 172.16.200.4:0->172.16.200.3:0 tun_id=10.10.10.3 tun_id6=::10.0.0.15
dst_mtu=1500 dpd-link=on weight=1
bound_if=10 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none/74408 options[122a8]=npu rgwy-
chg frag-rfc
              run_state=0 role=primary accept_traffic=1 overlay_id=0
parent=hub index=1
proxyid_num=1 child_num=0 refcnt=5 ilast=2 olast=2 ad=s/1
stat: rxp=21 txp=43 rxb=2615 txb=2718
dpd: mode=on-idle on=1 idle=60000ms retry=3 count=0 seqno=1
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=hub proto=0 sa=1 ref=3 serial=1 ads
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=6 options=826 type=00 soft=0 mtu=1438 expire=6665/0B replaywin=2048
       seqno=17 esn=0 replaywin_lastseq=00000002 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=7187/7200
  dec: spi=628d1813 esp=aes key=16 5fcca9194ced21b0a586a8fd7a27cbf7
       ah=sha1 key=20 6d6d9dc77d5af89f062927c4d4695d404df1ffe3
  enc: spi=8d568113 esp=aes key=16 2006f323b760238048fcd6f7783b0a04
       ah=sha1 key=20 bd6db68ee035088f35174b2b5c58a51fbbe3f5b5
  dec:pkts/bytes=22/2686, enc:pkts/bytes=65/5566
  npu_flag=03 npu_rgwy=172.16.200.3 npu_lgwy=172.16.200.4 npu_selid=d dec_npuid=1 enc_npuid=0
```

<!-- page 3757 -->
**2.** Verify the KMS keys for the VPN tunnel between the Hub and Spoke1:

```
Hub # get vpn ike
                   kms-keys
vd: root/0
name: hub_1
addr: 172.16.200.4:500 -> 172.16.200.3:500
  phase2
  name: hub
  server: "KMS_server"
  spi: 628d1813
    enc
      keyname: "Spoke2-hub-hub-ENC-AES-16"
      key: 5fcca9194ced21b0a586a8fd7a27cbf7
    auth
      keyname: "Spoke2-hub-hub-AUTH-SHA1-20"
      key: 6d6d9dc77d5af89f062927c4d4695d404df1ffe3
  spi: 8d568113
    enc
      keyname: "hub-Spoke2-hub-ENC-AES-16"
      key: 2006f323b760238048fcd6f7783b0a04
    auth
      keyname: "hub-Spoke2-hub-AUTH-SHA1-20"
      key: bd6db68ee035088f35174b2b5c58a51fbbe3f5b5
vd: root/0
name: hub_0
addr: 172.16.200.4:500 -> 172.16.200.1:500
  phase2
  name: hub
  server: "KMS_server"
  spi: 628d1814
    enc
      keyname: "Spoke1-hub-hub-ENC-AES-16"
      key: 5dad0d8d3568eab7c3f259349dc64039
    auth
      keyname: "Spoke1-hub-hub-AUTH-SHA1-20"
      key: e660f491b80b2cfdcdb0d737942bea2e853dac8d
  spi: 471dfe2e
    enc
      keyname: "hub-Spoke1-hub-ENC-AES-16"
      key: 1de4b8e8accaa792e0934fbd9f933a6a
    auth
      keyname: "hub-Spoke1-hub-AUTH-SHA1-20"
      key: 1fa244d3971b4d4df59b8d7b3655a1b77f8e65af
```

**3.** Verify the IKE and KMIP debug messages on both FortiGates:

<!-- page 3758 -->

```
# diagnose debug application ike -1
# diagnose debug application kmipd -1
```

**a.** For the responder FortiGate, Hub:

```
ike 0: comes 172.16.200.1:500->172.16.200.4:500,ifindex=10,vrf=0....
ike 0: IKEv2 exchange=AUTH id=6e99ee7fd238b462/82e575f08b93f44c:00000001 len=708
ike 0:hub:537: encrypted fragment 3 of 3 queued
ike 0:hub:537: reassembled fragmented message
ike 0:hub:537: responder received AUTH msg
ike 0:hub:537: processing notify type INITIAL_CONTACT
ike 0:hub:537: processing notify type INTERFACE_ADDR4
ike 0:hub:537: INTERFACE-ADDR4 10.10.10.2
ike 0:hub:537: processing notify type MESSAGE_ID_SYNC_SUPPORTED
ike 0:hub:537: processing notify type KMS_SUPPORT
...
ike 0:hub:hub: sending kmip locate request: id=4321 keyname=Spoke1-hub-hub-ENC-AES-16
ike 0:hub:hub: sending kmip locate request: id=4322 keyname=hub-Spoke1-hub-ENC-AES-16
ike 0:hub:hub: sending kmip locate request: id=4323 keyname=Spoke1-hub-hub-AUTH-SHA1-20
ike 0:hub:hub: sending kmip locate request: id=4324 keyname=hub-Spoke1-hub-AUTH-SHA1-20
...
ike 0:hub:hub: sending kmip create request: id=4328 keyname=hub-Spoke1-hub-AUTH-SHA1-20
keyalg=7 keylen=160
kmip_tsk_resp_finalizer()-365: server-KMS_server, vfid-0, cur_total-4, batch_count-4
kmip_free_tsk()-144: Freeing tsk pid=6487, job_id=4321, seq=4321
kmip_free_tsk()-144: Freeing tsk pid=6487, job_id=4322, seq=4322
kmip_free_tsk()-144: Freeing tsk pid=6487, job_id=4323, seq=4323
kmip_free_tsk()-144: Freeing tsk pid=6487, job_id=4324, seq=4324
...
kmipd_op_create_req_check()-35: New tsk for 'KMS_server', op-create, vfid-0, pid-6487,
job_id-4325, name-'Spoke1-hub-hub-ENC-AES-16'
kmip_new_tsk()-131: New tsk pid=6487, job_id=4325, seq=4325
...
kmipd_op_create_req_check()-35: New tsk for 'KMS_server', op-create, vfid-0, pid-6487,
job_id-4326, name-'hub-Spoke1-hub-ENC-AES-16'
kmip_new_tsk()-131: New tsk pid=6487, job_id=4326, seq=4326
...
kmipd_op_create_req_check()-35: New tsk for 'KMS_server', op-create, vfid-0, pid-6487,
job_id-4327, name-'Spoke1-hub-hub-AUTH-SHA1-20'
kmip_new_tsk()-131: New tsk pid=6487, job_id=4327, seq=4327
...
kmipd_op_create_req_check()-35: New tsk for 'KMS_server', op-create, vfid-0, pid-6487,
job_id-4328, name-'hub-Spoke1-hub-AUTH-SHA1-20'
kmip_new_tsk()-131: New tsk pid=6487, job_id=4328, seq=4328
...
kmip_send_reply()-32: Sending 28 data. Job_id-4332 ret-0
ike KMIP response received: id=4332 ret=0
ike 0:hub:hub processing kmip get-response
ike 0:hub:hub recevied KMS keys 4/4
...
ike 0:hub: adding new dynamic tunnel for 172.16.200.1:500
ike 0:hub_0: tunnel created tun_id 10.10.10.2/::10.0.0.12 remote_location 0.0.0.0
ike 0:hub_0: added new dynamic tunnel for 172.16.200.1:500
ike 0:hub_0:539: established IKE SA 709d9a9eab5b5a48/01afbbcfa47c1459
ike 0:hub_0:539: auto-discovery sender
ike 0:hub_0:539: auto-discovery 1
ike 0:hub_0:539: check peer route: if_addr4_rcvd=1, if_addr6_rcvd=0, mode_cfg=0
ike 0:hub_0:539: update peer route 0.0.0.0 -> 10.10.10.2
ike 0:hub_0:539: processing INITIAL-CONTACT
ike 0:hub_0: flushing
ike 0:hub_0: flushed
ike 0:hub_0:539: processed INITIAL-CONTACT
ike 0:hub_0:539: local cert, subject='hub', issuer='support'
ike 0:hub_0:539: local CA cert, subject='support', issuer='support'
ike 0:hub_0:539: add INTERFACE-ADDR4 10.10.10.1
ike 0:hub_0:hub: added KMS_KEY payloads
ike 0:hub_0:539:hub:1085: replay protection enabled
ike 0:hub_0:539:hub:1085: set sa life soft seconds=7190.
ike 0:hub_0:539:hub:1085: set sa life hard seconds=7200.
ike 0:hub_0:539:hub:1085: IPsec SA selectors #src=1 #dst=1
ike 0:hub_0:539:hub:1085: src 0 7 0:0.0.0.0-255.255.255.255:0
ike 0:hub_0:539:hub:1085: dst 0 7 0:0.0.0.0-255.255.255.255:0
ike 0:hub_0:539:hub:1085: add dynamic IPsec SA selectors
ike 0:hub_0:539:hub:1085: added dynamic IPsec SA proxyids, new serial 1
ike 0:hub_0:539:hub:1085: tunnel 2 of VDOM limit 0/0
ike 0:hub_0:539:hub:1085: add IPsec SA: SPIs=628d180e/471dfe29
ike 0:hub_0:539:hub:1085: IPsec SA dec spi 628d180e key
16:5DAD0D8D3568EAB7C3F259349DC64039 auth 20:E660F491B80B2CFDCDB0D737942BEA2E853DAC8D
ike 0:hub_0:539:hub:1085: IPsec SA enc spi 471dfe29 key
16:1DE4B8E8ACCAA792E0934FBD9F933A6A auth 20:1FA244D3971B4D4DF59B8D7B3655A1B77F8E65AF
ike 0:hub_0:539:hub:1085: added IPsec SA: SPIs=628d180e/471dfe29
ike 0:hub_0: tunnel up event
ike 0:hub_0:539:hub:1085: sending SNMP tunnel UP trap
```

<!-- page 3759 -->
**b.** For the initiator FortiGate, Spoke1:

```
ike 0:spoke1: schedule auto-negotiate
ike 0:spoke1:spoke1: initiator received KMS_KEY: "Spoke1-hub-hub-ENC-AES-16" "hub-Spoke1-
hub-ENC-AES-16" "Spoke1-hub-hub-AUTH-SHA1-20" "hub-Spoke1-hub-AUTH-SHA1-20"
...
ike 0:spoke1:spoke1: sending kmip locate request: id=77 keyname=Spoke1-hub-hub-ENC-AES-16
ike 0:spoke1:spoke1: sending kmip locate request: id=78 keyname=hub-Spoke1-hub-ENC-AES-16
ike 0:spoke1:spoke1: sending kmip locate request: id=79 keyname=Spoke1-hub-hub-AUTH-SHA1-
20
ike 0:spoke1:spoke1: sending kmip locate request: id=80 keyname=hub-Spoke1-hub-AUTH-SHA1-
20
...
kmipd_op_locate_req_check()-48: New tsk for 'KMS_server', op-locate, vfid-0, pid-3341,
job_id-78, name-'hub-Spoke1-hub-ENC-AES-16'
kmip_new_tsk()-131: New tsk pid=3341, job_id=78, seq=78
...
kmipd_op_locate_req_check()-48: New tsk for 'KMS_server', op-locate, vfid-0, pid-3341,
job_id-79, name-'Spoke1-hub-hub-AUTH-SHA1-20'
kmip_new_tsk()-131: New tsk pid=3341, job_id=79, seq=79
...
kmipd_op_locate_req_check()-48: New tsk for 'KMS_server', op-locate, vfid-0, pid-3341,
job_id-80, name-'hub-Spoke1-hub-AUTH-SHA1-20'
kmip_new_tsk()-131: New tsk pid=3341, job_id=80, seq=80
...
kmipd_op_locate_req_check()-48: New tsk for 'KMS_server', op-locate, vfid-0, pid-3341,
job_id-77, name-'Spoke1-hub-hub-ENC-AES-16'
kmip_new_tsk()-131: New tsk pid=3341, job_id=77, seq=77
...
kmipd_op_get_req_check()-35: New tsk for 'KMS_server', op-get, vfid-0, pid-3341, job_id-
81, keyid-'a98f50b20bfe4037a7c47283eef578e61b474bf3829f45beb4a6c972c31a5d63'
kmip_new_tsk()-131: New tsk pid=3341, job_id=81, seq=81
...
kmipd_op_get_req_check()-35: New tsk for 'KMS_server', op-get, vfid-0, pid-3341, job_id-
82, keyid-'b4867ef7052b484faea2e7916b585bfc171e0981b843444097ee39d67fba30ea'
kmip_new_tsk()-131: New tsk pid=3341, job_id=82, seq=82
...
kmipd_op_get_req_check()-35: New tsk for 'KMS_server', op-get, vfid-0, pid-3341, job_id-
83, keyid-'41d4e37c4a014811a78cd1e1053d6370edc62a5a975e46c8a8aeda3bf4d76061'
kmip_new_tsk()-131: New tsk pid=3341, job_id=83, seq=83
...
kmipd_op_get_req_check()-35: New tsk for 'KMS_server', op-get, vfid-0, pid-3341, job_id-
84, keyid-'2ba130bff7174ba7a237d7ea53611121383b132cf18a4fd183890ca196296cb4'
kmip_new_tsk()-131: New tsk pid=3341, job_id=84, seq=84
...
ike 0:spoke1:spoke1 processing kmip get-response
ike 0:spoke1:spoke1 recevied KMS keys 4/4
ike 0:spoke1:536:spoke1:549: replay protection enabled
ike 0:spoke1:536:spoke1:549: set sa life soft seconds=6901.
ike 0:spoke1:536:spoke1:549: set sa life hard seconds=7200.
ike 0:spoke1:536:spoke1:549: IPsec SA selectors #src=1 #dst=1
ike 0:spoke1:536:spoke1:549: src 0 7 0:0.0.0.0-255.255.255.255:0
ike 0:spoke1:536:spoke1:549: dst 0 7 0:0.0.0.0-255.255.255.255:0
ike 0:spoke1:536:spoke1:549: add IPsec SA: SPIs=471dfe29/628d180e
ike 0:spoke1:536:spoke1:549: IPsec SA dec spi 471dfe29 key
16:1DE4B8E8ACCAA792E0934FBD9F933A6A auth 20:1FA244D3971B4D4DF59B8D7B3655A1B77F8E65AF
ike 0:spoke1:536:spoke1:549: IPsec SA enc spi 628d180e key
16:5DAD0D8D3568EAB7C3F259349DC64039 auth 20:E660F491B80B2CFDCDB0D737942BEA2E853DAC8D
ike 0:spoke1:536:spoke1:549: added IPsec SA: SPIs=471dfe29/628d180e
ike 0:spoke1:536:spoke1:549: sending SNMP tunnel UP trap
```

<!-- page 3760 -->
**To verify the IPsec configuration and tunnel between the Spoke1 and Spoke2 FortiGates:**

**1.** Verify the tunnel state on Spoke1:

```
Spoke1 # diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=spoke1 ver=2 serial=1 172.16.200.1:0->172.16.200.4:0 tun_id=172.16.200.4 tun_
id6=::172.16.200.4 dst_mtu=1500 dpd-link=on weight=1
bound_if=19 lgwy=static/1 tun=intf mode=auto/1 encap=none/552 options[0228]=npu frag-rfc
                                                                                         run_
state=0 role=primary accept_traffic=1 overlay_id=0 proxyid_num=1 child_num=1 refcnt=5 ilast=35
olast=35 ad=r/2
stat: rxp=1 txp=11 rxb=71 txb=699
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=5
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=spoke1 proto=0 sa=1 ref=3 serial=2 adr
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=6 options=12026 type=00 soft=0 mtu=1438 expire=6621/0B replaywin=2048
       seqno=c esn=0 replaywin_lastseq=00000002 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=6903/7200
  dec: spi=471dfe2e esp=aes key=16 1de4b8e8accaa792e0934fbd9f933a6a
       ah=sha1 key=20 1fa244d3971b4d4df59b8d7b3655a1b77f8e65af
  enc: spi=628d1814 esp=aes key=16 5dad0d8d3568eab7c3f259349dc64039
       ah=sha1 key=20 e660f491b80b2cfdcdb0d737942bea2e853dac8d
  dec:pkts/bytes=2/142, enc:pkts/bytes=22/2131
  npu_flag=03 npu_rgwy=172.16.200.4 npu_lgwy=172.16.200.1 npu_selid=1 dec_npuid=2 enc_npuid=2
run_tally=0
------------------------------------------------------
name=spoke1_0 ver=2 serial=4 172.16.200.1:0->172.16.200.3:0 tun_id=172.16.200.3 tun_
id6=::172.16.200.3 dst_mtu=1500 dpd-link=on weight=1
bound_if=19 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none/66216 options[102a8]=npu rgwy-
chg frag-rfc
              run_state=0 role=primary accept_traffic=1 overlay_id=0 parent=spoke1 index=0
proxyid_num=1 child_num=0 refcnt=5 ilast=10 olast=10 ad=r/2
stat: rxp=1 txp=5 rxb=84 txb=420
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=1
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=spoke1 proto=0 sa=1 ref=3 serial=1 adr
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=6 options=12026 type=00 soft=0 mtu=1438 expire=6947/0B replaywin=2048
       seqno=6 esn=0 replaywin_lastseq=00000402 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=7190/7200
  dec: spi=471dfe2f esp=aes key=16 a6d6a25cd986860bcc502d58f32e99de
       ah=sha1 key=20 07d712156eaca28439fbe944e3a8c9af4c45166a
  enc: spi=8d568114 esp=aes key=16 b01c534b11792b856c1b95c78c4cad91
       ah=sha1 key=20 fe6a82177db6911b3203d1306969e5ddec8fd039
  dec:pkts/bytes=2/168, enc:pkts/bytes=10/1180
  npu_flag=03 npu_rgwy=172.16.200.3 npu_lgwy=172.16.200.1 npu_selid=4 dec_npuid=2 enc_npuid=2
```

<!-- page 3761 -->
**2.** Verify the KMS keys for the VPN tunnel between Spoke1 and Spoke2:

```
Spoke1 # get vpn ike kms-keys
vd: root/0
name: spoke1
addr: 172.16.200.1:500 -> 172.16.200.4:500
  phase2
  name: spoke1
  server: "KMS_server"
  spi: 628d1814
    enc
      keyname: "Spoke1-hub-hub-ENC-AES-16"
      key: 5dad0d8d3568eab7c3f259349dc64039
    auth
      keyname: "Spoke1-hub-hub-AUTH-SHA1-20"
      key: e660f491b80b2cfdcdb0d737942bea2e853dac8d
  spi: 471dfe2e
    enc
      keyname: "hub-Spoke1-hub-ENC-AES-16"
      key: 1de4b8e8accaa792e0934fbd9f933a6a
    auth
      keyname: "hub-Spoke1-hub-AUTH-SHA1-20"
      key: 1fa244d3971b4d4df59b8d7b3655a1b77f8e65af
vd: root/0
name: spoke1_0
addr: 172.16.200.1:500 -> 172.16.200.3:500
  phase2
  name: spoke1
  server: "KMS_server"
  spi: 8d568114
    enc
      keyname: "Spoke1-Spoke2-spoke2-ENC-AES-16"
      key: b01c534b11792b856c1b95c78c4cad91
    auth
      keyname: "Spoke1-Spoke2-spoke2-AUTH-SHA1-20"
      key: fe6a82177db6911b3203d1306969e5ddec8fd039
  spi: 471dfe2f
    enc
      keyname: "Spoke2-Spoke1-spoke2-ENC-AES-16"
      key: a6d6a25cd986860bcc502d58f32e99de
    auth
      keyname: "Spoke2-Spoke1-spoke2-AUTH-SHA1-20"
      key: 07d712156eaca28439fbe944e3a8c9af4c45166a
```

<!-- page 3762 -->
**3.** Verify the FortiGate (KMIP client) connection to the KMS server:

```
Spoke1 # execute kmip locate KMS_server hub-Spoke1-hub-AUTH-SHA1-20
Locating key 'hub-Spoke1-hub-AUTH-SHA1-20', jobid=1935521133
Ret=0, jobid=1935521133
        Key ID: 2ba130bff7174ba7a237d7ea53611121383b132cf18a4fd183890ca196296cb4
```

**4.** Verify the IKE and KMIP debug messages on Spoke1 to confirm that when the KMS server is down during IPsec rekey, IPsec tunnel does not go down:

```
Spoke1 # diagnose debug application ike -1
Spoke1 # diagnose debug application kmipd -1
ike 0:spoke1:543:580 rekey in progress for SPI 471dfe32
ike 0:spoke1:543: sent IKE msg (CREATE_CHILD): 172.16.200.1:500->172.16.200.4:500, len=416,
vrf=0, id=627aee1c2562d5e5/31d6fccbac9dae7b:00000003
ike 0:spoke1:543: sent IKE msg (RETRANSMIT_CREATE_CHILD): 172.16.200.1:500->172.16.200.4:500,
len=416, vrf=0, id=627aee1c2562d5e5/31d6fccbac9dae7b:00000003
ike 0:spoke1:543: sent IKE msg (RETRANSMIT_CREATE_CHILD): 172.16.200.1:500->172.16.200.4:500,
len=416, vrf=0, id=627aee1c2562d5e5/31d6fccbac9dae7b:00000003
ike 0: comes 172.16.200.4:500->172.16.200.1:500,ifindex=19,vrf=0....
ike 0: IKEv2 exchange=CREATE_CHILD_RESPONSE id=627aee1c2562d5e5/31d6fccbac9dae7b:00000003
len=192
ike 0:spoke1:543: received create-child response
ike 0:spoke1:543: initiator received CREATE_CHILD msg
ike 0:spoke1:543:spoke1:580: found child SA SPI 471dfe34 state=3
ike 0:spoke1:543: processing notify type KMS_KEYS_REUSE
...
ike 0:spoke1:543:spoke1:580: IPsec SA dec spi 471dfe34 key 16:1DE4B8E8ACCAA792E0934FBD9F933A6A
auth 20:1FA244D3971B4D4DF59B8D7B3655A1B77F8E65AF
ike 0:spoke1:543:spoke1:580: IPsec SA enc spi 628d181b key 16:5DAD0D8D3568EAB7C3F259349DC64039
auth 20:E660F491B80B2CFDCDB0D737942BEA2E853DAC8D
ike 0:spoke1:543:spoke1:580: added IPsec SA: SPIs=471dfe34/628d181b
ike 0:spoke1:543:spoke1:580: scheduling rekeyed SPI 471dfe32 for deletion
ike 0:spoke1:543:spoke1:580: rekey in progress, old SPI 471dfe32
...
ike 0:spoke1_0:spoke1: sending kmip locate request: id=166 keyname=FGT80FTK22056585-
FG200E4Q17904575-spoke2-ENC-AES-16
ike 0:spoke1_0:spoke1: sending kmip locate request: id=167 keyname=FG200E4Q17904575-
FGT80FTK22056585-spoke2-AUTH-SHA1-20
ike 0:spoke1_0:spoke1: sending kmip locate request: id=168 keyname=FGT80FTK22056585-
FG200E4Q17904575-spoke2-AUTH-SHA1-20
...
__kmip_conn_connect()-489: Failed to connect KMIP server 'KMS_server', vfid-0, addr-
172.16.200.221:5696
...
__kmip_conn_connect()-489: Failed to connect KMIP server 'KMS_server', vfid-0, addr-
172.16.200.222:5696
...
__kmip_conn_connect()-489: Failed to connect KMIP server 'KMS_server', vfid-0, addr-
172.16.200.223:5696
__kmip_conn_pick_one_addr()-212: No more host to try.
__kmip_conn_schedule_next_retry()-169: server-KMS_server, st=0, vfid-0
ike 0:spoke1_0:spoke1: kmip req expired: id=165
ike 0:spoke1_0:544:spoke1:581: KMS: rekey using old child_sa keys.
ike 0:spoke1: schedule auto-negotiate
ike 0:spoke1_0:544:spoke1:581: replay protection enabled
ike 0:spoke1_0:544:spoke1:581: set sa life soft seconds=111.
ike 0:spoke1_0:544:spoke1:581: set sa life hard seconds=120.
ike 0:spoke1_0:544:spoke1:581: IPsec SA selectors #src=1 #dst=1
ike 0:spoke1_0:544:spoke1:581: src 0 4 0:0.0.0.0/0.0.0.0:0
ike 0:spoke1_0:544:spoke1:581: dst 0 4 0:0.0.0.0/0.0.0.0:0
ike 0:spoke1_0:544:spoke1:581: add dynamic IPsec SA selectors
ike 0:spoke1_0:544:spoke1:581: added dynamic IPsec SA proxyids, existing serial 1
ike 0:spoke1_0:544:spoke1:581: add IPsec SA: SPIs=471dfe35/8d56811c
```

<!-- page 3764 -->
## Multiple interface monitoring for IPsec

IPsec can monitor multiple interfaces per tunnel, and activate a backup link only when all of the primary links are down. This can be useful if you have multiple WAN links and want to optimize your WAN link selection and performance while limiting the use of more expensive and bandwidth intensive interfaces, like 5G or LTE.

In cases where multiple primary overlays are deployed and the backup overlay is on an LTE connection, avoiding IPsec keep alive messages, BGP hellos, and SD-WAN health checks on the backup connection is required when the primary overlays are working. The backup overlay can monitor all of the primary overlays, and is not activated until the number of unhealthy primary overlays equals or surpasses the predefined threshold.

```
config vpn ipsec phase1-interface
    edit <phase-1 name>
        set monitor <overlay> <overlay> ... <overlay>
        set monitor-min <integer>
    next
end
```

| `monitor` | The IPsec interfaces to monitor. |
|---|---|
| `monitor-min` | The minimum number of monitored interfaces that must become degraded before this interface is activated (0 = all interfaces, default = 0). |

In this example, four primary overlays are configured, T1 - T4, on fixed broadband connections and one backup overlay, T5, is configured on an LTE connection.

The backup overlay stays down as long as the primary overlays are working normally. When all four of the primary overlays go down, the backup overlay is activated and used to forward traffic. If any of the primary overlays recover, then the backup overlay goes down.

SD-WAN can also be configured to steer traffic.

**To configure the overlays:**

**1.** Configure the VPN remote gateways:

```
config vpn ipsec phase1-interface
    edit "T1"
        set interface "dmz"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256
        set remote-gw 172.16.208.2
        set psksecret **********
    next
    edit "T2"
        set interface "agg1"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256
        set remote-gw 172.16.203.2
        set psksecret **********
    next
    edit "T3"
        set interface "vlan100"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256
        set remote-gw 172.16.206.2
        set psksecret **********
    next
    edit "T4"
        set interface "port15"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256
        set remote-gw 172.16.209.2
        set psksecret **********
    next
    edit "T5"
        set interface "vlan200"
        set ike-version 2
        set peertype any
        set monitor "T1" "T2" "T3" "T4"
        set monitor-min 4
        set net-device disable
        set proposal aes128-sha256
        set remote-gw 172.16.210.2
        set psksecret **********
    next
end
```

<!-- page 3765 -->
**2.** Configure the VPN tunnels:

```
config vpn ipsec phase2-interface
    edit "T1_P2"
        set phase1name "T1"
        set proposal aes256-sha256
        set auto-negotiate enable
    next
    edit "T2_P2"
        set phase1name "T2"
        set proposal aes256-sha256
        set auto-negotiate enable
    next
    edit "T3_P2"
        set phase1name "T3"
        set proposal aes256-sha256
        set auto-negotiate enable
    next
    edit "T4_P2"
        set phase1name "T4"
        set proposal aes256-sha256
        set auto-negotiate enable
    next
    edit "T5_P2"
        set phase1name "T5"
        set proposal aes256-sha256
        set auto-negotiate enable
    next
end
```

<!-- page 3766 -->
**3.** Configure the interfaces:

```
config system interface
    edit "T1"
        set vdom "root"
        set ip 100.1.1.1 255.255.255.255
        set allowaccess ping
        set type tunnel
        set remote-ip 100.1.1.2 255.255.255.0
        set snmp-index 113
        set interface "dmz"
    next
    edit "T2"
        set vdom "root"
        set ip 100.1.2.1 255.255.255.255
        set allowaccess ping
        set type tunnel
        set remote-ip 100.1.2.2 255.255.255.0
        set snmp-index 114
        set interface "agg1"
    next
    edit "T3"
        set vdom "root"
        set ip 100.1.3.1 255.255.255.255
        set allowaccess ping
        set type tunnel
        set remote-ip 100.1.3.2 255.255.255.0
        set snmp-index 115
        set interface "vlan100"
    next
    edit "T4"
        set vdom "root"
        set ip 100.1.4.1 255.255.255.255
        set allowaccess ping
        set type tunnel
        set remote-ip 100.1.4.2 255.255.255.0
        set snmp-index 65
        set interface "port15"
    next
    edit "T5"
        set vdom "root"
        set ip 100.1.5.1 255.255.255.255
        set allowaccess ping
        set type tunnel
        set remote-ip 100.1.5.2 255.255.255.0
        set snmp-index 117
        set interface "vlan200"
    next
end
```

<!-- page 3767 -->
**4.** Check the IPsec tunnel summary:

```
# get vpn ipsec tunnel summary
'T2' 172.16.203.2:0
                     selectors(total,up): 1/1
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/4
'T3' 172.16.206.2:0
                     selectors(total,up): 1/1
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/4
'T4' 172.16.209.2:0
                     selectors(total,up): 1/1
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/4
'T5' 172.16.210.2:0
                     selectors(total,up): 1/0
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/4
'T1' 172.16.208.2:0
                     selectors(total,up): 1/1
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/4
```

The backup overlay, T5, is down.

**To configure steering traffic with SD-WAN:**

**1.** Configure the SD-WAN:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "T1"
        next
        edit 2
            set interface "T2"
        next
        edit 3
            set interface "T3"
        next
        edit 4
            set interface "T4"
        next
        edit 5
            set interface "T5"
        next
    end
    config service
        edit 1
            set name "1"
            set load-balance enable
            set dst "all"
            set src "172.16.205.0"
            set priority-members 1 2 3 4 5
        next
    end
end
```

<!-- page 3768 -->
**2.** Configure a static route:

```
config router static
    edit 5
        set dst 8.0.0.0 255.0.0.0
        set distance 1
        set sdwan-zone "virtual-wan-link"
    next
end
```

**3.** Check the routing table:

```
# get router info routing-table static
Routing table for VRF=0
S
        8.0.0.0/8 [1/0] via T2 tunnel 172.16.203.2, [1/0]
                  [1/0] via T3 tunnel 172.16.206.2, [1/0]
                  [1/0] via T1 tunnel 172.16.208.2, [1/0]
                  [1/0] via T4 tunnel 172.16.209.2, [1/0]
```

**Check the results:**

- When both the T1 and T2 connections are down, T5 stays down as well, and traffic is load-balanced on T3 and T4 by the SD-WAN configuration:

```
 # get vpn ipsec tunnel summary
'T2' 172.16.203.2:0
                     selectors(total,up): 1/0
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/0
'T3' 172.16.206.2:0
                     selectors(total,up): 1/1
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/0
'T4' 172.16.209.2:0
                     selectors(total,up): 1/1
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/4
'T5' 172.16.210.2:0
                     selectors(total,up): 1/0
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/4
'T1' 172.16.208.2:0
                     selectors(total,up): 1/0
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/0
# get router info routing-table static
Routing table for VRF=0
S
        8.0.0.0/8 [1/0] via T3 tunnel 172.16.206.2, [1/0]
                  [1/0] via T4 tunnel 172.16.209.2, [1/0]
```

Traffic is load-balanced between the remaining tunnels:

```
# diagnose sniffer packet any 'host 8.8.8.8' 4
interfaces=[any]
filters=[host 8.8.8.8]
3.027055 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request
3.027154 T4 out 172.16.205.100 -> 8.8.8.8: icmp: echo request
3.031434 T4 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply
3.031485 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply
3.612818 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request
3.612902 T3 out 172.16.205.100 -> 8.8.8.8: icmp: echo request
3.617107 T3 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply
3.617159 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply
4.168845 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request
4.168907 T4 out 172.16.205.100 -> 8.8.8.8: icmp: echo request
4.173150 T4 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply
4.173174 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply
4.710907 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request
4.710991 T3 out 172.16.205.100 -> 8.8.8.8: icmp: echo request
4.715933 T3 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply
4.715958 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply
```

<!-- page 3769 -->
- When all of the primary overlays are down, T5 is activated and used for traffic

```
# get vpn ipsec tunnel summary
'T2' 172.16.203.2:0
                     selectors(total,up): 1/0
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/0
'T3' 172.16.206.2:0
                     selectors(total,up): 1/0
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/0
'T4' 172.16.209.2:0
                     selectors(total,up): 1/0
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/0
'T5' 172.16.210.2:0
                     selectors(total,up): 1/1
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/4
'T1' 172.16.208.2:0
                     selectors(total,up): 1/0
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/0
# get router info routing-table static
Routing table for VRF=0
S
        8.0.0.0/8 [1/0] via T5 tunnel 172.16.210.2, [1/0]
```

Traffic is using the backup overlay, T5:

```
# diagnose sniffer packet any 'host 8.8.8.8' 4
interfaces=[any]
filters=[host 8.8.8.8]
1.907944 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request
1.908045 T5 out 172.16.205.100 -> 8.8.8.8: icmp: echo request
1.912283 T5 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply
1.912351 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply
2.665921 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request
2.665999 T5 out 172.16.205.100 -> 8.8.8.8: icmp: echo request
2.670209 T5 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply
2.670235 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply
5.269997 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request
5.270090 T5 out 172.16.205.100 -> 8.8.8.8: icmp: echo request
5.274275 T5 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply
5.274300 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply
5.781848 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request
5.781920 T5 out 172.16.205.100 -> 8.8.8.8: icmp: echo request
5.786334 T5 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply
5.786363 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply
```

- If T4 recovers, T5 is deactivated and traffic switches to T4:

<!-- page 3770 -->

```
# get vpn ipsec tunnel summary
'T2' 172.16.203.2:0
                     selectors(total,up): 2/0
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/0
'T3' 172.16.206.2:0
                     selectors(total,up): 2/0
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/0
'T4' 172.16.209.2:0
                     selectors(total,up): 2/2
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/0
'T5' 172.16.210.2:0
                     selectors(total,up): 2/0
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/0
'T1' 172.16.208.2:0
                     selectors(total,up): 2/0
                                               rx(pkt,err): 0/0
                                                                tx(pkt,err): 0/0
# get router info routing-table static
Routing table for VRF=0
S
        8.0.0.0/8 [1/0] via T4 tunnel 172.16.209.2, [1/0]
```

The primary overlay T4 has recovered, and the backup overlay is down again:

```
# diagnose sniffer packet any 'host 8.8.8.8' 4
interfaces=[any]
filters=[host 8.8.8.8]
4.555685 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request
4.555790 T4 out 172.16.205.100 -> 8.8.8.8: icmp: echo request
4.560428 T4 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply
4.560478 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply
5.163223 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request
5.163332 T4 out 172.16.205.100 -> 8.8.8.8: icmp: echo request
5.167590 T4 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply
5.167620 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply
5.650089 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request
5.650194 T4 out 172.16.205.100 -> 8.8.8.8: icmp: echo request
5.654352 T4 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply
5.654387 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply
6.102181 port5 in 172.16.205.100 -> 8.8.8.8: icmp: echo request
6.102263 T4 out 172.16.205.100 -> 8.8.8.8: icmp: echo request
6.106411 T4 in 8.8.8.8 -> 172.16.205.100: icmp: echo reply
6.106445 port5 out 8.8.8.8 -> 172.16.205.100: icmp: echo reply
```
