---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Security Profiles"
title: "VoIP solutions"
pages: [2905, 2942]
---

# VoIP solutions

<!-- page 2905 -->

You can configure VoIP profiles to allow SIP and SCCP traffic and to protect your network from SIP- and SCCP-based attacks.

FortiOS includes two preloaded VoIP profiles:

- *default*

- *strict*

You can customize these profiles, or you can create your own and add them to firewall policies that allow VoIP.

VoIP profiles cannot be used in NGFW policy-based mode. See NGFW policy on page 2135 for more information.

The following topics provide information about VoIP profiles:

- General use cases on page 2905

- NAT46 and NAT64 for SIP ALG on page 2909

- SIP message inspection and filtering on page 2917

- SIP ALG and SIP session helper on page 2923

- SIP ALG and one-to-one NAT mapping to each voice server in VIP range on page 2930

- SIP pinholes on page 2933

- SIP over TLS on page 2935

- Voice VLAN auto-assignment on page 2937

- Scanning MSRP traffic on page 2938

## General use cases

There are three scenarios in which the FortiOS session initiation protocol (SIP) solution is usually deployed:

**1.** The SIP server is in a private network that is protected from the internet by a FortiGate. **2.** The SIP clients are in a private network that is protected from the internet by a FortiGate. **3.** The SIP server is in a private network, such as a corporation's internal network or an ISP’s network, that is protected from the internet by a FortiGate. The SIP clients are in a remote private network, such as a SOHO network, and behind a NAT device that is not aware of SIP applications.

The following VIP, NAT, and HNT examples show configurations for these common scenarios.

### VIP

A FortiGate with SIP Application Layer Gateway (ALG) or SIP session helper protects the SIP server from the internet, while SIP phones from the internet need to register to the SIP server and establish calls through it.

<!-- page 2906 -->

A VIP needs to be configured for the SIP server, and the VIP must be applied in a firewall policy for the phones to send REGISTER messages through the FortiGate from port1 to port2.

Only one firewall policy needs to be configured for all SIP phones on both the internet and private network to register to the SIP server through port1 and set up SIP calls. This example assumes either SIP ALG or SIP session helper is enabled.

**To configure the VIP for the SIP server:**

```
config firewall vip
    edit "VIP_for_SIP_Server"
        set extip 172.20.120.50
        set extintf "port1"
        set mappedip "10.11.101.50"
    next
end
```

**To configure the firewall policy:**

```
config firewall policy
    edit 1
        set srcintf "port1"
        set dstintf "port2"
        set srcaddr "all"
        set dstaddr "VIP_for_SIP_Server"
        set action accept
        set schedule "always"
        set service "SIP"
    next
end
```

Setting `service` to `SIP` and not `all` in the firewall policy can improve protection by restricting the data traffic passing through the FortiGate to the SIP call traffic only.

### NAT

A FortiGate with SIP ALG or SIP session helper protects the SIP phones and the internal network from the internet, while SIP phones in the internal network need to register to the SIP server installed on the internet and establish calls through it.

<!-- page 2907 -->

One firewall policy needs to be configured with NAT enabled for SIP phones to send REGISTER messages through the FortiGate from port2 to port1. This example assumes either SIP ALG or SIP session helper is enabled.

**To configure the firewall policy:**

```
config firewall policy
    edit 1
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "SIP"
        set nat enable
    next
end
```

### HNT

A FortiGate with SIP ALG protects the SIP server from the internet, while SIP phones are in remote private networks behind NAT devices that are not aware of the SIP application.

In this example, the SIP server is located in an ISP's service cloud that is protected by the FortiGate SIP ALG, and the SIP phones are installed in the home networks of the ISP's customers.

<!-- page 2908 -->

The SIP messages traversing the remote NAT devices might have their IP addresses translated by the NAT device at the network layer, but untranslated at the SIP application layer because those NAT devices are not aware of the SIP applications. This causes problems in a SIP session initiated process. Special configurations for the hosted NAT traversal (HNT) are required to resolve this issue.

**To configure the FortiGate with HNT support for SIP phones A and B to set up calls with each other:**

**1.** Identify port1 as the external interface:

```
config system interface
    edit "port1"
        set external enable
    next
end
```

**2.** Configure the VIP for the SIP server:

```
config firewall vip
    edit "VIP_for_SIP_Server"
        set extip 10.21.101.10
        set extintf "port1"
        set mappedip "10.30.120.20"
    next
end
```

**3.** Configure a VoIP profile with HNT enabled:

```
config voip profile
    edit "hnt"
        config sip
            set hosted-nat-traversal enable
            set hnt-restrict-source-ip enable
        end
    next
end
```

<!-- page 2909 -->
`hosted-nat-traversal` must be enabled. `hnt-restrict-source-ip` does not have to be enabled, but can be enabled to restrict the RTP packets’ source IP to be the same as the SIP packets’ source IP.

**4.** Apply the VoIP profile and VIP in a firewall policy for phone A and B to register and set up SIP calls through the FortiGate and SIP server:

```
config firewall policy
    edit 1
        set srcintf "port1"
        set dstintf "port2"
        set srcaddr "all"
        set dstaddr "VIP_for_SIP_Server"
        set action accept
        set schedule "always"
        set service "SIP"
        set utm-status enable
        set voip-profile "hnt"
        set nat enable
    next
end
```

`nat` must be enabled in the firewall policy.

## NAT46 and NAT64 for SIP ALG

NAT46 and NAT64 are supported for SIP ALG. A mix of IPv4 and IPv6 networks can use SIP ALG, allowing for proper call handling.

### NAT46 example

In this example, SIP phones on the internal network use IPv4, and the SIP server on an external network uses IPv6. NAT46 is used with SIP ALG to allow for seamless communication. A VoIP profile, `sip`, has already been created.

<!-- page 2910 -->

**To configure the FortiGate:**

**1.** Configure a firewall VIP with NAT46 enabled:

```
config firewall vip
    edit "vip46_server_asterisk"
        set extip 10.1.100.100
        set nat44 disable
        set nat46 enable
        set extintf "port1"
        set ipv6-mappedip 2000:172:16:200::44
    next
end
```

**2.** Configure an IPv6 pool:

```
config firewall ippool6
    edit "client_server_nat46"
        set startip 2000:172:16:200::200
        set endip 2000:172:16:200::207
        set nat46 enable
    next
end
```

**3.** Configure a firewall policy:

```
config firewall policy
    edit 1
        set name "policy46-1"
        set srcintf "port1"
        set dstintf "port9"
        set action accept
        set nat46 enable
        set srcaddr "all"
        set dstaddr "vip46_server_asterisk"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set voip-profile "sip"
        set logtraffic all
        set auto-asic-offload disable
        set ippool enable
        set poolname6 "client_server_nat46"
    next
end
```

<!-- page 2911 -->
**To check the SIP calls and session lists when the phones are registering to the SIP server:**

**1.** View the SIP proxy SIP calls:

```
# diagnose sys sip-proxy calls
sip calls
  vdom 3 (vdom1) vrf 0 call 7f64bf044b00
    call-id: 1513782757
    txn 7f64bf048f00 (REGISTER)
      cseq 2 dir 0 state 5 status 200 expiry 868 HA 0
      i_session: 7f64bf045e00
                               r_session: 7f64bf045e00
      register: present
      from: sip:2002@10.1.100.100
      to: sip:2002@10.1.100.100
      src: 10.1.100.22:5060
      dst: [2000:172:16:200::44]:5060
  vdom 3 (vdom1) vrf 0 call 7f64bf076700
    call-id: 1490871789
    txn 7f64bf047a00 (REGISTER)
      cseq 2 dir 0 state 5 status 200 expiry 861 HA 0
      i_session: 7f64bf045000
                               r_session: 7f64bf045000
      register: present
      from: sip:2001@10.1.100.100
      to: sip:2001@10.1.100.100
      src: 10.1.100.11:5060
      dst: [2000:172:16:200::44]:5060
```

**2.** View the IPv4 session list:

```
# diagnose sys session list
orgin->sink: org pre->post, reply pre->post dev=9->52/52->9 gwy=10.1.100.100/10.1.100.11
hook=pre dir=org act=noop 10.1.100.11:5060->10.1.100.100:5060(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.100:5060->10.1.100.11:5060(0.0.0.0:0)
peer=2000:172:16:200::203:65476->2000:172:16:200::44:5060 naf=1
hook=pre dir=org act=noop 2000:172:16:200::203:65476->2000:172:16:200::44:5060(:::0)
hook=post dir=reply act=noop 2000:172:16:200::44:5060->2000:172:16:200::203:65476(:::0)
orgin->sink: org pre->post, reply pre->post dev=9->52/52->9 gwy=10.1.100.100/10.1.100.22
hook=pre dir=org act=noop 10.1.100.22:5060->10.1.100.100:5060(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.100:5060->10.1.100.22:5060(0.0.0.0:0)
peer=2000:172:16:200::200:65476->2000:172:16:200::44:5060 naf=1
hook=pre dir=org act=noop 2000:172:16:200::200:65476->2000:172:16:200::44:5060(:::0)
hook=post dir=reply act=noop 2000:172:16:200::44:5060->2000:172:16:200::200:65476(:::0)
```

**3.** View the IPv4 expectation session list:

```
# diagnose sys session list expectation
orgin->sink: org pre->post, reply pre->post dev=9->0/52->0 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 10.1.100.100:0->10.1.100.11:5060(0.0.0.0:0)
hook=pre dir=org act=noop 0.0.0.0:0->0.0.0.0:0(0.0.0.0:0)
peer=:::0->:::0 naf=2
orgin->sink: org pre->post, reply pre->post dev=9->0/52->0 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 10.1.100.100:0->10.1.100.22:5060(0.0.0.0:0)
hook=pre dir=org act=noop 0.0.0.0:0->0.0.0.0:0(0.0.0.0:0)
peer=:::0->:::0 naf=2
```

<!-- page 2912 -->
**4.** View the IPv6 session list:

```
# diagnose sys session6 list
hook=pre dir=org act=noop 2000:172:16:200::203:65476->2000:172:16:200::44:5060(:::0)
hook=post dir=reply act=noop 2000:172:16:200::44:5060->2000:172:16:200::203:65476(:::0)
peer=10.1.100.100:5060->10.1.100.11:5060 naf=2
hook=pre dir=org act=noop 10.1.100.11:5060->10.1.100.100:5060(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.100:5060->10.1.100.11:5060(0.0.0.0:0)
hook=pre dir=org act=noop 2000:172:16:200::200:65476->2000:172:16:200::44:5060(:::0)
hook=post dir=reply act=noop 2000:172:16:200::44:5060->2000:172:16:200::200:65476(:::0)
peer=10.1.100.100:5060->10.1.100.22:5060 naf=2
hook=pre dir=org act=noop 10.1.100.22:5060->10.1.100.100:5060(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.100:5060->10.1.100.22:5060(0.0.0.0:0)
```

**5.** View the IPv6 expectation session list:

```
# diagnose sys session6 list expectation
orgin->sink: org pre->post, reply pre->post dev=17->0/52->0
hook=post dir=org act=noop 2000:172:16:200::44:0->2000:172:16:200::200:65476(:::0)
hook=pre dir=org act=noop :::0->:::0(:::0)
peer=10.1.100.100:0->10.1.100.22:5060 naf=1
orgin->sink: org pre->post, reply pre->post dev=17->0/52->0
hook=post dir=org act=noop 2000:172:16:200::44:0->2000:172:16:200::203:65476(:::0)
hook=pre dir=org act=noop :::0->:::0(:::0)
peer=10.1.100.100:0->10.1.100.11:5060 naf=1
```

**To check the SIP calls and session lists when one phone is calling another phone:**

**1.** View the SIP proxy SIP calls:

```
# diagnose sys sip-proxy calls
sip calls
  vdom 3 (vdom1) vrf 0 call 7f64bf057a00
    call-id: 217ac4733f80ac766c7e0f3a69d317a1@[2000:172:16:200::44]:5060
    txn 7f64bf038800 (INVITE)
      cseq 103 dir 1 state 11 status 200 expiry 252 HA 0
      i_session: 7f64bf036500
                               r_session: 7f64bf036500
      register: not-present
      contact[0]:
                   factory 7f64bf057900/4 expectation 7f64bf02cf00/2 session 7f64bf036500
      contact[1]:
                   factory 7f64bf057700/3 expectation 7f64bf02ca00/3 session 7f64bf036500
      from: sip:2001@[2000:172:16:200::44]
      to: sip:2002@[2000:172:16:200::200]:65476;o=10.1.100.22;line=28c59e086cac7c9
      src: [2000:172:16:200::44]:5060
      dst: 10.1.100.22:5060
  vdom 3 (vdom1) vrf 0 call 7f64bf057a00
    call-id: 217ac4733f80ac766c7e0f3a69d317a1@[2000:172:16:200::44]:5060
    txn 7f64bf038100 (INVITE)
      cseq 102 dir 1 state 11 status 200 expiry 252 HA 0
      i_session: 7f64bf036500
                               r_session: 7f64bf036500
      register: not-present
      contact[0]:
                   factory 7f64bf057900/4 expectation 7f64bf02cf00/2 session 7f64bf036500
      contact[1]:
                   factory 7f64bf057700/3 expectation 7f64bf02ca00/3 session 7f64bf036500
      from: sip:2001@[2000:172:16:200::44]
      to: sip:2002@[2000:172:16:200::200]:65476;o=10.1.100.22;line=28c59e086cac7c9
      src: [2000:172:16:200::44]:5060
      dst: 10.1.100.22:5060
  vdom 3 (vdom1) vrf 0 call 7f64bf057600
    call-id: 1876706695
    txn 7f64bf037300 (REGISTER)
      cseq 2 dir 0 state 5 status 200 expiry 856 HA 0
      i_session: 7f64bf036500
                               r_session: 7f64bf036500
      register: present
      from: sip:2002@10.1.100.100
      to: sip:2002@10.1.100.100
      src: 10.1.100.22:5060
      dst: [2000:172:16:200::44]:5060
  vdom 3 (vdom1) vrf 0 call 7f64bf057400
    call-id: 1372246794
    txn 7f64bf035e00 (REGISTER)
      cseq 2 dir 0 state 5 status 200 expiry 853 HA 0
      i_session: 7f64bf035000
                               r_session: 7f64bf035000
      register: present
      from: sip:2001@10.1.100.100
      to: sip:2001@10.1.100.100
      src: 10.1.100.11:5060
      dst: [2000:172:16:200::44]:5060
  vdom 3 (vdom1) vrf 0 call 7f64bf057800
    call-id: 16530657
    txn 7f64bf038f00 (INVITE)
      cseq 102 dir 1 state 11 status 200 expiry 252 HA 0
      i_session: 7f64bf035000
                               r_session: 7f64bf035000
      register: not-present
      contact[0]:
                   factory 7f64bf057900/4 expectation 7f64bf02cc80/2 session 7f64bf035000
      contact[1]:
                   factory 7f64bf057500/3 expectation 7f64bf02c780/3 session 7f64bf035000
      from: sip:2002@[2000:172:16:200::44]
      to: sip:2001@[2000:172:16:200::44]
      src: [2000:172:16:200::44]:5060
      dst: 10.1.100.11:5060
  vdom 3 (vdom1) vrf 0 call 7f64bf057800
    call-id: 16530657
    txn 7f64bf037a00 (INVITE)
      cseq 21 dir 0 state 11 status 200 expiry 252 HA 0
      i_session: 7f64bf035000
                               r_session: 7f64bf035000
      register: not-present
      contact[0]:
                   factory 7f64bf057500/3 expectation 7f64bf02c780/3 session 7f64bf035000
      contact[1]:
                   factory 7f64bf057900/4 expectation 7f64bf02cc80/2 session 7f64bf035000
      from: sip:2001@10.1.100.100
      to: sip:2002@10.1.100.100
      src: 10.1.100.11:5060
      dst: [2000:172:16:200::44]:5060
```

<!-- page 2914 -->
**2.** View the IPv6 session list:

```
# diagnose sys session6 list
hook=pre dir=org act=noop 2000:172:16:200::203:17078->2000:172:16:200::44:17090(:::0)
hook=post dir=reply act=noop 2000:172:16:200::44:17090->2000:172:16:200::203:17078(:::0)
peer=10.1.100.100:17090->10.1.100.11:17078 naf=2
hook=pre dir=org act=noop 2000:172:16:200::200:17078->2000:172:16:200::44:17082(:::0)
hook=post dir=reply act=noop 2000:172:16:200::44:17082->2000:172:16:200::200:17078(:::0)
peer=10.1.100.100:17082->10.1.100.22:17078 naf=2
hook=pre dir=org act=noop 10.1.100.22:17078->10.1.100.100:17082(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.100:17082->10.1.100.22:17078(0.0.0.0:0)
hook=pre dir=org act=noop 2000:172:16:200::203:65476->2000:172:16:200::44:5060(:::0)
hook=post dir=reply act=noop 2000:172:16:200::44:5060->2000:172:16:200::203:65476(:::0)
peer=10.1.100.100:5060->10.1.100.11:5060 naf=2
hook=pre dir=org act=noop 10.1.100.11:5060->10.1.100.100:5060(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.100:5060->10.1.100.11:5060(0.0.0.0:0)
hook=pre dir=org act=noop 2000:172:16:200::200:65476->2000:172:16:200::44:5060(:::0)
hook=post dir=reply act=noop 2000:172:16:200::44:5060->2000:172:16:200::200:65476(:::0)
peer=10.1.100.100:5060->10.1.100.22:5060 naf=2
hook=pre dir=org act=noop 10.1.100.22:5060->10.1.100.100:5060(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.100:5060->10.1.100.22:5060(0.0.0.0:0)
```

**3.** View the IPv6 expectation session list:

```
# diagnose sys session6 list expectation
hook=post dir=org act=noop 2000:172:16:200::44:0->2000:172:16:200::203:65476(:::0)
hook=pre dir=org act=noop :::0->:::0(:::0)
peer=10.1.100.100:0->10.1.100.11:5060 naf=1
```

**4.** View the IPv4 session list:

```
# diagnose sys session list
orgin->sink: org pre->post, reply pre->post dev=9->52/52->9 gwy=10.1.100.100/10.1.100.22
hook=pre dir=org act=noop 10.1.100.22:17078->10.1.100.100:17082(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.100:17082->10.1.100.22:17078(0.0.0.0:0)
peer=2000:172:16:200::200:17078->2000:172:16:200::44:17082 naf=1
hook=pre dir=org act=noop 2000:172:16:200::200:17078->2000:172:16:200::44:17082(:::0)
hook=post dir=reply act=noop 2000:172:16:200::44:17082->2000:172:16:200::200:17078(:::0)
orgin->sink: org pre->post, reply pre->post dev=9->52/52->9 gwy=10.1.100.100/10.1.100.22
hook=pre dir=org act=noop 10.1.100.22:5060->10.1.100.100:5060(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.100:5060->10.1.100.22:5060(0.0.0.0:0)
peer=2000:172:16:200::200:65476->2000:172:16:200::44:5060 naf=1
hook=pre dir=org act=noop 2000:172:16:200::200:65476->2000:172:16:200::44:5060(:::0)
hook=post dir=reply act=noop 2000:172:16:200::44:5060->2000:172:16:200::200:65476(:::0)
orgin->sink: org pre->post, reply pre->post dev=9->52/52->9 gwy=10.1.100.100/10.1.100.11
hook=pre dir=org act=noop 10.1.100.11:5060->10.1.100.100:5060(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.100:5060->10.1.100.11:5060(0.0.0.0:0)
peer=2000:172:16:200::203:65476->2000:172:16:200::44:5060 naf=1
hook=pre dir=org act=noop 2000:172:16:200::203:65476->2000:172:16:200::44:5060(:::0)
hook=post dir=reply act=noop 2000:172:16:200::44:5060->2000:172:16:200::203:65476(:::0)
```

<!-- page 2915 -->
**5.** View the IPv4 expectation session list:

```
# diagnose sys session list expectation
orgin->sink: org pre->post, reply pre->post dev=9->0/52->0 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 10.1.100.100:0->10.1.100.11:5060(0.0.0.0:0)
hook=pre dir=org act=noop 0.0.0.0:0->0.0.0.0:0(0.0.0.0:0)
peer=:::0->:::0 naf=2
orgin->sink: org pre->post, reply pre->post dev=9->0/52->0 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 10.1.100.100:0->10.1.100.22:17078(0.0.0.0:0)
peer=:::0->:::0 naf=2
orgin->sink: org pre->post, reply pre->post dev=9->0/52->0 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 10.1.100.100:0->10.1.100.22:17079(0.0.0.0:0)
peer=:::0->:::0 naf=2
orgin->sink: org pre->post, reply pre->post dev=9->0/52->0 gwy=0.0.0.0/0.0.0.0
hook=post dir=org act=noop 10.1.100.22:0->10.1.100.100:17083(0.0.0.0:0)
peer=2000:172:16:200::200:17085->2000:172:16:200::44:17903 naf=1
```

### Log messages

When the phones are registering to the SIP server:

```
date=2022-02-17 time=16:44:47 eventtime=1645145087805236720 tz="-0800" logid="0814044032"
type="utm" subtype="voip" eventtype="voip" level="information" vd="vdom1" session_id=924 epoch=0
event_id=9 srcip=10.1.100.11 src_port=5060 dstip=2000:172:16:200::44 dst_port=5060 proto=17 src_
int="port1" dst_int="port9" policy_id=1 profile="sip" voip_proto="sip" kind="register"
action="permit" status="authentication-required" duration=0 dir="session_origin" call_
id="1868762230" from="sip:2001@10.1.100.100" to="sip:2001@10.1.100.100"
```

When one phone is calling another phone:

<!-- page 2916 -->

```
date=2022-02-17 time=16:44:53 eventtime=1645145093351288241 tz="-0800" logid="0814044032"
type="utm" subtype="voip" eventtype="voip" level="information" vd="vdom1" session_id=924 epoch=0
event_id=11 srcip=10.1.100.11 src_port=5060 dstip=2000:172:16:200::44 dst_port=5060 proto=17 src_
int="port1" dst_int="port9" policy_id=1 profile="sip" voip_proto="sip" kind="call" action="permit"
status="start" duration=0 dir="session_origin" call_id="133636365" from="sip:2001@10.1.100.100"
to="sip:2002@10.1.100.100"
```

### NAT64 example

In this example, SIP phones on the internal network use IPv6, and the SIP server on an external network uses IPv4. NAT64 is used with SIP ALG to allow for seamless communication. A VoIP profile, `sip`, has already been created.

**To configure the FortiGate:**

**1.** Configure a firewall VIP with NAT64 enabled:

```
config firewall vip
    edit "vip64-1-asterisk"
        set extip 2000:10:1:100::100
        set nat66 disable
        set nat64 enable
        set ipv4-mappedip 172.16.200.44
    next
end
```

**2.** Configure an IP pool:

```
config firewall ippool
    edit "client_server_nat46"
        set startip 172.16.200.2
        set endip 172.16.200.3
        set nat64 enable
    next
end
```

**3.** Configure a firewall policy:

```
config firewall policy
    edit 1
        set name "policy64-1"
        set srcintf "port1"
        set dstintf "port9"
        set action accept
        set nat64 enable
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "vip64-1-asterisk"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set voip-profile "sip"
        set logtraffic all
        set auto-asic-offload disable
        set ippool enable
        set poolname "client_server_nat64"
    next
end
```

<!-- page 2917 -->
## SIP message inspection and filtering

There are two types of VoIP profiles that can be configured:

```
config voip profile
    edit <name>
        set feature-set {ips | voipd}
    next
end
```

| `feature-set {ips \| voipd}` | Set the inspection feature set. • `ips`: use the IPS Engine feature set for the `ips-voip-filter` firewall policy option. • `voipd`: use the SIP ALG feature set for `voip-profile` firewall policy option. |
|---|---|

SIP ALG provides users with security features to inspect and control SIP messages that are transported through the FortiGate, including:

- Verifying the SIP message syntax.

- Blocking particular types of SIP requests.

- Restricting the rate of particular SIP requests.

Proxy-based SIP ALG (`feature-set voipd`) is also able to handle features such as pin hole creation and NAT that flow-based SIP inspection cannot. Flow-based SIP (`feature-set ips`) can handle features such as MSRP decoding and scanning that proxy-based SIP ALG cannot.

The two VoIP profile types can be configured separately or at the same time on a firewall policy:

```
config firewall policy
    edit 1
        set voip-profile "voip_sip_alg"
        set ips-voip-filter "voip_sip_ips"
    next
end
```

<!-- page 2918 -->
Where:

- `voip-profile` can select a `voip-profile` with `feature-set voipd`.

- `ips-voip-filter` can select a `voip-profile` with `feature-set ips`.

The IPS-based VoIP profile (`ips-voip-filter`) allows flow-based SIP to complement SIP ALG while working together.

When both SIP ALG and SIP IPS are used and configured with same block rules, SIP IPS will take priority and do the blocking.

Unlike previous versions (7.0 and 7.2.0-7.2.4) where the firewall policy’s inspection mode determines whether the SIP traffic is scanned by SIP ALG or flow-based SIP, the inspection mode does not matter in this version. A `voipd`-based VoIP profile will activate SIP ALG inspection, while an `ips`-based VoIP profile will activate IPS-based SIP inspection. A `voip-profile` can be selected regardless of the `inspection-mode` used in the firewall policy.

For more information about the difference between SIP ALG and the SIP session helper, see SIP ALG and SIP session helper on page 2923.

### Example

In this example, SIP ALG is required for pinhole creation, handling NAT, and controlling SIP messages that requires flow-based SIP. The administrator needs to configure two SIP profiles, one with each feature set (`voipd` and `ips`), and apply these SIP profiles in the same firewall policy.

**To configure SIP ALG with SIP IPS:**

**1.** Configure the VoIP profiles:

```
config voip profile
    edit "voip_sip_alg"
        set feature-set voipd
        set comment "sip_alg_simple"
        config sip
            set log-violations enable
            set log-call-summary enable
        end
    next
    edit "voip_sip_ips"
        set feature-set ips
        set comment "ips_voip_blocking"
        config sip
            set block-invite enable
            set log-violations enable
        end
    next
end
```

<!-- page 2919 -->
**2.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port1"
        set dstintf "port9"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ips-sensor "g-default"
        set voip-profile "voip_sip_alg"
        set ips-voip-filter "voip_sip_ips"
        set logtraffic all
        set nat enable
    next
end
```

**To verify the SIP proxy SIP calls:**

**1.** Verify the register request:

```
# diagnose sys sip-proxy calls
sip calls
  vdom 1 (vdom1) vrf 0 call 7f2b99828300
    call-id: 619216389
    txn 7f2b998ad600 (REGISTER)
      cseq 2 dir 0 state 5 status 200 expiry 527 HA 0
      i_session: 7f2b998aac00
                               r_session: 7f2b998aac00
      register: present
      from: sip:2001@172.16.200.44
      to: sip:2001@172.16.200.44
      src: 10.1.100.11:5060
      dst: 172.16.200.44:5060
```

**2.** Verify the invite request:

<!-- page 2920 -->

```
# diagnose sys sip-proxy calls
sip calls
  vdom 1 (vdom1) vrf 0 call 7f2b99828300
    call-id: 619216389
    txn 7f2b998ad600 (REGISTER)
      cseq 2 dir 0 state 5 status 200 expiry 316 HA 0
      i_session: 7f2b998aac00
                               r_session: 7f2b998aac00
      register: present
      from: sip:2001@172.16.200.44
      to: sip:2001@172.16.200.44
      src: 10.1.100.11:5060
      dst: 172.16.200.44:5060
```

**Sample logs**

Register request:

```
date=2023-01-13 time=09:46:03 eventtime=1673631963477298677 tz="-0800" logid="0814044032"
type="utm" subtype="voip" eventtype="voip" level="information" vd="vdom1" session_id=17092 epoch=0
event_id=1 srcip=10.1.100.11 src_port=5060 dstip=172.16.200.44 dst_port=5060 proto=17 src_
int="port1" dst_int="port9" policy_id=1 profile="voip_sip_alg" voip_proto="sip" kind="register"
action="permit" status="succeeded" duration=0 dir="session_origin" call_id="619216389"
from="sip:2001@172.16.200.44" to="sip:2001@172.16.200.44"
```

Invite request:

```
date=2023-01-13 time=09:54:43 eventtime=1673632484065549240 tz="-0800" logid="0814044033"
type="utm" subtype="voip" eventtype="voip" level="notice" vd="vdom1" session_id=17092 epoch=0
event_id=0 srcip=10.1.100.11 src_port=5060 dstip=172.16.200.44 dst_port=5060 proto=17 src_
int="port1" dst_int="port9" policy_id=1 profile="voip_sip_ips" voip_proto="sip" kind="call"
action="block" status="N/A" reason="block-request" duration=0 dir="session_reverse" message_
type="request" request_name="INVITE" call_id="1967779864" count=0 from="<sip:2001@172.16.200.44>"
to="<sip:2002@172.16.200.44>" attackid=50083 attack="SIP.Invite.Method"
```

### SIP message syntax inspection

For syntax verification, the following attributes are available for configuration in the VoIP profile to determine what action is taken when a specific syntax error or attack based on invalid syntax is detected. For example, the action can be set to pass or discard it.

```
malformed-request-line
malformed-header-via
malformed-header-from
malformed-header-to
malformed-header-call-id
malformed-header-cseq
malformed-header-rack
malformed-header-rseq
malformed-header-contact
malformed-header-record-route
malformed-header-route
malformed-header-expires
malformed-header-content-type
malformed-header-content-length
malformed-header-max-forwards
malformed-header-allow
malformed-header-p-asserted-identity
malformed-header-sdp-v
malformed-header-sdp-o
malformed-header-sdp-s
malformed-header-sdp-i
malformed-header-sdp-c
malformed-header-sdp-b
malformed-header-sdp-z
malformed-header-sdp-k
malformed-header-sdp-a
malformed-header-sdp-t
malformed-header-sdp-r
malformed-header-sdp-m
malformed-header-no-require*
malformed-header-no-proxy-require*
```

<!-- page 2921 -->
`*` = only available in flow mode

### SIP message blocking

The following options are available in the VoIP profile to block SIP messages:

```
block-long-lines
block-unknown
block-ack
block-bye
block-cancel
block-info
block-invite
block-message
block-notify
block-options
block-prack
block-publish
block-refer
block-register
block-subscribe
block-update
block-geo-red-options**
```

`**` = only available in proxy mode

### SIP message rate limiting

The rate of certain types of SIP requests that are passing through the SIP ALG can be restricted:

<!-- page 2922 -->

```
register-rate
invite-rate
subscribe-rate
message-rate
notify-rate
refer-rate
update-rate
options-rate
ack-rate
prack-rate
info-rate
publish-rate
bye-rate
cancel-rate
```

Additionally, flow-based SIP supports the following rate tracking features:

```
register-rate-track none
invite-rate-track none
subscribe-rate-track none
message-rate-track none
notify-rate-track none
refer-rate-track none
update-rate-track none
options-rate-track none
ack-rate-track none
prack-rate-track none
info-rate-track none
publish-rate-track none
bye-rate-track none
cancel-rate-track none
```

### Call-Id and Content-Type regex

When the `ips` VoIP profile feature set is selected, options for Call-Id and Content-Type header values can be configured.

```
config voip profile
    edit <name>
        config sip
            set call-id-regex <string>
            set call-id-regex <string>
        end
    next
end
```

| `call-id-regex <string>` | Enter a validation PCRE regular expression for the Call-Id header value. |
|---|---|
| `call-id-regex <string>` | Enter a validation PCRE regular expression for the Content-Type header value. |

<!-- page 2923 -->

## SIP ALG and SIP session helper

The SIP session helper is a legacy solution that provides basic support for SIP calls passing through the FortiGate by opening SIP and RTP pinholes, and by performing NAT of the addresses in SIP messages.

SIP Application Layer Gateway (ALG) provides the same basic SIP support as the SIP session helper. In addition, SIP ALG provides a wide range of features that protect your network from SIP attacks, apply rate limiting to SIP sessions, check the syntax of SIP and SDP content of SIP messages, and provide detailed logging and reporting of SIP activity.

By default, all SIP traffic is processed by the SIP ALG. If the policy that accepts the SIP traffic includes a VoIP profile, the SIP traffic is processed by that profile. If the policy does not include a VoIP profile, the SIP traffic is processed by the SIP ALG using the default VoIP profile.

**To change between SIP ALG mode and SIP session helper mode:**

```
config system settings
    set default-voip-alg-mode {proxy-based | kernel-helper-based}
end
```

| `default-voip-alg-mode` `{proxy-based \| kernel-` `helper-based}` | Set how the FortiGate handles VoIP traffic when a policy that accepts the traffic does not include a VoIP profile. • `proxy-based`: use SIP ALG to process SIP traffic (default). • `kernel-helper-based`: use the SIP session helper to process SIP traffic. |
|---|---|

The `default-voip-alg-mode` setting works together with the VoIP profile configured in a firewall policy to determine whether SIP ALG, SIP ALG with IPS SIP, or the SIP session helper are used to process the SIP traffic. The following firewall policy settings correspond to the VoIP profiles (see also SIP message inspection and filtering on page 2917).

```
config firewall policy
    edit <id>
        set voip-profile <voipd-based_profile>
        set ips-voip-filter <ips-based_profile>
    next
end
```

The following table explains the results of configuring different combinations of the preceding settings.

| **Firewall policy setting** | **Default VoIP ALG mode setting** |
|---|---|

| **voip-profile** | **ips-voip-filter** | **kernel-helper-based** | **proxy-based** |
|---|---|---|---|
| Yes | Yes | SIP ALG + IPS SIP | SIP ALG + IPS SIP |
| Yes | No | SIP ALG | SIP ALG |
| No | Yes | SIP ALG + IPS SIP | SIP ALG + IPS SIP |
| No | No | SIP session helper | SIP ALG |

<!-- page 2924 -->

### SIP ALG configurations

SIP ALG can be enabled in several ways. The following configuration examples demonstrate different settings.

### Example 1

In this example, a `voipd`-based profile is configured and applied to a firewall policy. The `default-voip-alg-mode` remains as the default setting (`proxy-based`).

**To configure SIP ALG:**

**1.** Configure the default VoIP ALG mode:

```
config system settings
    set default-voip-alg-mode proxy-based
end
```

**2.** Configure the VoIP profile:

```
config voip profile
    edit "sip-alg-profile"
        set feature-set voipd
        config sip
            set status enable
        end
    next
end
```

**3.** Configure the firewall policy:

```
config firewall policy
    edit 0
        set name "VoIP-Proxy"
        set utm-status enable
        set voip-profile "sip-alg-profile"
    next
end
```

### Example 2

In this example, the `default-voip-alg-mode` is set to `kernel-helper-based`. A VoIP profile (VoIP-Proxy) has SIP enabled and is applied to a firewall policy.

**To configure SIP ALG:**

**1.** Configure the default VoIP ALG mode:

```
config system settings
    set default-voip-alg-mode kernel-helper-based
end
```

<!-- page 2925 -->
**2.** Configure the VoIP profile:

```
config voip profile
    edit "sip-alg-profile"
        set feature-set voipd
        config sip
            set status enable
        end
    next
end
```

**3.** Configure the firewall policy:

```
config firewall policy
    edit 0
        set name "VoIP-Proxy"
        set utm-status enable
        set voip-profile "sip-alg-profile"
    next
end
```

### Example 3

In this example, no VoIP profile is selected in the firewall policy. However, the `default-voip-alg-mode` is set to `proxy-based`. The default `voip-profile` is implicitly applied.

**To configure SIP ALG to implicitly use the default VoIP profile:**

**1.** Configure the default VoIP ALG mode:

```
config system settings
    set default-voip-alg-mode proxy-based
end
```

**2.** Configure the firewall policy:

```
config firewall policy
    edit 0
        set name "VoIP-Proxy"
        set utm-status enable
        set voip-profile ""
    next
end
```

### SIP session helper configurations

In some instances, SIP providers may recommend that customers disable SIP ALG on their edge firewall. This is how you can disable SIP ALG and enable the SIP session helper.

<!-- page 2926 -->

### Example 1

In this example, the `default-voip-alg-mode` is set to `kernel-helper-based`, and a VoIP profile is not applied in a firewall policy. Session helper 13 is enabled by default.

**To configure the SIP session helper:**

**1.** Configure the default VoIP ALG mode:

```
config system settings
    set default-voip-alg-mode kernel-helper-based
end
```

**2.** Configure the firewall policy:

```
config firewall policy
    edit 0
        set name "VoIP-session-helper"
        set utm-status enable
        set voip-profile ""
    next
end
```

**3.** Configure the session helper:

```
config system session-helper
    edit 13
        set name sip
        set protocol 17
        set port 5060
    next
end
```

### Example 2

In this example, the `default-voip-alg-mode` is set to either `proxy-based` or `kernel-helper-based`. A VoIP profile that has SIP disabled is applied to the firewall policy.

**To configure the SIP session helper:**

**1.** Configure the default VoIP ALG mode:

```
config system settings
    set default-voip-alg-mode {proxy-based | kernel-helper-based}
end
```

**2.** Configure the VoIP profile:

```
config voip profile
    edit "sip-disabled-profile"
        set feature-set voipd
        config sip
            set status disable
        end
    next
end
```

<!-- page 2927 -->
**3.** Configure the firewall policy:

```
config firewall policy
    edit 0
        set name "VoIP-session-helper"
        set utm-status enable
        set voip-profile "sip-disabled-profile"
    next
end
```

**4.** Configure the session helper:

```
config system session-helper
    edit 13
        set name sip
        set protocol 17
        set port 5060
    next
end
```

### Example 3

In certain scenarios, especially when advised by your SIP provider, it may be necessary to disable the SIP ALG and SIP session helper to ensure proper SIP traffic handling and avoid call issues.

**To disable the SIP ALG and SIP session helper from managing SIP traffic:**

**1.** Identify the SIP session helper entry:

```
# show system session-helper
```

Look for an entry similar to the following:

```
edit 13
    set name sip
    set protocol 17
    set port 5060
next
```

**2.** Once identified, remove the SIP session helper:

```
config system session-helper
    delete 13
end
```

Repeat this step for other ports if SIP traffic uses different ports.

<!-- page 2928 -->

**3.** Change the default SIP mode to set how the FortiGate handles VoIP traffic when a policy that accepts the traffic does not include a VoIP profile.

```
config system settings
    set default-voip-alg-mode kernel-helper-based
end
```

**4.** Inspect the firewall policy that governs SIP traffic:

```
# show firewall policy 1
config firewall policy
    edit 1
        set name "voip to internet"
        set srcintf "port1"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set voip-profile "default"
        set logtraffic all
        set nat enable
    next
end
```

If no VoIP profile is configured in the policy, skip to the next step. **5.** Modify or remove the VoIP profile:

- Disable SIP ALG in the VoIP profile:

```
config voip profile
    edit default
        config sip
            set status disable
            set rtp disable
        end
    next
end
```

- Remove the VoIP profile from the firewall policy:

```
config firewall policy
    edit 1
        unset voip-profile
    next
end
```

**6.** To ensure changes take effect, clear any existing SIP sessions:

```
  # diagnose sys session filter dport 5060
  # diagnose sys session clear
# diagnose sys session filter sport 5060
# diagnose sys session clear
```

<!-- page 2929 -->
Clearing sessions on port 5060 will terminate all active SIP calls passing through the FortiGate.

**7.** To ensure your FortiGate device is no longer utilizing SIP Session Helper or the SIP ALG, check the active sessions:

```
# diagnose sys session list | grep sip
```

Check for the following flags:

| **Flag** | **Description** |
|---|---|
| `ndr` | Flow SIP (IPS) handles the traffic. |
| `redir and local` | SIP ALG handles the traffic. |
| `helper=sip` | SIP kernel helper (session-helper) handles the traffic. |
| `helper=20 or helper=24` | SIP ALG handles the traffic. |

If you see any flags other than `ndr`, it indicates that either the SIP session helper or the SIP ALG is handling the traffic.

### Modifying the SIP port

Most SIP configurations use TCP or UDP port 5060 for SIP sessions and port 5061 for SIP SSL sessions. If your SIP network uses different ports for SIP sessions, the SIP port can be changed. You can also listen to two TCP and UDP ports .

**To change the SIP port:**

```
config system settings
    set sip-tcp-port 5064
    set sip-udp-port 5065
    set sip-ssl-port 5066
end
```

**To listen to two TCP and UDP ports:**

```
config system settings
    set sip-tcp-port 5060 5064
    set sip-udp-port 5061 5065
end
```

<!-- page 2930 -->
**To modify the SIP ports for the default SIP session helper:**

```
config system session-helper
    edit 13
        set name sip
        set protocol 17
        set port 5065
    next
end
```

**To add a new session helper to listen on UDP and TCP 5064:**

```
config system session-helper
    edit 0
        set name sip
        set port 5064
    next
end
```

## SIP ALG and one-to-one NAT mapping to each voice server in VIP range

SIP ALG now supports one-to-one NAT mapping to each voice server using a dedicated VIP range during SIP 302 redirect processing. By assigning a unique external IP to each server, the system ensures precise SIP header translation and robust NAT tracking. This architecture significantly improves scalability and reliability in load-balanced VoIP environments.

### Example

In this example, the client (Phone) sends a SIP INVITE through FortiGate to the load balancer. The load balancer responds with a 302 redirect to a specific backend voice server. With this feature, FortiGate:

- Inspects the SIP 302 response

- Extracts the Contact header (target server IP)

- Maps it to the corresponding external IP from the VIP range

<!-- page 2931 -->

- Rewrites the SIP message so the client sends the next INVITE to the correct external IP

**To configure FortiGate:**

**1.** Configure the VIP range: In the VIP table, each range is a fixed one-to-one mapping. For example, 10.1.100.111 is mapped to 172.16.200.44.

```
config firewall vip
    edit "1to1voip"
        set uuid 378574e0-606d-51f1-7e55-7aa16b4c399e
        set extip 10.1.100.100-10.1.100.111
        set mappedip "172.16.200.33-172.16.200.44"
        set extintf "port2"
    next
end
```

**2.** Configure the VIP range and apply it as a destination address in the firewall policy. The VIP table is selected as the only destination address. NAT is enabled, and port forwarding is disabled.

```
config firewall policy
    edit 1
        set name "1"
        set uuid a31e5a22-6069-51f1-6251-658ec6f51fdd
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "1to1voip"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set voip-profile "default"
        set logtraffic all
        set nat enable
    next
    edit 3
        set name "2"
        set uuid 213cb90a-606d-51f1-6e8d-c5887af7ce7b
        set srcintf "port1"
        set dstintf "port2"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
end
```

With this configuration, the FortiGate and load-balancer respond to the client (Phone) SIP INVITE as follows:

<!-- page 2932 -->

- The load-balancer and voice server side, sends a 302 response. FortiGate extracts the Contact header (target server IP) and maps it to the corresponding external IP from the VIP range. Then rewriters the SIP message to direct the client to send the next INVITE to the correct external IP:

```
sipp 10.1.100.11 -sf /home/fosqa/config/sipp-xml/UAS-302-Redirect.xml
                                                                      -i 172.16.200.33 -p
5060 <========================UAS-302-Redirect.xml defined---Wait INVITE----Send 302 Moved
Temporarily with Contact: @172.16.200.44:5060
```

Voice server Sipp server mode listens on new all:

```
sipp -sn uas -p 5060 -i 172.16.200.44
```

- The client sends the INVITE to the first load-balancer:

```
Run this INVITE first to load-balancer: sipp 10.1.100.100:5060 -sf /home/fosqa/config/sipp-
xml/UAC-302.xml -i 10.1.100.11 -p 5060 -m 1 <==================UAC-302.xml defined---Send
INVITE---Wait 302 Moved Temporarily----Send ACK for 302
```

Then the client sends the next INVITE to voice server:

```
sipp -sn uac 10.1.100.111:5060 -p 5060 -i 10.1.100.11 -m 1
```

**To view the one-to-one server mapping:**

When FortiGate receives SIP 302 response from the load-balancer, FortiGate can redirect the SIP session to the voice server 172.16.200.44 with one-to-one DNAT by translating 172.16.200.44 to 10.1.100.111 instead of always using first VIP 10.1.100.100.

In the following example, FortiGate translated the server from 172.16.200.44 to 10.1.100.111 with port 5060 using VIP DNAT one-to-one map.

```
(SIP/2.0 302 Moved Temporarily..Via: SIP/2.0/UDP 172.16.200.101:10177;branch=z9hG4bK-1..From:
"Caller" <sip:dave@172.16.200.101:10177>;tag=1..To: <sip:service@172.16.200.33>;tag=1..Call-ID: 1-
27822@10.1.100.11..CSeq: 1 INVITE..Contact: <sip:service@172.16.200.44:5060>..Expires:
60..Content-Length: 0....)]
sip port 28 vd 3 vrf 0 len 303
sip port 28 vd 3 vrf 0 Status 302
sip port 28 vd 3 vrf 0 CSeq: 1 INVITE
sip port 28 vd 3 vrf 0 Via: UDP 172.16.200.101:10177 len 20 received 0
                                                                       rport 0 0 branch 'z9hG4bK-
1'
sip port 28 vd 3 vrf 0 From: '"Caller" <sip:dave@172.16.200.101:10177>;tag=1' URI
'sip:dave@172.16.200.101:10177' tag '1'
sip port 28 vd 3 vrf 0 From: hostport '172.16.200.101:10177'
sip port 28 vd 3 vrf 0 To: '<sip:service@172.16.200.33>;tag=1' URI 'sip:service@172.16.200.33' tag
'1'
sip port 28 vd 3 vrf 0 To: hostport '172.16.200.33'
sip port 28 vd 3 vrf 0 Call-ID: '1-27822@10.1.100.11'
sip port 28 vd 3 vrf 0 Contact: '172.16.200.44:5060' addr 172.16.200.44:5060 expires 0
sip port 28 vd 3 vrf 0 Expires: 60
sip port 28 vd 3 vrf 0 Content-Length: 0
                                          len 1
sip port 28 vd 3 vrf 0 find call 3 0 '1-27822@10.1.100.11'
sip port 28 vd 3 vrf 0 call 0x7f6605e56000 found
sip port 28 vd 3 vrf 0 call 0x7f6605e56000 txn 0x7f6605e45700 INVITE 1 response 302
sip sess 0x7f6605e45000 vd 3 vrf 0 redirect 0x7f6605e23c00 add UDP DNAT 10.1.100.11:0 ->
10.1.100.111:5060 (172.16.200.44:5060) SNAT 172.16.200.101:0
sip sess 0x7f6605e45000 vd 3 vrf 0 add NAT translation 172.16.200.44:5060 <==> 10.1.100.111:5060
```

<!-- page 2933 -->
**To view the updated redirect list:**

When FortiGate receives SIP 302 response, FortiGate ALG can reflect one-to-one NAT mapping and update the redirect list.

The following example shows the VIP one-to-one mapping for SIP ALG meter 7f6605e0e000:

```
# diagnose sys sip-proxy config list
policy configuration
  vdom 3 (vdom1) config 7f6605e26100
    generation 25 users 3
    policy id: 1
    policy type: IPv4
    voip profile: 7f6605e4c1c0 (sip)
    static vip: ifindex 7
    vip 10.1.100.100-10.1.100.111 <---> mip 172.16.200.33-172.16.200.44
```

The following example shows the redirect list for voice server 172.16.200.44 when FortiGate receives 302 response:

```
# diagnose sys sip-proxy redirect list
sip redirects
  vdom 0 (root) vrf 0 redirect 7f6605e57034 proto 6 addr 0.0.0.0:5060 users 1
  vdom 0 (root) vrf 0 redirect 7f6605e5706c proto 6 addr 0.0.0.0:5061 users 1
  vdom 0 (root) vrf 0 redirect 7f6605e570a4 proto 6 addr [::]:5060 users 1
  vdom 0 (root) vrf 0 redirect 7f6605e570dc proto 6 addr [::]:5061 users 1
  vdom 0 (root) vrf 0 redirect 7f6605e57114 proto 17 addr 0.0.0.0:5060 users 1
  vdom 0 (root) vrf 0 redirect 7f6605e5714c proto 17 addr [::]:5060 users 1
  vdom 3 (vdom1) vrf 0 redirect 7f6605e57184 proto 6 addr 0.0.0.0:5060 users 1
  vdom 3 (vdom1) vrf 0 redirect 7f6605e571bc proto 6 addr 0.0.0.0:5061 users 1
  vdom 3 (vdom1) vrf 0 redirect 7f6605e571f4 proto 6 addr [::]:5060 users 1
  vdom 3 (vdom1) vrf 0 redirect 7f6605e5722c proto 6 addr [::]:5061 users 1
  vdom 3 (vdom1) vrf 0 redirect 7f6605e57264 proto 17 addr 0.0.0.0:5060 users 1
  vdom 3 (vdom1) vrf 0 redirect 7f6605e5729c proto 17 addr [::]:5060 users 1
  vdom 3 (vdom1) vrf 0 redirect 7f6605e572d4 proto 17 addr 10.1.100.11:5060 users 1
  vdom 3 (vdom1) vrf 0 redirect 7f6605e5730c proto 17 addr 172.16.200.44:5060 users 1
```

## SIP pinholes

When SIP ALG processes a SIP call, it usually opens pinholes for SIP signaling and RTP/RTCP packets. NAT usually takes place during the process at both the network and SIP application layers. SIP ALG ensures that, with NAT happening, corresponding SIP and RTP/RTCP pinholes are created during the process when it is necessary for call sessions to be established through FortiOS devices.

By default, SIP ALG manages pinholes automatically, but some special configurations can be used to restrict the pinholes if required.

<!-- page 2934 -->

### SIP pinhole restriction

The `strict-register` attribute is enabled by default. When enabled, after a SIP endpoint registers to the SIP server through a firewall policy on the FortiGate, only the SIP messages sent from the same IP address as the SIP server are allowed to pass through the SIP pinhole that is created in the FortiGate to reach the SIP endpoints. If the attribute is disabled, SIP messages from any IP addresses can pass through the pinhole created after the registration.

SIP pinhole restriction is only supported by SIP ALG and in proxy mode.

**To configure registrar connection ability:**

```
config voip profile
    edit <name>
        config sip
            set strict-register {enable | disable}
        end
    next
end
```

### RTP/RTCP pinhole restriction

The `nat-port-range` setting is used to specify a port range in the VoIP profile to restrict the NAT port range for Real-time Transport Protocol/Real-time Transport Control Protocol (RTP/RTCP) packets in a Session Initiation Protocol (SIP) call session that is handled by the SIP application layer gateway (ALG) in a FortiGate.

When NAT is enabled, or VIP is used in a firewall policy for SIP ALG to handle a SIP call session established through a FortiGate, the SIP ALG can perform NAT to translate the ports used for the RTP/RTCP packets when they are flowing through the device between the external and internal networks.

**To edit the translated port range for RTP/RTCP packets:**

```
config voip profile
    edit <name>
        config sip
            set nat-port-range <start_port_number>-<end_port_number>
        end
    next
end
```

| `nat-port-range <start_port_` `number>-<end_port_` `number>` | Enter the NAT port range (minimum port number = 5117, default = 5117- 65535). |
|---|---|

### Example

In this example, Phone 1 is in Subnet 1, and the SIP server and Phone 2 are in Subnet 2. All SIP signaling messages and RTP/RTCP packets go through the SIP server. The RTP/RTCP ports on Phone 1 are configured as

<!-- page 2935 -->

17078/17079.

The FortiGate administrator wants to use NAT for the port 17078/17079 to 30000/30001. If Phone 1 and Phone 2 are registered to the SIP server, and they establish a call session between them through the FortiGate and the SIP server, then the RTP/RTCP ports 17078/17079 of Phone 1 will be translated to ports 30000/30001. All RTP/RTCP packets going out of port2 have source ports of 30000/30001, and all RTP/RTCP packets going into port2 also have destination ports of 30000/30001.

**To configure the custom port range:**

**1.** Edit the VoIP profile:

```
config voip profile
    edit "natPortRange"
        config sip
            set nat-port-range 30000-30001
        end
    next
end
```

It is best practice to configure the starting port as an even number and the ending port as an odd number.

**2.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set srcintf port1
        set dstintf port2
        set srcaddr all
        set dstaddr all
        set service SIP
        set action accept
        set schedule always
        set voip-profile natPortRange
        set nat enable
    next
end
```

## SIP over TLS

Some SIP phones and servers can communicate using TLS to encrypt the SIP signaling traffic. To allow SIP over TLS calls to pass through the FortiGate, the encrypted signaling traffic must be unencrypted and inspected. The

<!-- page 2936 -->

FortiGate SIP ALG intercepts, unencrypts, and inspects the SIP packets, which are then re-encrypted and forwarded to their destination.

The SIP ALG only supports full mode TLS. This means that the SIP traffic between SIP phones and the FortiGate, and between the FortiGate and the SIP server, is always encrypted. The highest TLS version supported by SIP ALG is TLS 1.3.

To enable SIP over TLS support, the SSL mode in the VoIP profile must be set to `full`. The SSL server and client certificates can be provisioned so that the FortiGate can use them to establish connections to SIP phones and servers, respectively.

This configuration is only supported in proxy mode.

**To configure SIP over TLS:**

**1.** Configure a VoIP profile with SSL enabled:

```
config voip profile
    edit "tls"
        config sip
            set ssl-mode full
            set ssl-client-certificate "ssl_client_cert"
            set ssl-server-certificate "ssl_server_cert"
        end
    next
end
```

The `ssl_server_cert`, `ssl_client_cert`, and key files can be generated using a certification tool, such as OpenSSL, and imported to the local certificate store of the FortiGate from *System > Certificates* in the GUI. Existing local certificates in the certificate store can also be used. As always for TLS connections, the certificates used must be verified and trusted at the other end of the connection when required. For example, the CA certificate of the SIP server's certificate should be imported to the FortiGate as an external CA certification, so that the FortiGate can use it to verify the SIP server's certificate when setting up the TLS connection. The CA certificate configured as the `ssl_server_cert` should be installed as the trusted certificate on the SIP phones. The deployment of the certificates across the network depends on the SIP client and server devices that are used in the system. **2.** Apply the profile to the firewall policy:

```
config firewall policy
    edit 1
        set srcintf "port1"
        set dstintf "port2"
        set srcaddr "all"
        set dstaddr "vip_sip_server"
        set action accept
        set schedule "always"
        set service "SIP"
        set utm-status enable
        set voip-profile "tls"
    next
end
```

<!-- page 2937 -->
## Voice VLAN auto-assignment

You can leverage LLDP-MED to assign voice traffic to the desired voice VLAN. After detection and setup, the IP phone on the network is segmented to its own VLAN for policy, prioritization, and reporting. The LLDP reception capabilities in FortiOS include LLDP-MED assignment for voice, voice signaling, guest, guest voice signaling, softphone, video conferencing, streaming video, and video signaling.

You can configureVLAN auto-assignment using the following steps:

**1.** Set up the VLAN for the voice device **2.** Set up the DHCP server for the voice VLAN **3.** Sett up the LLDP network policy **4.** Enable LLDP on the physical interface that the VLAN belongs to **5.** Apply the LLDP network policy on the physical interface **6.** Confirm that the VLAN was assigned

**To set up the VLAN for the voice device:**

```
config system interface
    edit "vlan_100"
        set vdom "root"
        set ip 192.168.1.99 255.255.255.0
        set alias "voice_vlan"
        set device-identification enable
        set role lan
        set snmp-index 25
        set interface "port10"
        set vlanid 100
    next
end
```

**To set up the DHCP server for the voice VLAN:**

```
config system dhcp server
    edit 1
        set dns-service default
        set default-gateway 192.168.1.99
        set netmask 255.255.255.0
        set interface "vlan_100"
        config ip-range
            edit 1
                set start-ip 192.168.1.110
                set end-ip 192.168.1.210
            next
        end
    next
end
```

<!-- page 2938 -->
**To set up the LLDP network policy:**

```
config system lldp network-policy
    edit "1"
        config voice
            set status enable
            set tag dot1q
            set vlan 100
        end
    next
end
```

**To enable LLDP on the physical interface that the VLAN belongs to:**

```
config system interface
    edit "port10"
        set vdom "root"
        set type physical
        set lldp-reception enable
        set lldp-transmission enable
        set snmp-index 14
    next
end
```

**To apply the LLDP network policy on the physical interface:**

```
config system interface
    edit "port10"
        set lldp-network-policy "1"
    next
end
```

**To confirm that the VLAN was assigned as expected:**

**1.** Connect an IP phone to the network. **2.** Check the IP address on the phone. The IP address should belong to the voice VLAN. **3.** Sniff on the FortiGate incoming interface to see if traffic from the IP phone has the desired VLAN tag. In this example, the voice traffic from the IP phone should be in VLAN 100.

## Scanning MSRP traffic

An MSRP (Message Session Relay Protocol) decoder in the IPS engine scans for IPS signatures against the application data. Malicious payload in the text message can be blocked. A VoIP profile using flow inspection mode must be configured in the firewall policy. An IPS profile must be configured in the firewall policy to inspect the payload.

<!-- page 2939 -->

```
config voip profile
    edit <name>
        set feature-set flow
        config msrp
            set status {enable | disable}
            set log-violations {enable | disable}
            set max-msg-size <integer>
            set max-msg-size-action {pass | block | reset | monitor}
        end
    next
end
```

| `status {enable \| disable}` | Enable/disable MSRP. |
|---|---|
| `log-violations {enable \|` `disable}` | Enable/disable logging of MSRP violations. |
| `max-msg-size <integer>` | Maximum allowable MSRP message size, in bytes (0 - 65535, default = 0). |
| `max-msg-size-action {pass \|` `block \| reset \|` `monitor}` | Action for violating maximum MSRP message size: • pass: pass or allow matching traffic (default) • block: block or drop matching traffic • reset: reset sessions for matching traffic • monitor: pass and log matching traffic |

### Examples

In this first example, MSRP messages larger than 10 bytes will be blocked. The client sends an oversized MSRP message to the server. Message Automation & Protocol Simulation (MAPSTM) is used, and a client-server model was configured to use the software to send MSRP traffic from vlan843 (client) to vlan844 (server) with plain text placed in the message field. The software uses the content of the MsrpInputMessage.txt file located in the default folder, where anything in that file will be sent by MSRP. The following text is used:

GL's Message Automation & Protocol Simulation (MAPSTM) is a protocol simulation and conformance test tool that supports a variety of protocols such as SIP, MEGACO, MGCP, SS7, ISDN, GSM, MAP, CAS, LTE, UMTS, SS7 SIGTRAN, ISDN SIGTRAN, SIP I, GSM AoIP, Diameter and others. This message automation tool covers solutions for both protocol simulation and protocol analysis. The application includes various test plans and test cases to support the testing of real-time entities. Along with automation capability, the application gives users the unlimited ability to edit messages and control scenarios (message sequences).

<!-- page 2940 -->

**To configure MSRP traffic scanning:**

**1.** Configure the VoIP profile:

```
config voip profile
    edit msrp_test
        set feature-set flow
        config msrp
            set status enable
            set log-violations enable
            set max-msg-size 10
            set max-msg-size-action block
        end
    next
end
```

**2.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set name "vdom3"
        set srcintf "vlan843"
        set dstintf "vlan844"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set voip-profile "msrp_test"
        set logtraffic all
    next
end
```

**3.** Verify the log:

```
# execute log filter category 4
# execute log
display
1 logs found.
1 logs returned.
1: date=2021-06-10 time=17:21:19 eventtime=1623370879840284165 tz="-0700" logid="0419016384"
type="utm" subtype="ips" eventtype="signature" level="alert" vd="vdom3" severity="info"
srcip=192.168.12.212 srccountry="Reserved" dstip=192.168.12.213 srcintf="vlan843"
srcintfrole="lan" dstintf="vlan844" dstintfrole="lan" sessionid=27700 action="dropped" proto=6
service="MSRP" policyid=1 attack="MSRP.Max.Message.Size.Exceeded" srcport=20036 dstport=20036
direction="outgoing" attackid=1000000 profile="g-default"
ref="http://www.fortinet.com/ids/VID1000000" incidentserialno=189792275 psrcport=0 pdstport=0
msg="msrp_decoder: MSRP.Max.Message.Size.Exceeded, msg_size=270 exceeds config maximum=10"
```

**4.** In MAPS, verify that the call was terminated:

<!-- page 2941 -->

In this second example, malicious files will be blocked. The client sends an EICAR test sample to the server in an MSRP message. Message Automation & Protocol Simulation (MAPSTM) is used, and a client-server model was configured to use the software to send MSRP traffic from vlan843 (client) to vlan844 (server) with a plain text EICAR file containing a virus in the message field. The following text is used:

X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*

**To configure MSRP traffic scanning:**

**1.** Configure the VoIP profile:

```
config voip profile
    edit msrp_test
        set feature-set flow
        config msrp
            set status enable
            set log-violations enable
            set max-msg-size 0
            set max-msg-size-action pass
        end
    next
end
```

**2.** Configure the IPS profile:

```
config ips sensor
    edit "msrp"
        set extended-log enable
        config entries
            edit 1
                set rule 7470 29844
                set status enable
                set action block
            next
        end
    next
end
```

<!-- page 2942 -->
**3.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set name "vdom3"
        set srcintf "vlan843"
        set dstintf "vlan844"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set ips-sensor "msrp"
        set voip-profile "msrp_test"
        set logtraffic all
    next
end
```

**4.** Verify the log:

```
# execute log filter category 4
# execute log
display
1 logs found.
1 logs returned.
1: date=2021-09-16 time=11:29:48 eventtime=1631816988947762597 tz="-0700" logid="0419016384"
type="utm" subtype="ips" eventtype="signature" level="alert" vd="vdom3" severity="info"
srcip=192.168.12.212 srccountry="Reserved" dstip=192.168.12.213 srcintf="vlan843"
srcintfrole="lan" dstintf="vlan844" dstintfrole="lan" sessionid=41344 action="dropped" proto=6
service="MSRP" policyid=1 attack="Eicar.Virus.Test.File" srcport=20069 dstport=20069
direction="outgoing" attackid=29844 profile="msrp" ref="http://www.fortinet.com/ids/VID29844"
incidentserialno=123731970 psrcport=0 pdstport=0 msg="file_transfer: Eicar.Virus.Test.File,"
```
