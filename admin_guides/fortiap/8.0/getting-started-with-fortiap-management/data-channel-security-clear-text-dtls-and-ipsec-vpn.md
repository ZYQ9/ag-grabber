---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Getting started with FortiAP management"
title: "Data channel security: clear-text, DTLS, and IPsec VPN"
pages: [32, 34]
---

# Data channel security: clear-text, DTLS, and IPsec VPN

<!-- page 32 -->

After the FortiAP joins a FortiGate, a CAPWAP tunnel is established between the FortiGate and FortiAP.

There are two channels inside the CAPWAP tunnel:

- The control channel for managing traffic, which is always encrypted by DTLS.

- The data channel for carrying client data packets, which can be configured to be encrypted or not.

The default setting for `dtls-policy` is `clear-text`, meaning it is non-encrypted. The following settings are available to encrypt the data channel:

- `dtls-enabled`

- `ipsec-vpn`

- `ipsec-vpn-sn`

```
config wireless-controller wtp-profile
  edit "FortiAP-profile-name"
    set dtls-policy clear-text|dtls-enabled|ipsec-vpn|ipsec-vpn-sn
  next
end
```

Of these settings, `clear-text` has the highest possible data throughput. Furthermore, FortiGates with hardware acceleration chips can offload CAPWAP data traffic in `clear-text` and achieve much higher throughput performance (see CAPWAP Offloading on page 286).

You can only configure the data channel using the CLI.

When data security is not a major concern, we recommend that you set the data channel to non-encrypted. For example, when the FortiGate and FortiAP are operating in an internal network.

**To set the data channel to non-encrypted using the CLI:**

```
config wireless-controller wtp-profile
  edit "FortiAP-profile-name"
    set dtls-policy clear-text
  next
end
```

## Encrypting the data channel

There are data channel encryption settings on both the FortiGate unit and the FortiAP units. The settings must agree or the FortiAP unit will not be able to join the WiFi network. For more instructions on how to configure encryption on a FortiAP unit, see WiFi data channel encryption on page 370

<!-- page 33 -->

When the FortiGate and FortiAP are in different networks, such as in a branch office deployment where FortiAPs are connected to a remote FortiGate, the data channel might transit through a public network. We recommend that you encrypt the data channel to protect your data with either DTLS or IPsec VPN.

### DTLS

**To encrypt the data channel with DTLS using the CLI:**

```
config wireless-controller wtp-profile
  edit "FortiAP-profile-name"
    set dtls-policy dtls-enabled
    set dtls-in-kernel [disable|enable]
  next
end
```

`set dtls-in-kernel` is only available after `dtls-policy` is set to `dtls-enabled`. When you enable `dtls-in-kernel`, the FortiAP OS kernel processes the traffic encryption and decryption, which could provide better throughput performance. DTLS encryption cannot be hardware-accelerated on the FortiGate so when DTLS is enabled, data throughput performance is significantly lower than with `clear-text`.

### IPsec VPN

**To encrypt the data channel with IPsec VPN using the CLI:**

```
config wireless-controller wtp-profile
  edit "FortiAP-profile-name"
    set dtls-policy [ipsec-vpn|ipsec-vpn-sn]
  next
end
```

You can select either `ipsec-vpn` or `ipsec-vpn-sn` as the DTLS policy.

- `ipsec-vpn` automatically establishes an IPsec VPN tunnel between the FortiGate and FortiAP that carries CAPWAP data packets.

- `ipsec-vpn-sn` also establishes an IPsec VPN tunnel between the FortiGate and FortiAP that carries CAPWAP data packets, but it includes the FortiAP serial number within this tunnel.

FortiGates with NP6 chips can offload CAPWAP data traffic in IPsec, so this encryption option has better throughput performance than DTLS. Because there is no built-in hardware acceleration chip, the FortiAP is considered the performance bottleneck in this scenario.

When the DTLS policy is set to `ipsec-vpn` or `ipsec-vpn-sn`, FortiAP automatically offloads IPsec traffic by default, improving client throughput. You can configure IPsec offloading through the `ipsec-offload` CLI option.

```
config wireless-controller wtp-profile
  edit "FortiAP-profile-name"
    set dtls-policy ipsec-vpn
    set ipsec-offload [enable|disable]
  next
end
```

<!-- page 34 -->
