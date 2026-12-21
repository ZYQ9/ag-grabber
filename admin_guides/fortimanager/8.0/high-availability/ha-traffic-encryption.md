---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "High Availability"
title: "HA traffic encryption"
pages: [1372, 1372]
---

# HA traffic encryption

<!-- page 1372 -->

High availability (HA) traffic between FortiManager units is secured using TLS 1.3. With default settings, FortiManager uses the OpenSSL library and automatically selects the strongest encryption algorithms available to ensure that HA traffic is protected using the highest level of cryptographic security available.

You can configure the SSL/TLS protocol version using the CLI. By default, `follow-global-ssl-protocol` is enabled, which applies the global SSL protocol:

```
config system global
    set fgfm-ssl-protocol {follow-global-ssl-protocol | sslv3 | tlsv1.0 | tlsv1.1 | tlsv1.2 |
tlsv1.3}
    next
end
```

You can also configure the encryption strength using the following CLI command. When custom is selected, you can define specific set of encryption algorithms used:

```
config system global
    set enc-algorithm {high | medium | low | custom}
    next
end
```
