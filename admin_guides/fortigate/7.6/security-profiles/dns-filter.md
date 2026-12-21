---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Security Profiles"
title: "DNS filter"
pages: [2335, 2374]
---

# DNS filter

<!-- page 2335 -->

You can apply DNS category filtering to control user access to web resources. You can customize the default profile, or create your own to manage network user access and apply it to a firewall policy, or you can add it to a DNS server on a FortiGate interface. For more information about configuring DNS, see DNS on page 320.

When both a DNS and a web filter are configured on a firewall policy, the DNS filter takes precedence. If certificate inspection is also used, the web filter replacement message might be shown instead of the SDNS block page. If both filters are set to block, SSL inspection is set to certificate inspection, and the destination web traffic is HTTPS, then the client receives a redirect to the SDNS server, which is then blocked by the web filter because the redirect URL cannot pass the certificate inspection.

DNS filtering has the following features:

<!-- page 2336 -->

- FortiGuard Filtering: filters the DNS request based on the FortiGuard domain rating.

- Botnet C&C domain blocking: blocks the DNS request for the known botnet C&C domains.

- External dynamic category domain filtering: allows you to define your own domain category.

- DNS safe search: enforces Google, Bing, and YouTube safe addresses for parental controls.

- Local domain filter: allows you to define your own domain list to block or allow.

- External IP block list: allows you to define an IP block list to block resolved IPs that match this list.

- DNS translation: maps the resolved result to another IP that you define.

Some DNS filter features require a subscription to FortiGuard Web Filtering.

DNS filtering connects to the FortiGuard secure DNS server over anycast by default. For more information about this configuration, see DNS over TLS and HTTPS on page 354.

The IPS engine handles the DNS filter in flow mode policies and queries the FortiGuard web filter server for FortiGuard categories. In proxy mode, the DNS proxy daemon handles the DNS filter and queries the FortiGuard SDNS server for FortiGuard categories. When a DNS filter profile is enabled in `config system dns-server`, the DNS proxy daemon handles the traffic.

A DNS filter profile can be applied in a policy to scan DNS traffic traversing the FortiGate (see Configuring a DNS filter profile on page 2337), or applied on the DNS server interface (see Applying DNS filter to FortiGate DNS server on page 2360).

## DNS filter behavior in proxy mode

In cases where the DNS proxy daemon handles the DNS filter (described in the preceding section) and if DNS caching is enabled (this is the default setting), then the FortiGate will respond to subsequent DNS queries using the result in the DNS cache and will not forward these queries to a real DNS server.

There are two options to disable this behavior:

Disable DNS caching globally.

- 

- Remove the DNS filter profile from the proxy mode firewall policy or from the DNS server configured on a FortiGate interface.

**To disable DNS caching globally:**

```
config system dns
    set dns-cache-limit 0
end
```

There will be a performance impact to DNS queries since each query will not be cached, and will be forwarded to a real DNS server.

<!-- page 2337 -->

## FortiGuard DNS rating service

DNS over TLS connections to the FortiGuard secure DNS server is supported. The CLI options are only available when `fortiguard-anycast` is enabled. DNS filtering connects to the FortiGuard secure DNS server over anycast by default.

**To configure DoT to the secure DNS server in the CLI:**

```
config system fortiguard
    set fortiguard-anycast enable
    set fortiguard-anycast-source fortinet
    set anycast-sdns-server-ip 0.0.0.0
    set anycast-sdns-server-port 853
end
```

The following topics provide information about DNS filters:

- Configuring a DNS filter profile on page 2337

- FortiGuard category-based DNS domain filtering on page 2342

- Botnet C&C domain blocking on page 2345

- DNS safe search on page 2349

- Local domain filter on page 2351

- DNS translation on page 2356

- Applying DNS filter to FortiGate DNS server on page 2360

- DNS inspection with DoT and DoH on page 2362

- DNS over QUIC and DNS over HTTP3 for transparent and local-in DNS modes on page 2365

- Troubleshooting for DNS filter on page 2371

## Configuring a DNS filter profile

A DNS filter profile contains settings that enable or disable various forms of DNS filtering, including:

- FortiGuard filtering

- Botnet C&C domain blocking

- DNS safe search

- External dynamic category domain filtering

- Local domain filter

- External IP block list

- DNS translation

Once a DNS filter is configured, it can be applied to a firewall policy, or on a FortiGate DNS server if one is configured. In the following basic example, a DNS filter is created and applied to a firewall policy to scan DNS queries that pass through the FortiGate.

<!-- page 2338 -->

**To configure a DNS filter profile in the GUI:**

**1.** Go to *Security Profiles > DNS Filter* and click *Create New*, or edit an existing profile. **2.** Configure the settings as needed.

| *Name* | Enter a unique name for the profile. |
|---|---|
| *Comments* | Enter a comment (optional). |
| *Redirect botnet C&C requests* *to Block Portal* | Enable to block botnet website access at the DNS name resolution stage. See Botnet C&C domain blocking on page 2345 for more details. |
| *Enforce 'Safe Search' on* *Google, Bing, YouTube* | Enable to avoid explicit and inappropriate results in the Google, Bing, and YouTube search engines. See DNS safe search on page 2349 for more details. |
| *Restrict YouTube Access* | When *Enforce 'Safe Search' on Google, Bing, YouTube* is enabled, select either *Strict* or *Moderate* to restrict YouTube access by responding to DNS resolutions with CNAME restrict.youtube.com and restrictmoderate.youtube.com respectively. |
| *FortiGuard Category Based* *Filter* | Enable to use the FortiGuard domain rating database to inspect DNS traffic. A FortiGuard Web Filter license is required to use this option. Expand the category groups in the table to view and edit the FortiGuard category settings to *Allow*, *Monitor*, or *Redirect to Block Portal*. See FortiGuard category-based DNS domain filtering on page 2342 for more details. |
| *Static Domain Filter* | This section includes options related to the static domain filter. |

| *Domain Filter* | Enable to define local static domain filters to allow or block specific domains. The local domain filter has a higher priority than the FortiGuard category-based domain filter. Click *Create New* in the table to add a domain filter and configure the following settings. • *Domain*: enter a domain. • *Type*: select *Simple*, *Reg. Expression*, or *Wildcard*. • *Action*: select *Redirect to Block Portal*, *Allow*, or *Monitor*. • *Status*: select *Enable* or *Disable*. See Local domain filter on page 2351 for more details. |
|---|---|
| *External IP Block* *Lists* | Enable to add one or more external IP block lists. See IP address external feed on page 4562 for more details. |
| *DNS Translation* | Enable to translate a DNS resolved IP address to another IP address specified on a per-policy basis. Click *Create New* in the table to add a DNS translation and configure the following settings. • *Type*: select *IPv4* or *IPv6*. • *Original Destination*: enter the address of a host or subnet that you want translated. When a resolved address in a DNS response matches this destination, the FortiGate will replace the address with the address in *Translated Destination*. |

<!-- page 2339 -->

> • *Translated Destination*: enter the address of a host or subnet that you want the resolved address to be translated to. • *Network Mask*: enter the netmask for the original and translated destination. If a single host is used for the original and translated destination, set the netmask to *255.255.255.255*. • *Status*: select *Enable* or *Disable*. Enabling DNS translation will override matching DNS responses with translated IPs. See DNS translation on page 2356 for more details.

| *Options* | This section includes other options related to the DNS filter. |
|---|---|

| *Redirect Portal IP* | Set the IP address of the SDNS redirect portal. Select *Use FortiGuard* *Default*, or *Specify* and enter the IP address. When *FortiGuard Category Based Filter* categories are set to *Redirect to* *Block Portal*, the DNS response will use this IP address in its response to the client. If the client is accessing the domain on a web browser, they will be redirected to the block portal page on this address. |
|---|---|
| *Allow DNS* *requests when a* *rating error occurs* | Enable to allow all domains when FortiGuard DNS servers fail, or they are unreachable from the FortiGate. When this happens, a log message is recorded in the DNS logs by default. |
| *Log all DNS* *queries and* *responses* | Enable to log all domains visited (detailed DNS logging). |
| *Strip Encrypted* *Client Hello service* *parameters* | Enable removal of the ECH service parameter from supporting DNS RRs. ECH information is stripped from DoH responses, forcing the browser to not use ECH for TLS connections. |

**3.** Click *OK*.

**To apply a DNS filter profile to a policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*, or edit an existing policy. **2.** In the *Security Profiles* section, enable *DNS Filter* and select the DNS filter.

**3.** Configure the other settings as needed. **4.** Click *OK*.

<!-- page 2340 -->

### Redirecting to default Block Portal

By default, FortiGate redirects traffic to the FortiGuard SDNS block portal at 208.91.112.55, which is owned and hosted by Fortinet. When opening a blocked destination in the browser, two behaviors may occur:

- When opening a HTTP page, the blocked page is hosted on HTTP/80 and displays without errors.

- When opening a HTTPS page, the blocked page is hosted on HTTPS/443 and results in a warning. The warning is expected because the blocked page is redirected to the blocked portal on 208.91.112.55, but the page is served in HTTPS using the domain of the destination that the user is trying to reach. Therefore, a Fortinet CA must resign the SSL certificate in order to display the block page content. The Fortinet CA cannot be trusted natively because it is not a publicly trusted CA. As such, when you review the CA issuer, you find that the Common Name of the CA specifically indicates Fortinet Untrusted CA.

### CLI-only settings

The following DNS filter profile settings can only be configured in the CLI:

```
config dnsfilter profile
    edit <name>
        set block-action {block | redirect | block-servfail}
        set sdns-ftgd-err-log {enable | disable}
    next
end
```

| `block-action {block \|` `redirect \| block-` `servfail}` | Set the action to take for blocked domains: • `block`: return NXDOMAIN for blocked domains. • `redirect`: redirect blocked domains to SDNS portal (default). • `block-servfail`: return SERVFAIL for blocked domains. |
|---|---|

<!-- page 2341 -->

|  | When a FortiGuard or local domain filter category is set to *Redirect to Block* *Portal* in the GUI, the action is set to `block` in the CLI. By default, the `block-` `action` applied to a DNS profile is set to `redirect`. |
|---|---|
| `sdns-ftgd-err-log {enable \|` `disable}` | Enable/disable FortiGuard SDNS rating error logging (default = enable). |

**To configure a DNS filter profile in the CLI:**

```
config dnsfilter profile
    edit "demo"
        set comment ''
        config domain-filter
            unset domain-filter-table
        end
        config ftgd-dns
            set options error-allow
            config filters
                edit 2
                    set category 2
                    set action monitor
                next
                edit 7
                    set category 7
                    set action block
                next
                ...
                edit 22
                    set category 0
                    set action monitor
                next
            end
        end
        set log-all-domain enable
        set sdns-ftgd-err-log enable
        set sdns-domain-log enable
        set block-action redirect
        set block-botnet enable
        set safe-search enable
        set redirect-portal 93.184.216.34
        set youtube-restrict strict
        set strip-ech enable
    next
end
```

**To apply a DNS filter profile to a policy in the CLI:**

```
config firewall policy
    edit 1
        set name "Demo"
        set srcintf "port10"
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set logtraffic all
        set fsso disable
        set dnsfilter-profile "demo"
        set profile-protocol-options "default"
        set ssl-ssh-profile "deep-inspection"
        set nat enable
    next
end
```

<!-- page 2342 -->
## FortiGuard category-based DNS domain filtering

You can use the FortiGuard category-based DNS domain filter to inspect DNS traffic. This makes use of FortiGuard's continuously updated domain rating database for more reliable protection.

A DNS filter profile can be applied in a policy to scan DNS traffic traversing the FortiGate (see Configuring a DNS filter profile on page 2337), or applied on the DNS server interface (see Applying DNS filter to FortiGate DNS server on page 2360).

The FortiGate must have a FortiGuard Web Filter license to use the FortiGuard category-based filter.

**To configure FortiGuard category-based DNS domain filtering in the GUI:**

**1.** Go to *Security Profiles > DNS Filter* and click *Create New*, or edit an existing profile. **2.** Enable *FortiGuard Category Based Filter*. **3.** Select the category and then select *Allow*, *Monitor*, or *Redirect to Block Portal* for that category. **4.** In the *Options* section, select a setting for *Redirect Portal IP*. Select either *Use FortiGuard Default* (208.91.112.55) or click *Specify* and enter another portal IP. The FortiGate will use the portal IP to replace the resolved IP in the DNS response packet.

<!-- page 2343 -->

**5.** Click *OK*.

**To configure FortiGuard category-based DNS domain filtering in the CLI:**

```
config dnsfilter profile
   edit "demo"
      set comment ''
      config domain-filter
         unset domain-filter-table
      end
      config ftgd-dns
         set options error-allow
         config filters
             edit 2
                 set category 2
                 set action monitor
             next
             edit 7
                 set category 7
                 set action monitor
             next
            ...
             edit 22
                 set category 0
                 set action monitor
             next
         end
      end
      set log-all-domain enable
      set sdns-ftgd-err-log enable
      set sdns-domain-log enable
      set block-action {redirect | block}
      set block-botnet enable
      set safe-search enable
      set redirect-portal 93.184.216.34
      set youtube-restrict strict
   next
end
```

<!-- page 2344 -->
You can use the `get webfilter categories` command to determine the web filtering category that corresponds to a given category ID.

### Verifying the logs

From your internal network PC, use a command line tool, such as dig or nslookup, to do a DNS query for some domains. For example:

```
#dig www.example.com
;; ->>HEADER<<- opcode: QUERY; status: NOERROR; id: 61252
;; Flags: qr rd ra; QUERY: 1; ANSWER: 1; AUTHORITY: 13; ADDITIONAL: 11
;; QUESTION SECTION:
;; www.example.com.
                                IN
                                        A
;; ANSWER SECTION:
www.example.com.
                        17164
                                IN
                                        A
                                                93.184.216.34
;; AUTHORITY SECTION:
com.
                        20027
                                IN
                                        NS
                                                h.gtld-servers.net.
com.
                        20027
                                IN
                                        NS
                                                i.gtld-servers.net.
com.
                        20027
                                IN
                                        NS
                                                f.gtld-servers.net.
com.
                        20027
                                IN
                                        NS
                                                d.gtld-servers.net.
com.
                        20027
                                IN
                                        NS
                                                j.gtld-servers.net.
com.
                        20027
                                IN
                                        NS
                                                l.gtld-servers.net.
com.
                        20027
                                IN
                                        NS
                                                e.gtld-servers.net.
com.
                        20027
                                IN
                                        NS
                                                a.gtld-servers.net.
com.
                        20027
                                IN
                                        NS
                                                k.gtld-servers.net.
com.
                        20027
                                IN
                                        NS
                                                g.gtld-servers.net.
com.
                        20027
                                IN
                                        NS
                                                m.gtld-servers.net.
com.
                        20027
                                IN
                                        NS
                                                c.gtld-servers.net.
com.
                        20027
                                IN
                                        NS
                                                b.gtld-servers.net.
;; ADDITIONAL SECTION:
a.gtld-servers.net.
                        21999
                                IN
                                        A
                                                192.5.6.30
a.gtld-servers.net.
                        21999
                                IN
                                        AAAA
                                                2001:503:a83e::2:30
b.gtld-servers.net.
                        21997
                                IN
                                        A
                                                192.33.14.30
b.gtld-servers.net.
                        21997
                                IN
                                        AAAA
                                                2001:503:231d::2:30
c.gtld-servers.net.
                        21987
                                IN
                                        A
                                                192.26.92.30
c.gtld-servers.net.
                        20929
                                IN
                                        AAAA
                                                2001:503:83eb::30
d.gtld-servers.net.
                        3340
                                IN
                                        A
                                                192.31.80.30
d.gtld-servers.net.
                        3340
                                IN
                                        AAAA
                                                2001:500:856e::30
e.gtld-servers.net.
                        19334
                                IN
                                        A
                                                192.12.94.30
e.gtld-servers.net.
                        19334
                                IN
                                        AAAA
                                                2001:502:1ca1::30
f.gtld-servers.net.
                        3340
                                IN
                                        A
                                                192.35.51.30
;; Received 509 B
;; Time 2019-04-05 09:39:33 PDT
;; From 172.16.95.16@53(UDP) in 3.8 ms
```

<!-- page 2345 -->
**To check the DNS filter log in the GUI:**

**1.** Go to *Log & Report > Security Events*. **2.** Click the *DNS Query* card name. There are logs for the DNS traffic that just passed through the FortiGate with the FortiGuard rating for the domain name.

**To check the DNS filter log in the CLI:**

```
# execute log filter category utm-dns
# execute log display
2 logs found.
2 logs returned.
1: date=2019-04-05 time=09:39:34 logid="1501054802" type="utm" subtype="dns" eventtype="dns-
response" level="notice" vd="vdom1" eventtime=1554482373 policyid=1 sessionid=50868
srcip=10.1.100.18 srcport=34308 srcintf="port10" srcintfrole="undefined" dstip=172.16.95.16
dstport=53 dstintf="port9" dstintfrole="undefined" proto=17 profile="demo" xid=17647
qname="www.example.com" qtype="A" qtypeval=1 qclass="IN" ipaddr="93.184.216.34" msg="Domain is
monitored" action="pass" cat=52 catdesc="Information Technology"
2: date=2019-04-05 time=09:39:34 logid="1500054000" type="utm" subtype="dns" eventtype="dns-query"
level="information" vd="vdom1" eventtime=1554482373 policyid=1 sessionid=50868 srcip=10.1.100.18
srcport=34308 srcintf="port10" srcintfrole="undefined" dstip=172.16.95.16 dstport=53
dstintf="port9" dstintfrole="undefined" proto=17 profile="demo" xid=17647 qname="www.example.com"
qtype="A" qtypeval=1 qclass="IN"
```

## Botnet C&C domain blocking

FortiGuard Service continually updates the botnet C&C domain list. The botnet C&C domain blocking feature can block the botnet website access at the DNS name resolving stage. This provides additional protection for your network.

A DNS filter profile can be applied in a policy to scan DNS traffic traversing the FortiGate (see Configuring a DNS filter profile on page 2337), or applied on the DNS server interface (see Applying DNS filter to FortiGate DNS server on page 2360).

<!-- page 2346 -->

**To configure botnet C&C domain blocking in the GUI:**

**1.** Go to *Security Profiles > DNS Filter* and click *Create New*, or edit an existing profile. **2.** Enable *Redirect botnet C&C requests to Block Portal*. **3.** Optionally, click the *botnet package* link. The *Botnet C&C Domain Definitions* pane opens, which displays the latest list.

**4.** Configure the other settings as needed. **5.** Click *OK*.

**To configure botnet C&C domain blocking in the CLI:**

```
config dnsfilter profile
   edit "demo"
      set comment ''
      config domain-filter
         unset domain-filter-table
      end
      config ftgd-dns
         set options error-allow
         config filters
            ...
         end
      end
      set log-all-domain enable
      set sdns-ftgd-err-log enable
      set sdns-domain-log enable
      set block-action block
      set block-botnet enable
      set safe-search enable
      set redirect-portal 208.91.112.55
      set youtube-restrict strict
   next
end
```

<!-- page 2347 -->
### Verifying the logs

Select a botnet domain from that list. From your internal network PC, use a command line tool, such as dig or nslookup, to send a DNS query to traverse the FortiGate. For example:

```
#dig canind.co
;; ->>HEADER<<- opcode: QUERY; status: NOERROR; id: 997
;; Flags: qr rd; QUERY: 1; ANSWER: 1; AUTHORITY: 0; ADDITIONAL: 0
;; QUESTION SECTION:
;; canind.co.
                                IN
                                        A
;; ANSWER SECTION:
canind.co.
                        60
                                IN
                                        A
                                                208.91.112.55
;; Received 43 B
;; Time 2019-04-05 09:55:21 PDT
;; From 172.16.95.16@53(UDP) in 0.3 ms
```

The botnet domain query was blocked and redirected to the portal IP (208.91.112.55) .

**To check the DNS filter log in the GUI:**

**1.** Go to *Log & Report > Security Events*. **2.** Click the *DNS Query* card name to view the DNS query blocked as a botnet domain.

**To check the DNS filter log in the CLI:**

```
(vdom1) # execute log filter category utm-dns
(vdom1) # execute log display
2 logs found.
2 logs returned.
1: date=2019-04-04 time=16:43:59 logid="1501054601" type="utm" subtype="dns" eventtype="dns-
response" level="warning" vd="vdom1" eventtime=1554421439 policyid=1 sessionid=14135
srcip=10.1.100.18 srcport=57447 srcintf="port10" srcintfrole="undefined" dstip=172.16.95.16
dstport=53 dstintf="port9" dstintfrole="undefined" proto=17 profile="demo" xid=24339
qname="canind.co" qtype="A" qtypeval=1 qclass="IN" msg="Domain was blocked by dns botnet C&C"
action="redirect" botnetdomain="canind.co"
2: date=2019-04-04 time=16:43:59 logid="1500054000" type="utm" subtype="dns" eventtype="dns-query"
level="information" vd="vdom1" eventtime=1554421439 policyid=1 sessionid=14135 srcip=10.1.100.18
srcport=57447 srcintf="port10" srcintfrole="undefined" dstip=172.16.95.16 dstport=53
dstintf="port9" dstintfrole="undefined" proto=17 profile="demo" xid=24339 qname="canind.co"
qtype="A" qtypeval=1 qclass="IN"
```

<!-- page 2348 -->
### Botnet C&C IPDB blocking

FortiOS also maintains a botnet C&C IP address database (IPDB). If a DNS query response IP address (resolved IP address) matches an entry inside the botnet IPDB, this DNS query is blocked by the DNS filter botnet C&C.

**To view the botnet IPDB list in the CLI:**

```
(global) # diagnose sys botnet list 9000 10
9000. proto=TCP ip=103.228.28.166, port=80, rule_id=7630075, name_id=3, hits=0
9001. proto=TCP ip=5.9.32.166, port=481, rule_id=4146631, name_id=7, hits=0
9002. proto=TCP ip=91.89.44.166, port=80, rule_id=48, name_id=96, hits=0
9003. proto=TCP ip=46.211.46.166, port=80, rule_id=48, name_id=96, hits=0
9004. proto=TCP ip=77.52.52.166, port=80, rule_id=48, name_id=96, hits=0
9005. proto=TCP ip=98.25.53.166, port=80, rule_id=48, name_id=96, hits=0
9006. proto=TCP ip=70.120.67.166, port=80, rule_id=48, name_id=96, hits=0
9007. proto=TCP ip=85.253.77.166, port=80, rule_id=48, name_id=96, hits=0
9008. proto=TCP ip=193.106.81.166, port=80, rule_id=48, name_id=96, hits=0
9009. proto=TCP ip=58.13.84.166, port=80, rule_id=48, name_id=96, hits=0
```

Select an IP address from the IPDB list and use a reverse lookup service to find its corresponding domain name. From your internal network PC, use a command line tool, such as dig or nslookup, to query this domain and verify that it is blocked by the DNS filter botnet C&C. For example:

```
# dig cpe-98-25-53-166.sc.res.rr.com
;; ->>HEADER<<- opcode: QUERY; status: NOERROR; id: 35135
;; Flags: qr rd; QUERY: 1; ANSWER: 1; AUTHORITY: 0; ADDITIONAL: 0
;; QUESTION SECTION:
;; cpe-98-25-53-166.sc.res.rr.com.
                                                IN
                                                       A
;; ANSWER SECTION:
cpe-98-25-53-166.sc.res.rr.com. 60
                                        IN
                                                A
                                                       208.91.112.55
;; Received 64 B
;; Time 2019-04-05 11:06:47 PDT
;; From 172.16.95.16@53(UDP) in 0.6 ms
```

Since the resolved IP address matches the botnet IPDB, the query was blocked and redirected to the portal IP (208.91.112.55) .

**To check the DNS filter log in the GUI:**

**1.** Go to *Log & Report > DNS Query* to view the DNS query blocked by botnet C&C IPDB.

<!-- page 2349 -->

**To check the DNS filter log in the CLI:**

```
(global) # execute log filter category utm-dns
(global) # execute log display
2 logs found.
2 logs returned.
1: date=2019-04-05 time=11:06:48 logid="1501054600" type="utm" subtype="dns" eventtype="dns-
response" level="warning" vd="vdom1" eventtime=1554487606 policyid=1 sessionid=55232
srcip=10.1.100.18 srcport=60510 srcintf="port10" srcintfrole="undefined" dstip=172.16.95.16
dstport=53 dstintf="port9" dstintfrole="undefined" proto=17 profile="demo" xid=16265 qname="cpe-
98-25-53-166.sc.res.rr.com" qtype="A" qtypeval=1 qclass="IN" ipaddr="93.184.216.34" msg="Domain
was blocked by dns botnet C&C" action="redirect" botnetip=98.25.53.166
2: date=2019-04-05 time=11:06:48 logid="1500054000" type="utm" subtype="dns" eventtype="dns-query"
level="information" vd="vdom1" eventtime=1554487606 policyid=1 sessionid=55232 srcip=10.1.100.18
srcport=60510 srcintf="port10" srcintfrole="undefined" dstip=172.16.95.16 dstport=53
dstintf="port9" dstintfrole="undefined" proto=17 profile="demo" xid=16265 qname="cpe-98-25-53-
166.sc.res.rr.com" qtype="A" qtypeval=1 qclass="IN"
```

**To check botnet activity:**

**1.** Go to *Dashboard > Status* and locate the *Botnet Activity* widget.

**2.** If you do not see the widget, click *Add Widget*, and add the *Botnet Activity* widget.

## DNS safe search

The DNS safe search option helps avoid explicit and inappropriate results in the Google, Bing, DuckDuckGo, Qwant, and YouTube search engines. The FortiGate responds with content filtered by the search engine.

For individual search engine safe search specifications, refer to the documentation for Google, Bing, DuckDuckGo, Qwant, and YouTube.

A DNS filter profile can be applied in a policy to scan DNS traffic traversing the FortiGate (see Configuring a DNS filter profile on page 2337), or applied on the DNS server interface (see Applying DNS filter to FortiGate DNS server on page 2360).

<!-- page 2350 -->

**To configure safe search in the GUI:**

**1.** Go to *Security Profiles > DNS Filter* and click *Create New*, or edit an existing profile. **2.** Enable *Enforce 'Safe search' on Google, Bing, YouTube* (this setting also applies safe search on DuckDuckGo and Qwant). **3.** For *Restrict YouTube Access*, click *Strict* or *Moderate*.

**4.** Configure the other settings as needed. **5.** Click *OK*.

**To configure safe search in the CLI:**

```
config dnsfilter profile
    edit "demo"
        config ftgd-dns
            set options error-allow
            config filters
                edit 2
                    set category 2
                next
               ...
            end
        end
        set log-all-domain enable
        set block-botnet enable
        set safe-search enable
        set youtube-restrict strict
    next
end
```

### Verifying the logs

From your internal network PC, use a command line tool, such as dig or nslookup, and perform a DNS query on www.bing.com. For example:

```
# dig www.bing.com
;; ->>HEADER<<- opcode: QUERY; status: NOERROR; id: 46568
;; Flags: qr rd ra; QUERY: 1; ANSWER: 2; AUTHORITY: 0; ADDITIONAL: 0
;; QUESTION SECTION:
;; www.bing.com.
                                IN
                                        A
;; ANSWER SECTION:
www.bing.com.
                        103
                                IN
                                        CNAME
                                                strict.bing.com
strict.bing.com.
                        103
                                IN
                                        A
                                                204.79.197.220
;; Received 67 B
;; Time 2019-04-05 14:34:52 PDT
;; From 172.16.95.16@53(UDP) in 196.0 ms
```

<!-- page 2351 -->
The DNS query for www.bing.com returns with a CNAME strict.bing.com, and an A record for the CNAME. The user's web browser then connects to this address with the same search engine UI, but any explicit content search is filtered out.

**To check the DNS filter log in the GUI:**

**1.** Go to *Log & Report > Security Events*. **2.** Click the *DNS Query* card name.

The DNS filter log in FortiOS shows a message of *DNS Safe Search enforced*.

**To check the DNS filter log in the CLI:**

```
# execute log filter category utm-dns
# execute log display
2 logs found.
2 logs returned.
1: date=2019-04-05 time=14:34:53 logid="1501054804" type="utm" subtype="dns" eventtype="dns-
response" level="notice" vd="vdom1" eventtime=1554500093 policyid=1 sessionid=65955
srcip=10.1.100.18 srcport=36575 srcintf="port10" srcintfrole="undefined" dstip=172.16.95.16
dstport=53 dstintf="port9" dstintfrole="undefined" proto=17 profile="demo" xid=59573
qname="www.bing.com" qtype="A" qtypeval=1 qclass="IN" ipaddr="204.79.197.220" msg="DNS Safe Search
enforced" action="pass" sscname="strict.bing.com" cat=41 catdesc="Search Engines and Portals"
2: date=2019-04-05 time=14:34:53 logid="1500054000" type="utm" subtype="dns" eventtype="dns-query"
level="information" vd="vdom1" eventtime=1554500092 policyid=1 sessionid=65955 srcip=10.1.100.18
srcport=36575 srcintf="port10" srcintfrole="undefined" dstip=172.16.95.16 dstport=53
dstintf="port9" dstintfrole="undefined" proto=17 profile="demo" xid=59573 qname="www.bing.com"
qtype="A" qtypeval=1 qclass="IN"
```

## Local domain filter

In addition to the FortiGuard category-based domain filter, you can define a local static domain filter to allow or block specific domains.

In a DNS filter profile, the local domain filter has a higher priority than FortiGuard category-based domain filter. DNS queries are scanned and matched first with the local domain filter.

- If the local domain filter list has no match, then the FortiGuard category-based domain filter is used. If a DNS query domain name rating belongs to the block category, the query is blocked and redirected. If the FortiGuard category-based filter has no match, then the original resolved IP address is returned to the client DNS resolver.

<!-- page 2352 -->

- If the local domain filter action is set to block and an entry matches, then that DNS query is blocked and redirected.

- If the local domain filter action is set to allow and an entry matches, it will skip the FortiGuard category-based domain filter and directly return to the client DNS resolver.

- If the local domain filter action is set to monitor and an entry matches, it will skip the FortiGuard category-based domain filter, directly return to the client DNS resolver, and log the resolution.

A DNS filter profile can be applied in a policy to scan DNS traffic traversing the FortiGate (see Configuring a DNS filter profile on page 2337), or applied on the DNS server interface (see Applying DNS filter to FortiGate DNS server on page 2360).

In this example, a DNS filter profile is configured and applied to a firewall policy running proxy-based inspection mode.

**To configure the local domain filter in the GUI:**

**1.** Go to *Security Profiles > DNS Filter* and click *Create New*, or edit an existing profile. **2.** Set *Name* to *demo*. **3.** In the *Static Domain Filter* section, enable *Domain Filter*. **4.** Click *Create New*. The *Create Domain Filter* pane opens. **5.** Enter a domain, and select a *Type* and *Action*. This example has three filters:

| **Domain** | **Type** | **Action** |
|---|---|---|
| www.fortinet.com | Simple | Allow |
| *.example.com | Wildcard | Redirect to Block Portal |
| google | Reg. Expression | Monitor |

**6.** Click *OK*. The entry appears in the table.

**7.** In the *FortiGuard Category Based Filter* table, set *General Interest - Business > Search Engines and Portals* to *Redirect to Block Portal*. **8.** Configure the remaining settings as required. **9.** Click *OK*.

**To apply the DNS filter to a policy-mode policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*, or edit an existing policy. **2.** Configure the *Incoming Interface*, *Outgoing Interface*, *Source*, *Destination*, and *Service* as required.

<!-- page 2353 -->

**3.** Set *Inspection Mode* to *Proxy-based*. **4.** Enable *DNS Filter* and select the *demo* filter. **5.** Set *SSL Inspection* to *certificate-inspection*. **6.** Configure the remaining settings as required. **7.** Click *OK*.

**To configure the local domain filter in the CLI:**

```
config dnsfilter domain-filter
    edit 1
        set name "demo"
        set comment ''
        config entries
            edit 1
                set domain "www.fortinet.com"
                set type simple
                set action allow
                set status enable
            next
            edit 2
                set domain "*.example.com"
                set type wildcard
                set action block
                set status enable
            next
            edit 3
                set domain "google"
                set type regex
                set action monitor
                set status enable
            next
        end
        config domain-filter
            set domain-filter-table 1
        end
        config ftgd-dns
            config filters
                edit 23
                    set category 41
                    set action block
                next
            end
        end
    next
end
```

<!-- page 2354 -->
Wildcard entries are converted to regular expressions by FortiOS. As a result, wildcards will match any suffix, as long as there is a word boundary following the search term. For example:

```
config entries
    edit 1
        set domain "*.host"
        set type wildcard
    next
end
```

will match `wp36.host` and `wp36.host.pressdns.com`, but not `wp36.host123.pressdnds.com`. To avoid this, use an explicit regular expression search string:

```
config entries
    edit 1
        set domain "^.*\\.host$"
        set type regexp
    next
end
```

**To apply the DNS filter to a proxy-mode policy in the CLI:**

```
config firewall policy
    edit 1
        set name "port3-port1"
        set srcintf "port3"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "certificate-inspection"
        set dnsfilter-profile "demo"
        set logtraffic all
        set nat enable
    next
end
```

### Testing and Verification

On a client computer, perform DNS lookup on the three domains:

<!-- page 2355 -->

| **Domain** | **DNS query result** | **Log** |
|---|---|---|
| www.fortinet.com | Allowed. Resolved to correct IP. | None |
| www.example.com | Blocked. Redirected to IP of block page. | Deny log |
| www.google.com | Allowed. Resolved to correct IP. | Allow log |

**To check the DNS filter log in the GUI:**

**1.** Go to *Log & Report > Security Events*. **2.** Click the *DNS Query* card name to show the logs.

**To check the DNS filter log in the CLI:**

```
# execute log display
71 logs found.
10 logs returned.
1: date=2022-08-17 time=18:16:50 eventtime=1660785410733825945 tz="-0700" logid="1501054401"
type="utm" subtype="dns" eventtype="dns-response" level="information" vd="root" policyid=3
poluuid="6b80057c-1e76-51ed-c629-5fe117f24362" policytype="policy" sessionid=820031
srcip=192.168.0.10 srcport=52674 srccountry="Reserved" srcintf="port3" srcintfrole="lan"
dstip=8.8.8.8 dstport=53 dstcountry="United States" dstintf="port1" dstintfrole="wan" proto=17
profile="demo" xid=4352 qname="www.google.com" qtype="AAAA" qtypeval=28 qclass="IN"
ipaddr="2607:f8b0:400a:803::2004" msg="Domain was allowed because it is in the domain-filter list"
action="pass" domainfilteridx=1 domainfilterlist="demo"
2: date=2022-08-17 time=18:16:50 eventtime=1660785410718697625 tz="-0700" logid="1501054401"
type="utm" subtype="dns" eventtype="dns-response" level="information" vd="root" policyid=3
poluuid="6b80057c-1e76-51ed-c629-5fe117f24362" policytype="policy" sessionid=820030
srcip=192.168.0.10 srcport=52673 srccountry="Reserved" srcintf="port3" srcintfrole="lan"
dstip=8.8.8.8 dstport=53 dstcountry="United States" dstintf="port1" dstintfrole="wan" proto=17
profile="demo" xid=4096 qname="www.google.com" qtype="A" qtypeval=1 qclass="IN"
ipaddr="172.217.14.228" msg="Domain was allowed because it is in the domain-filter list"
action="pass" domainfilteridx=1 domainfilterlist="demo"
3: date=2022-08-17 time=18:16:40 eventtime=1660785401007448812 tz="-0700" logid="1501054400"
type="utm" subtype="dns" eventtype="dns-response" level="warning" vd="root" policyid=3
poluuid="6b80057c-1e76-51ed-c629-5fe117f24362" policytype="policy" sessionid=820019
srcip=192.168.0.10 srcport=59950 srccountry="Reserved" srcintf="port3" srcintfrole="lan"
dstip=8.8.8.8 dstport=53 dstcountry="United States" dstintf="port1" dstintfrole="wan" proto=17
profile="demo" xid=3840 qname="www.example.com" qtype="AAAA" qtypeval=28 qclass="IN"
ipaddr="2620:101:9000:53::55" msg="Domain was blocked because it is in the domain-filter list"
action="redirect" domainfilteridx=1 domainfilterlist="demo"
4: date=2022-08-17 time=18:16:40 eventtime=1660785401006872790 tz="-0700" logid="1501054400"
type="utm" subtype="dns" eventtype="dns-response" level="warning" vd="root" policyid=3
poluuid="6b80057c-1e76-51ed-c629-5fe117f24362" policytype="policy" sessionid=820018
srcip=192.168.0.10 srcport=59949 srccountry="Reserved" srcintf="port3" srcintfrole="lan"
dstip=8.8.8.8 dstport=53 dstcountry="United States" dstintf="port1" dstintfrole="wan" proto=17
profile="demo" xid=3584 qname="www.example.com" qtype="A" qtypeval=1 qclass="IN"
ipaddr="208.91.112.55" msg="Domain was blocked because it is in the domain-filter list"
action="redirect" domainfilteridx=1 domainfilterlist="demo"
```

<!-- page 2356 -->
## DNS translation

DNS translation is a technique that allows the translation of a DNS-resolved IP address to another specified IP address on a per-policy basis.

One of its use cases is as an alternative to hairpin NAT. By utilizing DNS translation, internal clients can access internal servers using external DNS names. This is achieved by translating DNS responses to internal IP addresses, which can streamline configurations and mitigate some of the complexities associated with Hairpin NAT. However, hairpin NAT can offer faster performance in certain scenarios by eliminating the need for DNS queries, thereby providing direct routing and potentially reducing overhead. The performance difference may not always be significant and largely depends on the specific network setup. For more information, see Hairpin NAT on page 1931.

How DNS translation works:

**1.** DNS Query Interception: When an internal client queries the DNS for the external IP address of an internal server the DNS server intercepts this request. **2.** DNS Response Modification: Instead of returning the external IP address, the DNS server responds with the internal IP address of the server. **3.** Direct Communication: The internal client then communicates directly with the internal server using its internal IP address, bypassing the need for NAT hairpinning.

DNS translation supports Service (SRV) records over the DNS filter profile for IPv4 and IPv6 and for flow and proxy inspection modes. The translation detects and logs DNS QTYP=SRV. You can view the records in the GUI by going to *Log & Report > Security Events* and filtering by *Query Type = SRV*.

A DNS filter profile can be applied in a policy to scan DNS traffic traversing the FortiGate (see Configuring a DNS filter profile on page 2337), or applied on the DNS server interface (see Applying DNS filter to FortiGate DNS server on page 2360).

### Example

This configuration allows both internal and remote employees to use the same domain name to access the server, such as www.pochiya.com. DNS translation ensures consistency, avoiding confusion and complications in network configurations. This setup is particularly useful for companies that save bookmarks to internal web servers using public domain names in users’ profiles, ensuring access whether connected to the internal LAN or the internet.

In this scenario, the user can access saved bookmarks containing public domain names from both their office computer on the internal network and their personal computer over the internet.

<!-- page 2357 -->

Before continuing, make sure that the port1 and wan interfaces have been configured with valid IP addresses and some publicly accessible domain names are saved as bookmarks in the user profile.

It is assumed that you have administrative access, the FortiGate is incorporated into your network, and the external IP address is the same as the FortiGate wan interface.

The configuration has three steps:

**1.** Create and attach DNS translation object: Map the external IP address to the internal IP address and attach the DNS translation object to a DNS filter profile, allowing internal clients to receive the internal IP address when querying the external DNS name. **2.** Apply the DNS filter profile to a policy: DNS traffic is filtered through the DNS translation profile, allowing internal users to access the internal server using the external DNS name. **3.** Verify the result: Confirm that the employee can access the internal web server using the external DNS name.

**To create and attach a DNS translation object in the GUI:**

**1.** Go to *Security Profiles > DNS Filter* and click *Create New*. **2.** Set the *Name* of the filter, such as *Reflective DNS*. **3.** Under *Static Domain Filter*, enable *DNS Translation*. **4.** In the *DNS Translation* table, click *Create New* and configure the new translation:

| *Original Destination* | 13.13.13.13 |
|---|---|
| *Translated Destination* | 172.16.200.55 |
| *Network Mask* | 255.255.255.255 |
| *Status* | Enable |

**5.** Click *OK*. **6.** Enable *Log all DNS queries and responses*. **7.** Click *OK*.

**To configure a firewall policy for DNS translation in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **2.** Configure the following:

| **Field** | **Value** |
|---|---|
| *Name* | lan-wan |
| *Schedule* | always |
| *Action* | ACCEPT |
| *Type* | Standard |
| *Incoming interface* | port1 |
| *Outgoing interface* | wan |
| **Field** | **Value** |
| *Source* | all |
| *Destination* | all |
| *Service* | ALL |
| *NAT* | Enabled |
| *IP pool configuration* | Use Outgoing Interface Address |
| *DNS Filter* | Enable and select *Reflective DNS* |
| *Log allowed traffic* | All sessions |

<!-- page 2358 -->

**3.** Click *OK*.

**To configure DNS translation in the CLI:**

**1.** Create and attach a DNS translation object :

```
config dnsfilter profile
    edit "Reflective DNS"
        set log-all-domain enable
        config dns-translation
            edit 1
                set src 13.13.13.13
                set dst 172.16.200.55
                set netmask 255.255.255.255
            next
        end
    next
end
```

**2.** Configure a firewall policy for DNS translation:

```
config firewall policy
    edit 1
        set name "lan-wan"
        set srcintf "port1"
        set dstintf "wan"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set dnsfilter-profile "Reflective DNS"
        set logtraffic all
        set nat enable
   next
end
```

<!-- page 2359 -->
**To verify the results:**

**1.** Access the internal machine and use the saved bookmarks that contain the public domain name of the internal web server to access it. This should be successful, and the web server should load correctly. On the FortiGate, this can be verified using the logs and session list **2.** On the FortiGate, go to *Log & Report > Security Events*, expand the *DNS Query* widget, and double click the desired log entry to view its details, or use the CLI to view the logs:

```
#execute log filter category 15
#execute log display
1: date =2024-12-13 time=07:39:37 eventtime=1734032377518565638 tz="+1200" logid="1501054802"
type="utm" subtype="dns" eventtype="dns-response" level="notice" vd="root" policyid=1
poluuid="62063350-b324-51ef-75c1-7c13a319762c" policytype="policy" sessionid=5147
srcip=172.16.200.13 srcport=60866 srccountry="Reserved" srcintf="port1"
srcintfrole="undefined" dstip=13.13.13.2 dstport=53 dstcountry="United States" dstintf="wan"
dstintfrole="undefined" proto=17 profile="Reflective DNS" xid=64 qname="www.pochiya.com"
qtype="A" qtypeval=1 qclass="IN" ipaddr="172.16.200.55" msg="Domain is monitored"
action="pass" cat==49 catdesc="Business" translationid=1
2: date=2024-12-13 time=07:39:37 eventtime=1734032377517238918 tz="+1200" logid="1500054000"
type="utm" subtype="dns" eventtype="dns-query" level="information" vd="root" policyid=1
poluuid="62063350-b324-51ef-75c1-7c13a319762c" policytype="policy" sessionid=5147
srcip=172.16.200.13 srcport=60866 srccountry="Reserved" srcintf="port1"
srcintfrole="undefined" dstip=13.13.13.2 dstport=53 dstcountry="United States" dstintf="wan"
dstintfrole="undefined" proto=17 profile="Reflective DNS" xid=64 qname="www.pochiya.com"
qtype="A" qtypeval=1 qclass="IN"
```

If the logs are missing, go to *Log & Report > Forward Traffic* and increase the time frame to ensure that all pertinent log entries are available.

### DNS translation network mask

The following is an example of DNS translation that uses a network mask other than /32 (255.255.255.255):

**To configure DNS translation in the CLI:**

```
config dns-translation
        edit 1
           set src 93.184.216.34
           set dst 1.2.3.4
           set netmask 255.255.224.0
        next
    end
```

<!-- page 2360 -->
**To check DNS translation using a command line tool after DNS translation:**

```
# dig www.example.com
;; ->>HEADER<<- opcode: QUERY; status: NOERROR; id: 6736
;; Flags: qr rd ra; QUERY: 1; ANSWER: 1; AUTHORITY: 2; ADDITIONAL: 0
;; QUESTION SECTION:
;; www.example.com.
                                IN
                                        A
;; ANSWER SECTION:
www.example.com.
                        29322
                                IN
                                        A
                                                1.2.24.34
;; AUTHORITY SECTION:
example.com.
                        13954
                                IN
                                        NS
                                                a.iana-servers.net.
example.com.
                        13954
                                IN
                                        NS
                                                b.iana-servers.net.
;; Received 97 B
;; Time 2019-04-08 12:04:30 PDT
;; From 172.16.95.16@53(UDP) in 2.0 ms
```

The binary arithmetic to convert 93.184.216.34 to 1.2.3.4 with the subnet mask is as follows:

**1.** AND src(Original IP) with negative netmask (93.184.216.34 & ~255.255.224.0):

```
01011101.10111000.11011000.00100010 93.184.216.34
00000000.00000000.00011111.11111111 ~255.255.224.0
-------------------------------------------------------- &
00000000.00000000.00011000.00100010 0.0.24.34
```

**2.** AND dst(Translated IP) with netmask:

```
00000001.00000010.00000011.00000100 1.2.3.4
11111111.11111111.11100000.00000000 255.255.224.0
-------------------------------------------------------- &
00000001.00000010.00000000.00000000 1.2.0.0
```

**3.** Final step 2 bitwise-OR 3:

```
00000000.00000000.00011000.00100010 0.0.24.34
00000001.00000010.00000000.00000000 1.2.0.0
-------------------------------------------------------- |
00000001.00000010.00011000.00100010 1.2.24.34
```

## Applying DNS filter to FortiGate DNS server

You can configure a FortiGate as a DNS server in your network. When you enable DNS service on a specific interface, the FortiGate will listen for DNS service on that interface.

Depending on the configuration, DNS service works in three modes: *Recursive*, *Non-Recursive*, or *Forward to* *System DNS* (server). For details on how to configure the FortiGate as a DNS server and configure the DNS database, see FortiGate DNS server on page 327.

<!-- page 2361 -->

You can apply a DNS filter profile to *Recursive* and *Forward to System DNS* mode. This is the same as the FortiGate working as a transparent DNS proxy for DNS relay traffic.

**To configure DNS service in the GUI:**

**1.** Go to *Network > DNS Servers* (if this option is not available, go to *System > Feature Visibility* and enable *DNS Database*). **2.** In the *DNS Service on Interface* section, click *Create New* and select an *Interface* from the dropdown. **3.** For *Mode*, select *Forward to System DNS*. **4.** Enable *DNS Filter* and select a profile from the dropdown.

**5.** Click *OK*.

**To configure DNS service in the CLI:**

```
config system dns-server
    edit "port10"
        set mode forward-only
        set dnsfilter-profile "demo"
    next
end
```

**To check DNS service with a DNS filter profile using a command line tool:**

In this example, port10 is enabled as a DNS service with the DNS filter profile demo. The IP address of port10 is 10.1.100.5 , and the DNS filter profile is configured to block category 52 (information technology). From your internal network PC, use a command line tool, such as dig or nslookup, to perform a DNS query. For example:

```
# dig @10.1.100.5 www.fortinet.com
;; ->>HEADER<<- opcode: QUERY; status: NOERROR; id: 52809
;; Flags: qr rd; QUERY: 1; ANSWER: 1; AUTHORITY: 0; ADDITIONAL: 0
;; QUESTION SECTION:
;; www.fortinet.com.
                                IN
                                        A
;; ANSWER SECTION:
www.fortinet.com.
                        60
                                IN
                                        A
                                                208.91.112.55
;; Received 50 B
;; Time 2019-04-08 14:36:34 PDT
;; From 10.1.100.5@53(UDP) in 13.6 ms
```

The relay DNS traffic was filtered based on the DNS filter profile configuration. It was blocked and redirected to the portal IP (208.91.112.55).

<!-- page 2362 -->

## DNS inspection with DoT and DoH

DNS over TLS (DoT) and DNS over HTTPS (DoH) are supported in DNS inspection. Prior to 7.6.0, DoT and DoH inspection can only be processed in proxy mode. Starting in 7.6.0, both proxy and flow inspection modes are able to handle DoT and DoH.

In the following examples, the FortiGate inspects DNS queries made over DoT and DoH to a Cloudflare DNS server. The DNS filter profile blocks the education category.

**To configure DNS inspection of DoT and DoH queries in the GUI:**

**1.** Configure the SSL-SSH profile: **a.** Go to *Security Profiles > SSL/SSH Inspection* and click *Create New*. **b.** Set *Inspection method* to *Full SSL Inspection*. DoT and DoH can only be inspected using doing deep inspection. **c.** In the *Protocol Port Mapping* section, enable *DNS over TLS*.

**d.** Configure the other settings as needed. **e.** Click *OK*. **2.** Configure the DNS filter profile:

<!-- page 2363 -->

**a.** Go to *Security Profiles > DNS Filter* and click *Create New*. **b.** Enable *Redirect botnet C&C requests to Block Portal*. **c.** Enable *FortiGuard Category Based Filter* and set the *Action* for the *Education* category to *Redirect to* *Block Portal*. **d.** Configure the other settings as needed. **e.** Click *OK*. **3.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Enable *DNS Filter* and select the profile you created. **c.** For *SSL Inspection*, select the profile you created. **d.** Configure the other settings as needed. **e.** Click *OK*.

**To configure DNS inspection of DoT and DoH queries in the CLI:**

**1.** Configure the SSL-SSH profile:

```
config firewall ssl-ssh-profile
    edit "ssl"
        config dot
            set status deep-inspection
            set client-certificate bypass
            set unsupported-ssl-cipher allow
            set unsupported-ssl-negotiation allow
            set expired-server-cert block
            set revoked-server-cert block
            set untrusted-server-cert allow
            set cert-validation-timeout allow
            set cert-validation-failure block
        end
    next
end
```

**2.** Configure the DNS filter profile:

```
config dnsfilter profile
    edit "dnsfilter"
        config ftgd-dns
            config filters
                edit 1
                    set category 30
                    set action block
                next
            end
        end
        set block-botnet enable
    next
end
```

**3.** Configure the firewall policy:

<!-- page 2364 -->

```
config firewall policy
    edit 1
        set srcintf "port1"
        set dstintf "port3"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set profile-protocol-options "protocol"
        set ssl-ssh-profile "ssl"
        set webfilter-profile "webfilter"
        set dnsfilter-profile "dnsfilter"
        set nat enable
    next
end
```

### Testing the connection

**To query DNS over TLS:**

**1.** Send a DNS query over TLS to the Cloudflare server 1.1.1.1 (this example uses kdig on an Ubuntu client). The www.ubc.ca domain belongs to the education category:

```
~$ kdig -d @1.1.1.1 +tls-ca +tls-host=cloudflare-dns.com www.ubc.ca
;; DEBUG: Querying for owner(www.ubc.ca.), class(1), type(1), server(1.1.1.1), port(853),
protocol(TCP)
;; DEBUG: TLS, imported 128 system certificates
;; DEBUG: TLS, received certificate hierarchy:
;; DEBUG:
           #1, C=US,ST=California,L=San Francisco,O=Cloudflare\, Inc.,CN=cloudflare-dns.com
;; DEBUG:
               SHA-256 PIN: elpYCnCs9ZtkQBI4+cb2QtZcyOl5UI9jMkSvbTsTad0=
;; DEBUG:
           #2, C=US,ST=California,L=Sunnyvale,O=Fortinet,OU=Certificate
Authority,CN=FG3H1E5818903681,EMAIL=support@fortinet.com
;; DEBUG:
               SHA-256 PIN: s48VtdODlNZfAG2g/92hMLhitU51qsP9pkHAUtTJ+f4=
;; DEBUG: TLS, skipping certificate PIN check
;; DEBUG: TLS, The certificate is trusted.
;; TLS session (TLS1.3)-(ECDHE-SECP256R1)-(ECDSA-SECP256R1-SHA256)-(AES-256-GCM)
;; ->>HEADER<<- opcode: QUERY; status: NOERROR; id: 56850
;; Flags: qr rd; QUERY: 1; ANSWER: 1; AUTHORITY: 0; ADDITIONAL: 0
;; QUESTION SECTION:
;; www.ubc.ca.
                                IN
                                        A
;; ANSWER SECTION:
www.ubc.ca.
                        60
                                IN
                                        A
                                                208.91.112.55
;; Received 44 B
;; Time 2021-03-12 06:53:37 UTC
;; From 1.1.1.1@853(TCP) in 6.0 ms
```

<!-- page 2365 -->
In this query, the FortiGate inspects the DNS query to the Cloudflare DNS server. It replaces the result with the IP of the FortiGuard block page, which successfully blocks the query.

**To query DNS over HTTPS:**

**1.** In your browser, enable DNS over HTTPS. **2.** Go to www.ubc.ca. The website is redirected to the block page.

## DNS over QUIC and DNS over HTTP3 for transparent and local-in DNS modes

DNS over QUIC (DoQ) and DNS over HTTP3 (DoH3) are supported in proxy mode inspection for transparent and local-in explicit modes. With DoQ and DoH3, connections can be established faster than with DNS over TLS (DoT) or DNS over HTTPS (DoH). The FortiGate can also handle the QUIC/TLS handshake and perform deep inspection for HTTP3 and QUIC traffic. This allows for faster and more secure DNS resolution, with improved privacy and reduced latency.

In transparent mode, the FortiGate is acting as a proxy, forwarding DNS queries, and not as a DNS server. In local-in DNS mode, the FortiGate acts as the DNS server and a DNS filter profile is applied in the system DNS server.

The firewall policy must be in proxy mode.

DoQ transparent and local-in query can be achieved using tools or applications in Linux, such as the q tiny command line DNS client from Natesales.

DoH3 transparent and local-in query can be achieved in Linux using q or Curl. In Windows, change the client network DNS server to the FortiGate and treat the FortiGate as an HTTP3 DNS server listening for DoH3 connections.

**To enable QUIC in SSL/SSH inspection profiles in the GUI:**

**1.** Go to *Security Profiles > SSL/SSH Inspection* and click *Create New*. **2.** Under *Protocol Port Mapping*, set *HTTP/3* and *DNS over QUIC* to *Inspect*.

<!-- page 2366 -->

**3.** Configure the remaining settings as required. **4.** Click *OK*.

**To configure DoQ in transparent mode in the CLI:**

**1.** Enable QUIC in the ssl-ssh-profile:

```
config firewall ssl-ssh-profile
    edit "protocols"
        config dot
            set status deep-inspection
            set quic inspect
        end
    next
end
```

**2.** Configure a DNS filter profile:

```
config dnsfilter profile
    edit "dnsfilter_fgd"
        config ftgd-dns
            config filters
                edit 1
                    set category 30
                    set action block
                next
            end
        end
    next
end
```

**3.** Apply the profiles to a proxy firewall policy:

```
config firewall policy
    edit 1
        set name "dnsfilter"
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set profile-protocol-options "protocol"
        set ssl-ssh-profile "protocols"
        set dnsfilter-profile "dnsfilter_fgd"
        set logtraffic all
        set nat enable
    next
end
```

<!-- page 2367 -->
**4.** Test the configuration: On the client, use q to query a FortiGuard category30 domain with the Adguard DNS server over QUIC. The default redirect block IP address should be returned:

```
pc03:~# q www.sfu.ca @quic://dns.adguard.com --tls-no-verify
2023/08/18 18:53:44 failed to sufficiently increase receive buffer size (was: 208 kiB, wanted:
2048 kiB, got: 416 kiB). See https://github.com/quic-go/quic-go/wiki/UDP-Receive-Buffer-Size
for details.
www.sfu.ca. 1m0s A 208.91.112.55
www.sfu.ca. 1m0s AAAA 2620:101:9000:53::55
```

**To enable DNS over HTTP3 or DNS over QUIC on the DNS server in the GUI:**

**1.** Go to *Network > DNS Servers*. If this option is not available, go to *System > Feature Visibility* and enable *DNS Database*. **2.** In the *DNS Service on Interface* section, edit an existing interface, or create a new one. **3.** Set the *Mode* option as desired. **4.** Enable *DNS Filter* and select a profile. **5.** Enable *DNS over HTTP3* or *DNS over QUIC*.

**6.** Click *OK*.

**To configure DoQ in local-in mode in the CLI:**

**1.** In the FortiGate DNS server configuration, enable DoQ for a port with the previously configured DNS filter profile applied:

<!-- page 2368 -->

```
config system dns-server
    edit "port2"
        set dnsfilter-profile "dnsfilter_fgd"
        set doq enable
    next
end
```

**2.** Test the configuration: On the client, use q to query a FortiGuard category30 domain with the FortiGate interface over QUIC. The default redirect block IP address should be returned:

```
pc03:~# q www.mcgill.ca @quic://10.1.100.150 --tls-no-verify
2023/08/18 20:05:53 failed to sufficiently increase receive buffer size (was: 208 kiB, wanted:
2048 kiB, got: 416 kiB). See https://github.com/quic-go/quic-go/wiki/UDP-Receive-Buffer-Size
for details.
www.mcgill.ca. 1m0s A 208.91.112.55
www.mcgill.ca. 1m0s AAAA 2620:101:9000:53::55
```

**To configure DoH3 in transparent mode in the CLI:**

**1.** Enable QUIC in the ssl-ssh-profile:

```
config firewall ssl-ssh-profile
    edit "protocols"
        config https
            set ports 443 8443
            set status deep-inspection
            set quic inspect
        end
    next
end
```

**2.** Configure a DNS filter profile:

```
config dnsfilter profile
    edit "dnsfilter_fgd"
        config ftgd-dns
            config filters
                edit 1
                    set category 30
                    set action block
                next
            end
        end
    next
end
```

**3.** Apply the profiles to a proxy firewall policy:

```
config firewall policy
    edit 1
        set name "dnsfilter"
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set profile-protocol-options "protocol"
        set ssl-ssh-profile "protocols"
        set dnsfilter-profile "dnsfilter_fgd"
        set logtraffic all
        set nat enable
    next
end
```

<!-- page 2369 -->
**4.** Test the configuration: On the client with HTTP3 support, use q or Curl to query a FortiGuard category30 domain with the Adguard DNS server or Cloudflare DNS server over QUIC. The default redirect block IP address should be returned:

```
pc03:~# q www.mcgill.ca --http3 @https://dns.adguard.com --tls-no-verify
2023/08/18 21:04:02 failed to sufficiently increase receive buffer size (was: 208 kiB, wanted:
2048 kiB, got: 416 kiB). See https://github.com/quic-go/quic-go/wiki/UDP-Receive-Buffer-Size
for details.
www.mcgill.ca. 1m0s A 208.91.112.55
www.mcgill.ca. 1m0s AAAA 2620:101:9000:53::55
pc03:~# curl -H 'accept: application/dns-message' -v -k --http3 'https://1.1.1.1/dns-
query?dns=q80BAAABAAAAAAAAA3d3dwN1YmMCY2EAAAEAAQ' | hexdump
*
    Trying 1.1.1.1:443...
* Connect socket 5 over QUIC to 1.1.1.1:443
* Sent QUIC client Initial, ALPN: h3,h3-29,h3-28,h3-27
  % Total
             % Received % Xferd
                                 Average Speed
                                                Time
                                                        Time
                                                                 Time
                                                                       Current
                                 Dload
                                        Upload
                                                Total
                                                        Spent
                                                                 Left
                                                                       Speed
  0
        0
             0
                   0
                        0
                              0
                                     0
                                            0 --:--:-- --:--:-- --:--:--
                                                                            0* Connected to
1.1.1.1 (1.1.1.1) port 443 (#0)
* h3 [:method: GET]
* h3 [:path: /dns-query?dns=q80BAAABAAAAAAAAA3d3dwN1YmMCY2EAAAEAAQ]
* h3 [:scheme: https]
* h3 [:authority: 1.1.1.1]
* h3 [user-agent: curl/7.80.0-DEV]
* h3 [accept: application/dns-message]
* Using HTTP/3 Stream ID: 0 (easy handle 0x558fdd1c2220)
> GET /dns-query?dns=q80BAAABAAAAAAAAA3d3dwN1YmMCY2EAAAEAAQ HTTP/3
> Host: 1.1.1.1
> user-agent: curl/7.80.0-DEV
> accept: application/dns-message
>
< HTTP/3 200
< content-type: application/dns-message
< content-length: 44
<
{ [44 bytes data]
100
       44
           100
                  44
                        0
                              0
                                  1305
                                            0 --:--:-- --:--:-- --:--:--
                                                                         1375
* Connection #0 to host 1.1.1.1 left intact
0000000 cdab 0081 0100 0100 0000 0000 7703 7777
0000010 7503 6362 6302 0061 0100 0100 0cc0 0100
0000020 0100 0000 3c00 0400 5bd0 3770
000002c
```

<!-- page 2370 -->
**To configure DoH3 in local-in mode in the CLI:**

**1.** In the FortiGate DNS server configuration, enable DoH3 for a port with the previously configured DNS filter profile applied:

```
config system dns-server
    edit "port2"
        set dnsfilter-profile "dnsfilter_fgd"
        set doh3 enable
    next
end
```

**2.** Test the configuration: On the client with HTTP3 support, use q or Curl to query a FortiGuard category30 domain with the FortiGate interface over HTTP3. The default redirect block IP address should be returned:

```
pc03:~# q www.mcgill.ca --http3 @https://10.1.100.150 --tls-no-verify
2023/08/18 20:37:55 failed to sufficiently increase receive buffer size (was: 208 kiB, wanted:
2048 kiB, got: 416 kiB). See https://github.com/quic-go/quic-go/wiki/UDP-Receive-Buffer-Size
for details.
www.mcgill.ca. 1m0s A 208.91.112.55
www.mcgill.ca. 1m0s AAAA 2620:101:9000:53::55
pc03:~# curl -H 'accept: application/dns-message' -v -k --http3 'https://10.1.100.150/dns-
query?dns=q80BAAABAAAAAAAAA3d3dwN1YmMCY2EAAAEAAQ' | hexdump
*
    Trying 10.1.100.150:443...
* Connect socket 5 over QUIC to 10.1.100.150:443
* Sent QUIC client Initial, ALPN: h3,h3-29,h3-28,h3-27
  % Total
             % Received % Xferd
                                 Average Speed
                                                Time
                                                        Time
                                                                 Time
                                                                       Current
                                 Dload
                                        Upload
                                                Total
                                                        Spent
                                                                 Left
                                                                       Speed
  0
        0
             0
                   0
                        0
                              0
                                     0
                                            0 --:--:-- --:--:-- --:--:--
                                                                            0* Connected to
10.1.100.150 (10.1.100.150) port 443 (#0)
* h3 [:method: GET]
* h3 [:path: /dns-query?dns=q80BAAABAAAAAAAAA3d3dwN1YmMCY2EAAAEAAQ]
* h3 [:scheme: https]
* h3 [:authority: 10.1.100.150]
* h3 [user-agent: curl/7.80.0-DEV]
* h3 [accept: application/dns-message]
* Using HTTP/3 Stream ID: 0 (easy handle 0x55ced8274250)
> GET /dns-query?dns=q80BAAABAAAAAAAAA3d3dwN1YmMCY2EAAAEAAQ HTTP/3
> Host: 10.1.100.150
> user-agent: curl/7.80.0-DEV
> accept: application/dns-message
>
< HTTP/3 200
< content-type: application/dns-message
< content-length: 44
<
{ [44 bytes data]
100
       44
           100
                  44
                        0
                              0
                                  1893
                                            0 --:--:-- --:--:-- --:--:--
                                                                         2000
* Connection #0 to host 10.1.100.150 left intact
0000000 cdab 0081 0100 0100 0000 0000 7703 7777
0000010 7503 6362 6302 0061 0100 0100 0cc0 0100
0000020 0100 0000 3c00 0400 5bd0 3770
000002c
```

<!-- page 2371 -->
## Troubleshooting for DNS filter

If you have trouble with the DNS filter profile in your policy, start with the following troubleshooting steps:

- Check the connection between the FortiGate and FortiGuard DNS rating server (SDNS server).

- Check that the FortiGate has a valid FortiGuard web filter license.

- Check the FortiGate DNS filter configuration.

### Checking the connection between the FortiGate and FortiGuard SDNS server

You need to ensure the FortiGate can connect to the FortiGuard SDNS server. By default, the FortiGate uses DNS over TLS (DoT, TCP port 853) to connect to the SDNS server. See DNS over TLS and HTTPS on page 354 for more information.

**To check the connection between the FortiGate and SDNS server:**

**1.** Verify the FortiGuard SDNS server information:

```
# diagnose test application dnsproxy 3
...
SDNS servers:
173.243.140.53:853 vrf=0 tz=-480 encrypt=dot req=0 to=0 res=0 rt=34 ready=1 timer=0 probe=0
failure=0 last_failed=0
```

The SDNS server IP address might be different depending on location (in this example, it is 173.243.140.53:853). **2.** In the management VDOM, check the communication between the FortiGate and the SDNS server:

```
# execute ping 173.243.140.53
```

**3.** If FortiGuard is not reachable using anycast, configure the default FortiGuard SDNS (unicast) server (208.91.112.220):

<!-- page 2372 -->

```
config system fortiguard
    set fortiguard-anycast disable
    set sdns-server-ip "208.91.112.220"
end
```

**4.** Verify the list of SDNS servers again:

```
# diagnose test application dnsproxy 3
FGD_DNS_SERVICE_LICENSE:
server=208.91.112.220:53, expiry=2023-10-28, expired=0, type=2
server=83.231.212.53:53, expiry=2023-10-28, expired=0, type=2
```

The default FortiGuard SDNS server should work in most cases; however, you can switch to another server to see if it improves latency.

By default, DNS filtering connects to the FortiGuard secure DNS server over anycast and uses DoT (TCP port 853) when the default settings of `fortiguard-anycast enable` and `fortiguard-anycast-source fortinet` are configured. Disabling `fortiguard-anycast` will force the FortiGate to use cleartext (UDP port 53) instead of DoT (TCP port 853) in addition to disabling FortiGuard secure DNS over anycast.

### Checking the FortiGuard DNS rating service license

The FortiGuard DNS rating service shares the license with the FortiGuard web filter, so you must have a valid web filter license for the DNS rating service to work. While the license is shared, the DNS rating service uses a separate connection mechanism from the web filter rating.

**To check the DNS rating service license in the CLI:**

**1.** View the DNS settings:

```
# diagnose test application dnsproxy 3
```

**2.** Find the `FGD_DNS_SERVICE_LICENSE` line and check that the license has not expired:

```
FGD_DNS_SERVICE_LICENSE:
server=173.243.140.53:853, expiry=2023-10-28, expired=0, type=2
```

**3.** Find the `SDNS servers` line to view the functioning servers:

```
SDNS servers:
173.243.140.53:853 vrf=0 tz=-480 encrypt=dot req=0 to=0 res=0 rt=34 ready=1 timer=0 probe=0
failure=0 last_failed=0
```

<!-- page 2373 -->
### Checking the FortiGate DNS filter profile configuration

**To check the DNS filter profile configuration:**

**1.** In FortiOS, create a local domain filter and set the *Action* to *Redirect to Block Portal* (see Local domain filter on page 2351). **2.** Apply this DNS filter profile to the policy. **3.** From the client PC, perform a DNS query on this domain. If you get the profile's redirected portal address, this means that the DNS filter profile works as expected.

### Additional troubleshooting

Use `diagnose test application dnsproxy <test level>` to troubleshoot further DNS proxy information, where:

| **Test level** | **Action** |
|---|---|
| 1 | Clear DNS cache |
| 2 | Show statistics |
| 3 | Dump DNS setting |
| 4 | Reload FQDN |
| 5 | Requery FQDN |
| 6 | Dump FQDN |
| 7 | Dump DNS cache |
| 8 | Dump DNS database |
| 9 | Reload DNS database |
| 10 | Dump secure DNS policy/profile |
| 11 | Dump botnet domain |
| 12 | Reload secure DNS setting |
| 13 | Show hostname cache |
| 14 | Clear hostname cache |
| 15 | Show SDNS rating cache |
| 16 | Clear SDNS rating cache |
| 17 | Show DNS debug bit mask |
| 18 | Show DNS debug object members |
| 99 | Restart the dnsproxy worker |

<!-- page 2374 -->

**To debug DNS proxy details:**

```
# diagnose debug application dnsproxy -1
# diagnose debug {enable | disable}
```
