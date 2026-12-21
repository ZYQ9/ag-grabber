---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Configure hotspot profile"
pages: [294, 296]
---

# Configure hotspot profile

<!-- page 294 -->

```
config wireless-controller hotspot20 hs-profile
```

| `edit <name>` | Hotspot profile name. |
|---|---|
| `set 3gpp-plmn {string}` | 3GPP PLMN name. |
| `set access-network-asra [enable\|disable]` | Enable/disable additional step required for access (ASRA). |
| `set access-network-esr [enable\|disable]` | Enable/disable emergency services reachable (ESR). |
| `set access-network-internet [enable\|disable]` | Enable/disable connectivity to the Internet. |
| `set access-network-type {option}` | Access network type. |
| `set access-network-uesa [enable\|disable]` | Enable/disable unauthenticated emergency service accessible (UESA). |
| `set advice-of-charge {string}` | Advice of charge. |
| `set anqp-domain-id {integer}` | ANQP Domain ID. |
| `set bss-transition [enable\|disable]` | Enable/disable basic service set (BSS) transition |
|  | Support. |
| `set conn-cap {string}` | Connection capability name. |
| `set deauth-request-timeout {integer}` | Deauthentication request timeout (in seconds). |
| `set dgaf [enable\|disable]` | Enable/disable downstream group-addressed forwarding (DGAF). |
| `set domain-name {string}` | Domain name. |
| `set gas-comeback-delay {integer}` | GAS comeback delay. |
| `set gas-fragmentation-limit {integer}` | GAS fragmentation limit. |
| `set hessid {mac-address}` | Homogeneous extended service set identifier (HESSID). |
| `set ip-addr-type {string}` | IP address type name. |
| `set l2tif [enable\|disable]` | Enable/disable Layer 2 traffic inspection and filtering. |
| `set nai-realm {string}` | NAI realm list name. |
| `set network-auth {string}` | Network authentication name. |
| `set oper-friendly-name {string}` | Operator friendly name. |
| `set oper-icon {string}` | Operator icon. |
| `set osu-provider <name1>, <name2>, ...` | Manually selected list of Online Sign Up (OSU) provider(s). OSU provider name. |
| `set osu-provider-nai {string}` | Online Sign Up (OSU) Provider NAI. |
| `set osu-ssid {string}` | Online sign up (OSU) SSID. |
| `set pame-bi [disable\|enable]` | Enable/disable Pre-Association Message Exchange BSSID Independent (PAME-BI). |
| `set proxy-arp [enable\|disable]` | Enable/disable Proxy ARP. |
| `set qos-map {string}` | QoS MAP set ID. |
| `set release {integer}` | Hotspot 2.0 Release number. |
| `set roaming-consortium {string}` | Roaming consortium list name. |
| `set terms-and-conditions {string}` | Terms and conditions. |
| `set venue-group {option}` | Venue group. |
| `set venue-name {string}` | Venue name. |
| `set venue-type {option}` | Venue type. |
| `set venue-url {string}` | Venue name. |
| `set wan-metrics {string}` | WAN metric name. |
| `set wnm-sleep-mode [enable\|disable]` | Enable/disable wireless network management (WNM) sleep mode. |
| `set roaming-consortium <string>` | Enable/disable Wireless Broadband Alliance (WBA) OpenRoaming support. |
| `set wba-open-roaming [enable\|disable]` | WBA ID of financial clearing provider. |
| `set wba-financial-clearing-provider <string>` | WBA ID of data clearing provider. |
| `set wba-data-clearing-provider <string>` | Three letter currency code. |
| `set wba-charging-currency <string>` | Number of currency units per kilobyte (0 to 4294967295). |
| `set wba-charging-rate <integer>` | Enable/disable Wireless Broadband Alliance (WBA) OpenRoaming support. |

<!-- page 295 -->

<!-- page 296 -->
