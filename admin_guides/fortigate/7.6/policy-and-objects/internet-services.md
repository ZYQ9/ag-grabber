---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Policy and Objects"
title: "Internet Services"
pages: [2118, 2152]
---

# Internet Services

<!-- page 2118 -->

The Internet Service Database (ISDB) data comes from the FortiGuard service system. Information is regularly added to this database, for example, geographic location, IP reputation, popularity & DNS, and so on. All this information helps users define Internet security more effectively. You can use the contents of the database as criteria for inclusion or exclusion in a policy.

Internet Service can be applied both as source and destination objects in a policy. You can also apply Internet Services to shaping policy.

The Internet Service Database can be configured with different numbers of addresses:

```
config system global
    set internet-service-database {mini | standard | full | on-demand}
end
```

<!-- page 2119 -->
| **Value** | **Description** |
|---|---|
| mini | Small sized Internet Service database with very limited IP addresses. |
| standard | Medium sized Internet Service database with most IP addresses. |
| full | Full sized Internet Service database with all IP addresses. |
| on-demand | Internet Service database with customer selected IP addresses. |

The default value varies between model. For FortiGate models that have 2GB of memory, it is recommended that the on-demand database be used.

The following topics provide instructions on configuring policies with Internet Service:

- Using Internet Service in a policy on page 2119 Using custom Internet Service in policy on page 2123

- 

- Using extension Internet Service in policy on page 2125

- Global IP address information database on page 2128

- IP reputation filtering on page 2130

- Internet service groups in policies on page 2131

- Allow creation of ISDB objects with regional information on page 2138

- Internet service customization on page 2140

- Look up IP address information from the Internet Service Database page on page 2141

- Internet Service Database on-demand mode on page 2142

- Enabling the ISDB cache in the FortiOS kernel on page 2145

- ISDB FQDN groups on page 2146

## Using Internet Service in a policy

This topic shows how to apply a predefined Internet Service entry into a policy.

There are three types of Internet Services you can apply to a firewall policy:

- Predefined Internet Services

- Custom Internet Services

- Extension Internet Services

### Sample IPv4 configuration

**To apply a predefined Internet Service entry to a policy using the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Click in the *Destination* field. **3.** In the *Select Entries* pane, select *Internet Service* from the dropdown list and select *Google-Gmail*.

<!-- page 2120 -->

**4.** Configure the remaining fields as needed. **5.** Click *OK*.

**To apply a predefined Internet Service entry to a policy in the CLI:**

In the CLI, enable the `internet-service` first and then use its ID to apply the policy.

This example uses Google Gmail and its ID is 65646. Each Internet Service has a unique ID.

```
config firewall policy
    edit 9
        set name "Internet Service in Policy"
        set srcintf "wan2"
        set dstintf "wan1"
        set srcaddr "all"
        set internet-service enable
        set internet-service-id 65646
        set action accept
        set schedule "always"
        set utm-status enable
        set av-profile "g-default"
        set ssl-ssh-profile "certificate-inspection"
        set nat enable
    next
end
```

**To diagnose an Internet Service entry in the CLI:**

```
# diagnose internet-service id-summary 65646
Version: 0000600096
Timestamp: 201902111802
Total number of IP ranges: 444727
Number of Groups: 7
Group(0), Singularity(20), Number of IP ranges(142740)
Group(1), Singularity(19), Number of IP ranges(1210)
Group(2), Singularity(16), Number of IP ranges(241)
Group(3), Singularity(15), Number of IP ranges(38723)
Group(4), Singularity(10), Number of IP ranges(142586)
Group(5), Singularity(8), Number of IP ranges(5336)
Group(6), Singularity(6), Number of IP ranges(113891)
Internet Service: 65646(Google.Gmail)
Number of IP range: 60
Number of IP numbers: 322845
Singularity: 15
Reputation: 5(Known and verified safe sites such as Gmail, Amazon, eBay, etc.)
Icon Id: 510
Second Level Domain: 53(gmail.com)
Direction: dst
Data source: isdb
```

<!-- page 2121 -->
### Result

Because the IP and services related to Google Gmail on the Internet are included in this Internet Service (65646), all traffic to Google Gmail is forwarded by this policy.

### Sample IPv6 configuration

In this example, the Google Gmail IPv6 ISDB address (ID 65646) is used as a destination in a firewall policy.

**To apply a predefined IPv6 Internet Service entry to a policy using the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** In the *Destination* field, select *Internet Service* from the dropdown list. **3.** In the *IPv6 Internet Service* section, select *Google-Gmail*. **4.** Optionally, hover over the *Google Gmail* and click *View/Edit Entries*. A pane appears that displays the IPv6 address ranges for this Internet Service.

<!-- page 2122 -->

**5.** Click *Return* to close the pane. **6.** Configure the other settings as needed. **7.** Click *OK*.

**To apply a predefined IPv6 Internet Service entry to a policy using the CLI:**

```
config firewall policy
    edit 4
        set name "Internet Service6 policy"
        set srcintf "vlan100"
        set dstintf "wan1"
        set action accept
        set srcaddr6 "all"
        set internet-service6 enable
        set internet-service6-name "Google-Gmail"
        set schedule "always"
        set nat enable
    next
end
```

**To diagnose an IPv6 Internet Service entry in the CLI:**

```
# diagnose internet-service6 id-summary 65646
Version: 00007.02907
Timestamp: 202212161345
Total number of IP ranges: 36878
Number of Groups: 12
Group(0), Singularity(20), Number of IP ranges(60)
Group(1), Singularity(18), Number of IP ranges(12)
Group(2), Singularity(17), Number of IP ranges(2728)
Group(3), Singularity(16), Number of IP ranges(2812)
Group(4), Singularity(15), Number of IP ranges(4011)
Group(5), Singularity(10), Number of IP ranges(2345)
Group(6), Singularity(9), Number of IP ranges(14)
Group(7), Singularity(8), Number of IP ranges(1555)
Group(8), Singularity(7), Number of IP ranges(2704)
Group(9), Singularity(6), Number of IP ranges(7300)
Group(10), Singularity(5), Number of IP ranges(3154)
Group(11), Singularity(4), Number of IP ranges(10183)
Internet Service: 65646(Google-Gmail)
Number of IP ranges: 482
Singularity: 15
Icon Id: 510
Direction: both
Data source: isdb
Country: 32 36 56 76 124 152 158 203 208 246 250 276 344 348 356 372 376 380 392 404 458 484
        528 616 634 643 682 702 710 724 752 756 784 826 840
Region: 65535
City: 65535
```

<!-- page 2123 -->
### Result

Because the IP and services related to Google Gmail on the Internet are included in this Internet Service (65646), all traffic to Google Gmail is forwarded by this policy.

## Using custom Internet Service in policy

Custom Internet Services can be created and used in firewall policies.

When creating a custom Internet Service, you must set following elements:

- IP or IP ranges

- Protocol number

- Port or port ranges

- Reputation

You must use CLI to create a custom Internet Service, except for geographic based services (see Allow creation of ISDB objects with regional information on page 2138).

### CLI syntax

```
config firewall internet-service-custom
    edit <name>
       set comment <comment>
       set reputation {1 | 2 | 3 | 4 | 5}
       config entry
           edit <ID>
               set protocol <protocol #>
               set dst <object_name>
               config port-range
                   edit <ID>
                       set start-port <port #>
                       set end-port <port #>
                   next
               end
           next
       end
    end
end
```

<!-- page 2124 -->
### Sample configuration

**To configure a custom Internet Service:**

```
config firewall internet-service-custom
   edit "test-isdb-1"
       set comment "Test Custom Internet Service"
       set reputation 4
       config entry
          edit 1
              set protocol 6
              config port-range
                  edit 1
                      set start-port 80
                      set end-port 443
                  next
              end
              set dst "10-1-100-0"
          next
          edit 2
              set protocol 6
              config port-range
                  edit 1
                      set start-port 80
                      set end-port 80
                  next
              end
              set dst "172-16-200-0"
          next
       end
   next
end
```

<!-- page 2125 -->
**To apply a custom Internet Service into a policy:**

```
config firewall policy
    edit 1
        set name "Internet Service in Policy"
        set srcintf "wan2"
        set dstintf "wan1"
        set srcaddr "all"
        set internet-service enable
        set internet-service-id 65646
        set internet-service-custom "test-isdb-1"
        set action accept
        set schedule "always"
        set utm-status enable
        set av-profile "g-default"
        set ssl-ssh-profile "certificate-inspection"
        set nat enable
    next
end
```

### Result

In addition to the IP address, IP address ranges, and services allowed by Google.Gmail, this policy also allows the traffic which access to 10.1.100.0/24 and TCP/80-443 and 172.16.200.0/24 and TCP/80.

## Using extension Internet Service in policy

Extension Internet Service lets you add custom or remove existing IP address and port ranges to an existing predefined Internet Service entries. Using an extension type Internet Service is actually editing a predefined type Internet Service entry and adding IP address and port ranges to it.

When creating an extension Internet Service and adding custom ranges, you must set following elements:

- IP or IP ranges

- Protocol number

- Port or port ranges

You must use CLI to add custom IP address and port entries into a predefined Internet Service.

You must use GUI to remove entries from a predefined Internet Service.

### Custom extension Internet Service CLI syntax

```
config firewall internet-service-extension
    edit <ID #>
        set comment <comment>
        config entry
            edit <ID #>
                set protocol <number #>
                set dst <object_name>
                config port-range
                    edit <ID #>
                         set start-port <number #>
                         set end-port <number #>
                    next
                end
            next
        end
    end
end
```

<!-- page 2126 -->
### Sample configuration

**To configure an extension Internet Service in the CLI:**

```
config firewall internet-service-extension
    edit 65646
        set comment "Test Extension Internet Service 65646"
        config entry
            edit 1
                set protocol 6
                config port-range
                    edit 1
                        set start-port 80
                        set end-port 443
                    next
                end
                set dst "172-16-200-0"
            next
            edit 2
                set protocol 17
                config port-range
                    edit 1
                        set start-port 53
                        set end-port 53
                    next
                end
                set dst "10-1-100-0"
            next
        end
    next
end
```

**To remove IP address and port entries from an existing Internet Service in the GUI:**

**1.** Go to *Policy & Objects > Internet Service Database*. **2.** Search for *google-gmail*. **3.** Select *Google-Gmail* and click *Edit*. **4.** In the gutter, click *View/Edit Entries*.

<!-- page 2127 -->

**5.** Select the *IP* entry that you need to remove and click *Disable*.

**6.** Click *Return* twice.

**To remove IP address and port entries from an existing Internet Service in the CLI:**

```
config firewall internet-service-extension
    edit 65646
        config disable-entry
            edit 1
                set protocol 17
                config port-range
                    edit 1
                    next
                end
                config ip-range
                    edit 1
                        set start-ip 142.250.191.165
                        set end-ip 142.250.191.165
                    next
                end
            next
        end
    next
end
```

**To apply an extension Internet Service into policy in the CLI:**

```
config firewall policy
    edit 9
        set name "Internet Service in Policy"
        set srcintf "wan2"
        set dstintf "wan1"
        set srcaddr "all"
        set internet-service enable
        set internet-service-id 65646
        set action accept
        set schedule "always"
        set utm-status enable
        set av-profile "g-default"
        set ssl-ssh-profile "certificate-inspection"
        set nat enable
    next
end
```

<!-- page 2128 -->
### Result

In addition to the IP addresses, IP address ranges, and services allowed by Google.Gmail, this policy also allows the traffic which accesses 10.1.100.0/24 and UDP/53 and 172.16.200.0/24 and TCP/80-443. At the same time, the traffic that accesses 2.20.183.160 is dropped because this IP address and port is disabled from Google.Gmail.

## Global IP address information database

The Internet Service and IP Reputation databases download details about public IP address, including: ownership, known services, geographic location, blocklisting information, and more. The details are available in drilldown information, tooltips, and other mechanisms in the FortiView and other pages.

The global IP address database is an integrated database containing all public IP addresses, and is implemented in the Internet Service Database.

**To view the owner of the IP address:**

```
(global) # get firewall internet-service-owner ?
    id
          Internet Service owner ID.
    1
       Google
    2
       Facebook
    3
       Apple
    4
       Yahoo
    5
       Microsoft
    ......
    115
         Cybozu
    116
         VNC
```

**To check for any known service running on an IP address:**

```
(global) # diagnose internet-service info FG-traffic 6 80 8.8.8.8
    Internet Service: 65537(Google.Web)
```

<!-- page 2129 -->
**To check GeoIP location and blocklist information:**

```
(global) # diagnose internet-service id 65537 | grep 8.8.8.8
    8.8.8.8-8.8.8.8 geo_id(11337) block list(0x0) proto(6) port(80 443)
    8.8.8.8-8.8.8.8 geo_id(11337) block list(0x0) proto(17) port(443)
```

**To check a known malicious server:**

```
(global) # diagnose internet-service id-summary 3080383
    Version: 0000600096
    Timestamp: 201902111802
    Total number of IP ranges: 444727
    Number of Groups: 7
    Group(0), Singularity(20), Number of IP ranges(142740)
    Group(1), Singularity(19), Number of IP ranges(1210)
    Group(2), Singularity(16), Number of IP ranges(241)
    Group(3), Singularity(15), Number of IP ranges(38723)
    Group(4), Singularity(10), Number of IP ranges(142586)
    Group(5), Singularity(8), Number of IP ranges(5336)
    Group(6), Singularity(6), Number of IP ranges(113891)
    Internet Service: 3080383(Botnet.C&C.Server)
    Number of IP range: 111486
    Number of IP numbers: 111486
    Singularity: 20
    Reputation: 1(Known malicious sites related to botnet servers, phishing sites, etc.)
    Icon Id: 591
    Second Level Domain: 1(other)
    Direction: dst
    Data source: irdb
```

**To check questionable usage:**

```
(global) # diagnose internet-service id-summary 2818238
    Version: 0000600096
    Timestamp: 201902111802
    Total number of IP ranges: 444727
    Number of Groups: 7
    Group(0), Singularity(20), Number of IP ranges(142740)
    Group(1), Singularity(19), Number of IP ranges(1210)
    Group(2), Singularity(16), Number of IP ranges(241)
    Group(3), Singularity(15), Number of IP ranges(38723)
    Group(4), Singularity(10), Number of IP ranges(142586)
    Group(5), Singularity(8), Number of IP ranges(5336)
    Group(6), Singularity(6), Number of IP ranges(113891)
    Internet Service: 2818238(Tor.Relay.Node)
    Number of IP range: 13718
    Number of IP numbers: 13718
    Singularity: 20
    Reputation: 2(Sites providing high risk services such as TOR, proxy, P2P, etc.)
    Icon Id: 43
    Second Level Domain: 1(other)
    Direction: dst
    Data source: irdb
(global) # diagnose internet-service id-summary 2818243
    Version: 0000600096
    Timestamp: 201902111802
    Total number of IP ranges: 444727
    Number of Groups: 7
    Group(0), Singularity(20), Number of IP ranges(142740)
    Group(1), Singularity(19), Number of IP ranges(1210)
    Group(2), Singularity(16), Number of IP ranges(241)
    Group(3), Singularity(15), Number of IP ranges(38723)
    Group(4), Singularity(10), Number of IP ranges(142586)
    Group(5), Singularity(8), Number of IP ranges(5336)
    Group(6), Singularity(6), Number of IP ranges(113891)
    Internet Service: 2818243(Tor.Exit.Node)
    Number of IP range: 1210
    Number of IP numbers: 1210
    Singularity: 19
    Reputation: 2(Sites providing high risk services such as TOR, proxy, P2P, etc.)
    Icon Id: 43
    Second Level Domain: 1(other)
    Direction: src
    Data source: irdb
```

<!-- page 2130 -->
## IP reputation filtering

There are currently five reputation levels in the Internet Service Database (ISDB), and custom reputation levels can be defined in a custom internet service. You can configure firewall policies to filter traffic according to the desired reputation level. If the reputation level of either the source or destination IP address is equal to or greater than the level set in the policy, then the packet is forwarded, otherwise, the packet is dropped.

The five default reputation levels are:

| **1** | Known malicious sites, such as phishing sites or sites related to botnet servers |
|---|---|
| **2** | High risk services sites, such as TOR, proxy, and P2P |
| **3** | Unverified sites |
| **4** | Reputable social media sites, such as Facebook and Twitter |
| **5** | Known and verified safe sites, such as Gmail, Amazon, and eBay |

The default minimum reputation level in a policy is zero, meaning that the reputation filter is disabled.

For IP addresses that are not included in the ISDB, the default reputation level is three.

The default reputation direction is `destination`.

### Example 1

Packets from the source IP address with reputation levels three, four, or five will be forwarded by this policy.

<!-- page 2131 -->

**To set the reputation level and direction in a policy using the CLI:**

```
config firewall policy
    edit 1
        set srcintf "wan2"
        set dstintf "port1"
        set srcaddr “all”
        set dstaddr "all"
        set reputation-minimum 3
        set reputation-direction source
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set auto-asic-offload disable
        set nat enable
    next
end
```

Packets from the source IP address with reputation levels three, four, or five will be forwarded by this policy.

### Example 2

This policy allows only outbound FTP traffic, if the destination server has a minimum reputation of 4.

**To set the reputation level and direction in a policy using the CLI:**

```
config firewall policy
    edit 1
        set srcintf "port1"
        set dstintf "wan2"
        set srcaddr “all”
        set dstaddr "all"
        set reputation-minimum 4
        set reputation-direction destination
        set action accept
        set schedule "always"
        set service "FTP"
        set logtraffic all
        set auto-asic-offload disable
        set nat enable
    next
end
```

## Internet service groups in policies

Groups of internet services can be created using the GUI or CLI. Once created, you can use the group with traffic shaping and firewall policies as criteria to match and shape traffic. The shaper is applied when the traffic matches.

<!-- page 2132 -->

Internet service groups can be used as the source and destination of the policy. When using the CLI, `internet-service` must be enabled to use an internet service group as a destination, and `internet-service-src` must be enabled to use an internet service group as a source.

The following CLI variables are available in the `firewall policy` and `firewall shaping-policy` commands:

| **Variable** | **Description** |
|---|---|
| `internet-service-group <string>` | Internet service group name. |
| `internet-service-custom-group <string>` | Custom internet service group name. |
| `internet-service-src-group <string>` | Source internet service group name. |
| `internet-service-src-custom-group <string>` | Custom source internet service group name. |

**To create an internet service group in the GUI:**

**1.** Go to *Policy & Objects > Internet Service Database*, select the *Internet Service Group* tab, and click *Create* *New*. **2.** Configure the settings as needed, and click *OK*.

**To clone an internet service group:**

**1.** Go to *Policy & Objects > Internet Service Database*, and click the *Internet Service Group* tab. **2.** Select an internet service group, and click *Clone*.

The *Edit Internet Service Group* pane opens.

<!-- page 2133 -->

**3.** Edit the options.

**4.** Click *OK*. The clone is created.

**To apply the internet service group to a firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **2.** Select the internet service group: **a.** Click the *Source* or *Destination* field. The *Select Entries* pane opens. **b.** Select *Internet Service*, and select one or more internet service groups, such as *NS_Grp2*. **c.** Click *Close*.

**3.** Configure the remaining options as needed, then click *OK*.

### Examples

The following examples use the below topology.

**Example 1**

In this example, the PC is allowed to access Google, so all Google services are put into an internet service group.

<!-- page 2134 -->

**To configure access to Google services using an internet service group using the CLI:**

**1.** Create an internet service group for Google services. In this example, the internet service group is named `Google_Group`.

```
config firewall internet-service-group
    edit "Google_Group"
        set direction destination
        set member Google-Other Google-Web Google-ICMP Google-DNS Google-Outbound_Email
Google-SSH Google-FTP Google-NTP Google-Inbound_Email Google-LDAP Google-
NetBIOS.Session.Service Google-RTMP Google-NetBIOS.Name.Service Google-Google.Cloud Google-
Gmail
    next
end
```

**2.** Create a firewall policy and select the internet service group to allow access to all Google services from the PC. In this example, `internet-service` is `enabled`, and the internet service group named `Google_Group` is selected to allow access to all Google services from the PC.

```
config firewall policy
    edit 1
        set name "PC to Google"
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "all"
        set internet-service enable
        set internet-service-group "Google_Group"
        set action accept
        set schedule "always"
        set fsso disable
        set nat enable
    next
end
```

**To configure access to Google services using an internet service group in the GUI:**

**1.** On the FortiGate, create an internet service group. **2.** Go to *Policy & Objects > Firewall Policy*, and create a new policy. **3.** Set the *Destination* to the internet service group.

<!-- page 2135 -->

**4.** Configure the remaining options, and click *OK*. **5.** Go to *Policy & Objects > Firewall Policy* and hover over the group to view a list of its members.

**Example 2**

In this example, two office FTP servers are put into a custom internet service group, and the PC connection to the FTP servers is limited to 1Mbps.

**To put two FTP servers into a custom internet service group and limit the PC connection speed to them in the CLI:**

**1.** Create a custom internet service group for the internal FTP servers in the CLI:

```
config firewall internet-service-custom
    edit "FTP_PM"
        config entry
            edit 1
                config port-range
                    edit 1
                        set start-port 21
                        set end-port 21
                    next
                end
                set dst "PM_Server"
            next
        end
    next
    edit "FTP_QA"
        config entry
            edit 1
                config port-range
                    edit 1
                        set start-port 21
                        set end-port 21
                    next
                end
                set dst "QA_Server"
            next
        end
    next
end
```

<!-- page 2136 -->
**2.** Edit a firewall policy and add the custom internet service group to it:

```
config firewall internet-service-custom-group
    edit "Internal_FTP"
        set member "FTP_QA" "FTP_PM"
    next
end
```

**3.** Create a traffic shaper to limit the maximum bandwidth:

```
config firewall shaper traffic-shaper
    edit "Internal_FTP_Limit_1Mbps"
        set guaranteed-bandwidth 500
        set maximum-bandwidth 1000
        set priority medium
    next
end
```

**4.** Create a firewall shaping policy to limit the speed from the PC to the internal FTP servers:

```
config firewall shaping-policy
    edit 1
        set name "For Internal FTP"
        set internet-service enable
        set internet-service-custom-group "Internal_FTP"
        set dstintf "port1"
        set traffic-shaper "Internal_FTP_Limit_1Mbps"
        set traffic-shaper-reverse "Internal_FTP_Limit_1Mbps"
        set srcaddr "PC"
    next
end
```

<!-- page 2137 -->
**To put two FTP servers into a custom service group and limit the PC connection speed to the in the GUI:**

**1.** Create custom internet services for the internal FTP servers using the CLI. **2.** Create a custom internet server group and add the just created custom internet services to it using the CLI. **3.** Create a traffic shaper to limit the maximum bandwidth: **a.** Go to *Policy & Objects > Traffic Shaping*, select the *Traffic Shaper* tab, and click *Create New*. **b.** Enter a *Name* for the shaper, such as *Internal_FTP_Limit_1Mbps*. **c.** Set the *Traffic Priority* to *Medium*. **d.** Enable *Max Bandwidth* and set it to *1000*. **e.** Enable *Guaranteed Bandwidth* and set it to *500*. **f.** Click *OK*. **4.** Create a firewall shaping policy to limit the speed from the PC to the internal FTP servers: **a.** Go to *Policy & Objects > Traffic Shaping*, select the *Traffic Shaping Policy* tab, and click *Create New*. **b.** Enter a name for the policy. **c.** Set *Source* to the address of the PC. **d.** Set the *Destination* to the just created custom internet service group. **e.** Enable *Apply shaper* and apply the just create traffic shaper to the *Shared shaper* and *Reverse shaper*.

**f.** Configure the remaining options as required, then click *OK*.

<!-- page 2138 -->

## Allow creation of ISDB objects with regional information

Geographic-based Internet Service Database (ISDB) objects allow users to define a country, region, and city. These objects can be used in firewall policies for more granular control over the location of the parent ISDB object. ISDB objects are now referenced in policies by name instead of ID.

**To apply a location-based ISDB object to a policy in the GUI:**

**1.** Create the ISDB object: **a.** Go to *Policy & Objects > Internet Service Database* and click *Create New > Geographic Based Internet* *Service*. **b.** Configure the settings as required.

**c.** Click *OK*. **2.** View the IP ranges in the location-based internet service: **a.** Go to *Policy & Objects > Internet Service Database* . **b.** In the table, hover over the object created in step 1 and click *View/Edit Entries*. The list of IPs is displayed:

**c.** Click *Return*. **3.** Add the ISDB object to a policy: **a.** Go to *Policy & Objects > Firewall Policy* and create a new policy or edit an existing one. **b.** For *Destination*, select *Internet Service* from the dropdown list and select the ISDB object created in step 1. **c.** Configure the other settings as needed.

<!-- page 2139 -->

**d.** Click *OK*.

**To apply a location-based ISDB object to a policy in the CLI:**

**1.** Create the ISDB object:

```
config firewall internet-service-name
    edit "test-location-isdb-1"
        set type location
        set internet-service-id 65536
        set country-id 840
        set region-id 283
        set city-id 23352
    next
end
```

**2.** View the IP ranges in the location-based internet service:

```
# diagnose internet-service id 65536 | grep "country(840) region(283) city(23352)"
96.45.33.73-96.45.33.73 country(840) region(283) city(23352) blocklist(0x0) reputation(4),
domain(5) popularity(0) botnet(0) proto(6) port(1-65535)
96.45.33.73-96.45.33.73 country(840) region(283) city(23352) blocklist(0x0) reputation(4),
domain(5) popularity(0) botnet(0) proto(17) port(1-65535)
198.94.221.56-198.94.221.56 country(840) region(283) city(23352) blocklist(0x0) reputation(4),
domain(5) popularity(4) botnet(0) proto(6) port(1-65535)
198.94.221.56-198.94.221.56 country(840) region(283) city(23352) blocklist(0x0) reputation(4),
domain(5) popularity(4) botnet(0) proto(17) port(1-65535)
```

**3.** Add the ISDB object to a policy:

```
config firewall policy
    edit 3
        set name "PC to Google"
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "PC"
        set internet-service enable
        set internet-service-name "test-location-isdb-1"
        set action accept
        set schedule "always"
        set logtraffic all
        set logtraffic-start enable
        set auto-asic-offload disable
        set nat enable
    next
end
```

<!-- page 2140 -->
## Internet service customization

Internet Service Database (ISDB) entries can be tuned for their environments by adding custom ports and port ranges, as well as port mapping.

If you are in multi-VDOM mode, Internet service customization can only occur at the Global level and not in a VDOM. See VDOM overview on page 3696 for more information.

**To add a custom port range:**

```
config firewall internet-service-addition
    edit 65646
        set comment "Add custom port-range:tcp/8080-8090 into 65646"
        config entry
            edit 1
                set protocol 6
                config port-range
                    edit 1
                        set start-port 8080
                        set end-port 8090
                    next
                end
            next
        end
    next
end
Warning: Configuration will only be applied after rebooting or using the 'execute internet-service
refresh' command.
```

**To verify that the change was applied:**

```
# diagnose internet-service info FG-traffic 6 8080 2.20.183.160
Internet Service: 65646(Google.Gmail)
```

<!-- page 2141 -->
**To configure additional port mapping:**

```
config firewall internet-service-append
    set match-port 10
    set append-port 20
end
Warning: Configuration will only be applied after rebooting or using the 'execute internet-service
refresh' command.
```

## Look up IP address information from the Internet Service Database page

The *IP Address Lookup* button allows users to look up IP address information from the Internet Service Database and GeoIP Database. Returned IP address information includes the reverse IP address/domain lookup, location, reputation, and other internet service information.

**To look up IP address information:**

**1.** Go to *Policy & Objects > Internet Service Database*. **2.** Click *IP Address Lookup*. The *IP Address Lookup* pane opens. **3.** In the *IP Address Query* field, enter the IP address and press `Enter`. Results of an IP address from the Internet Service Database:

Results of an IP address from the GeoIP Database:

<!-- page 2142 -->

Results of an IPv6 address from the GeoIP Database:

**4.** Click *Close*.

## Internet Service Database on-demand mode

Internet Service Database (ISDB) on-demand mode replaces the full-sized ISDB file with a much smaller file that is downloaded onto the flash drive. This file contains only the essential entries for Internet Services. When a service is used in a firewall policy, the FortiGate queries FortiGuard to download the IP addresses and stores them on the flash drive. The FortiGate also queries the local MAC Database (MADB) for corresponding MAC information. The content of the ISDB entries used in firewall policies persists through reboots.

For FortiGate models that have 2GB of memory, it is recommended that the on-demand database be used.

**To enable ISDB (FFDB) on-demand mode:**

**1.** Configure the global setting:

```
config system global
    set internet-service-database on-demand
end
```

All FFDB files are erased. **2.** Verify that there are no ISDB (FFDB) files:

```
# diagnose autoupdate versions | grep Internet -A 6
Internet-service On-Demand Database
---------
Version: 0.00000
Contract Expiry Date: n/a
Last Updated using manual update on Mon Jan
                                             1 00:00:00 2001
Last Update Attempt: n/a
Result: Updates Installed
```

<!-- page 2143 -->
Shortly after, the ISDB (FFDB) data structure is downloaded on the FortiGate. The following message appears in the debug messages:

```
do_ffsr_update[1567]-Starting
                               Update FFDB ondemand:(not final retry)
```

**3.** Run diagnostics again to verify that the ISDB (FFDB) files are saved on the FortiGate flash drive:

```
# diagnose autoupdate versions | grep Internet -A 6
Internet-service On-Demand Database
---------
Version: 7.02950
Contract Expiry Date: n/a
Last Updated using manual update on Fri Jan
                                             6 06:45:00 2023
Last Update Attempt: n/a
Result: Updates Installed
```

**4.** Since no services have been applied to a policy, the IP range and IP address values are blank in the the summary details. For example, check the summary details for ID 1245187, Fortinet DNS:

```
# diagnose internet-service id-summary 1245187
Version: 00007.02950
Timestamp: 202301060645
Total number of IP ranges: 3085
Number of Groups: 1
Group(0), Singularity(90), Number of IP ranges(3085)
Internet Service: 1245187(Fortinet-DNS)
Number of IP ranges: 0
Number of IP addresses: 0
Singularity: 0
Icon Id: 19
Direction: dst
Data source: isdb
Country:
Region:
City:
```

**5.** Apply the Fortinet DNS service in a firewall policy:

```
config firewall policy
    edit 1
        set name "FDNS"
        set srcintf "port1"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set internet-service enable
        set internet-service-name "Fortinet-DNS"
        set schedule "always"
        set nat enable
    next
end
```

<!-- page 2144 -->
**6.** Verify the summary details again for ID 1245187 (Fortinet DNS). There is now data for the IP range and IP address values:

```
# diagnose internet-service id-summary 1245187
Version: 00007.02951
Timestamp: 202301061144
Total number of IP ranges: 3558
Number of Groups: 2
Group(0), Singularity(90), Number of IP ranges(3078)
Group(1), Singularity(10), Number of IP ranges(480)
Internet Service: 1245187(Fortinet-DNS)
Number of IP ranges: 480
Number of IP addresses: 55242
Singularity: 10
Icon Id: 19
Direction: dst
Data source: isdb
Country: 12 32 36 40 56 124 158 170 203 222 250 276 320 332 344 356 360 372 380 392 458 484
        528 591 600 604 642 643 702 764 784 807 826 840
Region: 55 132 159 169 251 261 283 444 501 509 529 565 596 634 697 709 721 742 744 758 776 860
        1002 1056 1073 1151 1180 1190 1195 1216 1264 1280 1283 1284 1287 1290 1315 1319 1348
1363 1373 1380 1387
        1437 1457 1509 1536 1539 1660 1699 1740 1752 1776 1777 1826 1833 1874 1906 1965 2014
2028 2039 2060 2063
        2147 2206 65535
City: 615 679 818 1001 1106 1117 1180 1207 1330 1668 1986 2139 2812 2868 3380 3438 3485 3670
4276 4588 4622 4904
        5334 5549 5654 5827 6322 6325 6330 6355 6652 7844 9055 10199 10333 11420 12930 13426
13685 13769 14107 14813 15121
        15220 15507 15670 16347 16561 16564 16567 16631 17646 17746 17885 17975 17995 18071
18476 19066 19285 20784 21065 21092 21136
        21146 21266 21337 21779 21993 22292 22414 22912 23352 23367 23487 23574 23635 23871
23963 24076 24203 24298 24611 24955 25050
        25332 26854 27192 27350 28825 28866 65535
```

**To verify MAC vendor information:**

```
# diagnose vendor-mac id 1
Vendor MAC: 1(ASUS)
Version: 0000100146
Timestamp: 202301031100
Number of MAC ranges: 85
00:04:0f:00:00:00 - 00:04:0f:ff:ff:ff
00:0c:6e:00:00:00 - 00:0c:6e:ff:ff:ff
00:0e:a6:00:00:00 - 00:0e:a6:ff:ff:ff
...
```

<!-- page 2145 -->
### Troubleshooting

In on-demand mode, the ISDB will be updated automatically on schedule after a service is used in a firewall policy. However, to trigger an explicit download, use the following command:

```
# execute update-ffdb-on-demand
```

To ensure ISDB can be updated, the following setting must be enabled:

```
config system fortiguard
    set update-ffdb enable
end
```

To debug ISDB update issues in real-time, use the following real-time debugs:

```
# diagnose debug application update -1
# diagnose debug enable
```

## Enabling the ISDB cache in the FortiOS kernel

A software ISDB cache can be enabled in the FortiOS kernel. This ISDB cache can be used to enhance lookup performance by circumventing the ISDB lookup penalty when revisiting the same resources.

The ISDB cache can be enabled using the following command:

```
config system settings
    set internet-service-database-cache {enable | disable}
end
```

### Example

In the following example, after enabling the software ISDB cache, traffic will be generated twice to the same resource. Since the ISDB cache is enabled, no new query will occur in the ISDB. Instead, the ISDB lookup in performed in the cache table.

**To enable the software ISDB cache:**

**1.** Enable the ISDB cache:

```
config system settings
    set internet-service-database-cache enable
end
```

**2.** Create an ISDB firewall policy:

```
config firewall policy
    edit 1
        set internet-service enable
        set internet-service-name "Google-DNS" "Google-Other" "Google-Web"
        set internet-service6 enable
        set internet-service6-name "Google-DNS" "Google-Other" "Google-Web"
    next
end
```

<!-- page 2146 -->
**3.** Generate traffic to access the resource which matches the ISDB ID in the firewall policy. **4.** Check the Internet Service cache lists:

```
# diagnose firewall internet-service-cache list
List Internet Service (IPV4) Cache in Kernel:
MAX_ISDB_CACHE_ENTRY_SIZE=1024 num_isdb_cache_entry=2 isdb_cache_hit_count=0 isdb_query_
count=2
proto=6 port=443 IP=10.151.118.105 id=1245185 country_id=840 region_id=283 city_id=21065
reputation=5 insert_timestamp=4302579542 cache_hit_count=0
proto=6 port=443 IP=10.8.8.8 id=65537 country_id=840 region_id=283 city_id=15905 reputation=5
insert_timestamp=4302579760 cache_hit_count=0
# diagnose firewall internet-service6-cache list
List Internet Service (IPV6) Cache in Kernel:
MAX_ISDB_CACHE_ENTRY_SIZE=1024 num_isdb_cache_entry=1 isdb_cache_hit_count=0 isdb_query_
count=1
proto=6 port=443 IP=2600:140a:1000:196::b33 id=7929993 country_id=124 region_id=65535 city_
id=65535 reputation=4 insert_timestamp=4302580009 cache_hit_count=0
```

**5.** Generate traffic to access the same resource again. **6.** Check the Internet Service cache lists:

```
# diagnose firewall internet-service-cache list
List Internet Service (IPV4) Cache in Kernel:
MAX_ISDB_CACHE_ENTRY_SIZE=1024 num_isdb_cache_entry=2 isdb_cache_hit_count=1 isdb_query_
count=2
proto=6 port=443 IP=10.151.118.105 id=1245185 country_id=840 region_id=283 city_id=21065
reputation=5 insert_timestamp=4302579542 cache_hit_count=0
proto=6 port=443 IP=10.8.8.8 id=65537 country_id=840 region_id=283 city_id=15905 reputation=5
insert_timestamp=4302579760 cache_hit_count=1
# diagnose firewall internet-service6-cache list
List Internet Service (IPV6) Cache in Kernel:
MAX_ISDB_CACHE_ENTRY_SIZE=1024 num_isdb_cache_entry=1 isdb_cache_hit_count=1 isdb_query_
count=1
proto=6 port=443 IP=2600:140a:1000:196::b33 id=7929993 country_id=124 region_id=65535 city_
id=65535 reputation=4 insert_timestamp=4302580009 cache_hit_count=1
```

The ISDB lookup is performed in the cache table so there is no new query in the full ISDB.

## ISDB FQDN groups

ISDB Fully Qualified Domain Name (FQDN) groups are groups of well-known services like Amazon-AWS, Cisco-Webex, Google-Gmail, Microsoft-Update, and others that are comprised of various FDQNs that make up the service.

<!-- page 2147 -->

For example, Microsoft-Microsoft.Update includes several FQDNs used for their updating service:

- *.dsp.mp.microsoft.com

- *.windowsupdate.com

- windowsupdate.microsoft.com

- *.update.microsoft.com

- and others

FortiGate can resolve these FDQN addresses to their respective IP addresses and groups.

ISDB FQDN groups allow users to select well-known services as an FQDN group, as opposed to individual ISDB addresses that map directly to IP address and port entries.

ISDB FQDN groups can be used in firewall policies and in security policies when FortiGate is in NGFW policy-based mode.

### Applying FQDN address groups within the ISDB in the GUI

The option to filter ISDB entries by FQDN group is available in the *Policy & Objects > Internet Service Database* page. On the *Internet Service* tab, select *Internet Service FQDN* to view the list of FQDN entries. These address group entries can be applied to a policy in the GUI.

**To apply an ISDB FQDN group to a firewall policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New* or edit an existing policy. **3.** Assign the FQDN address group: **a.** Select the *Source* or *Destination* field. The *Select Entries* pane is displayed. **b.** Select *Internet Service* from the dropdown list.

<!-- page 2148 -->

**c.** In the *Internet Service FQDN* section, select the FQDN address groups you would like to assign.

**d.** Click *Close*. **4.** Configure the other fields, as needed. **5.** Click *OK*.

**To apply an ISDB FQDN group to an NGFW policy in the GUI:**

**1.** Ensure policy-based NGFW mode is enabled. See NGFW policy on page 1822. **2.** Go to *Policy & Objects > Security Policy*. **3.** Click *Create New* or edit an existing policy. **4.** Assign the FQDN address group: **a.** Select the *Source* or *Destination* field. The *Select Entries* pane is displayed. **b.** Select *Internet Service* from the dropdown list. **c.** In the *Internet Service FQDN* section, select the FQDN address groups you would like to assign. **d.** Click *Close*. **5.** Configure the other fields, as needed. **6.** Click *OK*.

### Applying FQDN address groups within the ISDB in the CLI

FQDN address groups can be applied in the CLI. Likewise, the following `diagnose` commands identify predefined FQDNs:

```
# diagnose ffdb-fqdn group-list [<Built-in group name>]
# diagnose ffdb-fqdn group-get <Built-in FQDN name>
# diagnose ffdb-fqdn icon-get <Built-in FQDN group name>
```

<!-- page 2149 -->
| **Command** | **Description** |
|---|---|
| `ffdb-fqdn group-list` | List all of the built-in ISDB FQDN groups. If the specific built-in FQDN name is appended to the end of the command, only that entry's information is displayed. If the specific built-in FQDN name name is not defined, all entries in the current database will be listed. |
| `ffdb-fqdn group-get` | Determine which built-in FQDN group the given FQDN name belongs to. |
| `ffdb-fqdn icon-get` | Determine which icon ID the given FQDN group name belongs to. |

### Example: firewall policy

In the following example, a predefined FQDN Internet service, `g-BuiltIn-Microsoft-Microsoft.Update`, is applied to a firewall policy. We will then review how the customer Internet service is loaded in the kernel and try to send packets to the FortiGate from the client to hit the policy. Finally, we will review the Internet service related fields in the traffic logs.

**To apply an ISDB FQDN group to a firewall policy in the CLI:**

**1.** Apply the built-in FQDN entry to the firewall policy:

```
config firewall policy
    edit 1
        set name "isdb-policy"
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set internet-service enable
        set internet-service-fortiguard "FQDN-Microsoft-Microsoft.Update"
        set schedule "always"
        set logtraffic all
        set auto-asic-offload disable
        set nat enable
    next
end
```

**2.** Review how the built-in FQDN entry is loaded into the kernel:

```
# diagnose firewall iprope list 100004 | grep -A 16 index=1
policy index=1 uuid_idx=8207 action=accept
flag (8050109): log redir nat master use_src pol_stats
flag2 (6200): no_asic log_fail resolve_sso
flag3 (a0): link-local best-route
flag4 (200): port-preserve
schedule(always)
cos_fwd=255
             cos_rev=255
group=00100004 av=00004e20 au=00000000 split=00000000
host=0 chk_client_info=0x0 app_list=0 ips_view=0
misc=0
zone(1): 8 -> zone(1): 7
source(1): 0.0.0.0-255.255.255.255, uuid_idx=8050,
dest(1): 0.0.0.0-255.255.255.255, uuid_idx=8050,
service(1):
        [0:0x0:0/(0,65535)->(0,65535)] flags:0 helper:auto
internet service(1): FQDN-Microsoft-Microsoft.Update(4278190087,0,0,0)
```

<!-- page 2150 -->
**3.** Review the FQDN domain name and corresponding IP address information contained in the built-in FQDN entry are listed. The resolution of these domain names comes from the DNS server set by the FortiGate.

```
# diagnose firewall internet-service-fortiguard list
List internet service in kernel(fortiguard):
name=FQDN-Microsoft-Microsoft.Update id=4278190087 reputation=3 Unverified site. singularity=0
flags=0x0 protocol=0
fqdn=(9):
        devicelistenerprod.microsoft.com ID(26) ADDR(4.255.252.37)
        *.download.microsoft.com ID(42)
        *.update.microsoft.com ID(79)
        *.dsp.mp.microsoft.com ID(83)
        ntservicepack.microsoft.com ID(147) ADDR(132.196.74.18)
        windowsupdate.microsoft.com ID(210) ADDR(20.72.235.82)
        wustat.windows.com ID(216)
        *.windowsupdate.com ID(241)
        *.delivery.mp.microsoft.com ID(339)
dynamic=(0):
```

**4.** Send packets from the client to the FQDN domain `windowsupdate.microsoft.com`, which is one of the FQDN domains included in `FQDN-Microsoft-Microsoft.Update`. The traffic will hit and be forwarded by the firewall policy.

```
1: date=2025-06-16 time=12:30:24 eventtime=1729107023938309279 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.1.100.41
srcport=46900 srcintf="port2" srcintfrole="undefined" dstip=20.72.235.82 dstport=443
dstintf="port1" dstintfrole="undefined" srcuuid="5cfbeb4e-b05e-51ee-233c-5026f6bf6d00"
srccountry="Reserved" dstcountry="United States" dstreputation=3 sessionid=1243 proto=6
action="close" policyid=1 policytype="policy" poluuid="ea3d8560-ea62-51ee-fa88-
20dfc247a38c" policyname="isdb-policy" dstinetsvc="FQDN-Microsoft-Microsoft.Update"
service="FQDN-Microsoft-Microsoft.Update" trandisp="snat" transip=172.16.200.6 transport=46900
appcat="unscanned" duration=2 sentbyte=1623 rcvdbyte=5268
sentpkt=16 rcvdpkt=13
```

### Example: NGFW policy

**To apply an ISDB FQDN group to an NGFW policy:**

**1.** Ensure policy-based NGFW mode is enabled. See NGFW policy on page 1822. **2.** Apply the built-in FQDN entry to a security policy in NGFW policy-based mode:

```
config firewall security-policy
    edit 100
        set uuid 4473436c-9b01-51f0-eea3-44af202bf3a1
        set srcintf "port3"
        set dstintf "port1"
        set srcaddr "all"
        set internet-service enable
        set internet-service-fortiguard "FQDN-Microsoft-Microsoft.Update"
        set action accept
        set schedule "always"
        set logtraffic all
    next
end
```

<!-- page 2151 -->
**3.** Send packets from the client to the FQDN domain `windowsupdate.microsoft.com` (IP address `128.85.102.70`), which is one of the FQDN domains included in `FQDN-Microsoft-Microsoft.Update`. The traffic is affected, and FortiGate forwards the traffic according to the security policy.

```
1: date=2025-09-26 time=10:54:25 eventtime=1758909265590012214 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.11 identifier=987
srcintf="port3" srcintfrole="undefined" dstip=128.85.102.70 dstintf="port1"
dstintfrole="undefined" srccountry="Reserved" dstinetsvc="FQDN-Microsoft-Microsoft.Update"
dstcountry="United States" dstregion="Washington" dstcity="Quincy" sessionid=10391 proto=1
action="accept" policyid=100 policytype="security-policy" poluuid="4473436c-9b01-51f0-eea3-
44af202bf3a1" centralnatid=1 service="FQDN-Microsoft-Microsoft.Update" trandisp="snat"
transip=172.16.200.68 appid=24466 app="Ping" appcat="Network.Service" apprisk="elevated"
duration=119 sentbyte=4956 rcvdbyte=0 sentpkt=59 rcvdpkt=0 srchwvendor="Fortinet"
devtype="Router" srcfamily="FortiGate" osname="FortiOS" srchwversion="200F"
mastersrcmac="d4:76:a0:03:23:38" srcmac="d4:76:a0:03:23:38" srcserver=0 dstdevtype="Unknown"
dstosname="Unknown" masterdstmac="90:6c:ac:c2:75:cb" dstmac="90:6c:ac:c2:75:cb" dstserver=0
```

<!-- page 2152 -->
