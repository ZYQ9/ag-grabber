---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "User & Authentication"
title: "User & Authentication"
pages: [3924, 3925]
---

# User & Authentication

<!-- page 3924 -->

In *User & Authentication*, you can control network access for different users and devices in your network. FortiGate authentication controls system access by user group. By assigning individual users to the appropriate user groups you can control each user’s access to network resources. You can define local users and peer users on the FortiGate unit. You can also define user accounts on remote authentication servers and connect them to FortiOS.

When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials.

- To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See Configuring an LDAP server on page 3949 and Configuring client certificate authentication on the LDAP server on page 3964.

- Apply the principle of least privilege. For the LDAP regular bind operation, do not use credentials that provide full administrative access to the Windows server when using credentials. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3957. To secure RADIUS connections, consider using RADSEC over TLS instead. See Configuring a RADSEC client on page 4007.

You can control network access for different device types in your network by doing the following:

- Identifying and monitoring the types of devices connecting to your network

- Using MAC address based access control to allow or deny individual devices

- Using Telemetry data received from FortiClient endpoints to construct a policy to deny access to endpoints with known vulnerabilities or to quarantine compromised endpoints

The following sections provide information about users and devices:

- User definition, groups, and settings on page 3925

- Basic authentication with cached client certificates on page 3947

- LDAP servers on page 3949

- RADIUS servers on page 3967

- SAML on page 4015

- TACACS+ servers on page 4061

- SCIM servers on page 4063

- FortiTokens on page 4074

- PKI on page 4105

- FSSO on page 4113

- Include usernames in logs on page 4131

<!-- page 3925 -->

## Sections

- [User definition, groups, and settings](user-definition-groups-and-settings.md) (p. 3925)
- [Basic authentication with cached client certificates](basic-authentication-with-cached-client-certificates.md) (p. 3947)
- [LDAP servers](ldap-servers.md) (p. 3949)
- [RADIUS servers](radius-servers.md) (p. 3967)
- [SAML](saml.md) (p. 4015)
- [TACACS+ servers](tacacs-servers.md) (p. 4061)
- [SCIM servers](scim-servers.md) (p. 4063)
- [Bearer token authentication for SCIM servers](bearer-token-authentication-for-scim-servers.md) (p. 4071)
- [FortiTokens](fortitokens.md) (p. 4074)
- [PKI](pki.md) (p. 4105)
- [FSSO](fsso.md) (p. 4113)
- [Include usernames in logs](include-usernames-in-logs.md) (p. 4131)
