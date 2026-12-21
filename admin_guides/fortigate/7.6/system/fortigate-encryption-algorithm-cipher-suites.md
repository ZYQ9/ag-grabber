---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "System"
title: "FortiGate encryption algorithm cipher suites"
pages: [4108, 4121]
---

# FortiGate encryption algorithm cipher suites

<!-- page 4108 -->

FortiGates use SSL/TLS encryption for HTTPS and SSH administrative access, and Agentless VPN remote access. When establishing an SSL/TLS or SSH connection, you can control the encryption level and the ciphers that are used in order to control the security level.

## HTTPS access

HTTP administrative access encryption is controlled using the following commands:

```
config system global
    set strong-crypto {enable | disable}
    set admin-https-ssl-versions {tlsv1-1 tlsv1-2 tlsv1-3}
    set admin-https-ssl-ciphersuites {<cipher_1> ... <cipher_n>}
    set admin-https-ssl-banned-ciphers {<cipher_1> ... <cipher_n>}
end
```

When strong encryption is enabled, only TLS 1.2 and TLS 1.3 are allowed. If strong encryption is then disabled, TLS 1.1 has to be manually enabled.

Setting `admin-https-ssl-ciphersuites` controls which cipher suites are offered in TLS 1.3. TLS 1.2 and lower are not affected by this command. To disable all TLS 1.3 cipher suites, remove TLS1-3 from `admin-https-ssl-versions`.

Setting `admin-https-ssl-banned-ciphers` controls which cipher technologies will not be offered for TLS 1.2 and lower.

Specific cipher suites are supported by each TLS version:

| **TLS version** | **Supported cipher suites** |
|---|---|

| TLS 1.11 | ECDHE-RSA-AES256-SHA1 | AES256-SHA1 |
|---|---|---|

| ECDHE-RSA-AES128-SHA1 | AES128-SHA1 |
|---|---|

<!-- page 4109 -->

| **TLS version** | **Supported cipher suites** |
|---|---|

| TLS 1.2 | ECDHE-RSA-AES256-GCM-SHA384 | AES256-GCM-SHA3841 |
|---|---|---|

| ECDHE-RSA-AES128-GCM-SHA256 | AES128-GCM-SHA2561 |
|---|---|
| ECDHE-RSA-CHACHA20-POLY1305 | AES256-SHA256 |
| ECDHE-RSA-AES256-SHA384 | AES128-SHA256 |
| ECDHE-RSA-AES128-SHA256 | AES256-SHA1 |
| ECDHE-RSA-AES256-SHA1 | AES128-SHA1 |
| ECDHE-RSA-AES128-SHA1 |  |

| TLS 1.3 | TLS-AES-128-GCM-SHA256 | TLS-AES-128-CCM-8-SHA2561 |
|---|---|---|

| TLS-AES-256-GCM-SHA384 | TLS-CHACHA20-POLY1305-SHA256 |
|---|---|
| TLS-AES-128-CCM-SHA2561 |  |

1 Disabled if strong encryption (`strong-crypto`) is enabled.

## SSH access

SSH access encryption is controlled using the following command:

```
config system global
    set admin-ssh-v1 {enable | disable}
    set strong-crypto {enable | disable}
end
config system ssh-config
    set ssh-enc-algo <algo_1> [<algo_2> ... <algo_n>]
    set ssh-hsk-algo <algo_1> [<algo_2> ... <algo_n>]
    set ssh-kex-algo <algo_1> [<algo_2> ... <algo_n>]
    set ssh-mac-algo <algo_1> [<algo_2> ... <algo_n>]
end
```

The algorithms available when configuring `set ssh-enc-algo` are affected by `set strong-crypto` as follows:

| **Strong** **encryption** **setting** | **Supported ciphers** |
|---|---|

| Enabled | aes256-gcm@openssh.com | aes256-ctr |
|---|---|---|

<!-- page 4110 -->

| **Strong** **encryption** **setting** | **Supported ciphers** |
|---|---|

| Disabled | chacha20-poly1305@openssh.com | aes128-ctr |
|---|---|---|

| aes192-ctr | aes256-ctr |
|---|---|
| arcfour256 | arcfour128 |
| aes128-cbc | 3des-cbc |
| blowfish-cbc | cast128-cbc |
| aes192-cbc | aes256-cbc |
| arcfour | rijndael-cbc@lysator.liu.se |
| aes128-gcm@openssh.com | aes256-gcm@openssh.com |

The following options are available for the `ssh-hsk-algo` algorithm based on the strong encryption setting:

| **Strong** **encryption** **setting** | **Supported ciphers** |
|---|---|

| Enabled | ecdsa-sha2-nistp521 | ecdsa-sha2-nistp384 |
|---|---|---|

| ecdsa-sha2-nistp256 | rsa-sha2-256 |
|---|---|
| rsa-sha2-512 | ssh-ed25519 |

| Disabled | ssh-rsa | ecdsa-sha2-nistp521 |
|---|---|---|

| ecdsa-sha2-nistp384 | ecdsa-sha2-nistp256 |
|---|---|
| rsa-sha2-256 | rsa-sha2-512 |
| ssh-ed25519 |  |

The following options are available for the `ssh-kex-algo` algorithm based on the strong encryption setting:

| **Strong** **encryption** **setting** | **Supported ciphers** |
|---|---|

| Enabled | diffie-hellman-group14-sha256 | diffie-hellman-group16-sha512 |
|---|---|---|

| diffie-hellman-group18-sha512 | diffie-hellman-group-exchange-sha256 |
|---|---|
| curve25519-sha256@libssh.org | ecdh-sha2-nistp256 |
| ecdh-sha2-nistp384 | ecdh-sha2-nistp521 |
| **Strong** **encryption** **setting** | **Supported ciphers** |

| Disabled | diffie-hellman-group14-sha1 | diffie-hellman-group14-sha256 |
|---|---|---|

| diffie-hellman-group16-sha512 | diffie-hellman-group18-sha512 |
|---|---|
| diffie-hellman-group-exchange-sha1 | diffie-hellman-group-exchange-sha256 |
| curve25519-sha256@libssh.org | ecdh-sha2-nistp256 |
| ecdh-sha2-nistp384 | ecdh-sha2-nistp521 |

<!-- page 4111 -->

The following options are available for the `ssh-mac-algo` algorithm based on the strong encryption setting:

| **Strong** **encryption** **setting** | **Supported ciphers** |
|---|---|

| Enabled | hmac-sha2-256 | hmac-sha2-256-etm@openssh.com |
|---|---|---|

| hmac-sha2-512 | hmac-sha2-512-etm@openssh.com |
|---|---|

| Disabled | hmac-md5 | hmac-md5-etm@openssh.com |
|---|---|---|

| hmac-md5-96 | hmac-md5-96-etm@openssh.com |
|---|---|
| hmac-sha1 | hmac-sha1-etm@openssh.com |
| hmac-sha2-256 | hmac-sha2-256-etm@openssh.com |
| hmac-sha2-512 | hmac-sha2-512-etm@openssh.com |
| hmac-ripemd160 | hmac-ripemd160@openssh.com |
| hmac-ripemd160-etm@openssh.com | umac-64@openssh.com |
| umac-128@openssh.com | umac-64-etm@openssh.com |
| umac-128-etm@openssh.com |  |

## Agentless VPN

For Agentless VPN connections, the TLS versions and cipher suites are controlled using the following commands:

```
config vpn ssl setting
    set algorithm {high | medium | low}
    set ssl-max-proto-ver {tls1-0 | tls1-1 | tls1-2 | tls1-3}
    set ssl-min-proto-ver {tls1-0 | tls1-1 | tls1-2 | tls1-3}
    set ciphersuite {TLS-AES-128-GCM-SHA256 TLS-AES-256-GCM-SHA384 TLS-CHACHA20-POLY1305-SHA256
TLS-AES-128-CCM-SHA256 TLS-AES-128-CCM-8-SHA256}
end
```

<!-- page 4112 -->
Only cipher suites supported by TLS 1.3 can be set using the `set ciphersuite` command.

When the Agentless VPN security level (`algorithm`) is set to high, only high levels are allowed. When it is set to medium, high and medium levels are allowed. When it is set to low, any level is allowed.

The strong encryption (`strong-crypto`) command has no effect on the Agentless VPN encryption level or ciphers.

Specific cipher suites are supported by each TLS version:

| **TLS version** | **Supported cipher suites** |
|---|---|

| TLS 1.0 | ECDHE-RSA-AES256-SHA | DHE-RSA-CAMELLIA128-SHA |
|---|---|---|

| DHE-RSA-AES256-SHA | AES128-SHA |
|---|---|
| DHE-RSA-CAMELLIA256-SHA | SEED-SHA1 |
| AES256-SHA | CAMELLIA128-SHA |
| CAMELLIA256-SHA | ECDHE-RSA-DES-CBC3-SHA1* |
| ECDHE-RSA-AES128-SHA | EDH-RSA-DES-CBC3-SHA1* |
| DHE-RSA-AES128-SHA1 | DES-CBC3-SHA1* |
| DHE-RSA-SEED-SHA |  |

| TLS 1.1 | ECDHE-RSA-AES256-SHA | DHE-RSA-CAMELLIA128-SHA |
|---|---|---|

| DHE-RSA-AES256-SHA | AES128-SHA |
|---|---|
| DHE-RSA-CAMELLIA256-SHA | SEED-SHA1 |
| AES256-SHA | CAMELLIA128-SHA |
| CAMELLIA256-SHA | ECDHE-RSA-DES-CBC3-SHA1* |
| ECDHE-RSA-AES128-SHA | EDH-RSA-DES-CBC3-SHA1* |
| DHE-RSA-AES128-SHA | DES-CBC3-SHA1* |
| DHE-RSA-SEED-SHA1 |  |
| **TLS version** | **Supported cipher suites** |

| TLS 1.2 | ECDHE-RSA-AES256-GCM-SHA384 | ECDHE-RSA-AES128-SHA |
|---|---|---|

| ECDHE-RSA-AES256-SHA384 | DHE-RSA-AES128-GCM-SHA256 |
|---|---|
| ECDHE-RSA-AES256-SHA | DHE-RSA-AES128-CCM8 |
| DHE-RSA-AES256-GCM-SHA384 | DHE-RSA-AES128-CCM |
| ECDHE-RSA-CHACHA20-POLY1305 | AES128-CCM8 |
| DHE-RSA-CHACHA20-POLY1305 | AES128-CCM |
| DHE-RSA-AES256-CCM8 | DHE-RSA-AES128-SHA256 |
| DHE-RSA-AES256-CCM | DHE-RSA-AES128-SHA |
| DHE-RSA-AES256-SHA256 | ECDHE-RSA-CAMELLIA128-SHA256 |
| DHE-RSA-AES256-SHA | DHE-RSA-CAMELLIA128-SHA256 |
| ECDHE-RSA-CAMELLIA256-SHA384 | DHE-RSA-SEED-SHA1 |
| DHE-RSA-CAMELLIA256-SHA256 | DHE-RSA-CAMELLIA128-SHA |
| DHE-RSA-CAMELLIA256-SHA | AES128-GCM-SHA256 |
| AES256-GCM-SHA384 | AES128-SHA256 |
| AES256-CCM8 | AES128-SHA |
| AES256-CCM | CAMELLIA128-SHA256 |
| AES256-SHA256 | SEED-SHA1 |
| AES256-SHA | CAMELLIA128-SHA |
| CAMELLIA256-SHA256 | ARIA128-GCM-SHA256 |
| CAMELLIA256-SHA | DHE-RSA-ARIA128-GCM-SHA256 |
| ARIA256-GCM-SHA384 | ECDHE-ARIA128-GCM-SHA256 |
| DHE-RSA-ARIA256-GCM-SHA384 | ECDHE-RSA-AES256-GCM-SHA384 |
| ECDHE-ARIA256-GCM-SHA384 | ECDHE-RSA-DES-CBC3-SHA1* |
| ECDHE-RSA-AES128-GCM-SHA256 | EDH-RSA-DES-CBC3-SHA1* |
| ECDHE-RSA-AES128-SHA256 | DES-CBC3-SHA1* |

| TLS 1.3 | TLS-AES-256-GCM-SHA384 | TLS-AES-128-CCM-SHA256 |
|---|---|---|

| TLS-CHACHA20-POLY1305-SHA256 | TLS-AES-128-CCM-8-SHA256 |
|---|---|
| TLS-AES-128-GCM-SHA256 |  |

<!-- page 4113 -->

1 This cipher is not available when the Agentless VPN security level (`algorithm`) is set to high. * This cipher is not available when the Agentless VPN security level (`algorithm`) is set to medium.

<!-- page 4114 -->

## Disable static key ciphers

Some cipher suites use static key exchange algorithms that do not provide forward secrecy. With a static key exchange, the same server private key is used to protect every session, so a future compromise of that key can be used to decrypt previously captured traffic. Forward secrecy protects past sessions against future key compromises by using ephemeral (one-time) key material for each session.

FortiGate classifies the following key exchange families as static, none of which provide forward secrecy:

| **Key exchange** **family** | **Examples** |
|---|---|

| Static RSA | TLS_RSA_WITH_AES_128_CBC_SHA | TLS_RSA_WITH_AES_256_CBC_SHA256 |
|---|---|---|

| TLS_RSA_WITH_AES_128_GCM_SHA256 | TLS_RSA_WITH_AES_256_GCM_SHA384 |
|---|---|

| Static DH | TLS_DH_DSS_WITH_* | TLS_DH_RSA_WITH_* |
|---|---|---|
| Static ECDH | TLS_ECDH_RSA_WITH_* | TLS_ECDH_ECDSA_WITH_* |

Only ephemeral key exchange methods provide forward secrecy: `TLS_DHE_*` (ephemeral Diffie-Hellman) and `TLS_ECDHE_*` (ephemeral Elliptic Curve Diffie-Hellman). TLS 1.3 uses ephemeral key exchange by design and is not affected by static key cipher controls.

### Disable static key ciphers globally

You can disable all static key cipher suites across TLS sessions terminated by the FortiGate using the following command:

```
config system global
    set ssl-static-key-ciphers {enable | disable}
end
```

Disabling `ssl-static-key-ciphers` removes all static key exchange cipher suites — static RSA (`TLS_RSA_WITH_` `*`), static DH (`TLS_DH_*`), and static ECDH (`TLS_ECDH_*`) — so that only ephemeral DHE and ECDHE cipher suites (and TLS 1.3 suites) remain available. The default is `enable`.

This command affects TLS sessions that are terminated by the FortiGate, including:

- HTTPS administrative access (GUI)

- Agentless VPN (SSL VPN)

- Captive portal

- Communication with FortiManager and FortiAnalyzer

- DNS-over-TLS (DoT) and DNS-over-HTTPS (DoH)

It does not affect SSH administrative access, which uses its own key exchange algorithms configured under `config system ssh-config`. It also does not affect the SSL proxy or deep inspection of forwarded traffic, and it does not affect TLS sessions that the FortiGate initiates as a client. Those sessions are controlled by their own configuration.

<!-- page 4115 -->

### Disable static key ciphers for Agentless VPN

The global `ssl-static-key-ciphers` setting applies to Agentless VPN sessions terminated by the FortiGate. To additionally control static key ciphers at the Agentless VPN level, use the `banned-cipher` option:

```
config vpn ssl settings
    set banned-cipher {RSA | DHE | ECDHE | DSS | ECDSA | AES | AESGCM | AESCCM | CAMELLIA | 3DES |
SHA1 | SHA256 | SHA384 | STATIC | CHACHA20 | ARIA}
end
```

Setting `banned-cipher` to `STATIC` bans the use of all cipher suites that use static key exchange, requiring forward secrecy for Agentless VPN sessions.

### Disable static key ciphers for VIP and virtual servers

For VIP and virtual server TLS offloading, static key ciphers are controlled using the `ssl-pfs` option:

```
config firewall vip
    edit <name>
        set ssl-algorithm {high | medium | low | custom}
        set ssl-pfs {require | deny | allow}
        set ssl-min-version {ssl-3.0 | tls-1.0 | tls-1.1 | tls-1.2 | tls-1.3}
        set ssl-max-version {ssl-3.0 | tls-1.0 | tls-1.1 | tls-1.2 | tls-1.3}
    next
end
```

The `ssl-pfs` option controls which cipher suites can be used for SSL perfect forward secrecy (PFS). It applies to both client and server sessions:

| **Option** | **Description** |
|---|---|
| require | Allow only Diffie-Hellman cipher suites, so PFS is applied. |
| deny | Allow only non-Diffie-Hellman cipher suites, so PFS is not applied. |
| allow | Allow use of any cipher suite, so PFS may or may not be used depending on the cipher suite selected. |

Setting `ssl-pfs` to `require` requires forward secrecy, which removes all static key cipher suites from the virtual server's TLS negotiation.

### Verify that static key ciphers are disabled

You can verify that static key ciphers are no longer offered using an external cipher enumeration tool such as nmap:

```
nmap -p 443 --script ssl-enum-ciphers <fortigate_ip_address>
```

<!-- page 4116 -->
After disabling `ssl-static-key-ciphers`, only ephemeral cipher suites such as `TLS_ECDHE_RSA_WITH_*` and `TLS_DHE_RSA_WITH_*` (and TLS 1.3 suites) should be listed for TLS 1.2 and earlier. Static RSA suites such as `TLS_` `RSA_WITH_AES_256_CBC_SHA256` should no longer appear.

After disabling `ssl-static-key-ciphers`, only ephemeral cipher suites such as `TLS_ECDHE_RSA_WITH_*` and `TLS_DHE_RSA_WITH_*` (and TLS 1.3 suites) should be listed for TLS 1.2 and earlier. Static RSA suites such as `TLS_` `RSA_WITH_AES_256_CBC_SHA256` should no longer appear.

## Additional features

Security hardening for other FortiOS features can also be achieved by managing the encryption level or ciphers. See SSL algorithm security level on page 4118 for more information about different levels of security.

An asterisk (*) represents the default values for each feature.

Some of these features are described next.

### WAN optimization

For WAN optimization tunnel connections, the encryption algorithm is controlled using the following commands:

```
config wanopt settings
    set tunnel-ssl-algorithm {high* | medium | low}
end
```

### Explicit FTP proxy

For explicit FTP proxy, the encryption algorithm is controlled using the following commands:

```
config ftp-proxy explicit
    set ssl-algorithm { high* | medium | low}
end
```

### Explicit web proxy

For explicit web proxy, the encryption algorithm is controlled using the following commands:

```
config web-proxy explicit
    set ssl-algorithm {high | medium | low*}
end
```

<!-- page 4117 -->
### SSL Server

For SSL server, the TLS versions and the encryption algorithm are controlled using the following commands:

```
config firewall ssl-server
    edit <name>
        set ssl-algorithm {high* | medium | low}
        set ssl-max-version {tls-1.0* | tls-1.1 | tls-1.2 | tls-1.3}
        set ssl-min-version {tls-1.0 | tls-1.1 | tls-1.2 | tls-1.3*}
    next
end
```

### VIP

For VIP, the TLS versions and the encryption algorithm are controlled using the following commands:

```
config firewall vip
    edit <name>
        set ssl-max-version {ssl-3.0 | tls-1.0 | tls-1.1 | tls-1.2 | tls-1.3*}
        set ssl-min-version {ssl-3.0 | tls-1.0 | tls-1.1* | tls-1.2 | tls-1.3}
        set ssl-algorithm {high* | medium | low | custom}
        config ssl-cipher-suites
            edit <priority>
                set cipher {TLS-AES-128-GCM-SHA256 | TLS-AES-256-GCM-SHA384|...}
                set versions {option1}, {option2}, ...
            next
        end
        set ssl-server-max-version {ssl-3.0 | tls-1.0 | tls-1.1 | tls-1.2 | tls-1.3 | client*}
        set ssl-server-min-version {ssl-3.0 | tls-1.0 | tls-1.1 | tls-1.2 | tls-1.3 | client*}
        set ssl-server-algorithm {high | medium | low | custom | client* }
        config ssl-server-cipher-suites
            edit <priority>
                set cipher {TLS-AES-128-GCM-SHA256 | TLS-AES-256-GCM-SHA384|...}
                set versions {option1}, {option2}, ...
            next
        end
    next
end
```

The command `config ssl-cipher-suites` is available only under certain conditions:

- When `set type` is set to either `server-load-balance` or `access-proxy`

- When `set ssl-algorithm` is set to `custom` Similarly, the command `config ssl-server-cipher-suites` is available only under certain conditions:

- When `set type` is set to `server-load-balance`

- When `set ssl-mode` is set to `full`

- When `set ssl-algorithm` is set to `custom`

<!-- page 4118 -->

### VoIP

For VoIP, the TLS versions and the encryption algorithm are controlled using the following commands:

```
config voip profile
    edit <name>
        config sip
            set ssl-algorithm {high* |medium | low}
            set ssl-max-version {ssl-3.0 | tls-1.0* | tls-1.1 | tls-1.2 | tls-1.3}
            set ssl-min-version {ssl-3.0 | tls-1.0 | tls-1.1 | tls-1.2 | tls-1.3*}
        end
    next
end
```

### SSL algorithm security level

| **Option** | **Description** |
|---|---|
| high | High encryption. Allow only AES and ChaCha. |
| medium | Medium encryption. Allow AES, ChaCha, 3DES, and RC4. |
| low | Low encryption. Allow AES, ChaCha, 3DES, RC4, and DES. |
| *custom | Custom encryption. Use `ssl-server-cipher-suites` to select the cipher suites that are allowed. |
| *client | Use the same encryption algorithms for both client and server sessions. |

The SSL algorithm security levels marked with an asterisk (*) are not supported across different FortiOS features.

## Other Products

The security level of communication to and from FortiOS can be managed by controlling the encryption level and ciphers used. See Encryption algorithm security level on page 4120 for more information about different levels of security.

An asterisk (*) represents the default value for each product.

Some products that commonly interact with the FortiGate device are listed next.

<!-- page 4119 -->

### syslog server

For syslog server, the TLS versions and the encryption algorithm are controlled using the following commands:

```
config log syslogd setting
    set enc-algorithm {high-medium | high | low | disable*}
    set ssl-min-proto-version {default* | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2 | TLSv1-3}
end
config log syslogd override-setting
    set enc-algorithm {high-medium | high | low | disable*}
    set ssl-min-proto-version {default* | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2 | TLSv1-3}
end
```

The command `ssl-min-proto-version` set to `default` means that the system global setting will be followed.

### FortiCloud

For logging to FortiCloud, the TLS versions and the encryption algorithm are controlled using the following commands:

```
config log fortiguard setting
    set enc-algorithm {high-medium | high* | low}
    set ssl-min-proto-version {default* | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2 | TLSv1-3}
end
```

### FortiAnalyzer Cloud

For FortiAnalyzer Cloud, the TLS versions and the encryption algorithm are controlled using the following commands:

```
config log fortianalyzer-cloud setting
    set enc-algorithm {high-medium | high* | low}
    set ssl-min-proto-version {default* | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2 | TLSv1-3}
end
```

### FortiAnalyzer

For FortiAnalyzer, the TLS versions and the encryption algorithm are controlled using the following commands:

```
config log fortianalyzer setting
    set enc-algorithm {high-medium | high* | low}
    set ssl-min-proto-version {default* | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2 | TLSv1-3}
end
config log fortianalyzer override-setting
    set enc-algorithm {high-medium | high* | low}
    set ssl-min-proto-version {default* | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2 | TLSv1-3}
end
```

<!-- page 4120 -->
### FortiSandbox

For FortiSandbox, the TLS versions and the encryption algorithm are controlled using the following commands:

```
config system fortisandbox
    edit <device>
        set enc-algorithm {default* | high | low}
        set ssl-min-proto-version {default* | SSLv3 | TLSv1 | TLSv1-1 | TLSv1-2 | TLSv1-3}
    next
end
```

### FortiManager

For central management, the TLS versions and the encryption algorithm are controlled using the following commands:

```
config system central-management
    set enc-algorithm {default | high* | low}
end
```

### Encryption algorithm security level

| **Option** | **Description** |
|---|---|
| *high-medium/ default | SSL communication with high and medium encryption algorithms. |
| high | SSL communication with high encryption algorithm |
| low | SSL communication with low encryption algorithms. |
| *disable | Disable SSL communication. |

Encryption algorithm security levels marked with an asterisk (*) are not supported across different products.

<!-- page 4121 -->
