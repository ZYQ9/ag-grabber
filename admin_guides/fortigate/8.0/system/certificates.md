---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "System"
title: "Certificates"
pages: [4437, 4489]
---

# Certificates

<!-- page 4437 -->

This section contains topics about uploading certificates and provides examples of how certificates may be used to encrypt and decrypt communications, and represent the identity of the FortiGate. This sections assumes that you have a high level understanding of the public key infrastructure (PKI) system, particularly how entities leverage trusted certificate authorities (CAs) to verify the authenticating party, and how public and private certificate keys work to secure communications.

The certificates feature is hidden by default in FortiOS. In the GUI, go to *System > Feature Visibility* and enable *Certificates*.

<!-- page 4438 -->

**Common certificate uses in FortiOS**

| **Type** | **How to** **generate/import** **certificate** | **FortiGate Use Examples** | **Private Key1** |
|---|---|---|---|
| Local Certificate | ACME, Self Sign, CSR, File Upload (PKCS #12 & CER+PEM) | Client certificates: • Site-to-Site VPN • Dialup SSL VPN • Dialup IPsec VPN Server certificates: • HTTPS admin access • Protecting an SSL Server | Yes |
| Remote Certificate | File Upload | SAML • SP: Security Fabric > Fabric Connectors > Security Fabric Setup > Advanced Options > SP certificate • IdP: Security Fabric > Fabric Connectors > Security Fabric Setup > Edit/create a SP > IdP certificate | No |
| Local CA (and sub- CA) | Online SCEP, File Upload | SSL Inspection Multiple Clients Connecting to Multiple Servers • Security Profiles > SSL/SSH Inspection > *profile_name* > CA certificate | Yes |
| Remote CA | Online SCEP, File Upload | Enable FortiGate to trust certificates signed by the remote CA. Example uses: • LDAPS connection • User authentication (policy & admin access) • FortiAnalyzer OFTP tunnel | No |

1Certificates with a private key are uploaded in the following common formats:

- Certificate and private key in one file (PKCS #12)

- .PFX

- Certificate and private key in separate files

- Certificate: .CER, .DER

- Key: .PEM

- When using Certificate Signing Request (CSR), the private key remains on the FortiGate and the signed CSR is returned to the FortiGate to complete the cert+key pair.

- .CER See Import a certificate on page 4446 for more details.

<!-- page 4439 -->

For additional capabilities and enhanced certificate management, please review the FortiAuthenticator Administration Guide and Cookbook. FortiManager can integrate with FortiAuthenticator to provide large scale FortiGate certificate deployment and management; see FortiManager Examples.

The following topics provide information about certificates:

- Automatically provision a certificate on page 4439

- Generate a new certificate on page 4444

- Regenerate default certificates on page 4445

- Import a certificate on page 4446

- Generate a CSR on page 4449

- CA certificate on page 4451

- Remote certificate on page 4452

- Certificate revocation list on page 4453

- Export a certificate on page 4453

- Uploading certificates using an API on page 4454

- Enrollment over Secure Transport for automatic certificate management on page 4474

- ACME External Account Binding support on page 4485

The following topics provide examples of how to use certificates:

- Procuring and importing a signed SSL certificate on page 4459

- Microsoft CA deep packet inspection on page 4461

- Administrative access using certificates on page 4466

- Creating certificates with XCA on page 4467

- Basic site-to-site VPN with digital certificate on page 3273

- Configuring FortiClient EMS on page 4870

- Agentless VPN with certificate authentication on page 3832

- Agentless VPN with LDAP-integrated certificate authentication on page 3838

- Configuring certificates for SAML SSO on page 5049

- Protecting an SSL server on page 3074

- Using the default certificate for HTTPS administrative access on page 4282

## Automatically provision a certificate

The Automated Certificate Management Environment (ACME), as defined in RFC 8555, is used by the public Let's Encrypt certificate authority (https://letsencrypt.org) to provide free SSL server certificates. The FortiGate can be configured to use certificates that are managed by Let's Encrypt, and other certificate management services, that use the ACME protocol. The server certificates can be used for secure administrator log in to the FortiGate.

ACME certificates do not support loopback interfaces.

- The FortiGate must have a public IP address and a hostname in DNS (FQDN) that resolves to the public IP address.

<!-- page 4440 -->

- The configured ACME interface must be publicly reachable, and port TCP/443 or TCP/80 must not be used by other services.

- By default, the challenge is sent on TCP/80. By default, port 80 on the FortiGate redirects to TCP/443 for security purposes.

- If TCP/443 is in use by a process on the FortiGate (such as HTTPS daemon), the ACME daemon will fall back to TCP/80 for the challenge.

- If TCP/80 is also used by another service, the ACME process will fail.

- If a VIP is in use on any of these ports, then the incoming ACME challenge will be processed by the VIP rather than the system/ACME daemon. A VIP can be intentionally used to allow servers behind the FortiGate to participate in the ACME process, and can also be used to forward ACME challenges to a management VDOM that is not directly reachable by the ACME service.

- The Subject Alternative Name (SAN) field is automatically filled with the FortiGate DNS hostname. It cannot be edited, wildcards cannot be used, and multiple SANs cannot be added.

### Security

FortiOS supports two forms of ACME challenge for Let's Encrypt: TLS-ALPN-01 (on TCP/443) and HTTP-01 (on TCP/80). By default, it uses the TLS-ALPN-01 challenge. See Challenge Types for an overview of the Let's Encrypt challenge types.

**TLS-ALPN-01**

This challenge requires the FortiGate to provide a self-signed certificate that includes specific requirements for ACME, such as SAN and acmeIdentifier. This self-signed certificate is often identified by security scans as an issue, but this is expected behavior for the TLS-ALPN-01 challenge. See RFC 8737 for details.

**HTTP-01**

As indicated by the lack of an *s* in the protocol name, HTTP-01 uses an unencrypted protocol (HTTP) to complete the challenge on TCP/80. This is often identified by security scans as an issue, but this is expected behavior.

### Example

This example shows how to import an ACME certificate from Let's Encrypt, and use it for secured remote administrator access to the FortiGate.

<!-- page 4441 -->

**To generate a certificate using ACME and Let’s Encrypt:**

**1.** Go to *System > Certificates* and click *Create/Import > Certificate*.

**2.** Click *Use Let's Encrypt*. **3.** Set *Certificate name* to an appropriate name for the certificate. This is what is referenced when using the certificate in FortiGate configurations. **4.** Set *Domain* to the public FQDN of the FortiGate. **5.** Set *Email* to a valid email address. The email is not used during the enrollment process.

**6.** Click *Create*. **7.** Set the *ACME interface*, on which the ACME client will listen for challenges in order to provision and renew certificates. The challenge is how the certificate signing request is validated by Let's Encrypt.

<!-- page 4442 -->

**8.** Click *OK*. Let's Encrypt provisions the certificate and the certificate is added to the certificate list in the *Local Certificates* section. **9.** Click *View Details* to verify that the FortiGate's FQDN is in the certificate's *Subject: Common Name (CN)*.

**To import an ACME certificate in the CLI:**

**1.** Set the interface that the FortiGate communicates with Let's Encrypt on:

```
config system acme
    set interface "port1"
end
```

**2.** Make sure that the FortiGate can contact the Let's Encrypt enrollment server:

```
# execute ping acme-v02.api.letsencrypt.org
PING ca80a1adb12a4fbdac5ffcbc944e9a61.pacloudflare.com (172.65.32.248): 56 data bytes
64 bytes from 172.65.32.248: icmp_seq=0 ttl=60 time=2.0 ms
64 bytes from 172.65.32.248: icmp_seq=1 ttl=60 time=1.7 ms
64 bytes from 172.65.32.248: icmp_seq=2 ttl=60 time=1.7 ms
64 bytes from 172.65.32.248: icmp_seq=3 ttl=60 time=2.1 ms
64 bytes from 172.65.32.248: icmp_seq=4 ttl=60 time=2.0 ms
--- ca80a1adb12a4fbdac5ffcbc944e9a61.pacloudflare.com ping statistics ---
5 packets transmitted, 5 packets received, 0% packet loss
round-trip min/avg/max = 1.7/1.9/2.1 ms
```

**3.** Configure the local certificate request:

```
config vpn certificate local
    edit "acme-test"
        set enroll-protocol acme2
        set acme-domain "test.ftntlab.de"
        set acme-email "techdoc@fortinet.com"
    next
By enabling this feature you declare that you agree to the Terms of Service at https://acme-
v02.api.letsencrypt.org/directory
Do you want to continue? (y/n)y
end
```

**4.** Verify that the enrollment was successful:

<!-- page 4443 -->

```
# get vpn certificate local details acme-test
path=vpn.certificate, objname=local, tablename=(null), size=2632
== [ acme-test ]
        Name:
                     acme-test
        Subject:
                     CN = test.ftntlab.de
        Issuer:
                     C = US, O = Let's Encrypt, CN = R3
        Valid from:
                     2021-03-11 17:43:04
                                          GMT
        Valid to:
                     2021-06-09 17:43:04
                                          GMT
        Fingerprint: 9A:03:0F:41:29:D7:01:45:04:F3:16:C0:BD:63:A2:DB
        Serial Num:
                     03:d3:55:80:d2:e9:01:b4:ca:80:3f:2e:fc:24:65:ad:7c:0c
ACME details:
        Status: The certificate for the managed domain has been renewed successfully and can
be used (valid since Thu, 11 Mar 2021 17:43:04 GMT).
        Staging status: Nothing in staging
```

**5.** Check the ACME client full status log for the CN domain:

```
# diagnose sys acme status-full test.ftntlab.de
{
  "name": "test.ftntlab.de",
  "finished": true,
  "notified": false,
  "last-run": "Thu, 11 Mar 2021 18:43:02 GMT",
  "valid-from": "Thu, 11 Mar 2021 17:43:04 GMT",
  "errors": 0,
  "last": {
    "status": 0,
    "detail": "The certificate for the managed domain has been renewed successfully and can be
used (valid since Thu, 11 Mar 2021 17:43:04 GMT). A graceful server restart now is
recommended.",
    "valid-from": "Thu, 11 Mar 2021 17:43:04 GMT"
  },
  "log": {
    "entries": [
      {
        "when": "Thu, 11 Mar 2021 18:43:05 GMT",
        "type": "message-renewed"
      },
      ...
      {
        "when": "Thu, 11 Mar 2021 18:43:02 GMT",
        "type": "starting"
      }
    ]
  }
}
```

**To exchange the default FortiGate administration server certificate for the new public Let's Encrypt server certificate in the GUI:**

**1.** Go to *System > Settings > Access*. **2.** Set *HTTPS server certificate* to the new certificate.

<!-- page 4444 -->

**3.** Click *Apply*. **4.** Log in to the FortiGate using an administrator account from any internet browser. There should be no warnings related to non-trusted certificates, and the certificate path should be valid.

**To exchange the default FortiGate administration server certificate for the new public Let's Encrypt server certificate in the CLI:**

```
config system global
    set admin-server-cert "acme-test"
end
```

When you log in to the FortiGate using an administrator account there should be no warnings related to non-trusted certificates, and the certificate path should be valid.

## Generate a new certificate

The FortiGate can generate a certificate using a pre-loaded, self-signed CA certificate: *Fortinet_CA_SSL*, instead of generating a CSR and providing it to a CA for signing. It is recommended that a server certificate from a well-known and trusted CA is used.

**To generate a new certificate:**

**1.** Go to *System > Certificates* and select *Create/Import > Certificate*. **2.** Click *Generate Certificate*. **3.** Set *Certificate name* to the name of the certificate. This is what is referenced when using the certificate in FortiGate configurations. **4.** Set the *Common name* (CN) for the certificate. The common name should match the FQDN or IP of the primary Agentless VPN interface. **5.** Optionally, set the *Subject alternative name*. **6.** Click *Download CA Certificate* to download the CA certificate so that it can be installed or imported to all the machines that need to trust this certificate.

<!-- page 4445 -->

**7.** Click *Create*. **8.** After the certificate is created, click *Download Certificate* to download the certificate. Click *View Details* to review the certificate details.

**9.** Click *OK*.

## Regenerate default certificates

The FortiGate includes default certificates that are generated the first time that the FortiGate is booted up. In some circumstances, it can be necessary to regenerate these certificates, such as when they are nearing expiry, or if the key becomes compromised.

**To regenerate default certificates:**

```
# execute vpn certificate local generate default-gui-mgmt-cert
# execute vpn certificate local generate default-ssl-ca
# execute vpn certificate local generate default-ssl-ca-untrusted
# execute vpn certificate local generate default-ssl-key-certs
# execute vpn certificate local generate default-ssl-serv-key
```

<!-- page 4446 -->
| `default-gui-mgmt-cert` | Regenerate the default GUI management admin-server (Fortinet_GUI_ Server) certificate. |
|---|---|
| `default-ssl-ca` | Regenerate the default CA certificate (Fortinet_CA_SSL) used by SSL Inspection. |
| `default-ssl-ca-untrusted` | Regenerate the default untrusted CA certificate (Fortinet_CA_Untrusted) used by SSL Inspection. |
| `default-ssl-key-certs` | Regenerate the default RSA, DSA, ECDSA, and EdDSA key certificates for SSL resign: • Fortinet_SSL_DSA1024 • Fortinet_SSL_DSA2048 • Fortinet_SSL_ECDSA256 • Fortinet_SSL_ECDSA384 • Fortinet_SSL_ECDSA521 • Fortinet_SSL_ED448 • Fortinet_SSL_ED25519 • Fortinet_SSL_RSA1024 • Fortinet_SSL_RSA2048 • Fortinet_SSL_RSA4096 |
| `default-ssl-serv-key` | Regenerate the default server key (Fortinet_SSL) used by SSL Inspection. |

## Import a certificate

You can upload a certificate to the FortiGate that was generated on its own. This is typical of wildcard certificates (*.domain.tld) where the same certificate is used across multiple devices (FGT.domain.tld, FAZ.domain.tld, and so on), but can also be used for individual certificates as long as the information provided to the signing CA matches that of the FortiGate.

Any certificate uploaded to a VDOM is only accessible to that VDOM. Any certificate uploaded to the Global VDOM is globally accessible by all VDOMs.

A signed certificate that is created using a CSR that was generated by the FortiGate does not include a private key, and can be imported to the FortiGate from a the management computer or a TFTP file server.

There are three options:

- Local certificate on page 4446

- PKCS #12 certificate on page 4447

- Certificate on page 4448

### Local certificate

This option allows you to upload a single file and no key. Use it when you have created a CSR on the FortiGate (Generate a CSR on page 4449), as the key is generated as part of the CSR process and remains on the

<!-- page 4447 -->

FortiGate. You must upload a .CER file.

When you create or import a local certificate, FortiGate imports the leaf certificate only without including any signing CA certificates.

When you create or import a local certificate, FortiGate imports the leaf certificate only without including any signing CA certificates.

**To import a local certificate in the GUI:**

**1.** Go to *System > Certificates* and select *Create/Import > Certificate*. **2.** Click *Import Certificate*. **3.** Set *Type* to *Local Certificate*. **4.** Click *Upload*, and locate the certificate on the management computer.

**5.** Click *Create*, then click *OK* on the confirmation page.

**To import a local certificate in the CLI:**

```
execute vpn certificate local import tftp <filename> <tftp_IP> cer
```

### PKCS #12 certificate

This option takes a specific certificate file type that contains the private key. The certificate is encrypted and a password must be supplied with the certificate file. PKCS #12 certificates are .PFX files.

**To import a PKCS #12 certificate in the GUI:**

**1.** Go to *System > Certificates* and select *Create/Import > Certificate*. **2.** Click *Import Certificate*. **3.** Set *Type* to *PKCS #12 Certificate*. **4.** Click *Upload*, and locate the certificate on the management computer. **5.** Enter the password, then confirm the password. **6.** Optionally, customize the *Certificate name*. **7.** Click *Create*, then click *OK* on the confirmation page.

<!-- page 4448 -->

**To import a PKCS #12 certificate in the CLI:**

```
execute vpn certificate local import tftp <filename> <tftp_IP> p12 <password>
```

### Certificate

This option is intended for certificates that were generated without using the FortiGate’s CSR. Because the certificate private key is being uploaded, a password is required. This option is similar to PKCS #12 certificate, but the certificate and key file are separate files, usually .CER and .PEM files.

**To import a certificate in the GUI:**

**1.** Go to *System > Certificates* and select *Create/Import > Certificate*. **2.** Click *Import Certificate*. **3.** Set *Type* to *Certificate*. **4.** In the *Certificate* field, click *Upload*, and locate the certificate on the management computer. **5.** In the *Key file* field, click *Upload*, and locate the key file on the management computer. **6.** Enter the password, then confirm the password.

**7.** Optionally, customize the *Certificate name*. **8.** Click *Create*, then click *OK* on the confirmation page.

**To import a certificate that requires a private key to a VDOM, or when VDOMs are disabled:**

```
config vpn certificate {local | ca | remote | ocsp-server | crl}
```

Refer to the FortiOS CLI Reference for detailed options for each certificate type (local, CA, remote, OSCP server, CRL).

**To import a global certificate that requires a private key when VDOMs are enabled:**

```
config certificate {local | ca | remote | crl}
```

This command is only available when VDOMs are enabled. For details, see the FortiOS CLI Reference.

<!-- page 4449 -->

## Generate a CSR

Certificate signing requests (CSRs) are used to generate a certificate which is then signed by a CA to create a chain of trust. The CSR includes details about the FortiGate and its public key. A CSR is not strictly necessary; some CAs allow you to provide the details of the FortiGate manually, but a CSR helps streamline the process.

**To generate a CSR in the GUI:**

**1.** Go to *System > Certificates* and select *Create/Import > Generate CSR*.

**2.** Enter the following information:

| **Certificate Name** | Enter the certificate name; this is how it will appear in the *Local* *Certificates* list. |
|---|---|
| **Subject Information** | Specify an ID type: host IP address, domain name (FQDN), or email address. |
| **Optional Information** | Although listed as optional, we recommended entering the information for each field in this section. If you are generating a CSR for a third-party CA, you need to insure that these values reflect those listed for your company or organization at said certificate authority. If you are generating a certificate for a Microsoft CA, you need to check with the administrator regarding these values. |

| **Organization Unit** | Enter the name of the organizational unit under which the certificate will be issued. |
|---|---|
| **Organization** | Enter the overall name of the organization. |
| **Locality(City)** | Enter the city where the SSL certificate is located. |
| **State / Province** | Some issuers will reject a CSR that has an abbreviated state or province, so enter the full name of the state or province. |
| **Country / Region** | Enable the option and select the country from the dropdown. |
| **E-Mail** | Enter the email address of the technical contact for the SSL certificate that is being requested. |
| **Subject Alternative** **Name** | This field allows multiple domains to be used in an SSL certificate. Select from email addresses, IP addresses, URIs, DNS names, and so on. You can use multiple of the same type, or a variety of different types at the same time. Examples: `DNS:example.fortinet.com` `IP Address:192.168.99.100` `email:user1@fortinet.com` `IP:192.168.99.101, email:user2@fortinet.com` |
| **Password for private** **key** | If supplied, this is used as an encryption password for the private key file. |
| **Key Type** | Select *RSA* or *Elliptic Curve*. |
| **Key Size** | When *Key Type* is *RSA*, select 1024, 1536, 2048, or 4096 for bit- size/strength. We recommend using at least 2048 if your CA can issue certificates of that size. |
| **Curve Name** | When *Key Type* is *Elliptic Curve*, select the elliptic curve type: secp256r1, secp384r1, or secp521r1. |
| **Enrollment Method** | Select one of the following methods that determines how the CSR will be signed. • *File Based*: this will generate a certificate in the certificate menu under *Local Certificate*, which differs from the existing ones because it has no *Subject*, *Comments*, *Issuer*, or *Expires* values in the table. It will also show a *Pending* status because it is only a CSR at the moment and cannot function as a certificate just yet. You can download the CSR to provide to a CA for signing. If you open the CSR file, it should look similar to this: `-----BEGIN CERTIFICATE REQUEST-----` `MIIC7jCCAdYCAQAwgZUxCzAJBgNVBAYT (… )HEKjDX+Hg==` `-----END CERTIFICATE REQUEST-----` Next. the CSR file is supplied to a CA for signing and the returned file from the CA should be in .CER format. This file is then uploaded to the FortiGate by going to *System >* *Certificates > Import > Local Certificate* and uploading the CER file. • *Online SCEP*: the Simple Certificate Enrollment Protocol (SCEP) allows devices to enroll for a certificate by using a URL and a |

<!-- page 4450 -->

<!-- page 4451 -->

> password. The SCEP server works as a proxy to forward the FortiGate’s request to the CA and returns the result to the FortiGate (setting up an SCEP server is beyond the scope of this topic). Once the request is approved by the SCEP server, the FortiGate will have a signed certificate containing the details provided in the CSR.

**3.** Click *OK*. The CSR generated, and can be downloaded from the local certificate list.

**To generate a CSR in the CLI:**

```
# execute vpn certificate local generate cmp-ec <certificate_name> <key_size> <server> <path>
<server_certificate> <auth_certificate> <user> <password> <subject> [SANs] [source_IP]
# execute vpn certificate local generate cmp-rsa <certificate_name> <key_size> <server> <path>
<server_certificate> <auth_certificate> <user> <password> <subject> [SANs] [source_IP]
# execute vpn certificate local generate ec <certificate_name> <curve_name> <subject> <country>
<state/province> <city> <organization> <OU> <email> [SANs] [options]
# execute vpn certificate local generate rsa <certificate_name> <key_size> <subject> <country>
<state/province> <city> <organization> <OU> <email> [SANs] [options]
```

| cmp-ec | Generate an ECDSA certificate request over CMPv2. To enable SSL/TLS, append `https://` to the server address. |
|---|---|
| cmp-rsa | Generate a RSA certificate request over CMPv2. To enable SSL/TLS, append `https://` to the server address. |
| ec | Generate an elliptic curve certificate request. |
| rsa | Generate a RSA certificate request. |

## CA certificate

FortiGates come with many CA certificates from well-known certificate authorities pre-installed, just as most modern operating systems like Windows and MacOS. Use this option to add private CA certificates to the FortiGate so that certificates signed by this private CA are trusted by the FortiGate.

For example, a private CA can be used when two FortiGates are establishing a site-to-site VPN tunnel using a certificate not signed by a public or trustworthy CA, or for your LDAPS connection to your corporate AD server that also uses a certificate signed with a private CA in your domain. It is very common to upload a private CA when using PKI user authentication, since most PKI user certificates will be signed by an internal CA.3

When you upload a certificate file including multiple CA certificates, FortiGate imports each CA certificate separately.

<!-- page 4452 -->

**To import a CA certificate in the GUI:**

**1.** Go to *System > Certificates* and select *Create/Import > CA Certificate*. **2.** Set the *Type* to *Online SCEP* or *File*.

- *Online SCEP*: Enter the *URL of the SCEP server* and optionally, the *Optional CA Identifier*. The FortiGate contacts an SCEP server to request the CA certificate.

- *File*: Upload the CA certificate file directly from the management computer. **3.** Click *OK*.

**To import a CA certificate in the CLI:**

```
# execute vpn certificate ca import auto <CA_server> [identifier] [source_ip] [fingerprint]
# execute vpn certificate ca import bundle <filename> <tftp_IP>
# execute vpn certificate ca import tftp <filename> <server_address>
# execute vpn certificate ems_ca import tftp <filename> <server_address>
```

| **Command** | **Description** |
|---|---|
| `auto` | Import CA certificate via SCEP. |
| `bundle` | Import certificate bundle from a TFTP server. |
| `tftp` | Import CA certificate from a TFTP server. |

In proxy mode, when building a certificate chain, WAD will consider user-installed CA certificates before falling back to searching CA certificates from FortiGuard or built-in certificates.

## Remote certificate

Remote certificates are public certificates and contain only the public key. They are used to identify a remote device. For example, when configuring your FortiGate for SAML authentication with the FortiGate as an identity provider (IdP), you can optionally specify the service provider (SP) certificate. However, when configuring your FortiGate as a SP, you must specify the certificate used by the IdP. Both these certificates can be uploaded to the FortiGate as a remote certificate, since the private key is not necessary for its implementation.

**To upload a remote certificate in the GUI:**

**1.** Go to *System > Certificates* and select *Create/Import > Remote Certificate*. **2.** Upload the remote certificate file directly from the management computer. **3.** Click *OK*.

**To upload a remote certificate in the CLI:**

```
# execute vpn certificate remote import tftp <file_name> <server_address>
```

<!-- page 4453 -->
## Certificate revocation list

Because it is not possible to recall a certificate, the certificate revocation list (CRL) details certificates signed by valid CAs that should no longer be trusted. Certificates may be revoked for many reasons, such as if the certificate was issued erroneously or if the private key of a valid certificate has been compromised.

**To import a CRL in the GUI:**

**1.** Go to *System > Certificates* and select *Create/Import > CRL*. **2.** Set the *Import Method* to *File Based* or *Online Updating*.

- *File Based*: Upload the CRL file directly from the management computer. CAs publish files containing the list of certificates that should no longer be trusted.

- *Online Updating*: This is the preferred method to keep the list of revoked certificates up to date. Configure the protocols as required.

- *HTTP*: Enter the *URL of the HTTP server*.

- *LDAP*: Select the *LDAP Server* and enter the *Username* and *Password*.

- *SCEP*: Select the *Certificate* and enter the *URL of the SCEP server*.

**3.** Click *OK*.

**To import a CRL in the CLI:**

```
# execute vpn certificate crl import auto <CRL_name>
```

## Export a certificate

Certificates can be downloaded to the management computer in the GUI and exported to a TFTP server in the CLI.

**To back up a certificate in the GUI:**

**1.** Go to *System > Certificates*. **2.** Select the certificate from the list. **3.** Click *Download*. **4.** Save the file to the management computer.

<!-- page 4454 -->

**To export the certificate in the CLI:**

```
# execute vpn certificate ca export tftp <certificate_name> <filename> <tftp_IP>
# execute vpn certificate local export tftp <certificate_name> <file_type> <filename> <tftp_
server>
# execute vpn certificate remote export tftp <certificate_name> <filename> <tftp_server>
```

## Uploading certificates using an API

There are several API methods to upload a certificate based on the type and purpose of the certificate. The parameters of each method are available options, and some methods do not require all parameters to upload the certificate.

When uploading a certificate to the FortiGate using API, the certificate must be provided to the FortiGate in Base64 encoding. You must create a REST API user to authenticate to the FortiGate and use the generated API token in the request.

### api/v2/monitor/vpn-certificate/ca/import

```
{
  "import_method": "[file|scep]",
  "scep_url": "string",
  "scep_ca_id": "string",
  "scope": "[vdom*|global]",
  "file_content": "string"
}
```

### api/v2/monitor/vpn-certificate/crl/import

```
{
  "scope": "[vdom*|global]",
  "file_content": "string"
}
```

### api/v2/monitor/vpn-certificate/local/import

```
{
  "type": "[local|pkcs12|regular]",
  "certname": "string",
  "password": "string",
  "key_file_content": "string",
  "scope": "[vdom*|global]",
  "acme-domain": "string",
  "acme-email": "string",
  "acme-ca-url": "string",
  "acme-rsa-key-size": 0,
  "acme-renew-window": 0,
  "file_content": "string"
}
```

<!-- page 4455 -->
### api/v2/monitor/vpn-certificate/remote/import

```
{
  "scope": "[vdom*|global]",
  "file_content": "string"
}
```

### api/v2/monitor/vpn-certificate/csr/generate

```
{
  "certname": "string",
  "subject": "string",
  "keytype": "[rsa|ec]",
  "keysize": [1024|1536|2048|4096],
  "curvename": "[secp256r1|secp384r1|secp521r1]",
  "orgunits": [
    "string"
  ],
  "org": "string",
  "city": "string",
  "state": "string",
  "countrycode": "string",
  "email": "string",
  "sub_alt_name": "string",
  "password": "string",
  "scep_url": "string",
  "scep_password": "string",
  "scope": "[vdom*|global]"
}
```

### Example

In this example, a PKCS 12 certificate is uploaded as a local certificate using Postman as the API client. PowerShell is used for the Base64 encoding.

**To upload a PKCS 12 certificate using an API:**

**1.** In PowerShell , encode the PKCS 12 certificate to Base64:

```
cd C:\users\username\desktop
$pkcs12cert = get-content 'C:\users\path\to\certificate\certificatename.p12' -Encoding Byte
[System.Convert]::ToBase64String($pkcs12cert) | Out-File ‘base12encodedcert.txt’
```

These three lines of code do the following:

<!-- page 4456 -->

**a.** Changes to working directory to the location where the encoded certificate will be created. In this example, it is the desktop. **b.** Creates a variable called `pkcs12cert` and defines it as the certificate file by specifying the full path to the certificate. **c.** Creates a text file called `base12encodedcert` at the location specified in the first step. You will copy and paste the contents of this as `file_content` later in Postman. **2.** Generate an API token on the FortiGate by creating a REST API user. See Generate an API token on the FKYC. A subscription to the Fortinet KYC Network is required to view this topic. **3.** Open Postman and create a new request: **a.** Click the *+*. **b.** Click the *Authorization* tab and in the *Type* dropdown, select *API Key*. **c.** For *Key*, enter *access_token* and enter the *Value* for the API user. **d.** For *Add to*, select *Query Params*.

**4.** In the HTTP request dropdown, change the request from *GET* to *POST*, and enter the FortiGate’s IP address and the URL of the API call. **5.** Click the *Body* tab, and copy and paste the API parameters.

<!-- page 4457 -->

**6.** Remove unnecessary parameters (ACME related parameters and `key_file_content`) and enter the correct settings for your certificate. Copy and paste the contents of the file generated by PowerShell earlier into `file_content`.

**7.** Click *Send*. The lower window will return the results.

<!-- page 4458 -->

**8.** In FortiOS, go to *System > Certificates* and verify that the uploaded certificate is shown in the table (*api_* *crt*).

**To debug using the HTTPS daemon:**

```
# diagnose debug reset
# diagnose debug enable
# diagnose debug application httpsd -1
<output>
# diagnose debug disable
```

<!-- page 4459 -->
## Procuring and importing a signed SSL certificate

A signed SSL certificate can be used when configuring Agentless VPN, for administrator GUI access, and for other functions that require a certificate.

Before creating a certificate, you must have a registered domain. With a valid FortiGuard subscription, FortiDDNS can be used to register a domain; see DDNS on page 433 for more information.

Follow these instructions to purchase, import, and use a signed SSL certificate:

- Obtain, setup, and download an SSL certificate package from a certificate authority

- Generate a CSR

- Import the signed certificate into your FortiGate

- Configure your FortiGate to use the signed certificate

### Obtain, setup, and download an SSL certificate package from a certificate authority

SSL certificate packages can be purchased from any Certificate Authority (CA), such as DigiCert, GoDaddy, or GlobalSign.

Let's Encrypt can be used to generate a free, trusted SSL certificate. See Automatically provision a certificate on page 4439 for more information.

A third party CA might not sign a certificate with an intranet name or IP address. For details, see Can I request a certificate for an intranet name or IP address?

The process for purchasing, setting up, and downloading a certificate will vary depending on the CA that is used, and if a CSR must be generated on the FortiGate.

**To purchase a certificate package:**

**1.** Create an account with your chosen vendor, or use the account that you used to purchase your domain. **2.** Locate the SSL Certificates page. **3.** Purchase a basic SSL certificate for domain validation only. If required, a more secure SSL certificate can be purchased. **4.** If required, load the CSR, either by uploaded the text file or copying and pasting the contents into the requisite text box. See Generate a CSR on page 4460 for information on generating the CSR on the FortiGate. **5.** If required, set the server type to *Other*. **6.** Verify the certificate per the requirements of the CA. **7.** Download the signed certificate to your computer.

<!-- page 4460 -->

**8.** Import the signed certificate into your FortiGate; see Import the signed certificate into your FortiGate on page 4460.

### Generate a CSR

Some CAs can auto-generate the CSR during the signing process, or provide tools for creating CSRs. If necessary, a CSR can be created in your FortiGate device’s GUI.

**To generate a CSR on your FortiGate:**

**1.** Go to *System > Certificates* and select *Create/Import > Generate CSR*. **2.** Configure the CSR:

- Ensure that the certificate has a unique name.

- Set the *ID Type* to *Domain Name* and enter a *Domain Name*.

- An email address is required.

- Ensure that the *Key Size* is set to *2048 Bit*.

- Set the *Enrollment Method* to *File Based*. **3.** Click *OK*. The CSR will be added to the certificate list with a status of *PENDING*. **4.** In the certificate list, select the new CSR then click *Download* to save the CSR to your computer. The CSR file can be opened in any text editor, and will resemble the following:

```
-----BEGIN CERTIFICATE REQUEST-----
MIICuTCCAaECAQAwSzEcMBoGA1UEAxMTZm9ydGlzc2x2cG5kZW1vLmNvbTErMCkG
CSqGSIb3DQEJARYcZm9ydGlzc2x2cG5kZW1vQGZvcnRpbmV0LmNvbTCCASIwDQYJ
KoZIhvcNAQEBBQADggEPADCCAQoCggEBAMtnpNoR20NH2+UEX/NsyCmZhQqc4af3
Be1u9iOoNbo9Fk42gw47r71moAN+1jTL/Tcp3hRhXtpgoI7Zh3vjZnBbD2wwU8Ow
U7d1h5MULyMehR9r4T6OAJl4KbKPt5u90r5SpIb6mM1OIKvzMncuRS66rW1St0KP
mp/f6QjpjMrthnyJkCejgyTA1YwWNuT9BcO6PTkxBqVMLaRP6TUH6He9uhOx1Cj/
5tzvSdAozZIr2moMieQy0lNd6oQcgpdzaB9QN41+cZOlUXRCMPoH7E4KUe3/Gnis
+NMdQ8rIBijvWCXrKj20wb6sUEjAGJkcXlqVHWYCKWXl6Owejmc4ipkCAwEAAaAp
MCcGCSqGSIb3DQEJDjEaMBgwCQYDVR0TBAIwADALBgNVHQ8EBAMCBaAwDQYJKoZI
hvcNAQELBQADggEBAJKhtz2BPIKeHH9HcJKnfBKL+a6vu1l+1sW+YqnyD+3oR9ec
0eCmLnPxyyxsVel/tRsUg4DTfmooLNDhOjgfMsWxAGUQgrDH2k87cw6kiDAPCqv1
b+hFPNKZQSd09+HXAvOpXrMlrw5YdSaoRnau6Q02yUIYennKTIzFIscgh1mk4FSe
mb12DhPF+QydDCGDgtqnQbfxlDC0WmDcmxwa/0ZktoQhhhEbYgJ2O7l4TMqOxs/q
AZgwJlSNGBALLA2AxkIRUMKUteDdXz0QE8xNrvZpLTbWCNIpYJdRRqSd5C1w2VF4
CFgugTjFaJ13kYmBimeMRQsFtjLV5AxN+bUUsnQ=
-----END CERTIFICATE REQUEST-----
```

### Import the signed certificate into your FortiGate

**To import the signed certificate into your FortiGate:**

**1.** Unzip the file downloaded from the CA. There should be two CRT files: a CA certificate with *bundle* in the file name, and a local certificate. **2.** Import the local certificate:

<!-- page 4461 -->

**a.** Go to *System > Certificates* and select *Create/Import > Certificate*. **b.** Click *Import Certificate*. **c.** Set *Type* to *Local Certificate*, upload the local certificate file, then click *Create*. See Local certificate on page 4446 for more information. The status of the certificate will change from *PENDING* to *OK*. **3.** Import the CA certificate: **a.** Go to *System > Certificates* and select *Create/Import > CA Certificate*. **b.** Set the *Type* to *File*, upload the CA certificate file, then click *OK*. See CA certificate on page 4451 for more information. The CA certificate will be listed in the *CA Certificates* section of the certificates list.

### Configure your FortiGate to use the signed certificate

After the signed certificates have been imported, you can use it when configuring Agentless VPN, for administrator GUI access, and for other functions that require a certificate.

**To configure your FortiGate to use the signed certificate for Agentless VPN:**

**1.** Go to *VPN > Agentless VPN Settings*. **2.** Set *Server Certificate* to the new certificate. **3.** Configure other settings as needed. **4.** Click *Apply*.

For more information on configuring Agentless VPN, see Agentless VPN on page 3788.

**To configure using the certificate for administrator GUI access in the CLI:**

```
config system global
    set admin-server-cert fortisslvpndemo
end
```

**To change the certificate that is used for administrator GUI access in the GUI:**

**1.** Go to *System > Settings > Access*. **2.** In the *Administration settings* section, change *HTTPS server certificate* as needed. **3.** Click *Apply*. You will be logged out of FortiOS.

## Microsoft CA deep packet inspection

In most production environments, you want to use a certificate issued by your own PKI for deep packet inspection (DPI). This is due to the trust relationship involved with certificates and the access (trust) they are given. As such, it is extremely important to take precautions that these certificates are not misused and in the event that they are compromised, you retain the ability to revoke their validity.

Microsoft PKI best practice utilizes a two-tier system where a Root CA signs a sub-CA (or Issuing CA, named after its role), and this Sub-CA is used to sign (sometimes referred to as *generate*) end-entity certificates, such

<!-- page 4462 -->

as the certificate used by FortiGates for DPI. The purpose of this two tier system is to keep the Root CA offline so that the private key of the Root CA is better protected from being compromised.

If a sub-CA becomes compromised, it can be removed from the PKI. If the Root CA becomes compromised, the entire PKI must be replaced. Therefore, the following steps take place on a sub-CA of the Root CA for your organization.

Complete the following steps to create your own sub-CA certificate and use it for DPI:

**1.** Create a Microsoft sub-CA certificate **2.** Export the certificate and private key **3.** Import the certificate and private key into the FortiGate **4.** Configure a firewall policy for DPI **5.** Verify that the sub CA certificate is being used for DPI

The FortiGate firewall uses information in the original web server certificate (e.g. www.google.com), then issues a new certificate signed by the DPI certificate. The FortiGate then sends this new certificate along with the issuing DPI certificate to the client's web browser when the SSL session is being established.

The browser verifies that the web server certificate (e.g.www.google.com) was issued by a valid CA, then looks for the issuing CA of the DPI certificate in its local trusted Root-CA store to complete the path to trusted Root-CA. In this case, the issuing CA is a sub-CA of the Root-CA. The end device will need a trust chain to ensure it understands that this sub-CA is approved by the Root-CA that the device trusts.

The Root-CA certificate is normally deployed to all client PCs in the Windows domain, so the client can complete the certificate path up to a trusted root CA. Note that this is the public key of the Root-CA. The FortiGate now controls and can inspect the two HTTPS sessions: one with the external web server, and one with the client PC.

### Create a Microsoft sub-CA certificate

A Microsoft sub-CA certificate can be created directly on a Microsoft sub-CA server, or remotely using a web browser.

Creating a certificate remotely requires that the web enrollment option is configured on the Microsoft sub-CA server. Remote certificate requests require HTTPS; requests are not allowed with HTTP.

**To create a Microsoft sub CA certificate remotely:**

**1.** Open a web browser and go to one of the following URLs:

- *https://<FQDN-CA-server>/CertSrv*

- *https://<IP-CA-server>/CertSrv* **2.** Log in to a domain administrator account that has web enrollment rights.

<!-- page 4463 -->

**3.** Click *Request a certificate*. **4.** Click *advanced certificate request*.

**5.** Click *Create and submit a request to this CA*, then click *Yes* in the *Web Access Confirmation* warning. **6.** For the *Certificate Template*, select *Subordinate Certification Authority*. **7.** Enable *Mark keys as exportable*. **8.** Fill out the remaining information according to your security policy.

**9.** Submit the request. **10.** Click *Yes* in the *Web Access Confirmation* warning. **11.** Click *Install this certificate*. The certificate and private key are located in the current user's certificate store.

### Export the certificate and private key

**To export the certificate and private key:**

**1.** Open the Microsoft Management Console (MMC) and add the *Certificate Snap-in*. **2.** Go to the user's certificate store to locate the sub CA certificate that you just installed.

**3.** Right-click the certificate and select *All Tasks > Export*.

<!-- page 4464 -->

**4.** Click *Next* to start the *Microsoft Certificate Export Wizard*. **5.** Follow the steps in the wizard:

- When asked, select *Yes, export the private key*.

- Only the PKCS #12 (.PFX) format is available, and it requires a password.

- When selecting the encryption type, select *TripleDES-SHA1* if you are using an older version of FortiOS (5.6.9 and earlier). Otherwise, select *AES256-SHA256*.

**6.** Complete the wizard, and save the DPI certificate to a local folder.

### Import the certificate and private key into the FortiGate

The certificate can be imported from the local computer using the GUI, or from a TFTP server using the CLI.

After importing the certificate, you can view it in the GUI to verify that it was successfully imported.

**To import the certificate and private key into the FortiGate in the GUI:**

**1.** Go to *System > Certificates* and select *Create/Import > Certificate*. **2.** Click *Import Certificate*. **3.** Set *Type* to *PKCS #12 Certificate*. **4.** Click *Upload*, and locate the certificate on the management computer. **5.** Enter the password, then confirm the password. **6.** Optionally, customize the *Certificate name*.

**7.** Click *OK*.

**To import the certificate and private key into the FortiGate in the CLI:**

```
execute vpn certificate local import tftp fsso2019subca-AES256.pfx <tftp_IP> p12 <password>
```

<!-- page 4465 -->
**To verify that the certificate was imported:**

**1.** Go to *System > Certificates*. **2.** Locate the newly imported certificate in the table. **3.** Select the certificate and click *View Details* to view the certificate details.

### Configure a firewall policy for DPI

The certificate is used in an SSL/SSH inspection profile that is then used in a firewall policy.

**To configure a firewall policy for DPI:**

**1.** Go to *Security Profiles > SSL/SSH Inspection* and click *Create New*. **2.** Configure the inspection profile, selecting the new certificate

**3.** Click *Apply*. **4.** Go to *Policy & Objects > Firewall Policy*. **5.** Create a new policy, or edit an existing policy. **6.** In the *SSL Inspection* field, select the new SSL inspection profile.

**7.** Configure the remaining settings as needed. **8.** Click *OK*.

<!-- page 4466 -->

### Verify that the sub CA certificate is being used for DPI

You can verify that the certificate is being used for resigning web server certificates when a user connects to an external HTTPS website.

**To verify that the certificate is being used:**

**1.** On a client PC that is behind the FortiGate, go to an external HTTPS website. When connecting to the website, no certificate warning should be shown. **2.** In your web browser, view the certificate and certificate path. The methods for doing this vary depending on the browser. See your browsers documentation for information.

## Administrative access using certificates

Certificates can be used for administrative authentication.

Generated key pairs can also be used for this authentication. See Public key SSH access on page 4187 for information about generating a key pair.

**To log in to the FortiGate with a certificate private key:**

**1.** On the PC, generate a certificate. **2.** In FortiOS, import the PEM file for the remote certificate:

```
# execute vpn certificate remote import tftp certificate.pem 172.16.200.55
```

**3.** Display the imported remote certificate:

```
config certificate remote
    edit "REMOTE_Cert_1"
    next
end
```

**4.** Apply the remote certificate to the administrative user:

```
config system admin
    edit "admin1"
        set accprofile "prof_admin"
        set vdom "root"
        set ssh-certificate "REMOTE_Cert_1"
        set password ************
    next
end
```

**5.** On the PC, verify that the administrator can log in to the FortiGate with the SSH certificate:

<!-- page 4467 -->

```
root@PC05:~# ssh -i certificate-private.pem admin1@172.16.200.1
FortiGate-101F $ get system status
Version: FortiGate-101F v7.0.2,build0234,211019 (GA)
```

## Creating certificates with XCA

This topic explains how to generate various certificates to be used in conjunction with a FortiGate, including:

- CA certificate Signing server and client certificates

- 

- Issuing subordinate CAs for deep inspection

- Server certificate

- SSL/TLS web administration authentication

- VPN authentication

- Internal SSL server protection

- Client certificate

- End user authentication for SSL or IPsec VPN

XCA is an x509 certificate generation tool that handles RSA, DSA, and EC keys, as well as certificate signing requests (PKCS #10) and CRLs.

There are several options for generating and managing certificates. This topic covers basic certificate generation for XCA. It is not a comprehensive guide to its application and does not explore all options available when generating a certificate.

### Creating the XCA database

Before creating any certificates, you must create an XCA database to group the certificates in. You should use a different database for each PKI you create.

**To create the database:**

**1.** Go to *File > New Database*. **2.** Select a directory to store the created certificates and keys. **3.** Enter a name. The provided password encrypts the private keys and is used to access the XCA database in the future.

The remaining procedures in this topic assume you are using this XCA database.

### Creating a CA certificate

A CA certificate marks the root of a certificate chain. If this CA certificate is trusted by an end entity, any certificates signed by the CA certificate are also trusted.

<!-- page 4468 -->

**To create a CA certificate:**

**1.** Click the *Certificates* tab, then click *New Certificate*. **2.** Edit the *Source* tab: **a.** Set *Template for the new certificate* to *[default] CA*. **b.** Click *Apply extensions*.

**3.** Edit the *Subject* tab: **a.** Enter an *Internal Name* to reference this certificate within XCA. **b.** Enter a *commonName*. **c.** Optionally, click *Add* to add other distinguished name fields. **d.** Since this XCA database does not contain any keys yet, click *Generate a new key*. The *Private key* field is now populated.

<!-- page 4469 -->

**4.** Optionally, edit the *Extensions* tab: **a.** Adjust the *Time range* if needed. **b.** Click *Apply*. **5.** Click *OK*.

### Issuing a subordinate CA certificate for deep inspection

Subordinate CA certificates are similar to CA certificates because they are used to sign other certificates to establish trust of the signed certificate's content. This trust of the signed certificate is only valid if the subordinate CA is also trusted by the client.

When performing deep inspection on a FortiGate, the FortiGate proxies the connection between the endpoint and the server. This is done transparently so that the end user believes they are communicating with the server, and the server with the client. To do this, when the webpage is requested by a client, the FortiGate must present a certificate that matches the requested website and is trusted by the client.

The certificate presented by the FortiGate is generated on-demand to match the requested website and is signed by this subordinate CA to establish trust with the requesting endpoint. The subordinate CA must be installed on the ForitGate (with the private key) and on the client device (without the private key).

A subordinate CA is used in place of a CA so that it may be revoked as necessary. This is critical since the subordinate CA’s private key is exported and becomes susceptible of being compromised. If the CA private key becomes compromised, you would be forced to re-create your entire PKI with a new root CA because root CAs cannot be revoked. See Microsoft CA deep packet inspection on page 4461 for more information about using subordinate CA certificates.

<!-- page 4470 -->

**To issue a subordinate CA certificate for deep inspection:**

**1.** Click the *Certificates* tab, then click *New Certificate*. **2.** Edit the *Source* tab: **a.** Set *Use this Certificate for signing* to the CA created previously. **b.** Set *Template for the new certificate* to *[default] CA*. **c.** Click *Apply extensions*. **3.** Edit the *Subject* tab: **a.** Enter an *Internal Name* to reference this certificate within XCA. **b.** Enter a *commonName*. **c.** Optionally, click *Add* to add other distinguished name fields. **d.** Click *Generate a new key* to create a new private key for the subordinate CA.

**4.** Optionally, edit the *Extensions* tab: **a.** Adjust the *Time range* if needed. **b.** Click *Apply*. **5.** Click *OK*.

### Creating a server host certificate

When a CA signs a host certificate, that CA is vouching for the credentials in the certificate. These credentials are what identifies the host.

Some endpoints can generate a certificate signing request (CSR). A CSR is a certificate outline that specifies the details of the endpoint, including its public key. This allows the CA to review the details and sign the request if they are true. This request is then returned or uploaded to the generating endpoint to be used.

Since some endpoints cannot generate their own CSR, you can create the certificate manually in XCA. If you already have a CSR, use the *Certificate signing requests* tab to import and then sign it.

<!-- page 4471 -->

**To create a server host certificate:**

**1.** Click the *Certificates* tab, then click *New Certificate*. **2.** Edit the *Source* tab: **a.** Set *Template for the new certificate* to *[default] TLS_server*. **b.** Click *Apply extensions*. **c.** In the *Signing* section, select *Use this Certificate for signing* and select the subordinate CA certificate. **3.** Edit the *Subject* tab: **a.** Enter an *Internal Name* to reference this certificate within XCA. **b.** Enter the distinguished name fields as needed. **c.** Click *Generate a new key*.

**4.** Edit the *Extensions* tab: **a.** For *X509v3 Subject Alternative Name*, enter *email:user@domain.tld*. **5.** Click *OK*.

<!-- page 4472 -->

**6.** Click the *Certificates* tab to view the certificate.

This certificate may be used to identify an SSL or TLS server by uploading the certificate and key pair to the server, such as when the FortiGate presents the administrative webpage or for Agentless VPN authentication (see Configure your FortiGate to use the signed certificate on page 4461). Another use case for a server host certificate is to enable SSL server protection so the FortiGate simulates the real server and brokers the connection (see Protecting an SSL server on page 3074).

### Creating a client host certificate

A client host certificate is used to identify an end entity in a more secure way than a username and password. Once the client host certificate is generated, see Agentless VPN with certificate authentication on page 3832 for more information about using the certificate.

**To create a client host certificate:**

**1.** Click the *Certificates* tab, then click *New Certificate*. **2.** Edit the *Source* tab: **a.** In the *Signing* section, select *Use this Certificate for signing* and select the CA or subordinate CA. **b.** Set *Template for the new certificate* to *[default] TLS_client*. **c.** Click *Apply extensions*. **3.** Edit the *Subject* tab: **a.** Enter an *Internal Name* to reference this certificate within XCA. **b.** Enter the distinguished name fields as needed.

<!-- page 4473 -->

**c.** Click *Generate a new key*.

**4.** Click *OK*. **5.** Click the *Certificates* tab. The FortiGate and client certificates are listed under the signing CA certificate and are ready to be exported.

**6.** Select a certificate and click *Export*. **7.** Enter the file name and select an export format. **8.** Click *OK*.

### Certificate formats

Certificate file formats indicate what is contained in the file, how it is formatted, and how it is encoded. See Import a certificate on page 4446 for more information about which formats the FortiGate expects for a given certificate type.

<!-- page 4474 -->

## Enrollment over Secure Transport for automatic certificate management

The FortiGate supports Enrollment over Secure Transport (EST) and the RFC 7030 standards when generating a new CSR request, performing automatic renewals, or manually regenerating a certificate. EST provides more security for automatic certificate management than Simple Certificate Enrollment Protocol (SCEP), which is commonly used for certificate enrollment.

### Background

SCEP helps automate and simplify the process for obtaining a digital certificate from a certificate authority (CA). However, SCEP does not natively support secure connections, and instead relies on the underlying transport protocol to provide security. EST was developed, which uses TLS to establish a secure communication channel over which subsequent certificate management protocol messages like initial certificate enroll and certificate renewal messages are exchanged.

On the FortiGate, when generating a certificate signing request (CSR), you can use the SCEP method to send the request to an SCEP server, or use EST to send the request to an EST server to be signed by a CA.

**To configure the enrollment protocol settings for a local certificate:**

```
config vpn certificate local
    edit <name>
        set enroll-protocol est
        set est-server <string>
        set est-ca-id <string>
        set est-http-username <string>
        set est-http-password <string>
        set est-client-cert <certificate>
        set est-server-cert <certificate>
        set est-srp-username <string>
        set est-srp-password <string>
    next
end
```

| `est-server <string>` | Enter the address and port for EST server (such as https://example.com:1234). |
|---|---|
| `est-ca-id <string>` | Enter the CA identifier of the CA server for signing with EST. |
| `est-http-username <string>` | Enter the HTTP Authentication username for signing with EST. |
| `est-http-password <string>` | Enter the HTTP Authentication password for signing with EST. |
| `est-client-cert` `<certificate>` | Enter the certificate used to authenticate this FortiGate to the EST server. |
| `est-server-cert` `<certificate>` | Enter the EST server's certificate that has to be verifiable by the specified certificate on the FortiGate. |
| `est-srp-username <string>` | Enter the EST SRP authentication username. |
| `est-srp-password <string>` | Enter the EST SRP authentication password. |

<!-- page 4475 -->

**To manually generate a CSR for the EST server to be signed by a CA:**

```
# execute vpn certificate local generate est {reqired_1} {reqired_2} {reqired_3} [options]
```

| option 1 (required) | Name of the local server certificate. |
|---|---|
| option 2 (required) | Cryptography algorithm: `rsa-1024`, `rsa-1536`, `rsa-2048`, `rsa-4096`, `ec-` `secp256r1`, `ec-secp384r1`, or `ec-secp521r1`. |
| option 3 (required) | URL and listening port of the remote EST responder. |
| option 4 (optional) | Server certificate subject in the certificate enroll request. Separate fields by a comma (,). |
| option 5 (optional) | Subject Alternative Name (SAN). This can be an FQDN and/or IP. Use DNS:<FQDN>,IP:<IP_address> for example. If the issuing CA does not support SAN, this option will be ignored. Separate fields by a comma (,). |
| option 6 (optional) | HTTP authentication username. |
| option 7 (optional) | HTTP authentication password. |
| option 8 (optional) | CA identifier. |
| option 9 (optional) | CA certificate used to verify the remote EST responder server certificate and certificates issued by a remote PKI. |
| option 10 (optional) | Password for the private key. |
| option 11 (optional) | Client certificate. |
| option 12 (optional) | Source IP for communications to the CA server. |
| option 13 (optional) | TLS-SRP username. |
| option 14 (optional) | TLS-SRP password. |

### Example 1: enrolling for a new FortiGate server certificate with EST

**To enroll for a new FortiGate server certificate with EST:**

**1.** Verify that the FortiGate can communicate with remote EST responder (testrfc7030.com):

```
# execute ping testrfc7030.com
PING testrfc7030.com (54.70.32.33): 56 data bytes
64 bytes from 54.70.32.33: icmp_seq=0 ttl=31 time=13.6 ms
64 bytes from 54.70.32.33: icmp_seq=1 ttl=31 time=19.1 ms
64 bytes from 54.70.32.33: icmp_seq=2 ttl=31 time=16.5 ms
^C
--- testrfc7030.com ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
round-trip min/avg/max = 13.6/16.4/19.1 ms
```

<!-- page 4476 -->
**2.** Start running debugs to track the progress of the enrollment:

```
# diagnose debug application est -1
# diagnose debug enable
```

**3.** Create a new server CSR file locally and send it to the remote EST responder:

```
# execute vpn certificate local generate est est-test101 ec-secp256r1
https://testrfc7030.com:8443 CN=firewall-portal1,DC=local,DC=COM DNS:firewall-
portal1.local.ca,IP:172.18.60.184 estuser estpwd G_CA_Cert_1
```

The CA certificate (G_CA_Cert_1) is used to verify the remote EST responder server certificate and certificates issued by a remote PKI. testrfc7030.com is a self-signed CA, which by default is not in the local trusted root store and must be imported prior to enrollment. If the CA that issues the server certificate is not in the local root store, an error would appear in the debug messages:

```
# diagnose debug application est -1
# diagnose debug enable
...
[1795] est_curl_req: Error buf: SSL certificate problem: self-signed certificate in
certificate chain,
[2402] est_simple_enroll: Failed to get ca certs: -1.
...
```

**4.** If the enrollment was successful, in a few seconds, a `Done` message appears. Verify the debugs to view the enrollment process. **a.** The remote CA's certificate is retrieved and stored locally in the EST configuration after being verified with the CA in the trusted root store:

```
[1962] __est_curl_set_auth: trace
[2046] __est_curl_set_auth: HTTP Authentication username is set
[2050] __est_curl_set_auth: HTTP Authentication password is set
[2075] __est_get_ca_certs: ============STARTED============
[1728] est_curl_req: URL: https://testrfc7030.com:8443/.well-known/est/cacerts
[1776] est_curl_req: HTTP GET
[143] __curl_ssl_ctx_finalizer: global CAs are loaded.
[165] __curl_ssl_ctx_finalizer: SSL_CTX ex data is set.
[1651] curl_header_debug_func: Header received:HTTP/1.1 200 OK
```

**b.** The debug displays the CA used by the remote EST responder:

```
[1191] save_pkcs7_certs: Saving pkcs7 response
[505] est_print_pkcs7: Certs: (1 in total)
[507] est_print_pkcs7: Cert 1:
[427] est_print_x509:
                              Version: 3 (0x2)
        Serial Number:
            ab:e8:32:e1:f6:6a:6b:43
        Issuer: CN=estExampleCA
        Subject: CN=estExampleCA
        X509v3 extensions:
            X509v3 Basic Constraints:
                CA:TRUE
            X509v3 Subject Key Identifier:
                1A:DF:39:84:C2:56:E6:6C:CF:2A:B4:26:A5:FD:0C:D2:43:F5:3D:3E
[1220] save_pkcs7_certs: Received 1 certs
[1228] save_pkcs7_certs: Saving cert(s):
        is_global:1
        est_url:https://testrfc7030.com:8443
        source_ip:NULL
        ca_identifier:NULL
```

<!-- page 4477 -->
**c.** The CA certificate is imported. FortiOS sends a query to learn about the attributes supported by the CA in the certificate request and will then create the CSR accordingly:

```
[1288] save_pkcs7_certs: CA certs imported!
[2101] __est_get_csr_attrs: ============STARTED============
[1728] est_curl_req: URL: https://testrfc7030.com:8443/.well-known/est/csrattrs
[1776] est_curl_req: HTTP GET
[1651] curl_header_debug_func: Header received:HTTP/1.1 200 OK
[1651] curl_header_debug_func: Header received:Status: 200 OK
[1651] curl_header_debug_func: Header received:Content-Type: application/csrattrs
[1651] curl_header_debug_func: Header received:Content-Transfer-Encoding: base64
[1651] curl_header_debug_func: Header received:Content-Length: 57
[1651] curl_header_debug_func: Header received:
[1787] est_curl_req: Response 200
[1788] est_curl_req: Buffer:MCYGBysGAQEBARYGCSqGSIb3DQEJAQYFK4EEACIGCWCGSAFlAwQCAg==
[1439] decode_csrattrs_callback: Decoding csrattrs, resp->len: 57
[1474] decode_csrattrs_callback: Object: 1.3.6.1.1.1.1.22 undefined
[1474] decode_csrattrs_callback: Object: 1.2.840.113549.1.9.1 emailAddress
[1474] decode_csrattrs_callback: Object: 1.3.132.0.34 secp384r1
[1474] decode_csrattrs_callback: Object: 2.16.840.1.101.3.4.2.2 sha384
```

**d.** The CSR information is generated, which is sent to the remote EST responder:

```
        est_ctx: is_global:1
        vfid:0
        svr_original_url:https://testrfc7030.com:8443
        svr_hostinfo:Exists
        ca_identifier:(null)
        http_username:estuser
        http_password:*
        clt_cert:(null)
        svr_cert:(null)
        srp_username:(null)
        srp_password:(null)
        source_ip:(null)
        need_pop:0
        newcert_name:est-test101
        passwd:(null)
        rsa_keysize:0
        ec_curvename:secp256r1
        subject:CN=firewall-portal1,DC=local,DC=COM
        sub_alt_name:DNS:firewall-portal1.local.ca,IP:172.18.60.184
        svr_cert_x509:NULL
        csr_attrs:Exists
        csr:NULL
        pkey:NULL
        header_ptr:NULL
        tmp_p10:NULL
[2259] __est_simple_enroll: ============STARTED============
```

<!-- page 4478 -->
**e.** The CSR is sent to the EST responder:

```
[1728] est_curl_req: URL: https://testrfc7030.com:8443/.well-known/est/simpleenroll
[1753] est_curl_req: HTTP POST
[1651] curl_header_debug_func: Header received:HTTP/1.1 200 OK
[1651] curl_header_debug_func: Header received:Status: 200 OK
[1651] curl_header_debug_func: Header received:Content-Type: application/pkcs7-mime;
smime-type=certs-only
[1651] curl_header_debug_func: Header received:Content-Transfer-Encoding: base64
[1651] curl_header_debug_func: Header received:Content-Length: 585
[1651] curl_header_debug_func: Header received:
```

**f.** The CA issues the certificate and sends it back in a PKCS #7 structure:

```
[1787] est_curl_req: Response 200
[1788] est_curl_req:
Buffer:MIIBqwYJKoZIhvcNAQcCoIIBnDCCAZgCAQExADALBgkqhkiG9w0BBwGgggGAMIIB
fDCCASOgAwIBAgIDB0aXMAoGCCqGSM49BAMCMBcxFTATBgNVBAMTDGVzdEV4YW1w
...
```

**g.** The FortiGate decodes and displays the attributes of the certificate, then saves the certificate:

```
[1191] save_pkcs7_certs: Saving pkcs7 response
[505] est_print_pkcs7: Certs: (1 in total)
[507] est_print_pkcs7: Cert 1:
[427] est_print_x509:
                              Version: 3 (0x2)
        Serial Number: 476823 (0x74697)
        Issuer: CN=estExampleCA
        Subject: CN=firewall-portal1
        X509v3 extensions:
            X509v3 Basic Constraints:
                CA:FALSE
            X509v3 Key Usage:
                Digital Signature
            X509v3 Subject Key Identifier:
                9B:F8:39:D5:21:E6:FF:49:FF:AC:02:57:5B:FC:4C:1A:8B:1E:5D:8F
            X509v3 Authority Key Identifier:
                1A:DF:39:84:C2:56:E6:6C:CF:2A:B4:26:A5:FD:0C:D2:43:F5:3D:3E
[1220] save_pkcs7_certs: Received 1 certs
[1228] save_pkcs7_certs: Saving cert(s):
        is_global:1
        est_url:https://testrfc7030.com:8443
        source_ip:NULL
        ca_identifier:NULL
[1246] save_pkcs7_certs: Received 1 cert(s)
[427] est_print_x509:
                              Version: 3 (0x2)
        Serial Number: 476823 (0x74697)
        Issuer: CN=estExampleCA
        Subject: CN=firewall-portal1
        X509v3 extensions:
            X509v3 Basic Constraints:
                CA:FALSE
            X509v3 Key Usage:
                Digital Signature
            X509v3 Subject Key Identifier:
                9B:F8:39:D5:21:E6:FF:49:FF:AC:02:57:5B:FC:4C:1A:8B:1E:5D:8F
            X509v3 Authority Key Identifier:
                1A:DF:39:84:C2:56:E6:6C:CF:2A:B4:26:A5:FD:0C:D2:43:F5:3D:3E
[827] est_cmdb_update_cert: Cert est-test101 updated in CMDB
[1276] save_pkcs7_certs: The cert is saved!
[592] est_ctx_clear_tmp_data: trace
[2408] est_simple_enroll: POST ret:0
[592] est_ctx_clear_tmp_data: trace
Done.
```

<!-- page 4479 -->
### Example 2: automatically renewing a FortiGate server certificate with EST

When the time for certificate renewal is up, the FortiGate will use the existing EST parameters to perform an automatic renewal. This example demonstrates the renewal process through debugs.

**To automatically renew a FortiGate server certificate with EST:**

**1.** Verify the current local certificate configuration:

```
config vpn certificate local
(local) # get est-test101
name
                    : est-test101
password
                    : *
comments
                    :
private-key
                    : *
certificate
                    :
        Subject:
                     CN = firewall-portal1
        Issuer:
                     CN = estExampleCA
        Valid from:
                     2023-04-06 22:37:34
                                          GMT
        Valid to:
                     2024-04-05 22:37:34
                                          GMT
        Fingerprint: AE:67:11:CF:7D:F9:57:A4:09:8B:55:0A:F1:B1:7A:CF
...
state
                    : OK
range
                    : global
source
                    : user
source-ip
                    : 0.0.0.0
ike-localid-type
                    : asn1dn
enroll-protocol
                    : est
est-server
                    : https://testrfc7030.com:8443
est-ca-id
                    :
est-http-username
                    : estuser
est-http-password
                    : *
est-client-cert
                    :
est-server-cert
                    :
est-srp-username
                    :
est-srp-password
                    :
auto-regenerate-days: 0
auto-regenerate-days-warning: 0
```

<!-- page 4480 -->
Note that the current `Valid to` date and time is `2024-04-05 22:37:34 GMT`, which is one year from the issue date. **2.** Start running debugs to track the progress of the renewal:

```
# diagnose debug application est -1
# diagnose debug enable
```

**3.** For demonstration purposes, update the `auto-regenerate-days` setting to 364 days to trigger the automatic renewal on the FortiGate:

```
config vpn certificate local
    edit est-test101
        set auto-regenerate-days 364
    next
end
```

**4.** Verify the debugs to confirm that the certificate was renewed. **a.** The FortiGate uses the content of the current certificate to create a new CSR. User credentials used for the initial enrollment are stored in local certificate configuration, but they are not used for renewal:

```
[1024] reconstruct_est_ctx: Reconstruction succeeded
est_ctx:
                is_global:1
        vfid:0
        svr_original_url:https://testrfc7030.com:8443
        svr_hostinfo:NULL
        ca_identifier:
        http_username:estuser
        http_password:*
        clt_cert:
        svr_cert:
        srp_username:
        srp_password:
        source_ip:(null)
        need_pop:0
        newcert_name:est-test101
        passwd:f51da8548af5fef820edfe6267b0c178e76f7c3eae40ee0900318fc77ab6bd
        rsa_keysize:0
        ec_curvename:(null)
        subject:(null)
        sub_alt_name:(null)
        svr_cert_x509:NULL
        csr_attrs:NULL
        csr:NULL
        pkey:NULL
        header_ptr:NULL
        tmp_p10:NULL
```

<!-- page 4481 -->
**b.** The FortiGate sends the current server certificate for authentication/authorization and not the username/password used for initial enrollment:

```
[2453] est_simple_reenroll: Try to use est-test101 as client cert to authenticate
[1962] __est_curl_set_auth: trace
[2011] __est_curl_set_auth: Warning: cert est-test101 may not have the correct key usage
for TLS client authentication
[2014] __est_curl_set_auth: Will use cert est-test101 to prove my identity
...
[1651] curl_header_debug_func: Header received:
[1787] est_curl_req: Response 200
[1788] est_curl_req: Buffer:MCYGBysGAQEBARYGCSqGSIb3DQEJAQYFK4EEACIGCWCGSAFlAwQCAg==
[1439] decode_csrattrs_callback: Decoding csrattrs, resp->len: 57
[1474] decode_csrattrs_callback: Object: 1.3.6.1.1.1.1.22 undefined
[1474] decode_csrattrs_callback: Object: 1.2.840.113549.1.9.1 emailAddress
[1474] decode_csrattrs_callback: Object: 1.3.132.0.34 secp384r1
[1474] decode_csrattrs_callback: Object: 2.16.840.1.101.3.4.2.2 sha384
est_ctx:
                is_global:1
        vfid:0
        svr_original_url:https://testrfc7030.com:8443
        svr_hostinfo:Exists
        ca_identifier:
        http_username:estuser
        http_password:*
        clt_cert:est-test101
        svr_cert:
        srp_username:
        srp_password:
        source_ip:(null)
        need_pop:0
        newcert_name:est-test101
        passwd:f51da8548af5fef820edfe6267b0c178e76f7c3eae40ee0900318fc77ab6bd
        rsa_keysize:0
        ec_curvename:(null)
        subject:(null)
        sub_alt_name:(null)
        svr_cert_x509:NULL
        csr_attrs:Exists
        csr:NULL
        pkey:NULL
        header_ptr:NULL
        tmp_p10:NULL
[2274] __est_simple_reenroll: ============STARTED============
```

<!-- page 4482 -->
**c.** The CSR for renewal is successfully generated:

```
[965] est_generate_csr_from_cert: Successfully generated CSR for est-test101
[2200] __est_simple_post: Data to be posted:
|||MIIBQDCB5gIBAjAbMRkwFwYDVQQDDBBmaXJld2FsbC1wb3J0YWwxMFkwEwYHKoZI
zj0CAQYIKoZIzj0DAQcDQgAEQoJQmPedxPNUcfCyRvpqyt1oiiJX/me+TdButUSu
8hg+9nPF6+xNf+5LmtG/YKHeXyCKG6xB9OmJf255Zmx+5qBpMGcGCSqGSIb3DQEJ
DjFaMFgwCQYDVR0TBAIwADALBgNVHQ8EBAMCB4AwHQYDVR0OBBYEFJv4OdUh5v9J
/6wCV1v8TBqLHl2PMB8GA1UdIwQYMBaAFBrfOYTCVuZszyq0JqX9DNJD9T0+MAoG
CCqGSM49BAMCA0kAMEYCIQCK3Li51F7fXsyKZwtIcYMFvDobY3cKKTTDixtN7QZ2
jwIhAKUkqfWPAzwcxQaNQw6pyYvo18ymB9aEheeIXZfGI+tV
|||
[1728] est_curl_req: URL: https://testrfc7030.com:8443/.well-known/est/simplereenroll
[1753] est_curl_req: HTTP POST
[1651] curl_header_debug_func: Header received:HTTP/1.1 200 OK
[1651] curl_header_debug_func: Header received:Status: 200 OK
[1651] curl_header_debug_func: Header received:Content-Type: application/pkcs7-mime;
smime-type=certs-only
[1651] curl_header_debug_func: Header received:Content-Transfer-Encoding: base64
[1651] curl_header_debug_func: Header received:Content-Length: 590
[1651] curl_header_debug_func: Header received:
[1787] est_curl_req: Response 200
```

**d.** The new certificate is received in PKCS #7 and is saved:

```
[1788] est_curl_req:
Buffer:MIIBrQYJKoZIhvcNAQcCoIIBnjCCAZoCAQExADALBgkqhkiG9w0BBwGgggGCMIIB
fjCCASOgAwIBAgIDB0aYMAoGCCqGSM49BAMCMBcxFTATBgNVBAMTDGVzdEV4YW1w
...
[1191] save_pkcs7_certs: Saving pkcs7 response
[505] est_print_pkcs7: Certs: (1 in total)
...
[1220] save_pkcs7_certs: Received 1 certs
[1228] save_pkcs7_certs: Saving cert(s):
        is_global:1
        est_url:https://testrfc7030.com:8443
        source_ip:NULL
        ca_identifier:
[1246] save_pkcs7_certs: Received 1 cert(s)
[427] est_print_x509:
                              Version: 3 (0x2)
        Serial Number: 476824 (0x74698)
        Issuer: CN=estExampleCA
        Subject: CN=firewall-portal1
        X509v3 extensions:
            X509v3 Basic Constraints:
                CA:FALSE
            X509v3 Key Usage:
                Digital Signature
            X509v3 Subject Key Identifier:
                9B:F8:39:D5:21:E6:FF:49:FF:AC:02:57:5B:FC:4C:1A:8B:1E:5D:8F
            X509v3 Authority Key Identifier:
                1A:DF:39:84:C2:56:E6:6C:CF:2A:B4:26:A5:FD:0C:D2:43:F5:3D:3E
[827] est_cmdb_update_cert: Cert est-test101 updated in CMDB
[1276] save_pkcs7_certs: The cert is saved!
[592] est_ctx_clear_tmp_data: trace
[2477] est_simple_reenroll: POST ret:0
[592] est_ctx_clear_tmp_data: trace
```

<!-- page 4483 -->
**5.** Verify the renewed local certificate configuration:

```
config vpn certificate local
(local) # get est-test101
name
                    : est-test101
password
                    : *
comments
                    :
private-key
                    : *
certificate
                    :
        Subject:
                     CN = firewall-portal1
        Issuer:
                     CN = estExampleCA
        Valid from:
                     2023-04-06 22:55:09
                                          GMT
        Valid to:
                     2024-04-05 22:55:09
                                          GMT
        Fingerprint: D9:51:6C:EF:04:E9:79:8D:A0:EE:10:23:4A:F4:46:B7
        Root CA:
                     No
        Version:
                     3
        Serial Num:
                07:46:a5
        Extensions:
                Name:
                          X509v3 Basic Constraints
                Critical: no
                Content:
```

Note that the `Valid to` date and time is now `2024-04-05 22:55:09 GMT`.

### Example 3: manually regenerating a local certificate with EST

Note that manually regenerating the certificate will not generate a new server key pair.

**To manually regenerate a local certificate with EST:**

**1.** Run the following command:

```
# execute vpn certificate local generate est est-test101
Certificate 'est-test101' already exists, re-generate will ignore all the options you have
provided.
Are you sure to re-generate the certificate?
Do you want to continue? (y/n) y
```

<!-- page 4484 -->
**2.** Verify the debugs to confirm that the certificate was generated:

```
# diagnose debug application est -1
# diagnose debug enable
...
[1024] reconstruct_est_ctx: Reconstruction succeeded
est_ctx:
                is_global:1
        vfid:0
        svr_original_url:https://testrfc7030.com:8443
        svr_hostinfo:NULL
        ca_identifier:
        http_username:estuser
        http_password:*
        clt_cert:
        svr_cert:
        srp_username:
        srp_password:
        source_ip:(null)
        need_pop:0
        newcert_name:est-test101
        passwd:f51da8548af5fef820edfe6267b0c178e76f7c3eae40ee0900318fc77ab6bd
        rsa_keysize:0
        ec_curvename:(null)
        subject:(null)
        sub_alt_name:(null)
        svr_cert_x509:NULL
        csr_attrs:NULL
        csr:NULL
        pkey:NULL
        header_ptr:NULL
        tmp_p10:NULL
[2453] est_simple_reenroll: Try to use est-test101 as client cert to authenticate
[1962] __est_curl_set_auth: trace
...
```

**3.** Once the certificate is saved, verify the local certificate configuration:

```
config vpn certificate local
(local) # get est-test101
name
                    : est-test101
password
                    : *
comments
                    :
private-key
                    : *
certificate
                    :
        Subject:
                     CN = firewall-portal1
        Issuer:
                     CN = estExampleCA
        Valid from:
                     2023-04-13 17:23:40
                                          GMT
        Valid to:
                     2024-04-12 17:23:40
                                          GMT
        Fingerprint: 4A:96:E1:73:6D:D3:64:FE:A3:A8:28:56:1D:39:05:37
        Root CA:
                     No
        Version:
                     3
        Serial Num:
                07:47:02
        Extensions:
                Name:
                          X509v3 Basic Constraints
                Critical: no
                Content:
                CA:FALSE
                Name:
                          X509v3 Key Usage
                Critical: no
                Content:
                Digital Signature
                Name:
                          X509v3 Subject Key Identifier
                Critical: no
                Content:
                9B:F8:39:D5:21:E6:FF:49:FF:AC:02:57:5B:FC:4C:1A:8B:1E:5D:8F
                Name:
                          X509v3 Authority Key Identifier
                Critical: no
                Content:
                1A:DF:39:84:C2:56:E6:6C:CF:2A:B4:26:A5:FD:0C:D2:43:F5:3D:3E
state
                    : OK
range
                    : global
source
                    : user
source-ip
                    : 0.0.0.0
ike-localid-type
                    : asn1dn
enroll-protocol
                    : est
est-server
                    : https://testrfc7030.com:8443
est-ca-id
                    :
est-http-username
                    : estuser
est-http-password
                    : *
est-client-cert
                    :
est-server-cert
                    :
est-srp-username
                    :
est-srp-password
                    :
auto-regenerate-days: 0
auto-regenerate-days-warning: 0
```

<!-- page 4485 -->
The Subject Key Identifier is the same, so no new key pair was generated.

## ACME External Account Binding support

ACME External Account Binding (EAB) is supported as defined in RFC 8555 section 7.3.4.

EAB is a way to associate an ACME account with an existing non-ACME account, such as a CA customer database, by adding additional information in newAccount requests. This additional information is used by the

<!-- page 4486 -->

CA operating the ACME server to verify domain ownership by the requester, without the need for human users to follow interactive, natural-language instructions from the CA. Domain ownership verification is done when you register for EAB with your CA.

```
config vpn certificate local
    edit < name>
        set acme-eab-key-id <key>
        set acme-eab-key-hmac <HMAC>
    next
end
```

| **Command** | **Description** |
|---|---|
| `acme-eab-key-id <key>` | External Account Binding Key ID (optional setting). |
| `acme-eab-key-hmac <HMAC>` | External Account Binding HMAC Key (URL-encoded base64). |

A user obtains EAB from ACME CA or creates it using their web account access provided by ACME CA. Note that this feature is not supported by all CAs; for example, Let's Encrypt CA does not currently support EAB. Once created, EAB can be utilized for ACME certificate enrollment. Some ACME CAs allow the use of EAB as an authentication method, bypassing the standard online verification of domain ownership during the ACME certificate enrollment process via HTTP.

### Example

In this example, public ZeroSSL CA is used (zerossl.com) as it supports EAB and allows registered accounts to create an EAB online. The server is an Azure VM with a public IP address and DNS.

**To configure and verify ACME EAB:**

**1.** Create an account with zeroSSL and create the EAB. Securely save both the `eab-key-id` and `acme-eab-key-hmac`. They are not stored in your account. **2.** On the FortiGate, set the ACME interface to the port that is used for external communication:

```
config system acme
    set interface port1
end
```

**3.** Create a local VPN certificate using ACME as the enrollment protocol:

```
config vpn certificate local
    edit "test-acme-zeroSSL"
        set enroll-protocol acme2
        set acme-ca-url "https://acme.zerossl.com/v2/DV90"
        set acme-email owahn@fortinet.com
        set acme-eab-key-id "ZSx3bMEaa99RRt7wIjaRrw"
        set acme-eab-key-hmac "DeGr0jpQkZ1hqMVskqpe99dsyyPUM-SS77qqQQTTMM88-
yy331kf2DOzmG6dg96aM3-HuHi_OVELPsBFQSLNJw"
        set acme-domain qa-fgt-acme-test-vkonddcbssww2.westus.cloudapp.azure.com
    next
By enabling this feature you declare that you agree to the Terms of Service at
https://acme.zerossl.com/v2/DV90
Do you want to continue? (y/n)y
end
```

<!-- page 4487 -->
**4.** Verify the results:

```
config vpn certificate local
    edit "test-acme-zeroSSL"
        get
name
                    : test-acme-zeroSSL
password
                    : *
comments
                    : Renewed with ACME on Tue Mar
                                                   4 22:43:35 2025 (UTC)
private-key
                    : *
certificate
                    :
        Subject:
                     CN = qa-fgt-acme-test-vkonddcbssww2.westus.cloudapp.azure.com
        Issuer:
                     C = AT, O = ZeroSSL, CN = ZeroSSL RSA Domain Secure Site CA
        Valid from:
                     2025-03-04 00:00:00
                                          GMT
        Valid to:
                     2025-06-02 23:59:59
                                          GMT
        Fingerprint:
3F:9A:A8:1F:3A:C4:AB:44:15:66:FD:83:EA:D0:58:01:4E:73:0B:52:69:22:9F:A0:1D:0A:17:FE:6A:7E:33:4
2
        Root CA:
                     No
        Version:
                     3
        Serial Num:
                e8:90:0e:9f:0b:b7:76:3b:76:42:1b:1a:7a:81:02:e6
        Extensions:
                Name:
                          X509v3 Authority Key Identifier
                Critical: no
                Content:
                C8:D9:78:68:A2:D9:19:68:D5:3D:72:DE:5F:0A:3E:DC:B5:86:86:A6
                Name:
                          X509v3 Subject Key Identifier
                Critical: no
                Content:
                4C:B6:A3:DD:20:A4:33:2C:21:8A:B8:BA:96:A3:4E:FD:A3:2B:E3:BA
                Name:
                          X509v3 Key Usage
                Critical: yes
                Content:
                Digital Signature, Key Encipherment
                Name:
                          X509v3 Basic Constraints
                Critical: yes
                Content:
                CA:FALSE
                Name:
                          X509v3 Extended Key Usage
                Critical: no
                Content:
                TLS Web Server Authentication, TLS Web Client Authentication
                Name:
                          X509v3 Certificate Policies
                Critical: no
                Content:
                Policy: 1.3.6.1.4.1.6449.1.2.2.78
                CPS: https://sectigo.com/CPS
                Policy: 2.23.140.1.2.1
                Name:
                          Authority Information Access
                Critical: no
                Content:
                CA Issuers -
URI:http://zerossl.crt.sectigo.com/ZeroSSLRSADomainSecureSiteCA.crt
                OCSP - URI:http://zerossl.ocsp.sectigo.com
                Name:
                          CT Precertificate SCTs
                Critical: no
                Content:
                Signed Certificate Timestamp:
    Version
              : v1 (0x0)
    Log ID
              : CF:11:56:EE:D5:2E:7C:AF:F3:87:5B:D9:69:2E:9B:E9:
                1A:71:67:4A:B0:17:EC:AC:01:D2:5B:77:CE:CC:3B:08
    Timestamp : Mar
                     4 22:43:32.069 2025 GMT
    Extensions: none
    Signature : ecdsa-with-SHA256
                30:45:02:20:42:95:F3:A6:8D:23:8D:B7:FC:AC:69:E5:
                82:78:D7:AA:B6:15:A1:3B:2F:C2:57:66:36:E8:96:63:
                C4:16:F2:09:02:21:00:E3:59:20:04:3A:34:8B:0F:25:
                04:A3:3B:52:AA:F
                Name:
                          X509v3 Subject Alternative Name
                Critical: no
                Content:
                DNS:qa-fgt-acme-test-vkonddcbssww2.westus.cloudapp.azure.com
state
                    : OK
range
                    : global
source
                    : user
source-ip
                    : 0.0.0.0
ike-localid-type
                    : asn1dn
enroll-protocol
                    : acme2
acme-ca-url
                    : https://acme.zerossl.com/v2/DV90
acme-domain
                    : qa-fgt-acme-test-vkonddcbssww2.westus.cloudapp.azure.com
acme-email
                    : owahn@fortinet.com
acme-eab-key-id
                    : ZSxXXXXXXXXXXXXXXXXXXXIjaRrw
acme-eab-key-hmac
                    : DeGr0XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXBFQSLNJw
acme-rsa-key-size
                    : 2048
acme-renew-window
                    : 30
```

<!-- page 4488 -->
If the certificate details are not shown, check the detailed status and error messages for the enrollment process:

```
#
   diagnose sys acme status-full <acme-domain>
```

<!-- page 4489 -->
