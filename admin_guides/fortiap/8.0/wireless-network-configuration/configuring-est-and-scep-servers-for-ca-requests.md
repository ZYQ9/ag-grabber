---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Configuring EST and SCEP servers for CA requests"
pages: [236, 241]
---

# Configuring EST and SCEP servers for CA requests

<!-- page 236 -->

You can configure an Enrollment over Secure Transport (EST) or Simple Certificate Enrollment Protocol (SCEP) server in the FortiAP profile. FortiAPs connected over an 802.1X WAN port can request Certificate Authority (CA) certificates from the configured EST or SCEP servers, eliminating the need for manual CA uploads through TFTP for each device.

The FortiAP must be running firmware version 7.6.4 or later to support this feature.

Commands to configure EST and SCEP servers are available under the WTP profile:

```
config wireless-controller wtp-
profile
  edit <name>
    set apcfg-auto-cert [enable | disable]
    set apcfg-auto-cert-enroll-protocol [none | est | scep]
  next
end
```

| `apcfg-auto-cert` | Enable/disable AP local auto cert configuration (default = `disable`). |
|---|---|
| `apcfg-auto-cert-enroll-` `protocol` | Select a certificate enrollment protocol (default = `none`). Once you select an enrollment protocol, EST and SCEP specific commands will become available. |

**Commands to configure an EST server:**

```
config wireless-controller wtp-profile
  edit <name>
    set apcfg-auto-cert enable
    set apcfg-auto-cert-enroll-protocol est
    set apcfg-auto-cert-crypto-algo [rsa-1024 | rsa-1536 | rsa-2048 | rsa-4096 | ec-secp256r1 |
ec-secp384r1 | ec-secp521r1]
    set apcfg-auto-cert-est-server <string>
    set apcfg-auto-cert-est-ca-id <string>
    set apcfg-auto-cert-est-http-username <string>
    set apcfg-auto-cert-est-http-password <string>
    set apcfg-auto-cert-est-subject <string>
    set apcfg-auto-cert-est-subject-alt-name <string>
    set apcfg-auto-cert-auto-regen-days <0-294967295>
    set apcfg-auto-cert-est-https-ca <string>
  next
end
```

<!-- page 237 -->
| `apcfg-auto-cert-crypto-` `algo` | Select a cryptography algorithm: `rsa-1024`, `rsa-1536`, `rsa-2048`, `rsa-4096`, `ec-secp256r1`, `ec-secp384r1`,or `ec-secp521r1` (default = `ec-secp256r1`). |
|---|---|
| `apcfg-auto-cert-est-server` | Enter the address and port for EST server (such as https://example.com:1234). |
| `apcfg-auto-cert-est-ca-id` | Enter the CA identifier of the CA server for signing with EST. |
| `apcfg-auto-cert-est-http-` `username` | Enter the HTTP Authentication username for signing with EST. |
| `apcfg-auto-cert-est-http-` `password` | Enter the HTTP Authentication password for signing with EST. |
| `apcfg-auto-cert-est-` `subject` | Enter the subject (default = `CN=FortiAP,DC=local,DC=COM`). |
| `apcfg-auto-cert-est-` `subject-alt-name` | Enter the subject alternative name (optional, for example "`DNS:dns1.com,IP:192.168.1.99`"). |
| `apcfg-auto-cert-auto-` `regen-days` | Enter the number of days to wait before the expiration date of an updated local certificate is requested (`0` = disabled) (default = `30`). |
| `apcfg-auto-cert-est-https-` `ca` | Enter the PEM format https CA Certificate. |

**Commands to configure an SCEP server:**

```
config wireless-controller wtp-profile
  edit <name>
    set apcfg-auto-cert enable
    set apcfg-auto-cert-enroll-protocol scep
    set apcfg-auto-cert-auto-regen-days <0-294967295>
    set apcfg-auto-cert-scep-keytype [rsa | ec]
    set apcfg-auto-cert-scep-keysize [1024 | 1536 | 2048 | 4096]
    set apcfg-auto-cert-scep-sub-fully-dn <string>
    set apcfg-auto-cert-scep-url <string>
    set apcfg-auto-cert-scep-password <password>
    set apcfg-auto-cert-scep-ca-id <string>
    set apcfg-auto-cert-scep-subject-alt-name <string>
    set apcfg-auto-cert-scep-https-ca <string>
  next
end
```

| `apcfg-auto-cert-` `auto-regen-days` | Enter the number of days to wait before the expiration date of an updated local certificate is requested (`0` = disabled) (default = `30`). |
|---|---|
| `apcfg-auto-cert-` `scep-keytype` | Enter the key type (default = `rsa`). |
| `apcfg-auto-cert-` `scep-keysize` | Select the key size: `1024`, `1536`, `2048`, or `4096` (default = `2048`). |
| `apcfg-auto-cert-` `scep-sub-fully-dn` | Enter the full DN of the subject (for example, `C=US,ST=CA,L=Sunnyvale,O=Fortinet,OU=Dep1,emailAddress=test@example.com`). There should be no space in between the attributes. Supported DN attributes (case- sensitive) are: `C`, `ST`, `L`, `O`, `OU`, and `emailAddress`. The CN defaults to the device's SN and cannot be changed. |
| `apcfg-auto-cert-` `scep-url` | Enter the SCEP server URL. |
| `apcfg-auto-cert-` `scep-password` | Enter the SCEP server challenge password for auto-regeneration. |
| `apcfg-auto-cert-` `scep-ca-id` | Enter the CA identifier of the CA server for signing via SCEP. |
| `apcfg-auto-cert-` `scep-subject-alt-` `name` | Enter the subject alternative name (optional, for example "`DNS:dns1.com,IP:192.168.1.99`"). |
| `apcfg-auto-cert-` `scep-https-ca` | Enter the PEM format https CA Certificate. |

<!-- page 238 -->

## Example configurations

**To configure an EST or SCEP server on the FortiAP profile:**

**1.** If the EST or SCEP server is through HTTPS, you must first import the CA certificate on the FortiGate. **a.** Ensure that you have enabled *Certificates* from *System > Feature Visibility*. **b.** From the FortiGate, go to *System > Certificates > Create/Import > CA Certificate*. **c.** Complete the fields to import the certificate. **d.** After the certificate is imported, it will show under the *Remote CA Certificate* section. **2.** From the FortiGate CLI, configure your EST or SCEP server in the WTP profile.

- Configuring an EST server:

```
config wireless-controller wtp-profile
  edit "231F_EST"
    set apcfg-auto-cert enable
    set apcfg-auto-cert-enroll-protocol est
    set apcfg-auto-cert-crypto-algo rsa-4096
    set apcfg-auto-cert-est-server "https://example.com"
    set apcfg-auto-cert-est-http-username "estuser"
    set apcfg-auto-cert-est-http-password ENC
    set apcfg-auto-cert-est-subject "CN=AP"
    set apcfg-auto-cert-est-subject-alt-name "FAP"
    set apcfg-auto-cert-est-https-ca "CA_Cert_2"
    set apcfg-auto-cert-auto-regen-days 364
  next
end
```

- Configuring an SCEP server:

<!-- page 239 -->

```
config wireless-controller wtp-profile
  edit "231F_SCEP"
    set apcfg-auto-cert enable
    set apcfg-auto-cert-enroll-protocol scep
    set apcfg-auto-cert-scep-keysize 4096
    set apcfg-auto-cert-scep-sub-fully-dn
"C=CA,ST=BC,L=VANCOUVER,CN=FAP231F,emailAddress=user@example.com"
    set apcfg-auto-cert-scep-url "https://www.example.com"
    set apcfg-auto-cert-scep-subject-alt-name "FAP"
    set apcfg-auto-cert-scep-https-ca "CA_Cert_1"
    set apcfg-auto-cert-auto-regen-days 5
    set apcfg-auto-cert-scep-password ENC
    set apcfg-auto-cert-scep-ca-id "scep_ca"
  next
end
```

**3.** When you are finished, the FortiAP downloads the certificates from the EST or SCEP server. The FortiAP should be able to use the deployed certificates to pass 802.1x WAN Authentication. For more information about configuring an 802.1X supplicant, see Configuring 802.1X supplicant on LAN on page 161.

**To verify the certificates are downloaded:**

**1.** From the FortiAP CLI, enter the following command:

```
FortiAP-231F # cw_diag -c
cert
Device
CA:
    AUTO_CERT_HTTPS_
CA.cer
    SCEP_CA_CERTS.cer
    Fortinet_
CA1.cer
    Fortinet_
CA2.cer
    Fortinet_Sub_
CA.cer
    Fortinet_
CA.cer
Device
Cert:
    SCEP_CLIENT_CERT.cer
    Fortinet_
Factory.cer
    Fortinet_Factory2.cer
```

- AUTO_CERT_HTTPS_CA.cer is the web CA certificate.

- SCEP_CA_CERTS.cer is the SCEP server CA certificate.

- SCEP_CLIENT_CERT is the client certificate generated by SCEP:

<!-- page 240 -->

**2.** From the FortiGate wireless logs, you can see the certificate generation status:

- SCEP success log:

```
date=2025-10-09 time=10:46:45 eventtime=1759963604953939690 tz="+1200" logid="0104043729"
type="event" subtype="wireless" level="notice" vd="vdom1" logdesc="Wireless controller
certificate auto generation succeed" sn="FP231FTF23026329" ap="FP231FTF23026329"
profile="231F_SCEP" ip=10.100.100.234 meshmode="mesh root ap" snmeshparent="N/A"
action="ap-auto-certificate" reason="N/A" msg="AP Successfully generated local cert via
SCEP on enroll."
```

- EST success log:

```
date=2025-10-09 time=14:39:06 eventtime=1759977545882468276 tz="+1200" logid="0104043729"
type="event" subtype="wireless" level="notice" vd="vdom1" logdesc="Wireless controller
certificate auto generation succeed" sn="FP231FTF23026329" ap="FP231FTF23026329"
profile="231F_EST" ip=10.100.100.234 meshmode="mesh root ap" snmeshparent="N/A"
action="ap-auto-certificate" reason="N/A" msg="AP Successfully generated local cert via
EST on reenroll."
```

<!-- page 241 -->
