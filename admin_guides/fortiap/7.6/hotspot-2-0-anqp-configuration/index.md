---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Hotspot 2.0 ANQP configuration"
title: "Hotspot 2.0 ANQP configuration"
pages: [294, 294]
---

# Hotspot 2.0 ANQP configuration

<!-- page 294 -->

Hotspot 2.0 Access Network Query Protocol (ANQP) is a query and response protocol that defines seamless roaming services offered by an AP. FortiGate configurations are available up Hotspot 2.0 Release 3.

To configure Hotspot 2.0 ANQP, use the CLI commands available under `config wireless-controller` `hostspot20`.

A hotspot profile needs to be attached to VAP, and can only be attached to an enterprise security VAP. You can configure the security type and attach the hotspot profile with the following commands:

```
config wireless-controller vap
   edit {name}
      set security wpa2-only-enterprise
      set hotspot20-profile {string}
   next
end
```

## Sections

- [Configure hotspot profile](configure-hotspot-profile.md) (p. 294)
- [Configure 3GPP public land mobile network (PLMN)](configure-3gpp-public-land-mobile-network-plmn.md) (p. 296)
- [Configure IP address type availability](configure-ip-address-type-availability.md) (p. 297)
- [Configure network access identifier (NAI) realm](configure-network-access-identifier-nai-realm.md) (p. 297)
- [Configure network authentication type](configure-network-authentication-type.md) (p. 298)
- [Configure roaming consortium](configure-roaming-consortium.md) (p. 298)
- [Configure venue name duple](configure-venue-name-duple.md) (p. 298)
- [Configure venue URL](configure-venue-url.md) (p. 299)
- [Configure advice of charge (AOC)](configure-advice-of-charge-aoc.md) (p. 299)
- [Configure connection capability](configure-connection-capability.md) (p. 300)
- [Configure operator friendly name](configure-operator-friendly-name.md) (p. 300)
- [Configure online sign up (OSU) provider Network Access Identifier (NAI) list](configure-online-sign-up-osu-provider-network-access-identifier-nai-list.md) (p. 301)
- [Configure online sign up (OSU) provider list](configure-online-sign-up-osu-provider-list.md) (p. 301)
- [Configure terms and conditions](configure-terms-and-conditions.md) (p. 302)
- [Configure WAN metrics](configure-wan-metrics.md) (p. 302)
- [Configure Online Sign Up (OSU) provider icon](configure-online-sign-up-osu-provider-icon.md) (p. 303)
- [Configure Quality of Service (QoS) map set](configure-quality-of-service-qos-map-set.md) (p. 303)
- [Configuring OpenRoaming on FortiAP](configuring-openroaming-on-fortiap.md) (p. 304)
