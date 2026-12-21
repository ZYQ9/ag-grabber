---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Remote TACACS user access for FortiAP management"
title: "Remote TACACS user access for FortiAP management"
pages: [463, 465]
---

# Remote TACACS user access for FortiAP management

<!-- page 463 -->

You can use remote user accounts from a third-party TACACS server to log in to the FortiAP over console, SSH, and HTTPS.

**To configure a TACACS+ server for remote FortiAP authentication:**

**1.** Configure a TACACS+ user account and enter the server access information.

```
config user tacacs+
  edit "tacacs1"
    set server "172.16.200.148"
    set key *
    set authorization enable
    set authen-type pap
  next
end
```

**Note:** You can log into a FortiAP over SSH when you configure the TACACS server with different `authen-types` including `pap`, `chap`, `ascii`, `mschap`, and `auto`. **2.** Add the TACACS+ user account you created to a FortiAP profile, and then disable local admin access.

```
config wireless-controller wtp-profile
  edit "433F"
    set allowaccess https ssh
    set admin-auth-tacacs+ "tacacs1"
    set admin-restrict-local disable
  next
end
```

**To log in and out of a FortiAP SSH session over TACACS+:**

```
FortiGate-301E (vdom1) (Interim)# diagnose wireless
                                                    wlac -c wtpprof
WTPPROF (002/002) vdom,name: vdom1, 433F
    platform
                                 : FAP433F.
    refcnt
                                   : 7 own(1) wlan(3) wtp(1) bleprof(1) TACACS+(1)
…
ssh user1@10.233.80.24
user1@10.233.80.24's password:
FortiAP-433F #
FortiAP-433F # wcfg
WTP Configuration
    name
                                 : FortiAP-433F
   loc
                                    : N/A
…
    TACACS+ server
                        : server=172.16.200.148:49
                                                   authen-type=PAP admin-restrict-local= disabled
    console-login
                             : enabled
    frequency-handoff
                         : disabled
    ap-handoff
                              : disabled
FortiAP-433F # exit
Connection to 10.233.80.24 closed.
```

<!-- page 464 -->
**To view TACACS+ access on the FortiGate system event log:**

```
FortiGate-301E (vdom1) (Interim)# execute
                                           log
                                                display
2: date=2024-08-30 time=16:15:33 eventtime=1725059733751700217 tz="-0700" logid="0100032003"
type="event" subtype="system" level="information" vd="vdom1" logdesc="Admin logout successful"
sn="21273" user="FortiAP:FP433FTF21001160" ui="ssh(10.233.80.1)" method="ssh" action="logout"
status="success" srcip=10.233.80.1 dstip=10.233.80.24 reason="exit" msg="Administrator user1
logged out from ssh(10.233.80.1)"
4: date=2024-08-30 time=16:15:26 eventtime=1725059726834362629 tz="-0700" logid="0100032001"
type="event" subtype="system" level="information" vd="vdom1" logdesc="Admin login successful"
sn="21273" user="FortiAP:FP433FTF21001160" ui="ssh(10.233.80.1)" method="ssh" action="login"
status="success" srcip=10.233.80.1 dstip=10.233.80.24 reason="none" msg="Administrator user1
logged in successfully from ssh(10.233.80.1)"
```

<!-- page 465 -->
