---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "User & Authentication"
title: "PKI"
pages: [4105, 4113]
---

# PKI

<!-- page 4105 -->

The following topics include information about public key infrastructure (PKI):

- Configuring a PKI user on page 4105

- Using the SAN field for LDAP-integrated certificate authentication on page 4109

- Agentless VPN with certificate authentication on page 3832

- Agentless VPN with LDAP-integrated certificate authentication on page 3838

## Configuring a PKI user

PKI users are users who are identified by a digital certificate they hold. Defining a PKI user in FortiOS specifies:

- Which CA certificate to use to validate the user’s certificate

- The field and value of the user’s certificate that FortiOS will check to verify a user

These peer users can then be used in a FortiGate user group, or as a peer certificate group used for IPsec VPN configurations that accept RSA certificate authentication.

**Example X.509 certificate**

The following certificate demonstrates which FortiGate settings can be used to match on different fields.

<!-- page 4106 -->

Subject:

Subject Alternative Name:

Certification path:

<!-- page 4107 -->

**To configure a PKI user:**

```
config user peer
    edit <name>
        set ca <string>
        set mandatory-ca-verify {enable | disable}
        set subject <string>
        set cn <string>
        set cn-type {string | email | FQDN | ipv4 | ipv6}
        set mfa-server <string>
        set mfa-username <string>
        set mfa-password <string>
        set mfa-mode {none | password | subject-identity}
    next
end
```

| **Command** | **Description** |
|---|---|
| `ca <string>` | Specify which certificate on the FortiGate is used to validate the client’s certificate. This can be any CA in the client’s certificate chain. You may need to upload a CA certificate to the FortiGate specifically to identify PKI peer users (see CA certificate on page 4451). |
| `mandatory-ca-verify {enable` `\| disable}` | Control the action if the CA certificate used to sign the client’s certificate is not installed on the FortiGate (default = enable). Disabling this setting makes the FortiGate consider any certificate presented by the peer as valid. In the example certificate, the certification path shows that VF_CA signed jcarrey’s certificate. |
| `subject <string>` | Enter the peer certificate name constraints. |
| `cn <string>` | Enter the peer certificate common name. |
| `cn-type {string \| email \|` `FQDN \| ipv4 \| ipv6}` | Set the peer certificate common name type: string, email, FQDN, IPv4 address, or IPv6 address. See CN on page 4108 for more details. |
| `mfa-server <string>` | Enter the name of a multi-factor authentication server defined under `config` `user ldap` for performing client access rights checks. See LDAP servers on page 3949 for more details. |
| `mfa-mode {none \| password \|` `subject-identity}` | Set the mode for remote peer authentication, either by password or subject identity extracted from certificate. See LDAP on page 4109 for more details. |
| `mfa-username <string>` | Enter the username for the remote multi-factor authentication server bind when the MFA mode is password. |
| `mfa-password <string>` | Enter the password for the multi-factor authentication server bind when the MFA mode is password. |

### Identifying users based on their client certificate

When the client’s certificate is valid, or `mandatory-ca-verify` is disabled, the FortiGate can then inspect the certificate to check specific fields for matching values. There are three ways of specifying which certificate field

<!-- page 4108 -->

to verify: by subject, CN, or LDAP. All string comparisons are case sensitive.

### Subject

This basic method verifies that the subject string defined in the PKI user setting matches a value or substring in the subject field of the user certificate. Further matching is controlled in the following VPN certificate settings.

```
config vpn certificate setting
    set subject-match {substring | value}
    set subject-set {superset | subset}
    set cn-match {substring | value}
    set cn-allow-multi {enable | disable}
end
```

| **Command** | **Description** |
|---|---|
| `subject-match {substring \|` `value}` | Control how to do relative distinguished name (RDN) value matching with the certificate subject name: • substring: find a match if any string in the certificate subject name matches the name being searched for (such as `set subject jcarrey`). • value: find a match if any attribute value string in a certificate subject name is an exact match with the name being searched for (such as `set` `subject "OU=TAC"` or `set subject "C=CA, CN=jcarrey, OU=TAC"`). |
| `subject-set {superset \|` `subset}` | Control how to do RDN value matching with the certificate subject name: • superset: a certificate only passes verification if it contains all the RDNs defined in the subject settings (such as `set subject "E =` `jcarrey@fortinet.com, CN = jcarrey, OU = TAC, O = Fortinet, L` `= Burnaby, S = British Columbia, C = CA"`). • subset: a certificate passes verification if the RDN is a subset of the certificate subject (such as `set subject "CN = jcarrey, OU = TAC"`). |
| `cn-match {substring \| value}` | Control how to do CN value matching with the certificate subject name: • substring: find a match if any string in the certificate subject name matches the name being searched for. • value: find a match if any attribute value string in a certificate subject name is an exact match with the name being searched for. |
| `cn-allow-multi {enable \|` `disable}` | Enable/disable allowing multiple CN entries with the certificate subject name (default = enable). |

### CN

Common name (CN) certificate verification compares the CN in the subject field with the configured string (such as `set cn "jcarrey"`. The following logic is used when configuring different CN types:

| **Type** | **Action** |
|---|---|
| `string` | Based on the `cn-match` setting, perform a substring or exact match in the certificate subject. |
| **Type** | **Action** |
| `email` | Look for a match in the certificate subject. |
| `FQDN` | Look for a match in the certificate subject, then compare the mapped IP and client IP. The FQDN is only retrieved from the CN. |
| `ipv4` | Look for a match in the certificate subject, then compare the IP. |
| `ipv6` | Look for a match in the certificate subject, then compare the IP. |

<!-- page 4109 -->

The CN type also controls the format checking of the CN string. In this example, if the CN type is set to email, the CN must be in email format (`set cn "jcarrey@fortinet.com"`).

### LDAP

LDAP-integrated user authentication allows the FortiGate to check the connecting user against an LDAP server in two ways: through a username and password, or the certificate’s principal name. The `password` method requires the username and password of each authenticating user to be entered, so it is not recommended when configuring PKI users. The `subject-identity` method is recommended.

The UPN in the user certificate’s Subject Alternative Name (SAN) field is used to look up the user in the LDAP directory. The SAN in the certificate for UPN matching can the UPN on the AD LDAP server (default), RFC 822 Name (corporate email address), or DNS name. If a match is found, then authentication succeeds. This type of configuration scales well since only one PKI user needs to be created on the FortiGate. Connecting clients use their unique user certificate to match within the configured LDAP server. See Using the SAN field for LDAP-integrated certificate authentication on page 4109 for an example.

## Using the SAN field for LDAP-integrated certificate authentication

Certificate-based authentication against Active Directory LDAP (AD LDAP) supports the UserPrincipalName (UPN), RFC822 Name (corporate email address) defined in the Subject Alternative Name (SAN) extension of the certificate, the DNS defined in the user certificate as the unique identifier in the SAN field for peer user certificates, and the Subject Common Name (CN) defined in the certificate.

```
config user ldap
    edit <name>
        set account-key-cert-field {othername | rfc822name | dnsname | cn}
    next
end
```

| **Command** | **Description** |
|---|---|
| `account-key-cert-field` `{othername \|` `rfc822name \| dnsname \|` `cn}` | Define subject identity field in certificate for user access right checking: • `othername`: match to UPN in SAN (default). • `rfc822name`: match to RFC822 email address in SAN. • `dnsname`: match to DNS name in SAN. • `cn`: match to CN in subject. |

<!-- page 4110 -->

The LDAP server configurations are applied to the user peer configuration when the PKI user is configured.

```
config user peer
    edit <name>
        set ca <string>
        set cn <string>
        set mfa-server <string>
        set mfa-mode subject-identity
    next
end
```

When a user authenticates to the FortiGate for an administrative log in, Agentless VPN, IPsec dialup, or firewall authentication using a user certificate, it presents a signed certificate issued by a trusted CA to the FortiGate. The following sequence of events occurs as the FortiGate processes the certificate for authentication:

**1.** The FortiGate verifies if the certificate is issued by a trusted CA. If the CA is not a public CA, ensure that the CA certificate is uploaded and trusted by the FortiGate, and is applied to the user peer configurations (`set` `ca <string>`). **2.** The FortiGate verifies that the CN field of the certificate matches the CN specified in the user peer configurations (`set cn <string>`). **3.** If the `user peer` configuration has `mfa-server` configured and the `mfa-mode` is set to `subject-identity`, the FortiGate uses the unique identifier in the certificate to authenticate against the LDAP server.

- If `set account-key-cert-field othername` is configured (the default setting), the FortiGate uses the UPN in the certificate’s SAN field to authenticate against LDAP.

- If `set account-key-cert-field rfc822name` is configured, the FortiGate uses the RFC822 Name in the certificate’s SAN field to authenticate against LDAP.

- If `set account-key-cert-field dnsname` is configured, the FortiGate uses the DNS name in the certificate’s SAN field to authenticate against LDAP.

- If `account-key-cert-field` is set to `cn`, then the FortiGate uses the CN in the certificate's subject to authenticate against LDAP. **4.** By default, the FortiGate tries to match the UPN attribute on the AD LDAP. If this needs to be changed to another field, configure the `account-key-filter` setting on the LDAP configuration:

```
config user ldap
    edit <name>
        set account-key-filter <string>
    next
end
```

When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials.

- To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See Configuring an LDAP server on page 3949 and Configuring client certificate authentication on the LDAP server on page 3964.

- Apply the principle of least privilege. For the LDAP regular bind operation, do not use credentials that provide full administrative access to the Windows server when using credentials. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3957.

<!-- page 4111 -->

### Example

In this example, a user certificate is issued by a customer’s CA to a user. The user uses this certificate to authenticate to the Agentless VPN web portal. The administrator decides to use the RFC822 Name in the SAN field to authenticate against their corporate AD LDAP. The Active Directory attribute to check against the RFC822 Name field is the mail attribute.

User certificate information:

The configuration used in this example assumes the following:

- The CA certificate has already been uploaded to the FortiGate.

- The Agentless VPN configurations have already been configured, pending the assignment of the PKI user group.

**To configure the authentication settings:**

**1.** Configure the LDAP server:

```
config user ldap
    edit "ad-ldap-peer-user"
        set server "10.1.100.131"
        set cnid "cn"
        set dn "dc=fortinet-fsso,dc=com"
        set type regular
        set username "cn=Administrator,cn=users,dc=fortinet-fsso,dc=com"
        set password ENC XXXXXXXXXXXXXXXXX
        set password-renewal enable
        set account-key-cert-field rfc822name
        set account-key-filter "(&(mail=%s)(!(UserAccountControl:1.2.840.113556.1.4.803:=2)))"
    next
end
```

By default, the `account-key-filter` filters on the UPN attribute uses the following string: (& (**userPrincipalName=%s**)(!(UserAccountControl:1.2.840.113556.1.4.803:=2))).

<!-- page 4112 -->

- (userPrincipalName=%s) matches the UPN attribute on the AD LDAP.

- (!(UserAccountControl:1.2.840.113556.1.4.803:=2)) filters out inactive and locked AD accounts. **2.** Configure the local peer user:

```
config user peer
    edit "peer-RFC822-name"
        set ca "CA_Cert_2"
        set cn "test2"
        set mfa-server "ad-ldap-peer-user"
        set mfa-mode subject-identity
    next
end
```

**3.** Configure the firewall user group for Agentless VPN authentication:

```
config user group
    edit "vpn-group"
        set member "peer-RFC822-name"
    next
end
```

**4.** Apply the user group to the Agentless VPN configuration and firewall policy.

### Verification

When the Agentless VPN user authenticates in a browser, the FortiOS fnbamd daemon first validates the certificate supplied by the user. If the certificate check is successful, the information in the SAN field of the user certificate is used to find a matching user record on the AD LDAP.

**To verify the configuration:**

```
# diagnose debug app fnbamd -1
# diagnose debug enable
```

The output includes the following information.

- Validate the certificate:

```
...
    __check_crl-***CERTIFICATE IS GOOD***
[567] fnbamd_cert_verify-Issuer found: CA_Cert_2 (SSL_DPI opt 1)
[500] fnbamd_cert_verify-Following cert chain depth 1
[675] fnbamd_cert_check_group_list-checking group with name 'vpn-group'
[490] __check_add_peer-check 'peer-RFC822-name'
[366] peer_subject_cn_check-Cert subject 'C = CA, ST = BC, L = Burnaby, CN = test2'
[294] __RDN_match-Checking 'CN' val 'test2' -- match.
[404] peer_subject_cn_check-CN is good.
```

- Bind to LDAP and try to match the content of the SAN in the user certificate with the user record in the AD LDAP:

<!-- page 4113 -->

```
...
_cert_ldap_query-LDAP query, idx 0
[448] __cert_ldap_query-UPN = 'test2@fortinet-fsso.com'
[1717] fnbamd_ldap_init-search filter is: (&(mail=test2@fortinet-fsso.com)(!
(UserAccountControl:1.2.840.113556.1.4.803:=2)))
```

Confirm the successful match:

- 

```
...
     __cert_ldap_query_cb-LDAP ret=0, server='ad-ldap-peer-user', req_id=269178889
[388] __cert_ldap_query_cb-Matched peer 'peer-RFC822-name'
...
[1066] fnbamd_cert_auth_copy_cert_status-req_id=269178889
[1074] fnbamd_cert_auth_copy_cert_status-Matched peer user 'peer-RFC822-name'
[833] fnbamd_cert_check_matched_groups-checking group with name 'vpn-group'
[895] fnbamd_cert_check_matched_groups-matched
[1193] fnbamd_cert_auth_copy_cert_status-Cert st 290, req_id=269178889
[209] fnbamd_comm_send_result-Sending result 0 (nid 672) for req 269178889, len=2155
```
