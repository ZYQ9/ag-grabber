---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Appendix B - Log Integrity and Secure Log Transfer"
title: "Secure Log Transfer"
pages: [686, 693]
---

# Secure Log Transfer

<!-- page 686 -->

Optimized Fabric Transfer Protocol (OFTP) is a proprietary Fortinet protocol. It is used for connectivity, performing health checks, file transfers, and log display on FortiGate. OFTP listens on ports TCP514 and UDP514.

In the default configuration, there are two communication streams between FortiGate and FortiAnalyzer. OFTP communication is encrypted and log communication is not.

- OFTP communication occurs on TCP514 using TLS.

- Log communication occurs on UDP514 (default setting).

To secure log transfer, you can enable TCP and encryption. When enabled, logs are transferred securely between the FortiGate and FortiAnalyzer using TCP514 (TLS).

<!-- page 687 -->

## Configuring secure log transfer settings

Reliable logging from FortiGate to FortiAnalyzer prevents lost logs when the connection between FortiGate and FortiAnalyzer is disrupted. If connection is lost between the FortiAnalyzer and FortiGate device, logs will be cached and sent to FortiAnalyzer once the connection resumes. For more information, see *FortiAnalyzer log* *caching* in the FortiGate / FortiOS Administration Guide.

**To enable secure log transfer:**

**1.** In the FortiGate CLI, enter the following commands:

```
configure log fortianalyzer setting
   set reliable enable
end
```

Enabling secure log transfer over TCP will impact overall logging performance.

OFTP SSL protocol supports SSLv3, TLSv1.0, TLSv1.2, and TLSv1.3 (default TLSv1.2).

## Log caching with secure log transfer enabled

When secure log transfer is enabled, log sync logic guarantees that no logs are lost due to connection issues between the FortiGate and FortiAnalyzer. When connection is lost, logs will be cached and sent to FortiAnalyzer once the connection resumes.

**To confirm cached logs are sent when connection is lost/resumed between FortiGate and FortiAnalyzer:**

**1.** Confirm the value of `logsync_enabled` is `1` on the FortiGate device. In the FortiGate CLI, enter the following command:

```
diagnose test application fgtlogd 1
faz2: global , enabled
   server=10.2.169.54, realtime=1, ssl=1, state=connected
   server_log_status=Log is allowed.,
   src=, mgmt_name=FGh_Log_root_10.2.169.54, reliable=1, sni_prefix_type=none,
   required_entitlement=none, region=ca-west-1,
   logsync_enabled:1, logsync_conn_id:131071, seq_no:257
      status: ver=6, used_disk=0, total_disk=0, global=0, vfid=0 conn_verified=Y
      SNs: last sn update:2097 seconds ago.
         Sn list:
         (FAZ-VM0000000001,age=2097s)
                                       (FAZ-VMJY00000004,age=2097s)
      queue: qlen=0.
filter: severity=6, sz_exclude_list=0
```

**2.** While connection between the FortiGate and FortiAnalyzer is established, check the log sequence number on the OFTP connection. In the FortiAnalyzer CLI, enter the following command:

```
 diagnose test application oftpd 3
#
   DEVICE
                CONN
                         HOSTNAME
                                     IP
                                             UPTIME
                                                    IDLETIME
                                                              #PKTS
----------------------------------------------------------------------------------------
1
   FGT40FTK20025663
                     131071: 257
                                  FortiGate-40F
                                                10.3.169.1
                                                            31m14s
                                                                    4s
                                                                           620
```

<!-- page 688 -->
The `CONN` column has been added to record the connection ID and log sequence number. In this example, the connection ID is `131071` and the sequence number is `257`. **3.** When connection between the FortiGate and FortiAnalyzer is lost, check the log sequence number on the OFTP connection. In the FortiAnalyzer CLI, enter the following command:

```
diagnose test application oftpd 3
#
   DEVICE
                CONN
                         HOSTNAME
                                     IP
                                             UPTIME
                                                    IDLETIME
                                                              #PKTS
----------------------------------------------------------------------------------------
1
   FGT40FTK20025663
                     131071: 257
                                  FortiGate-40F
                                                10.3.169.1
                                                            35m14s
                                                                    244s
                                                                             620
```

While the connection is lost, logs generated on the FortiGate device will be stored in its memory queue. The log squence number on the OFTP connection will not increase. In this example, the log sequence number has remained at `257`. **4.** When the connection between the FortiGate and FortiAnalyzer devices resumes, check logs on the FortiGate device. In the FortiGate CLI, enter the following command:

```
diagnose test application fgtlogd 41
cache maximum: 100573388(95MB) objects: 37 used: 25788(0MB) allocated: 29440(0MB)
VDOM:root
Memory queue for: global-faz
   queue:
      num:0 size:0(0MB) total size:25788(0MB) max:100573388(95MB) logs:0
Confirm queue for: global-faz
   queue:
      num:25 size:17382(0MB) total size:25788(0MB) max:100573388(95MB) logs:81
Memory queue for: global-faz2
   queue:
      num:0 size:0(0MB) total size:25788(0MB) max:100573388(95MB) logs:0
Confirm queue for: global-faz2
   queue:
      num:12 size:8406(0MB) total size:25788(0MB) max:100573388(95MB) logs:40
```

The confirm queue on the FortiGate device shows all the logs that are waiting to be confirmed and cleared. Once the confirm queue displays 0, all of the cached logs have been sent to the FortiAnalyzer device. **5.** Once the logs have been confirmed and cleared from the FortiGate device, check the log sequence number on the OFTP connection. In the FortiAnalyzer CLI, enter the following command:

```
diagnose test application oftpd 3
#
   DEVICE
                CONN
                         HOSTNAME
                                     IP
                                             UPTIME
                                                    IDLETIME
                                                              #PKTS
----------------------------------------------------------------------------------------
1
   FGT40FTK20025663
                     131071: 308
                                  FortiGate-40F
                                                10.3.169.1
                                                            36m23s
                                                                    6s
                                                                           635
```

Once the cached logs have been sent to the FortiAnalyzer device, the log sequence number increases. In this example, the log sequence number has increased to `308`.

<!-- page 689 -->

## Supported ciphers

The list of supported ciphers is determined when configuring `enc_algorithm` using the `configure log` `fortianalyzer setting` command in the FortiGate CLI.

### Cipher security levels

FortiAnalyzer allows administrators to specify the security levels for cipher suites as low, medium, or high. Using a higher security level means using more secure ciphers. SSL static key ciphers can be disabled to support forward secrecy.

Defining the `enc-algorithm` and `ssl-static-key-ciphers` usage settings in FortiAnalyzer allows administrators to choose which OpenSSL cipher suites are supported.

- Low `enc-algorithm` uses all OpenSSL ciphers.

- Medium `enc-algorithm` uses high and medium OpenSSL ciphers.

- High `enc-algorithm` uses only high OpenSSL ciphers.

- Disabling `ssl-static-key-ciphers` enables forward secrecy.

**To configure the cipher suite security level in the FortiAnalyzer CLI:**

**1.** Enter the following command in the FortiAnalyzer CLI: **a.**

```
config system global
   set enc-algorithm {high | medium | low}
   set ssl-static-key-ciphers {enable | disable}
end
```

If `enc-algorithm` is set to `custom`, configure the ssl-cipher-suites table to enforce the user specified preferred cipher order in the incoming SSL connections. Enter the following command:

```
config system global
   config ssl-cipher-suites
      edit <priority>
         set cipher <string>
         set version {tls1.2-or-below | tls1.3}
      end
```

If using `enc-algorithm` is set to `high`, `medium`, or `low`, see the list of supported ciphers based on security level settings below.

> **ssl-static-key-ciphers enabled**

> **enc-algorithm**

<!-- page 690 -->

| **Low** FortiAnalyzer 8.0.3 Administration Guide | TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_ 128_GCM_SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA- AES256-GCM-SHA384:DHE-DSS-AES256-GCM-SHA384:DHE-RSA-AES256- GCM-SHA384:ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA- CHACHA20-POLY1305:DHE-RSA-CHACHA20-POLY1305:ECDHE-ECDSA- AES256-CCM:DHE-RSA-AES256-CCM:ECDHE-ECDSA-ARIA256-GCM- SHA384:ECDHE-ARIA256-GCM-SHA384:DHE-DSS-ARIA256-GCM- SHA384:DHE-RSA-ARIA256-GCM-SHA384:ECDHE-ECDSA-AES256- SHA384:ECDHE-RSA-AES256-SHA384:DHE-RSA-AES256-SHA256:DHE- DSS-AES256-SHA256:ECDHE-ECDSA-CAMELLIA256-SHA384:ECDHE-RSA- CAMELLIA256-SHA384:DHE-RSA-CAMELLIA256-SHA256:DHE-DSS- CAMELLIA256-SHA256:ECDHE-ECDSA-AES256-SHA:ECDHE-RSA-AES256- SHA:DHE-RSA-AES256-SHA:DHE-DSS-AES256-SHA:DHE-RSA- CAMELLIA256-SHA:DHE-DSS-CAMELLIA256-SHA:RSA-PSK-AES256-GCM- SHA384:DHE-PSK-AES256-GCM-SHA384:RSA-PSK-CHACHA20- POLY1305:DHE-PSK-CHACHA20-POLY1305:ECDHE-PSK-CHACHA20- POLY1305:DHE-PSK-AES256-CCM:RSA-PSK-ARIA256-GCM-SHA384:DHE- PSK-ARIA256-GCM-SHA384:AES256-GCM-SHA384:AES256-CCM:ARIA256- GCM-SHA384:PSK-AES256-GCM-SHA384:PSK-CHACHA20-POLY1305:PSK- AES256-CCM:PSK-ARIA256-GCM-SHA384:AES256-SHA256:CAMELLIA256- SHA256:ECDHE-PSK-AES256-CBC-SHA384:ECDHE-PSK-AES256-CBC- SHA:SRP-DSS-AES-256-CBC-SHA:SRP-RSA-AES-256-CBC-SHA:SRP-AES- 256-CBC-SHA:RSA-PSK-AES256-CBC-SHA384:DHE-PSK-AES256-CBC- SHA384:RSA-PSK-AES256-CBC-SHA:DHE-PSK-AES256-CBC-SHA:ECDHE- PSK-CAMELLIA256-SHA384:RSA-PSK-CAMELLIA256-SHA384:DHE-PSK- CAMELLIA256-SHA384:AES256-SHA:CAMELLIA256-SHA:PSK-AES256-CBC- SHA384:PSK-AES256-CBC-SHA:PSK-CAMELLIA256-SHA384:ECDHE- ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:DHE- DSS-AES128-GCM-SHA256:DHE-RSA-AES128-GCM-SHA256:ECDHE- ECDSA-AES128-CCM:DHE-RSA-AES128-CCM:ECDHE-ECDSA-ARIA128- GCM-SHA256:ECDHE-ARIA128-GCM-SHA256:DHE-DSS-ARIA128-GCM- SHA256:DHE-RSA-ARIA128-GCM-SHA256:ECDHE-ECDSA-AES128- SHA256:ECDHE-RSA-AES128-SHA256:DHE-RSA-AES128-SHA256:DHE-DSS- AES128-SHA256:ECDHE-ECDSA-CAMELLIA128-SHA256:ECDHE-RSA- CAMELLIA128-SHA256:DHE-RSA-CAMELLIA128-SHA256:DHE-DSS- CAMELLIA128-SHA256:ECDHE-ECDSA-AES128-SHA:ECDHE-RSA-AES128- SHA:DHE-RSA-AES128-SHA:DHE-DSS-AES128-SHA:DHE-RSA- CAMELLIA128-SHA:DHE-DSS-CAMELLIA128-SHA:RSA-PSK-AES128-GCM- SHA256:DHE-PSK-AES128-GCM-SHA256:DHE-PSK-AES128-CCM:RSA-PSK- ARIA128-GCM-SHA256:DHE-PSK-ARIA128-GCM-SHA256:AES128-GCM- SHA256:AES128-CCM:ARIA128-GCM-SHA256:PSK-AES128-GCM- SHA256:PSK-AES128-CCM:PSK-ARIA128-GCM-SHA256:AES128- SHA256:CAMELLIA128-SHA256:ECDHE-PSK-AES128-CBC-SHA256:ECDHE- PSK-AES128-CBC-SHA:SRP-DSS-AES-128-CBC-SHA:SRP-RSA-AES-128- CBC-SHA:SRP-AES-128-CBC-SHA:RSA-PSK-AES128-CBC-SHA256:DHE- PSK-AES128-CBC-SHA256:RSA-PSK-AES128-CBC-SHA:DHE-PSK-AES128- CBC-SHA:ECDHE-PSK-CAMELLIA128-SHA256:RSA-PSK-CAMELLIA128- SHA256:DHE-PSK-CAMELLIA128-SHA256:AES128-SHA:CAMELLIA128- SHA:PSK-AES128-CBC-SHA256:PSK-AES128-CBC-SHA:PSK-CAMELLIA128- SHA256:ECDHE-ECDSA-AES256-CCM8:ECDHE-ECDSA-AES128-CCM8:DHE- RSA-AES256-CCM8:DHE-RSA-AES128-CCM8:DHE-PSK-AES256- CCM8:DHE-PSK-AES128-CCM8:AES256-CCM8:AES128-CCM8:PSK-AES256- CCM8:PSK-AES128-CCM8 |
|---|---|

<!-- page 691 -->

| **Medium** FortiAnalyzer 8.0.3 Administration Guide | TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_ 128_GCM_SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA- AES256-GCM-SHA384:DHE-DSS-AES256-GCM-SHA384:DHE-RSA-AES256- GCM-SHA384:ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA- CHACHA20-POLY1305:DHE-RSA-CHACHA20-POLY1305:ECDHE-ECDSA- AES256-CCM:DHE-RSA-AES256-CCM:ECDHE-ECDSA-ARIA256-GCM- SHA384:ECDHE-ARIA256-GCM-SHA384:DHE-DSS-ARIA256-GCM- SHA384:DHE-RSA-ARIA256-GCM-SHA384:ECDHE-ECDSA-AES256- SHA384:ECDHE-RSA-AES256-SHA384:DHE-RSA-AES256-SHA256:DHE- DSS-AES256-SHA256:ECDHE-ECDSA-CAMELLIA256-SHA384:ECDHE-RSA- CAMELLIA256-SHA384:DHE-RSA-CAMELLIA256-SHA256:DHE-DSS- CAMELLIA256-SHA256:ECDHE-ECDSA-AES256-SHA:ECDHE-RSA-AES256- SHA:DHE-RSA-AES256-SHA:DHE-DSS-AES256-SHA:DHE-RSA- CAMELLIA256-SHA:DHE-DSS-CAMELLIA256-SHA:RSA-PSK-AES256-GCM- SHA384:DHE-PSK-AES256-GCM-SHA384:RSA-PSK-CHACHA20- POLY1305:DHE-PSK-CHACHA20-POLY1305:ECDHE-PSK-CHACHA20- POLY1305:DHE-PSK-AES256-CCM:RSA-PSK-ARIA256-GCM-SHA384:DHE- PSK-ARIA256-GCM-SHA384:AES256-GCM-SHA384:AES256-CCM:ARIA256- GCM-SHA384:PSK-AES256-GCM-SHA384:PSK-CHACHA20-POLY1305:PSK- AES256-CCM:PSK-ARIA256-GCM-SHA384:AES256-SHA256:CAMELLIA256- SHA256:ECDHE-PSK-AES256-CBC-SHA384:ECDHE-PSK-AES256-CBC- SHA:SRP-DSS-AES-256-CBC-SHA:SRP-RSA-AES-256-CBC-SHA:SRP-AES- 256-CBC-SHA:RSA-PSK-AES256-CBC-SHA384:DHE-PSK-AES256-CBC- SHA384:RSA-PSK-AES256-CBC-SHA:DHE-PSK-AES256-CBC-SHA:ECDHE- PSK-CAMELLIA256-SHA384:RSA-PSK-CAMELLIA256-SHA384:DHE-PSK- CAMELLIA256-SHA384:AES256-SHA:CAMELLIA256-SHA:PSK-AES256-CBC- SHA384:PSK-AES256-CBC-SHA:PSK-CAMELLIA256-SHA384:ECDHE- ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:DHE- DSS-AES128-GCM-SHA256:DHE-RSA-AES128-GCM-SHA256:ECDHE- ECDSA-AES128-CCM:DHE-RSA-AES128-CCM:ECDHE-ECDSA-ARIA128- GCM-SHA256:ECDHE-ARIA128-GCM-SHA256:DHE-DSS-ARIA128-GCM- SHA256:DHE-RSA-ARIA128-GCM-SHA256:ECDHE-ECDSA-AES128- SHA256:ECDHE-RSA-AES128-SHA256:DHE-RSA-AES128-SHA256:DHE-DSS- AES128-SHA256:ECDHE-ECDSA-CAMELLIA128-SHA256:ECDHE-RSA- CAMELLIA128-SHA256:DHE-RSA-CAMELLIA128-SHA256:DHE-DSS- CAMELLIA128-SHA256:ECDHE-ECDSA-AES128-SHA:ECDHE-RSA-AES128- SHA:DHE-RSA-AES128-SHA:DHE-DSS-AES128-SHA:DHE-RSA- CAMELLIA128-SHA:DHE-DSS-CAMELLIA128-SHA:RSA-PSK-AES128-GCM- SHA256:DHE-PSK-AES128-GCM-SHA256:DHE-PSK-AES128-CCM:RSA-PSK- ARIA128-GCM-SHA256:DHE-PSK-ARIA128-GCM-SHA256:AES128-GCM- SHA256:AES128-CCM:ARIA128-GCM-SHA256:PSK-AES128-GCM- SHA256:PSK-AES128-CCM:PSK-ARIA128-GCM-SHA256:AES128- SHA256:CAMELLIA128-SHA256:ECDHE-PSK-AES128-CBC-SHA256:ECDHE- PSK-AES128-CBC-SHA:SRP-DSS-AES-128-CBC-SHA:SRP-RSA-AES-128- CBC-SHA:SRP-AES-128-CBC-SHA:RSA-PSK-AES128-CBC-SHA256:DHE- PSK-AES128-CBC-SHA256:RSA-PSK-AES128-CBC-SHA:DHE-PSK-AES128- CBC-SHA:ECDHE-PSK-CAMELLIA128-SHA256:RSA-PSK-CAMELLIA128- SHA256:DHE-PSK-CAMELLIA128-SHA256:AES128-SHA:CAMELLIA128- SHA:PSK-AES128-CBC-SHA256:PSK-AES128-CBC-SHA:PSK-CAMELLIA128- SHA256:ECDHE-ECDSA-AES256-CCM8:ECDHE-ECDSA-AES128-CCM8:DHE- RSA-AES256-CCM8:DHE-RSA-AES128-CCM8:DHE-PSK-AES256- CCM8:DHE-PSK-AES128-CCM8:AES256-CCM8:AES128-CCM8:PSK-AES256- CCM8:PSK-AES128-CCM8 |
|---|---|

<!-- page 692 -->

| **High** | TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_ 128_GCM_SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA- AES256-GCM-SHA384:DHE-DSS-AES256-GCM-SHA384:DHE-RSA-AES256- GCM-SHA384:ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA- CHACHA20-POLY1305:DHE-RSA-CHACHA20-POLY1305:ECDHE-ECDSA- AES256-CCM:DHE-RSA-AES256-CCM:ECDHE-ECDSA-ARIA256-GCM- SHA384:ECDHE-ARIA256-GCM-SHA384:DHE-DSS-ARIA256-GCM- SHA384:DHE-RSA-ARIA256-GCM-SHA384:ECDHE-ECDSA-AES256- SHA384:ECDHE-RSA-AES256-SHA384:DHE-RSA-AES256-SHA256:DHE- DSS-AES256-SHA256:ECDHE-ECDSA-CAMELLIA256-SHA384:ECDHE-RSA- CAMELLIA256-SHA384:DHE-RSA-CAMELLIA256-SHA256:DHE-DSS- CAMELLIA256-SHA256:ECDHE-ECDSA-AES256-SHA:ECDHE-RSA-AES256- SHA:DHE-RSA-AES256-SHA:DHE-DSS-AES256-SHA:DHE-RSA- CAMELLIA256-SHA:DHE-DSS-CAMELLIA256-SHA:RSA-PSK-AES256-GCM- SHA384:DHE-PSK-AES256-GCM-SHA384:RSA-PSK-CHACHA20- POLY1305:DHE-PSK-CHACHA20-POLY1305:ECDHE-PSK-CHACHA20- POLY1305:DHE-PSK-AES256-CCM:RSA-PSK-ARIA256-GCM-SHA384:DHE- PSK-ARIA256-GCM-SHA384:AES256-GCM-SHA384:AES256-CCM:ARIA256- GCM-SHA384:PSK-AES256-GCM-SHA384:PSK-CHACHA20-POLY1305:PSK- AES256-CCM:PSK-ARIA256-GCM-SHA384:AES256-SHA256:CAMELLIA256- SHA256:ECDHE-PSK-AES256-CBC-SHA384:ECDHE-PSK-AES256-CBC- SHA:SRP-DSS-AES-256-CBC-SHA:SRP-RSA-AES-256-CBC-SHA:SRP-AES- 256-CBC-SHA:RSA-PSK-AES256-CBC-SHA384:DHE-PSK-AES256-CBC- SHA384:RSA-PSK-AES256-CBC-SHA:DHE-PSK-AES256-CBC-SHA:ECDHE- PSK-CAMELLIA256-SHA384:RSA-PSK-CAMELLIA256-SHA384:DHE-PSK- CAMELLIA256-SHA384:AES256-SHA:CAMELLIA256-SHA:PSK-AES256-CBC- SHA384:PSK-AES256-CBC-SHA:PSK-CAMELLIA256-SHA384:ECDHE- ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:DHE- DSS-AES128-GCM-SHA256:DHE-RSA-AES128-GCM-SHA256:ECDHE- ECDSA-AES128-CCM:DHE-RSA-AES128-CCM:ECDHE-ECDSA-ARIA128- GCM-SHA256:ECDHE-ARIA128-GCM-SHA256:DHE-DSS-ARIA128-GCM- SHA256:DHE-RSA-ARIA128-GCM-SHA256:ECDHE-ECDSA-AES128- SHA256:ECDHE-RSA-AES128-SHA256:DHE-RSA-AES128-SHA256:DHE-DSS- AES128-SHA256:ECDHE-ECDSA-CAMELLIA128-SHA256:ECDHE-RSA- CAMELLIA128-SHA256:DHE-RSA-CAMELLIA128-SHA256:DHE-DSS- CAMELLIA128-SHA256:ECDHE-ECDSA-AES128-SHA:ECDHE-RSA-AES128- SHA:DHE-RSA-AES128-SHA:DHE-DSS-AES128-SHA:DHE-RSA- CAMELLIA128-SHA:DHE-DSS-CAMELLIA128-SHA:RSA-PSK-AES128-GCM- SHA256:DHE-PSK-AES128-GCM-SHA256:DHE-PSK-AES128-CCM:RSA-PSK- ARIA128-GCM-SHA256:DHE-PSK-ARIA128-GCM-SHA256:AES128-GCM- SHA256:AES128-CCM:ARIA128-GCM-SHA256:PSK-AES128-GCM- SHA256:PSK-AES128-CCM:PSK-ARIA128-GCM-SHA256:AES128- SHA256:CAMELLIA128-SHA256:ECDHE-PSK-AES128-CBC-SHA256:ECDHE- PSK-AES128-CBC-SHA:SRP-DSS-AES-128-CBC-SHA:SRP-RSA-AES-128- CBC-SHA:SRP-AES-128-CBC-SHA:RSA-PSK-AES128-CBC-SHA256:DHE- PSK-AES128-CBC-SHA256:RSA-PSK-AES128-CBC-SHA:DHE-PSK-AES128- CBC-SHA:ECDHE-PSK-CAMELLIA128-SHA256:RSA-PSK-CAMELLIA128- SHA256:DHE-PSK-CAMELLIA128-SHA256:AES128-SHA:CAMELLIA128- SHA:PSK-AES128-CBC-SHA256:PSK-AES128-CBC-SHA:PSK-CAMELLIA128- SHA256 |
|---|---|

<!-- page 693 -->

| **fips enabled** | TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256:TLS_AES_ 128_GCM_SHA256:AES256-SHA:AES256-SHA256:DHE-RSA-AES256- SHA:DHE-RSA-AES256-SHA256:ECDHE-RSA-AES256-SHA:ECDHE-RSA- AES256-GCM-SHA384:ECDHE-ECDSA-AES256-SHA:ECDHE-ECDSA- AES256-GCM-SHA384:AES128-SHA:AES128-SHA256:DHE-RSA-AES128- SHA:DHE-RSA-AES128-SHA256:ECDHE-RSA-AES128-SHA:ECDHE-RSA- AES128-GCM-SHA256:ECDHE-ECDSA-AES128-SHA:ECDHE-ECDSA-AES128- GCM-SHA256 |
|---|---|

The following ciphers are *not available* when using forward secrecy (`ssl-static-key-ciphers` is disabled).

> **ssl-static-key-ciphers disabled**

> **enc-algorithm**

| **Low** | AES256-GCM-SHA384:AES256-CCM:ARIA256-GCM-SHA384:AES256- SHA256:CAMELLIA256-SHA256:AES256-SHA:CAMELLIA256-SHA:AES128- GCM-SHA256:AES128-CCM:AES128-SHA256:CAMELLIA128- SHA256:AES128-SHA:CAMELLIA128-SHA:AES256-CCM8:AES128-CCM8 |
|---|---|
| **Medium** | AES256-GCM-SHA384:AES256-CCM:ARIA256-GCM-SHA384:AES256- SHA256:CAMELLIA256-SHA256:AES256-SHA:CAMELLIA256-SHA:AES128- GCM-SHA256:AES128-CCM:AES128-SHA256:CAMELLIA128- SHA256:AES128-SHA:CAMELLIA128-SHA:AES256-CCM8:AES128-CCM8 |
| **High** | AES256-GCM-SHA384:AES256-CCM:ARIA256-GCM-SHA384:AES256- SHA256:CAMELLIA256-SHA256:AES256-SHA:CAMELLIA256-SHA:AES128- GCM-SHA256:AES128-CCM:AES128-SHA256:CAMELLIA128- SHA256:AES128-SHA:CAMELLIA128-SHA |
| **fips enabled** | AES256-SHA:AES256-SHA256:AES128-SHA:AES128-SHA256 |
