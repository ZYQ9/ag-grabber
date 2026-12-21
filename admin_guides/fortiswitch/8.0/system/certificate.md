---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "System"
title: "Certificate"
pages: [117, 123]
---

# Certificate

<!-- page 117 -->

This section contains information about importing local and remote certificates, certificate authority (CA) certificates, and certificate revocation lists (CRLs):

- Local on page 118

- Remote on page 120

- Authorities on page 121

- CRLs on page 122

<!-- page 118 -->

## Local

Use the Local Certificates page to import or generate a local certificate.

### Importing a local certificate

There are three options for importing a local certificate in the GUI:

- Local certificate

This option allows you to upload a single file and no key. You must upload a .CER file.

- PKCS12 certificate

This option takes a specific certificate file type that contains the private key. The certificate is encrypted and a password must be supplied with the certificate file. PKCS #12 certificates are .PFX files. The following sizes are supported: 1024, 2048, and 4096 bits.

- Certificate

This option is similar to PKCS #12 certificate, but the certificate and key file are separate files, usually .CER and .PEM files.

You cannot import a PKCS12 certificate if the password is missing. To work around this issue, extract the certificate and key from the `.p12` file and then use the GUI to import the certificate and key.

In the CLI, you can import a local certificate from an FTP, SFTP, or TFTP server using an IPv4 or IPv6 address or fully qualified domain name.

You can also generate a Rivest–Shamir–Adleman (RSA) certificate or elliptic curve (ECDSA) certificate using a certificate signing request (CSR).

Import a local certificate using the GUI:

1. Go to System > Certificate > Local.

2. Click Import.

3. Select the type of certificate that you want to import: Local Certificate, PKCS12 Certificate, or Certificate.

4. In the Certificate File field, click Choose File and browse to your certificate file.

5. If you selected Certificate, click Choose File and browse to your key file.

6. If you selected PKCS12 Certificate or Certificate, enter a password in the Password field.

7. Click Import.

<!-- page 119 -->

Import a local certificate using the CLI:

```
execute system certificate local import {ftp | sftp | tftp} <server_IPv4_IPv6_fqdn> <server_user_
      name> <server_password> <local_certificate_file_name> {cer | p12} [optional_password_for_
      PKCS12_file]
```

For example:

```
execute system certificate local import tftp 10.105.17.77 admin password p12certificate.pfx p12
      mypassword
```

### Importing a PKCS12 certificate without a password ("")

Because the default algorithm for certificate encryption has changed, there is a different procedure for generating a PKCS12 certificate if you are running OpenSSL 1.x.x.

To generate and import the PKCS12 certificate if you are running OpenSSL 1.x.x:

1. Generate the PKCS12 certificate.

2. Run this command:

```
openssl pkcs12 -in <PKCS12_certificate>.p12 -out <PKCS12_certificate>.pem
```

3. Run this command:

```
openssl pkcs12 -keypbe PBE-SHA1-3DES -certpbe PBE-SHA1-3DES -export -in <PKCS12_certificate>.pem
      -out <new_PKCS12_certificate>.p12
```

4. Use the CLI or GUI to import `<new_PKCS12_certificate>.p12` into FortiSwitchOS.

### Generating a local certificate

Generate a local certificate using the GUI:

1. Go to System > Certificate > Local.

2. Click Generate.

3. In the Certificate Name field, enter the certificate name, which will appear in the Local Certificates table.

4. In the Key Type dropdown list, select RSA or Elliptic Curve.

5. If you selected RSA for the key type, select 1024 Bit, 1536 Bit, 2048 Bit, or 4096 Bit from the Key Size dropdown list.

6. If you selected Elliptic Curve for the key type, select SECP256R1, SECP384R1, or SECP521R1 from the Curve Name dropdown list.

7. From the ID Type dropdown list, select Host IP, Domain Name, or Email.

8. In the IP, Domain Name, or Email field, enter the IP address, domain name, or email address.

9. In the Country/Region dropdown list, select the country or region where the FortiSwitch unit is located.

10. In the State/Province field, enter the state or province where the FortiSwitch unit is located.

11. In the Locality (City) field, enter the city where the FortiSwitch unit is located.

12. In the Organization Name field, enter the name of your organization.

13. In the Organization Unit field, enter the business unit.

14. In the Email field, enter your email address.

15. In the Subject Alternative Name field, enter multiple domains to be used in an SSL certificate.

16. Under Enrollment Method, select File-Based or Online SCEP.

17. If you selected Online SCEP, enter the CA server URL and challenge password.

<!-- page 120 -->

18. Click Add.

Generate an elliptic curve local certificate using the CLI:

```
execute system certificate local generate ec <local_certificate_name> {secp256r1 | secp384r1 |
      secp521r1} <IP_address_domain_name_email> <country> <state> <city> <organization> <business_
      unit> <email> [<subject alternative name>] [<URL_of_CA_server>] [<challenge_password>]
      [<source_IP_address>] [<CA_identifier_of_CA_server>] [<password_for_private_key>
```

For example:

```
execute system certificate local generate ec localcertificate secp256r1 1.2.3.4 northamerica CA
      Sunnyvale Fortinet "R&D" "admin@fortinet.com"
```

Generate an RSA local certificate using the CLI:

```
execute system certificate local generate rsa <local_certificate_name> {1024 | 1536 | 2048 | 4096}
      <IP_address_domain_name_email> <country> <state> <city> <organization> <business_unit> <email>
      [<subject alternative name>] [<URL_of_CA_server>] [<challenge_password>] [<source_IP_address>]
      [<CA_identifier_of_CA_server>] [<password_for_private_key>]
```

For example:

```
execute system certificate local generate rsa localcertificate 1024 1.2.3.4 northamerica CA
      Sunnyvale Fortinet "R&D" "admin@fortinet.com"
```

## Remote

Use the Remote Certificates page to import a remote certificate. Remote certificates are public certificates and contain only the public key. They are used as OCSP (Online Certificate Status Protocol) server certificates. They are used to identify a remote device.

In the CLI, you can import a remote certificate from a TFTP server or export a remote certificate from the FortiSwitch unit to a TFTP server.

Import a remote certificate using the GUI:

1. Go to System > Certificate > Remote.

2. Click Import.

3. In the Local PC field, click Choose File and browse to your certificate file.

4. Click Import.

Import a remote certificate using the CLI:

```
execute system certificate remote import tftp <remote_certificate_name> <TFTP_server_IP_address>
```

<!-- page 121 -->
For example:

```
execute system certificate remote import tftp remotecertificate 1.2.3.4
```

Export a remote certificate using the CLI:

```
execute system certificate remote export tftp <remote_certificate_name> <file_name_on_TFTP_server>
      <TFTP_server_IP_address>
```

For example

```
execute system certificate remote export tftp remotecertificate remote_cert.cer 1.2.3.4
```

## Authorities

FortiSwitch units come with many CA certificates from well-known certificate authorities pre-installed. Use the Certificate Authorities page to add private CA certificates to the FortiSwitch unit so that certificates signed by the private CA are trusted by the FortiSwitch unit.

In the CLI, you can import a CA certificate from an FTP, SFTP, TFTP, or SCEP server to the FortiSwitch unit or export a CA certificate from the FortiSwitch unit to a TFTP server. Before using either CLI command, you must obtain a CA certificate issued by a Certificate Authority.

Import a CA certificate using the GUI:

1. Go to System > Certificate > Authorities.

2. Click Import.

3. In the Type dropdown list, select SCEP or Local PC.

4. If you selected SCEP, enter the CA server URL and the CA identifier.

5. If you selected Local PC, click Choose File and browse to your certificate file.

6. Click Import.

<!-- page 122 -->

Import a CA certificate using the CLI:

- `execute system certificate ca import auto <CA_certificate_server_URL> [ca_identifier]`

- `execute system certificate ca import tftp <CA_certificate_file_name> <server_IPv4_IPv6_` `fqdn>`

- `execute system certificate ca import ftp <CA_certificate_file_name> <server_IPv4_IPv6_fqdn>` `<server_user_name> <server_password>`

- `execute system certificate ca import sftp <CA_certificate_file_name> <server_IPv4_IPv6_` `fqdn> <server_user_name> <server_password>`

For example:

```
execute system certificate ca import tftp cacert.cer 1.2.3.4
```

Export a CA certificate using the CLI:

```
execute system certificate ca export tftp <CA_certificate_name> <file_name_on_TFTP_server> <TFTP_
      server_IP_address>
```

For example:

```
execute system certificate ca export tftp cacertificate ca_cert.cer 1.2.3.4
```

## CRLs

Because it is not possible to recall a certificate, the CRL lists certificates signed by valid CAs that should no longer be trusted. Certificates might be revoked for many reasons, such as if the certificate was issued erroneously or if the private key of a valid certificate has been compromised.

In the CLI, you can get a certificate revocation list using LDAP, HTTP, or SCEP, depending on the `autoupdate` configuration.

Import a CRL using the GUI:

1. Go to System > Certificate > CRLs.

2. Click Import.

3. In the Type dropdown list, select No Local or Local PC.

4. If you selected No Local, enter the URL of the HTTP server, select the LDAP server and SCEP server, and enter the URL for the SCEP server.

5. If you selected Local PC, click Choose File and browse to your certificate file.

6. Click Import.

<!-- page 123 -->

Import a CRL using the CLI:

```
execute system certificate crl import auto <CRL_name>
```

For example:

```
execute system certificate crl import auto CRL1
```
