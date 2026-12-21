---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "IPsec VPN"
title: "Other VPN topics"
pages: [3122, 3193]
---

# Other VPN topics

<!-- page 3122 -->

The following topics provide instructions on configuring other VPN topics.

- VPN and ASIC offload on page 3123

- Fragmenting IP packets before IPsec encapsulation on page 3133

- Configure DSCP for IPsec tunnels on page 3134

- Defining gateway IP addresses in IPsec with mode-config and DHCP on page 3136

- Windows native IKEv2 VPN with user certificate on page 3138

- Windows 11 native IKEv2 VPN with EAP-TTLS on page 3152

- IPsec IKE load balancing based on FortiSASE account information on page 3165

- IPsec SA key retrieval from a KMS server using KMIP on page 3168

- Securely exchange serial numbers between FortiGates connected with IPsec VPN on page 3180

- Multiple interface monitoring for IPsec on page 3184

- Cross-validation for IPsec VPN on page 3191

<!-- page 3123 -->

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

<!-- page 3124 -->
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

<!-- page 3126 -->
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

<!-- page 3129 -->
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

<!-- page 3131 -->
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

<!-- page 3133 -->
## Fragmenting IP packets before IPsec encapsulation

The `ip-fragmentation` command controls packet fragmentation before IPsec encapsulation, which can benefit packet loss in some environments.

For example, when a packet is encapsulated and exceeds the MTU size but it is NP-offloaded, the NPU cannot generate an ICMP unreachable, need to frag message. This message can only be generated when NPU offloading is disabled. This can lead to packet loss because the sender cannot be notified and the IP fragments cannot be transmitted.

By enabling pre-encapsulation, the TCP packet is fragmented before it is encapsulated, so all fragments are encapsulated and transmitted as ESP packets.

The following options are available for the `ip-fragmentation` variable.

| **Option** | **Description** |
|---|---|
| `pre-encapsulation` | Fragment before IPsec encapsulation. |
| `post-encapsulation` | Fragment after IPsec encapsulation (RFC compliant) (default value). |

<!-- page 3134 -->

**To configure packet fragmentation using the CLI:**

```
config vpn ipsec phase1-interface
    edit "demo"
        set interface "port1"
        set authmethod signature
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set ip-fragmentation pre-encapsulation
        set remote-gw 172.16.200.4
        set certificate "Fortinet_Factory"
    next
end
```

When TCP traffic goes through an IPsec tunnel and a TCP packet is larger than the tunnel's MTU, FortiGate reduces the TCP MSS size. In FortiOS 7.6.1 to 7.6.7 and 8.0.0, FortiGate did not reduce the MSS size and instead relied on the ICMP_FRAG_NEEDED message to notify the sender of the MTU size. However, as described above, when traffic is NP-offloaded the NPU cannot generate this message, which can lead to packet loss. On those versions, enabling `ip-fragmentation pre-encapsulation` avoids this limitation. Starting in FortiOS 7.6.8 and 8.0.1, FortiGate again reduces the TCP MSS size.

## Configure DSCP for IPsec tunnels

Configuring the differentiated services (DiffServ) code in phase2 of an IPsec tunnel allows the tag to be applied to the outer IP header of the Encapsulating Security Payload (ESP) packet. This allows more control over the DSCP value of the ESP packet that can be used by the ISP for QoS controls.

This may be helpful when there is already a DSCP tag within the inner IP header of encapsulated payload. When the inner IP header has a DSCP tag:

- If `diffserv` is disabled in the IPsec phase2 configuration, then the ESP packets' DSCP value is copied from the DSCP value of the inner IP header.

- If `diffserv` is enabled in the IPsec phase2 configuration, then ESP packets' DSCP value is set to the configured value.

Offloading traffic to the NPU must be disabled for the tunnel in order for the configured DSCP value to be applied to the outer IP header of the ESP packet. If NPU offloading is enabled, and diffserv is enabled on the IPsec phase2 settings, then the DSCP value is copied from the inner IP header to the outer IP header.

<!-- page 3135 -->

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

<!-- page 3136 -->
**4.** Use a packet analyzer, or sniffer, to check the ESP packets:

## Defining gateway IP addresses in IPsec with mode-config and DHCP

For an IPsec tunnel, the gateway IP address (giaddr) can be defined on a DHCP relay agent. Both IPv4 and IPv6 addresses are supported. An IPsec tunnel with mode-config and DHCP relay cannot specify a DHCP subnet range to the DHCP server.

The DHCP server assigns an IP address based on the giaddr set on the IPSec phase1 interface and sends an offer to this subnet. The DHCP server must have a route to the specified subnet giaddr.

<!-- page 3137 -->

### Example

**To define the gateway IP address on the DHCP relay server:**

**1.** Configure the VPN IPsec phase1 interface:

```
config vpn ipsec phase1-interface
    edit "ipv4"
        set type dynamic
        set interface "port2"
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal des-md5 des-sha1
        set dpd on-idle
        set dhgrp 5
        set assign-ip-from dhcp
        set dhcp-ra-giaddr 11.11.11.1
        set psksecret ***********
        set dpd-retryinterval 60
    next
end
```

IPv6 could also be configured:

```
config vpn ipsec phase1-interface
    edit "ipv6"
        set type dynamic
        set interface "port2"
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal des-md5 des-sha1
        set dpd on-idle
        set dhgrp 5
        set assign-ip-from dhcp
        set dhcp6-ra-linkaddr 2000:11:11:11::1
        set psksecret **********
        set dpd-retryinterval 60
    next
end
```

<!-- page 3138 -->
**2.** Enable DHCP proxy and configure the DHCP server IP address:

```
config system settings
    set dhcp-proxy enable
    set dhcp-server-ip "10.1.1.1"
end
```

**3.** Repeat the above steps for FGT_C and subnet B.

## Windows native IKEv2 VPN with user certificate

In this example, IKEv2 with Extensible Authentication Protocol – Transport Layer Security (EAP-TLS) using mutual certificate authentication is configured. Mutual certificate authentication means that both the client and server use certificates to identify themselves. EAP uses RADIUS, which is handled by the Network Policy Server (NPS) on the Windows server. Certificates are generated and distributed through Active Directory Certificate Services (AD CS). An additional certificate is used to identify the IPsec gateway.

This example assumes that the following Windows server roles are installed and available:

- NPS (RADIUS)

- AD CS with a generated CA

- Group Policy Management

- DNS server

It is also assumed that a connection is established between the NPS and FortiGate, and a DNS entry exists for the NPS that the FortiGate can resolve.

### Certificates

The following certificates are required:

- CA certificate for EAP-TLS to sign the client and server certificates. The CA certificate must be able to sign other certificates. It is created after AD CSs CA role installation. It is named lab-local-CA, as lab.local is the domain that is used in this example. The CA certificate is automatically installed on the server that is hosting the AD CS role. In this example, that server is also hosting the NPS and DNS server. The *Key Usage* specifies *Certificate Signing*.

<!-- page 3139 -->

- Client certificate for EAP-TLS used by the windows client. The client certificate is stored in the personal user certificate store and is used to authenticate the user. The certificate has *Client Authentication* and a SAN of the user's FQDN, and is signed by the CA. The CA is stored in *Current User > Trusted Root Certification Authorities*.

- Server certificate for EAP-TLS used by the server providing RADIUS authentication. The NPS certificate must be in the hosting server's certificate store so that the NPS can access it. It has *Server Authentication* and a SAN DNS name to match the server's IP address. The user must use the FQDN to connect to the VPN. If the IP address that the name resolves to is used, the certificate will not be considered valid.

- VPN certificate used to identify the FortiGate dialup gateway. The VPN certificate and private key are installed to the FortiGate using a CSR generated by the FortiGate

### Configure the Windows server

The Windows server includes AD-CS, a RADIUS server, and a DNS server.

After the AD CS role has been installed and configured, the CA is ready to sign certificates.

Users and groups are defined first. The groups are configured to automatically receive certificates and relay membership to the FortiGate for granular access control through group matching in policies.

RADIUS is used to authorize connecting users. The RADIUS server returns users' groups with the access-accept response, to indicate to the FortiGate what groups the users belong to.

**To create security groups and users:**

**1.** Open *Active Directory Users and Computers*. **2.** Create two groups, *Group1* and *Group2*. **3.** Create two users, *User1* and *User2*. **a.** To ensure that the automatic enrollment process succeeds in subsequent steps, ensure that each users has an email address configured in the *Email* field under *Properties > General*. **4.** Add *User1* to *Group1* and *User2* to *Group2*.

**To create a certificate template to enable automatic enrollment for the user groups:**

**1.** Open *Certification Authority*. **2.** In the navigation pane, expand the new CA, right-click *Certificate Template* and click *Manage*. **3.** Configure a new certificate template: **a.** Right-click the *User* template and click *Duplicate Template*. **b.** On the *General* tab, enter a *Template display name*, such as *User Auto Enroll*. **c.** Enable *Publish certificate in Active Directory* and *Do not automatically reenroll...*.

<!-- page 3140 -->

**d.** Configure the remaining settings as required, then go to the *Request Handling* tab. **e.** Disable *Allow private key to be exported* and select *Enroll subject without requiring any user input*. **f.** On the *Security* tab, in *Group or user name*, click *Add*. **g.** Add *Group1* and *Group2*. **h.** Select each group and, under *Permissions*, enable *Read*, *Enroll*, and *Autoenroll*. **i.** On the *Extensions* tab, click *Application Policies* then click *Edit*. **j.** Remove all of the policies expect for *Client Authentication*. **k.** Click *OK* then close the *Certificate Templates* console. **4.** In the navigation pane, right-click *Certificate Template* and click *New > Certificate Template to Issue*. **5.** Select the new certificate template, *User Auto Enroll*, then click *OK*.

**To create a group policy to enable automatic enrollment:**

**1.** Open the *Group Policy Management* console. **2.** In the navigation pane, go to *Forest:lab.local > Domains > lab.local*, and then click *Group Policy Objects*. **3.** Click *Action*, and then click *New*. **4.** Set a *Name* for the new GPO then click *OK*. **5.** Right-click the new GPO and click *Edit*. **6.** In the *Group Policy Management Editor* navigation pane, go to *User configuration > Policies > Windows* *Settings > Security Settings > Public Key Policies*. **7.** In the content pane, double-click *Certificate Services Client - Auto-Enrollment*. **8.** Set *Configuration Model* to *Enabled*. **9.** Enable *Renew expired certificates...* and *Update certificates...*.

<!-- page 3141 -->

**10.** Click *OK*.

**To verify that users are receiving certificates:**

**1.** Log into an endpoint with a domain user. **2.** On the server, open Certification Authority. **3.** Expand the CA and select *Issued Certificates*. **4.** Verify that the user logged into the endpoint is listed under *Requested Name*. You can also check the local user certificate store on the endpoint.

**To generate and sign a CSR and import the signed certificate to the FortiGate:**

**1.** On the FortiGate and go to *System > Certificates* and click *Create/Import > Generate CSR*. **2.** Configure the CSR:

| **Certificate Name** | vpn.lab.local |
|---|---|
| **ID Type** | Domain Name |
| **Domain Name** | vpn.lab.local |
| **Subject Alternative Name** | DNS:vpn.lab.local |

**3.** Configure the remaining settings as required, then click *OK*. **4.** Download the CSR to a location that is accessible to the CA server, in this example: C:\CSR\ **5.** Sign the CSR with the previously created CA: **a.** Open the command prompt as an administrator and enter the following:

```
certreq -submit -attrib "CertificateTemplate:WebServer" C:\CSR\vpn.lab.local.csr
```

The *Certification Authority List* window opens. **b.** Select the CA and click *OK*.

<!-- page 3142 -->

**c.** Save the signed certificate with a .cer file extension to a location that is accessible from the FortiGate. **6.** Import the signed certificate to the FortiGate: **a.** On the FortiGate, go to *System > Certificates* and click *Create/Import > Certificate*. **b.** Click *Import Certificate*. **c.** Set *Type* to *Local Certificate*. **d.** Click *Upload* and locate and select the signed certificate **e.** Click *Create* then click *OK*.

**To configure network policies on the RADIUS server:**

**1.** Open the *Network Policy Server* and, in the console tree, expand *Policies*. **2.** Right-click on *Network Policies* and click *New*. **3.** Enter a *Policy name*, such as *VPN-Group1*, then click *Next*. **4.** Under *Condition description* click *Add*: **a.** Select *User Groups*, then click *Add*. **b.** Click *Add Groups*. **c.** Enter the group name, *Group1*, click *Check Names* to confirm the group. **d.** Click *OK* in both windows. **5.** Click *Next*. **6.** Make sure that *Access granted* is selected, then click *Next*. **7.** On the *Configure Authentication Methods* page, click *Add* and add the EAP type *Microsoft: Smart Care or* *other certificate*. **8.** Edit the EAP type, select the previously generated certificate, then click *OK*.

**9.** Deselect all of the *Less secure authentication methods* then click *Next*. **10.** Configure constraints as needed, then click *Next*. **11.** On the *Configure Settings* page, under *RADIUS Attributes*, select *Vendor Specific*, then click *Add*:

<!-- page 3143 -->

**a.** In the *Attributes* list, select *Vendor-Specific*, then click *Add*.

**b.** In the *Attribute Information* window, click *Add*. **c.** In the *Vendor-Specific Attribute Information* window, enter the *Vendor Code*, *12356*, and select *Yes. It* *conforms*. **d.** Click *Configure Attribute* and configure the following:

| Vendor-assigned attribute number | 1 |
|---|---|
| Attribute format | String |
| Attribute value | Group |

**e.** Click *OK* on all three windows and on the *Add Vendor Specific Attribute* window click *Close*. **12.** Click *Next*. **13.** On the *Completing New Network Policy* page, review the configuration, then click *Finish*. **14.** Duplicate the policy for *Group2*, and call the new policy *VPN-Group2*. **15.** Reorder the policies so that *VPN-Group1* and *VPN-Group2* are one and two in the processing order.

**To add the FortiGate as a RADIUS client:**

**1.** Open the *Network Policy Server* and, in the console tree, expand *RADIUS Clients and Servers*.

**2.** Right-click on *RADIUS Clients* and click *New*.

**3.** Add the FortiGate as a RADIUS client:

| **Friendly name** | FGT1 |
|---|---|

<!-- page 3144 -->

| **Address** | 10.0.1.1 |
|---|---|
| **Shared Secret** | Manually enter the shared secret. |

**4.** Click *OK*.

**To create a DNS entry for the VPN connection:**

**1.** Open the *DNS Manager*. **2.** Go to *DC > Forward Lookup Zones* and select *lab.local*. **3.** Right click in the content pane and select *New Host (A or AAAA)*. **4.** Enter the VPN name. The FQDN should be auto-filled with *vpn.lab.local*.

**5.** Enter an IP address. **6.** Click *Add Host*.

<!-- page 3145 -->

### Configure the FortiGate

An IPsec VPN tunnel is configured to connect to the NPS (RADIUS) server for EAP authentication. For information about IPsec VPN, see IPsec VPN on page 2698.

A RADIUS server is added to relay VPN authentication requests to the NPS server. For information about RADIUS servers, see RADIUS servers on page 3385.

Three groups are created that point to the RADIUS server for authentication: one group each for user group *Group1*, user group *Group2*, and the remote server. For information about groups, see User groups on page 3345.

Three firewall policies are created to test the functionality of the three user groups (see Policies on page 1795):

- Policy 1 allows VPN clients to communicate with each other.

- Policy 2 allows VPN clients in the *Group1* user group to communicate with *Server1* and *Server3*.

- Policy 3 allows VPN clients in the *Group2* user group to communicate with *Server1* and *Server2*.

**To configure IPsec VPN in the GUI:**

**1.** Go to *VPN > IPsec Wizard*. **2.** Enter a name for the VPN, such as *VPN1*. **3.** Set *Template type* to *Custom*, then click *Next*. **4.** In the *Network* section, configure the following:

| **Remote Gateway** | Dialup User |
|---|---|
| **Interface** | port1 |
| **Mode Config** | Enable |
| **Assign IP From** | Range |
| **Client Address Range** | 10.58.58.1-10.58.58.10 |
| **DNS Server** | 192.168.1.100 |
| **Enable IPv4 Split Tunnel** | Enable |
| **Accessible Networks** | Select the networks that VPN users will have access to. |

**5.** In the *Authentication* section, configure the following:

| **Method** | Signature |
|---|---|
| **Certificate Name** | vpn.lab.local |
| **Version** | 2 |
| **Accept Types** | Any peer ID |

**6.** In the *Phase 1 Proposal* section, configure the following:

| **Encryption / Authentication** | AES128 / SHA256 |
|---|---|
| **Encryption / Authentication** | AES256 / SHA256 |
| **Encryption / Authentication** | AES128 / SHA1 |
| **Diffie-Hellman Groups** | 14, 5, 2 |
| **Local ID** | vpn.lab.local |

<!-- page 3146 -->

**7.** In the *Phase 2 Selectors* section, configure the following:

| **Local Address** | Named Address - all |
|---|---|
| **Remote Address** | Named Address - all |
| **Encryption / Authentication** | AES128 / SHA256 |
| **Encryption / Authentication** | AES256 / SHA256 |
| **Encryption / Authentication** | AES128 / SHA1 |
| **Enable Perfect Forward** **Secrecy (PFS)** | Disable |
| **Autokey Keep Alive** | Enable |

**8.** Enable EAP settings in the CLI:

```
config vpn ipsec phase1-interface
    edit VPN1
        set eap enable
        set eap-identity send-request
    next
end
```

**To configure IPsec VPN in the CLI:**

```
config vpn ipsec phase1-interface
    edit "VPN1"
        set type dynamic
        set interface "port1"
        set ike-version 2
        set authmethod signature
        set peertype any
        set net-device disable
        set mode-cfg enable
        set ipv4-dns-server1 192.168.1.100
        set proposal aes128-sha256 aes256-sha256 aes128-sha1
        set localid "vpn.lab.local"
        set dpd on-idle
        set dhgrp 14 5 2
        set eap enable
        set eap-identity send-request
        set certificate "vpn.lab.local"
        set ipv4-start-ip 10.58.58.1
        set ipv4-end-ip 10.58.58.10
        set ipv4-split-include "10/8_net"
        set dpd-retryinterval 60
    next
end
config vpn ipsec phase2-interface
    edit "VPN1"
        set phase1name "VPN1"
        set proposal aes128-sha256 aes256-sha256 aes128-sha1
        set pfs disable
        set keepalive enable
        set src-addr-type name
        set dst-addr-type name
        set src-name "all"
        set dst-name "all"
    next
end
```

<!-- page 3147 -->
**To add the RADIUS server in the GUI:**

**1.** Go to *User & Authentication > RADIUS Servers* and click *Create New*. **2.** Enter a name for the server, such as *NPS*. **3.** Enter the *Primary Server IP/Name* and *Secret*. The *Test User Credentials* option will not work, as it does not use certificates for the test. **4.** Click *OK*.

**To add the RADIUS server in the CLI:**

```
config user radius
    edit "NPS"
        set server <ip>
        set secret **********
    next
end
```

**To configure the user groups in the GUI:**

**1.** Go to *User & Authentication > User Groups* and click *Create New*. **2.** Enter a name for the group, such as *Group1*. **3.** In the *Remote Groups* table, click *Add*: **a.** Set *Remote Server* to the just created RADIUS server, *NPS*. **b.** Set *Groups* to *Specify* and enter *Group1*. **c.** Click *OK*. **4.** Click *OK*. **5.** Create a second group called *Group2* with the same *Remote Server* and *Group Name* set to *Group2*. **6.** Create a third group called RADIUS with the same *Remote Server* but no *Group Name*.

<!-- page 3148 -->

**To configure the user groups in the CLI:**

```
config user group
    edit "Group1"
        set member "NPS"
        config match
            edit 1
                set server-name "NPS"
                set group-name "Group1"
            next
        end
    next
    edit "Group2"
        set member "NPS"
        config match
            edit 1
                set server-name "NPS"
                set group-name "Group2"
            next
        end
    next
    edit "RADIUS"
        set member "NPS"
    next
end
```

**To configure the policies in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Configure policy 1:

| **Name** | VPN-VPN |
|---|---|
| **Incoming Interface** | VPN1 |
| **Outgoing Interface** | VPN1 |
| **Source** | all, RADIUS |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **NAT** | Disable |

**3.** Click *OK*. **4.** Click *Create New* again and configure policy 2:

| **Name** | VPN Group1 |
|---|---|
| **Incoming Interface** | VPN1 |
| **Outgoing Interface** | Server1, Server3 |
| **Source** | all, Group1 |
| **Destination** | 10.10.0.1, 10.10.0.3 |
| **Schedule** | always |
| **Service** | ALL |
| **NAT** | Disable |

<!-- page 3149 -->

**5.** Click *OK*. **6.** Click *Create New* again and configure policy 3:

| **Name** | VPN Group2 |
|---|---|
| **Incoming Interface** | VPN1 |
| **Outgoing Interface** | Server1, Server2 |
| **Source** | all, Group2 |
| **Destination** | 10.10.0.1, 10.10.0.2 |
| **Schedule** | always |
| **Service** | ALL |
| **NAT** | Disable |

**7.** Click *OK*.

**To configure the policies in the CLI:**

```
config firewall policy
    edit 1
        set name "VPN-VPN"
        set srcintf "VPN1"
        set dstintf "VPN1"
        set action accept
        set srcaddr "all" "RADIUS"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat disable
    next
    edit 2
        set name "VPN Group1"
        set srcintf "VPN1"
        set dstintf "Server1" "Server3"
        set action accept
        set srcaddr "all" "Group1"
        set dstaddr "10.10.0.1" "10.10.0.3"
        set schedule "always"
        set service "ALL"
        set nat disable
    next
    edit 3
        set name "VPN Group2"
        set srcintf "VPN1"
        set dstintf "Server1" "Server2"
        set action accept
        set srcaddr "all" "Group2"
        set dstaddr "10.10.0.1" "10.10.0.2"
        set schedule "always"
        set service "ALL"
        set nat disable
    next
end
```

<!-- page 3150 -->
### Configure the Windows client

The configuration is done on a Windows 10 Enterprise endpoint.

**To add VPN connection and configure a VPN interface:**

**1.** Open the *Settings* page and go to *Network & Internet > VPN*. **2.** Click *Add a VPN connection*. **3.** Configure the following:

| **VPN provider** | Windows (built-in) |
|---|---|
| **Connection name** | vpn.lab.local |
| **Server name or address** | vpn.lab.local |
| **VPN type** | IKEv2 |
| **Type of sign-in info** | Certificate |

<!-- page 3151 -->

**4.** Click *Save*. **5.** Go to *Network & Internet > Status* and, under *Advanced network settings*, click *Change adapter options*. **6.** Select the VPN connection then click *Change settings of this connection*, or right-click on the connection and select *Properties*: **a.** Go to the *Security* tab and, in the *Authentication* section, click *Properties*. **b.** Select *Use a certificate on this computer* and enable *Use simple certification selection*. **c.** Enable *Verify the server's identity by validating the certificate*. **d.** Optionally, enable *Connect to these servers* and enter your NPS server's FQDN, in this case *DC.lab.local*. **e.** In the *Trusted Root Certificate Authorities* list, select the CA *lab-local-CA*.

**f.** Click *OK*, then click *OK* again.

<!-- page 3152 -->

**To test the connection:**

**1.** Log in to the Windows endpoint as user1. **2.** Open the network settings and connect to the *vpn.lab.local* VPN. **3.** Ping each of the three servers to confirm that you can connect to server1 (10.10.0.1) and server3 (10.10.0.3), but not server2 (10.10.0.2). **4.** Log out of the Windows endpoint, then log back in as user2. **5.** Open the network settings and connect to the *vpn.lab.local* VPN. **6.** Ping each of the three servers to confirm that you can connect to server1 (10.10.0.1) and server2 (10.10.0.2), but not server3 (10.10.0.3).

## Windows 11 native IKEv2 VPN with EAP-TTLS

This topic provides examples configurations for a Windows 11 native IKEv2 VPN using EAP-TTLS authentication against a FortiGate with local users. It allows Windows 11 clients to connect to a FortiGate VPN using the native client with EAP-TTLS. Authentication is performed against local users on the FortiGate.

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

<!-- page 3153 -->

**3.** Click *Save*.

**To configure EAP-TTLS properties:**

**1.** Go to *Control Panel > Network and Internet > Network and Sharing Center* and click *Change adapter* *settings*. **2.** Right-click your new VPN connection and select *Properties*.

<!-- page 3154 -->

**3.** Go to the *Security* tab. **4.** Set *Data encryption* to *Maximum strength encryption (disconnect if server declines)*. **5.** Set *Authentication* to *Use Extensible Authentication Protocol (EAP)* and select *Microsoft: EAP-TTLS* *(encryption enabled)* in the drop-down. **6.** Click *Properties* and configure the *TTLS Properties*: **a.** Set *Connect to these servers* to the server name, such as *auth-cert.fortinet.com* or your custom CN. **b.** Under *Trusted Root Certification Authorities*, select the CA that signed the FortiGate certificate (such as *DigiCert Global Root G2*). **c.** Under *Client authentication*, enable *Select an EAP method for authentication* and select *Microsoft:* *Secured password (EAP-MSCHAP v2)* in the drop-down. **d.** Click *OK*. **7.** Click *OK*.

Windows default groups and algorithms are outdated. Changing them is only possible using the command line. Here is the command to change them to recommended values:

```
Set-VpnConnectionIPsecConfiguration -ConnectionName vpn.demoforti.cloud
                                                                        -
AuthenticationTransformConstants GCMAES256 -CipherTransformConstants GCMAES256
-DHGroup ECP384 -EncryptionMethod GCMAES256 -IntegrityCheckMethod SHA384 -
PfsGroup PFS2048 -Force
```

<!-- page 3155 -->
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

<!-- page 3156 -->

**4.** Configure the *Authentication* settings:

<!-- page 3157 -->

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

<!-- page 3158 -->

<!-- page 3159 -->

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

<!-- page 3160 -->

**7.** Click *OK*.

<!-- page 3161 -->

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

<!-- page 3162 -->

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

<!-- page 3163 -->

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

<!-- page 3164 -->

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

<!-- page 3165 -->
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

**1.** Create a Local User and add them to a Local User Group. See Users on page 3343 and User groups on page 3345 for more information. **2.** Create a policy from the VPN interface to the Internal interface, specifying the User Group as the source. See Firewall policy on page 1796 for more information.

### Connecting

When prompted for credentials, enter your FortiGate local user username and password.

If FortiToken is enabled, enter passwordOTP in the password field.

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

<!-- page 3166 -->
This device ID configuration is required when the FortiGate is configured as a secure edge LAN extension for FortiSASE. It allows FortiSASE to distribute IKE/IPsec traffic according to the FortiGate device ID to achieve load balancing.

### Example

In this example, a FortiGate SD-WAN is configured, which acts as a secure edge. FortiSASE ensures secure internet access for users in the local network behind the FortiGate and allows other FortiSASE remote users with secure private access to private resources behind the FortiGate.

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

<!-- page 3167 -->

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
       seqno=1bca esn=0 replaywin_lastseq=00000a80 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42897/43200
  dec: spi=acf1f0fc esp=aes key=16 97d75ba10fbc904f14ce4a4caf8b4148
       ah=sha1 key=20 4ab706602068f9590314c4b16f53130a8011f410
  enc: spi=ca8de50b esp=aes key=16 8185ec9d2ecbb1d157663a6c199fc998
       ah=sha1 key=20 9430df55054152ab88e7372a322aad8f87688614
  dec:pkts/bytes=2690/278560, enc:pkts/bytes=14227/1632503
  npu_flag=03 npu_rgwy=172.16.200.2 npu_lgwy=172.16.200.1 npu_selid=2 dec_npuid=2 enc_npuid=2
run_tally=0
```

**3.** Perform a packet capture of IPsec traffic (Wireshark is used in this example) and locate the initiator request IKE packet's NOTIFY message (type 61699).

<!-- page 3168 -->

## IPsec SA key retrieval from a KMS server using KMIP

In environments that require centralized management of cryptographic keys where no key derivations or algorithmic operations are allowed on edge devices (such as the FortiGate), they will deploy a Key Management Services (KMS) server cluster to generate and manage all cryptographic keys. Then, the Key Management Interoperability Protocol (KMIP) is used on the edge devices to locate the KMS server, create keys if they do not exist, and retrieve keys to be used for securing these edge devices.

FortiGates have a KMIP client that sends KMIP requests to locate the Key Management Services (KMS) server, creates keys if they do not exist on the KMS server, and retrieves keys from the KMS server to use as IPsec security association (SA) keys for IKEv2 only.

This feature allows the FortiGate to offload the task of generating IPsec SA keys to a KMS server, regardless of specific IPsec VPN topologies with a FortiGate, when the administrator has the requirement to centralize cryptographic keys management in a KMS server.

The FortiGate's integrated KMIP client also supports the following:

- If the KMS server is unavailable, then the FortiGate continues to use the previous keys to avoid a network blackout.

- ADVPN configurations for the hub and spoke, so that shortcuts between two spokes will use their own encryption keys retrieved from the KMS server.

<!-- page 3169 -->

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

In this example, there is a topology with an ADVPN hub FortiGate and two spoke FortiGates. There is a cluster or three KMS server VMs (172.16.200.221, 172.16.200.222, and 172.16.200.223) that operates in round-robin mode. The `testuser1_Cert` certificate is issued by the KMS server, and the `testuser1` user is defined on the KMS server. Authentication to the KMS server by the KMIP client requires both a certificate and a password.

<!-- page 3170 -->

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

**2.** Configure the IPsec VPN phase 1 settings:

<!-- page 3171 -->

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
       seqno=15 esn=0 replaywin_lastseq=00000002 qat=0 rekey=0 hash_search_len=1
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
       seqno=17 esn=0 replaywin_lastseq=00000002 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=7187/7200
  dec: spi=628d1813 esp=aes key=16 5fcca9194ced21b0a586a8fd7a27cbf7
       ah=sha1 key=20 6d6d9dc77d5af89f062927c4d4695d404df1ffe3
  enc: spi=8d568113 esp=aes key=16 2006f323b760238048fcd6f7783b0a04
       ah=sha1 key=20 bd6db68ee035088f35174b2b5c58a51fbbe3f5b5
  dec:pkts/bytes=22/2686, enc:pkts/bytes=65/5566
  npu_flag=03 npu_rgwy=172.16.200.3 npu_lgwy=172.16.200.4 npu_selid=d dec_npuid=1 enc_npuid=0
```

<!-- page 3172 -->
**2.** Verify the KMS keys for the VPN tunnel between the Hub and Spoke1:

<!-- page 3173 -->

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

```
# diagnose debug application ike -1
# diagnose debug application kmipd -1
```

<!-- page 3174 -->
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

<!-- page 3175 -->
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

<!-- page 3176 -->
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
       seqno=c esn=0 replaywin_lastseq=00000002 qat=0 rekey=0 hash_search_len=1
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
       seqno=6 esn=0 replaywin_lastseq=00000402 qat=0 rekey=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=7190/7200
  dec: spi=471dfe2f esp=aes key=16 a6d6a25cd986860bcc502d58f32e99de
       ah=sha1 key=20 07d712156eaca28439fbe944e3a8c9af4c45166a
  enc: spi=8d568114 esp=aes key=16 b01c534b11792b856c1b95c78c4cad91
       ah=sha1 key=20 fe6a82177db6911b3203d1306969e5ddec8fd039
  dec:pkts/bytes=2/168, enc:pkts/bytes=10/1180
  npu_flag=03 npu_rgwy=172.16.200.3 npu_lgwy=172.16.200.1 npu_selid=4 dec_npuid=2 enc_npuid=2
```

<!-- page 3177 -->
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

<!-- page 3178 -->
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

<!-- page 3180 -->
## Securely exchange serial numbers between FortiGates connected with IPsec VPN

Serial numbers can be securely exchanged between FortiGates connected with IPsec VPN. This feature is supported in IKEv2, IKEv1 main mode, and IKEv1 aggressive mode. The exchange is only performed with participating FortiGates that have enabled the `exchange-fgt-device-id` setting under `config vpn ipsec` `phase1-interface`.

### Example

In this example, FortiGates A and B are in an HA cluster, so the serial numbers will not exchange after failover. The cluster is connected to FortiGate D through IPsec VPN.

**To securely exchange serial numbers between the FortiGates:**

**1.** Configure the IPsec settings on FortiGate A. **a.** Configure the phase 1 interface settings:

```
config vpn ipsec phase1-interface
    edit "to_FGTD"
        set interface "port1"
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set exchange-fgt-device-id enable
        set remote-gw 172.16.200.4
        set psksecret **********
    next
end
```

**b.** Configure the phase 2 interface settings:

```
config vpn ipsec phase2-interface
    edit "to_FGTD"
        set phase1name "to_FGTD"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set src-addr-type name
        set dst-addr-type name
        set src-name "to_FGTD_local"
        set dst-name "to_FGTD_remote"
    next
end
```

<!-- page 3181 -->
**2.** Configure the IPsec settings on FortiGate D. **a.** Configure the phase 1 interface settings:

```
config vpn ipsec phase1-interface
    edit "to_FGTA"
        set interface "port2"
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set exchange-fgt-device-id enable
        set remote-gw 172.16.200.1
        set psksecret **********
    next
end
```

**b.** Configure the phase 2 interface settings:

```
config vpn ipsec phase2-interface
    edit "to_FGTA"
        set phase1name "to_FGTA"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm
aes256gcm chacha20poly1305
        set src-addr-type name
        set dst-addr-type name
        set src-name "to_FGTA_local"
        set dst-name "to_FGTA_remote"
    next
end
```

**3.** Verify the peer serial numbers. **a.** On FortiGate A:

```
# diagnose vpn ike gateway list
vd: root/0
name: to_FGTD
version: 1
interface: port1 19
addr: 172.16.200.1:500 -> 172.16.200.4:500
tun_id: 172.16.200.4/::172.16.200.4
remote_location: 0.0.0.0
network-id: 0
created: 783s ago
peer-id: 172.16.200.4
peer-id-auth: no
peer-SN: FG181FTK19900083
IKE SA: created 1/1
                     established 1/1
                                      time 0/0/0 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 2 a8b2df203ef134e8/955fafbd10a04fa0
  direction: initiator
  status: established 783-783s ago = 0ms
  proposal: aes128-sha256
  key: 644db099e1178d1f-119fee3141f1e2a6
  lifetime/rekey: 86400/85316
  DPD sent/recv: 00000000/00000000
  peer-id: 172.16.200.4
```

<!-- page 3182 -->
**b.** On FortiGate D:

```
# diagnose vpn ike gateway list
vd: root/0
name: to_FGTA
version: 1
interface: port2 10
addr: 172.16.200.4:500 -> 172.16.200.1:500
tun_id: 172.16.200.1/::172.16.200.1
remote_location: 0.0.0.0
network-id: 0
created: 723s ago
peer-id: 172.16.200.1
peer-id-auth: no
peer-SN: FG200E4Q17904575
IKE SA: created 1/1
                     established 1/1
                                      time 10/10/10 ms
IPsec SA: created 0/0
  id/spi: 7 a8b2df203ef134e8/955fafbd10a04fa0
  direction: responder
  status: established 723-723s ago = 10ms
  proposal: aes128-sha256
  key: 644db099e1178d1f-119fee3141f1e2a6
  lifetime/rekey: 86400/85406
  DPD sent/recv: 00000000/00000000
  peer-id: 172.16.200.1
```

**4.** After an HA failover, verify that the peer serial numbers have not changed. **a.** On FortiGate B:

```
# diagnose vpn ike gateway
                            list
vd: root/0
name: to_FGTD
version: 2
interface: port1 19
addr: 172.16.200.1:500 -> 172.16.200.4:500
tun_id: 172.16.200.4/::172.16.200.4
remote_location: 0.0.0.0
network-id: 0
created: 104s ago
peer-id: 172.16.200.4
peer-id-auth: no
peer-SN: FG181FTK19900083
PPK: no
IKE SA: created 1/2
                     established 1/2
                                      time 0/0/0 ms
IPsec SA: created 1/2
                       established 1/2
                                        time 0/0/0 ms
  id/spi: 8 3aab6778ea613bcd/e28dd0a1251a2eb1
  direction: responder
  status: established 101-101s ago = 0ms
  proposal: aes128-sha256
  child: no
  SK_ei: c05f59ac726e4c3c-0d273aa8bf5dde35
  SK_er: 5be947724fbbd85b-d1e090a757823e6a
  SK_ai: 11f85a5c896a897f-2d7a551a91d5c1e2-63394ec02414ddb2-33598a09e77c8207
  SK_ar: 4291445e00062982-f7c5a848c9ada403-6ce7e4394e3a4fd5-bf2dc03492576cfc
  PPK: no
  message-id sent/recv: 12/3
  lifetime/rekey: 86400/86028
  DPD sent/recv: 00000000/00000000
  peer-id: 172.16.200.4
```

<!-- page 3183 -->
**b.** On FortiGate D:

```
# diagnose vpn ike gateway list
vd: root/0
name: to_FGTA
version: 2
interface: port2 10
addr: 172.16.200.4:500 -> 172.16.200.1:500
tun_id: 172.16.200.1/::172.16.200.1
remote_location: 0.0.0.0
network-id: 0
created: 132s ago
peer-id: 172.16.200.1
peer-id-auth: no
peer-SN: FG200E4Q17904575
PPK: no
IKE SA: created 1/2
                     established 1/2
                                      time 0/10500/21000 ms
IPsec SA: created 1/2
                       established 1/2
                                        time 0/10500/21000 ms
  id/spi: 9 3aab6778ea613bcd/e28dd0a1251a2eb1
  direction: initiator
  status: established 132-111s ago = 21000ms
  proposal: aes128-sha256
  child: no
  SK_ei: c05f59ac726e4c3c-0d273aa8bf5dde35
  SK_er: 5be947724fbbd85b-d1e090a757823e6a
  SK_ai: 11f85a5c896a897f-2d7a551a91d5c1e2-63394ec02414ddb2-33598a09e77c8207
  SK_ar: 4291445e00062982-f7c5a848c9ada403-6ce7e4394e3a4fd5-bf2dc03492576cfc
  PPK: no
  message-id sent/recv: 3/12
  lifetime/rekey: 86400/85988
  DPD sent/recv: 00000000/00000000
  peer-id: 172.16.200.1
```

<!-- page 3184 -->
**To retrieve the peer serial number in FortiManager:**

**1.** Add and authorize FortiGate A (see Adding online devices using Discover mode for more details). **2.** Go to *Device Manager > Device & Groups* and select the FortiGate A. **3.** Add the *IPsec VPN* widget (see Customizing the dashboard for more details). **4.** Open the developer tools in your browser and select the *Network* tab. **5.** Refresh the *IPsec VPN* widget. **6.** In the *Network* tab, there should be a JSON POST request that FortiManager will proxy request to the FortiGate for the IPsec API. The response should contain the peer serial number.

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

<!-- page 3185 -->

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

<!-- page 3186 -->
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

<!-- page 3187 -->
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

<!-- page 3188 -->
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

<!-- page 3189 -->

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

<!-- page 3190 -->
- If T4 recovers, T5 is deactivated and traffic switches to T4:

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

<!-- page 3191 -->
## Cross-validation for IPsec VPN

FortiOS supports a cross-validation mechanism for IPsec VPN, aimed at bolstering security and user authentication by mitigating the risk of unauthorized access and identity spoofing. This mechanism functions by cross-checking whether the username provided by the client matches the identity field specified in the peer certificate. The identity field, which could be an Othername, RFC 822 Name, or CN, serves as a unique identifier for the client.

```
config vpn ipsec phase1-interface
    edit <name>
        set cert-peer-username-validation {none | othername | rfc822name | cn}
        set cert-peer-username-strip {enable | disable}
    next
end
```

Validation can be enabled for IPsec VPN when the peer sends certificates for authentication and XAUTH, EAP, SAML, or `azure-ad-autoconnect` is used. Name matching is not case sensitive.

**To configure cross-validation for IPsec VPN:**

**1.** Configure IPsec VPN phase1:

```
config vpn ipsec phase1-interface
    edit "toclient"
        set type dynamic
        set interface "port8"
        set authmethod signature
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256
        set dpd on-idle
        set dhgrp 5
        set xauthtype auto
        set authusrgrp "vpnad01- ldap-group"
        set cert-peer-username-validation othername
        set cert-peer-username-strip enable
        set certificate "FTG-D"
    next
end
```

**2.** Configure IPsec VPN phase2:

```
  config vpn ipsec phase2-interface
     edit "toclient"
         set phase1name "toclient"
         set proposal aes128-sha256 aes256-sha256
         set dhcp-ipsec enable
    next
end
```

<!-- page 3192 -->
**3.** In FortiClient, input a username that corresponds with the identity in the certificate, such as *tester2*. **4.** Verify that the cross-validation succeeded and the tunnel is established:

```
# diagnose vpn ike gateway list
vd: root/0
name: toclient_0
version: 1
interface: port8 16
addr: 173.1.1.1:4500 -> 173.1.1.2:64917
tun_id: 173.1.1.2/::10.0.0.12
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 17s ago
xauth-user: tester2
2FA: no
peer-id: DC=com, DC=vpnfosqa, CN=Users, CN=tester2
peer-id-auth: yes
FortiClient UID: 43B7079E9D244365A91CB0F139EA470F
nat: peer
pending-queue: 0
IKE SA: created 1/1  established 1/1  time 20/20/20 ms
IPsec SA: created 1/2  established 1/2  time 0/95/190 ms
  id/spi: 26 df4fd267a4ba2093/a9161305effacd5a
  direction: responder
  status: established 17-17s ago = 20ms
  proposal: aes128-sha256
  key: 3cbdc74916c1b2aa-e00b39fda1b2e324
  QKD: no
  lifetime/rekey: 86400/86112
  DPD sent/recv: 00000000/00000002
  peer-id: DC=com, DC=vpnfosqa, CN=Users, CN=tester2
```

**5.** In FortiClient, input a username that does not correspond with the identity in the certificate, such as *tester1*. **6.** Verify that the cross-validation failed:

```
# diagnose debug application fnbamd -1
# diagnose debug enable
ike V=root:0:toclient:23: received p1 notify type INITIAL-CONTACT
ike V=root:0:toclient:23: received peer identifier DER_ASN1_DN 'DC=com, DC=vpnfosqa, CN=Users,
CN=tester2'
ike V=root:0:toclient:23: re-validate gw ID
ike V=root:0:toclient:23: gw validation OK
ike V=root:0:toclient:23: Validating X.509 certificate
[984] __ldap_next_state-State: Primary Group Query -> Done
[1982] ldap_copy_grp_list-copied CN=Domain Admins,CN=Users,DC=vpnfosqa,DC=com
[1982] ldap_copy_grp_list-copied CN=Administrators,CN=Builtin,DC=vpnfosqa,DC=com
[1982] ldap_copy_grp_list-copied CN=Domain Users,CN=Users,DC=vpnfosqa,DC=com
[626] fnbam_user_auth_group_match-req id: 2207758716938, server: vpnad01, local auth: 0, dn
match: 1
[580] __group_match-Check if vpnad01 is a group member
[586] __group_match-Group 'vpnad01- ldap-group' passed group matching
[589] __group_match-Add matched group 'vpnad01- ldap-group'(17)
[202] find_matched_usr_grps-Passed group matching
[2423] fnbamd_ldap_result-Result for ldap svr vpnad01 is SUCCESS
[626] fnbam_user_auth_group_match-req id: 2207758716938, server: vpnad01, local auth: 0, dn
match: 1
[580] __group_match-Check if vpnad01 is a group member
[586] __group_match-Group 'vpnad01- ldap-group' passed group matching
[589] __group_match-Add matched group 'vpnad01- ldap-group'(17)
[2431] fnbamd_ldap_result-Passed group matching
[239] fnbamd_comm_send_result-Sending result 0 (nid 0) for req 0x20208AC900A, len=2750
ike V=root:0:toclient_0:23: XAUTH 2207758716938 result FNBAM_SUCCESS
ike V=root:0:toclient_0: XAUTH succeeded for user "tester1" group "vpnad01- ldap-group" 2FA=no
[1254] fnbamd_rads_destroy-
ike V=root:0:toclient_0: client cert username validation failed. Input username [tester1] does
not match name [tester2@vpnfosqa.com] in client cert.
[1830] fnbamd_ldaps_destroy-
ike V=root:0:toclient_0: connection expiring due to client cert username validation failure
[442] fnbamd_ldap_auth_ctx_free-Freeing 'vpnad01' ctx
ike V=root:0:toclient_0: going to be deleted
```

<!-- page 3193 -->
