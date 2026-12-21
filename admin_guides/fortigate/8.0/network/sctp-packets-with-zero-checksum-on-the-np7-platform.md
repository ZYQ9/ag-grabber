---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Network"
title: "SCTP packets with zero checksum on the NP7 platform"
pages: [1141, 1142]
---

# SCTP packets with zero checksum on the NP7 platform

<!-- page 1141 -->

The `sctp-csum-err` command provides flexibility to discard or permit IPv4 SCTP packets with zero checksum on the NP7 platform.

```
config system npu
    config fp-anomaly
        set sctp-csum-err {allow | drop | trap-to-host}
    end
end
```

| `allow` | The NP7 platform will forward all SCTP packets with zero checksum. |
|---|---|
| `drop` | The NP7 platform will drop all SCTP packets with zero checksum. This is the default value. |
| `trap-to-host` | NP7 anomaly protection for SCTP will be disabled and SCTP packets with zero checksum will be forwarded. This option can also be used with a DoS policy to configure anomaly protection. If `policy-offload-level` is set to `dos-` `offload`, DoS policy anomaly protection is offloaded to the NP7 platform. |

> This option can also be used with a DoS policy to configure anomaly protection. If `policy-offload-level` is set to `dos-` `offload`, DoS policy anomaly protection is offloaded to the NP7 platform.

<!-- page 1142 -->
