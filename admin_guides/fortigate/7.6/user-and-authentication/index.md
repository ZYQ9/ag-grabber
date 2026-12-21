---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "User & Authentication"
title: "User & Authentication"
pages: [3342, 3343]
---

# User & Authentication

<!-- page 3342 -->

In *User & Authentication*, you can control network access for different users and devices in your network. FortiGate authentication controls system access by user group. By assigning individual users to the appropriate user groups you can control each user’s access to network resources. You can define local users and peer users on the FortiGate unit. You can also define user accounts on remote authentication servers and connect them to FortiOS.

When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials.

- To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See Configuring an LDAP server on page 3367 and Configuring client certificate authentication on the LDAP server on page 3382.

- Apply the principle of least privilege. For the LDAP regular bind operation, do not use credentials that provide full administrative access to the Windows server when using credentials. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3375. To secure RADIUS connections, consider using RADSEC over TLS instead. See Configuring a RADSEC client on page 3424.

You can control network access for different device types in your network by doing the following:

- Identifying and monitoring the types of devices connecting to your network

- Using MAC address based access control to allow or deny individual devices

- Using Telemetry data received from FortiClient endpoints to construct a policy to deny access to endpoints with known vulnerabilities or to quarantine compromised endpoints

The following sections provide information about users and devices:

- User definition, groups, and settings on page 3343

- Basic authentication with cached client certificates on page 3365

- LDAP servers on page 3367

- RADIUS servers on page 3385

- SAML on page 3432

- TACACS+ servers on page 3478

- SCIM servers on page 3480

- FortiTokens on page 3493

- PKI on page 3525

- FSSO on page 3533

- Include usernames in logs on page 3551

<!-- page 3343 -->

## Sections

- [User definition, groups, and settings](user-definition-groups-and-settings.md) (p. 3343)
- [Basic authentication with cached client certificates](basic-authentication-with-cached-client-certificates.md) (p. 3365)
- [LDAP servers](ldap-servers.md) (p. 3367)
- [RADIUS servers](radius-servers.md) (p. 3385)
- [SAML](saml.md) (p. 3432)
- [TACACS+ servers](tacacs-servers.md) (p. 3478)
- [SCIM servers](scim-servers.md) (p. 3480)
- [Bearer token authentication for SCIM servers](bearer-token-authentication-for-scim-servers.md) (p. 3491)
- [FortiTokens](fortitokens.md) (p. 3493)
- [PKI](pki.md) (p. 3525)
- [FSSO](fsso.md) (p. 3533)
- [Include usernames in logs](include-usernames-in-logs.md) (p. 3551)
