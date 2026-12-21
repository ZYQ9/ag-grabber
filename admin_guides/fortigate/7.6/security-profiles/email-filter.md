---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Security Profiles"
title: "Email filter"
pages: [2472, 2490]
---

# Email filter

<!-- page 2472 -->

Email filters can be configured to perform spam detection and filtering. You can customize the default profile, or create your own and apply it to a firewall policy.

<!-- page 2473 -->

Two kinds of filtering can be defined in a single profile, and they will act independent of one another.

Filter options can be organized according to the source of the decision:

- Local options: the FortiGate qualifies the email based on local conditions, such as block/allowlists, banned words, or DNS checks using FortiGuard Antispam.

- FortiGuard-based options: the FortiGate qualifies the email based on the score or verdict returned from FortiGuard Antispam.

- Third-party options: the FortiGate qualifies the email based on information from a third-party source (like an ORB list).

Local and FortiGuard block/allowlists can be enabled and combined in a single profile. When combined, the local block/allowlist has a higher priority than the FortiGuard block list during a decision making process. For example, if a client IP address is blocklisted in the FortiGuard server, but you want to override this decision and allow the IP to pass through the filter, you can define the IP address or subnet in a local block/allowlist with the clear action. Because the information coming from the local list has a higher priority than the FortiGuard service, the email will be considered clean.

Some features of this functionality require a subscription to FortiGuard Antispam.

## Protocol comparison between email filter inspection modes

The following table indicates which email filters are supported by their designated inspection modes.

|  | **SMTP** | **POP3** | **IMAP** | **MAPI** |
|---|---|---|---|---|
| Proxy | Yes | Yes | Yes | Yes (1) |
| Flow | Yes | Yes | Yes | No |

**1.** Not available on FortiGate models with 2 GB RAM or less.

The following topics provide information about email filter profiles:

- Configuring an email filter profile on page 2474

- Local-based filters on page 2474

- FortiGuard-based filters on page 2482

- Third-party-based filters on page 2484

- Filtering order on page 2485

- Protocols and actions on page 2487

- Configuring webmail filtering on page 2488

- Spam email header on page 2489

<!-- page 2474 -->

## Configuring an email filter profile

Email filters can be configured to perform spam detection and filtering.

**To configure an email filter profile:**

**1.** Go to *Security Profiles > Email filter* and click *Create New*. **2.** Configure the following settings:

| *Name* | Enter a unique name for the profile. |
|---|---|
| *Comments* | Enter a comment (optional). |
| *Enable spam detection and* *filtering* | Enable/disable spam detection and filtering. |

| *Spam Detection by* *Protocol* | Configure settings for SMTP, POP3, IMAP, and MAPI protocols. See Protocols and actions on page 2487 and Filtering order on page 2485 for more information. |
|---|---|
| *FortiGuard Spam* *Filtering* | The FortiGate consults FortiGuard servers to help identify spammer IP address or emails, known phishing and spam URLs, known spam email checksums, and others. See FortiGuard-based filters on page 2482 for more information. |
| *Local Spam* *Filtering* | Enable and configure local spam filters. See Local-based filters on page 2474 for more information. |

**3.** Click *OK*.

## Local-based filters

There are six types of local spam filters:

- HELO DNS lookup

- Return email DNS check

- Block/allow list

- Banned words*

- Trusted IP addresses*

- MIME header* * These filters can only be configured in the CLI.

<!-- page 2475 -->

By default, HELO DNS and return email DNS checks are done before the block/allow list check. In some situations, such as when configuring a block/allow list to clear an email from performing further filtering, configure the following to give precedence to the block/allow list:

```
config emailfilter profile
    edit <name>
        config smtp
            set local-override enable
        next
    end
end
```

HELO DNS lookup and return email DNS checking are not supported while in flow-based inspection mode. See Inspection mode feature comparison on page 2154.

### HELO DNS lookup

Whenever a client opens an SMTP session with a server, the client sends a HELO command with the client domain name. The FortiGate takes the domain name specified by the client in the HELO and performs a DNS lookup to determine if the domain exists. If the lookup fails, the FortiGate determines that any emails delivered during the SMTP session are spam. The HELO DNS lookup is only available for SMTP traffic.

### Return email DNS check

The FortiGate performs a DNS lookup on the return field. If no such record exists, the email is treated as spam. When return email DNS checking is enabled, the FortiGate takes the domain in the reply-to email address and reply-to domain, and checks the DNS servers to see if there is an A or MX record for the domain. If the domain does not exist, the FortiGate treats the email as spam.

### Block/allow list

Block/allow lists can be made from emails or IP subnets to forbid or allow them to send or receive emails. The following table summarizes the configurable options in a block/allow list.

| **Type** | **Description** | **Pattern** | **Action** |
|---|---|---|---|
| *IP/Netmask* and *IPv6/Netmask* | The FortiGate compares the IP address of the client delivering the email to the addresses in the IP address block/allow list specified in the email filter profile. | The filter is an IP address with a subnet mask. | • *Mark as Reject*: the email is dropped before reaching its destination. |
| **Type** | **Description** | **Pattern** | **Action** |
|  | If a match is found, the FortiGate takes the action configured for the matching block/allow list entry against all delivered email. By default the `hdrip` setting under `config smtp` is disabled. If enabled, the FortiGate checks all the IP addresses in the header of SMTP email against the specified IP address block/allow list. |  | • *Mark as Spam*: the email is allowed through, but it will be tagged with an indicator marking the email as spam. • *Mark as Clear*: the email is allowed to go through to its destination on the assumption that it is not spam. |
| *Recipient Address* | The FortiGate compares the sender email address to the contents of the RCPT TO envelope header and To: mail header to the specified pattern. If a match is found, the FortiGate takes the action configured for the matching block/allow list entry. | • *Wildcard*: the filter is an email address with a wildcard symbol in place of the variable characters (such as **.example.com* or *fred@*.com*). • *Regular Expression*: the filter is a regular expression. For example, *^* *[_a-z0-9-]+(\.[_a-z0-* *9-]+)*@* *(example\|xmple\|examp).* *(com\|org\|net)* can be used to filter based on a number of email domain name combinations. | • *Mark as Spam*: the email is allowed through, but it will be tagged with an indicator marking the email as spam. • *Mark as Clear*: the email is allowed to go through to its destination on the assumption that it is not spam. |

| *Sender Address* | The FortiGate compares the sender email address to the contents of the MAIL FROM envelope header, From: mail header, and Sender: mail header to the specified pattern. If a match is found, the FortiGate takes the action configured for the matching block/allow list entry. |
|---|---|
| *Subject* | The FortiGate compares the sender email address to the contents of the Subject: mail header to the specified pattern. If a match is found, the FortiGate takes the action configured for the matching block/allow list entry. |

<!-- page 2476 -->

<!-- page 2477 -->

### Banned words

When banned word checking is enabled, the FortiGate examines emails for words that appear in the banned word list specified in the email filter profile.

The banned word pattern can be either wildcard or Perl regular expression, which could include part of a word, a whole word, a phrase, multiple words, or multiple phrases.

Each time the banned word filter detects a pattern in an email, it adds the pattern score to the sum of scores for the message. The score is set when creating a new pattern to block content (`set score`). Higher scores indicate more offensive content. If the total score of the discovered banned words in the email exceeds the threshold value set in the email filter profile, then the FortiGate treats the email as spam. The score for each pattern is counted only once, even if that pattern appears many times in the email. The default score for banned word patterns is 10, and the default threshold in the email filter is 10. This means that by default, an email message is blocked by a single match.

For example, if the FortiGate scans an email containing only this sentence: “The score for each word or phrase is counted only once, even if that word or phrase appears many times in the email message.” and the banned word list contains the following patterns:

| **Banned word** **pattern** | **Pattern** **type** | **Assigned** **score** | **Score added to** **sum for entire** **page** | **Comments** |
|---|---|---|---|---|
| word | Wildcard | 20 | 20 | The pattern appears twice, but it is counted once. |
| word phrase | Wildcard | 20 | 0 | Both words appear in the email, but they do not appear together as specified in the pattern. There are no matches. |
| word*phrase | Wildcard | 20 | 20 | A match occurs as long as “word” appears before “phrase” regardless of what is in between them. The pattern appears twice, but it is counted once. |
| mail*age | Wildcard | 20 | 20 | This pattern is a match because “email message” appears in the email. |

The email would be treated as spam if the banned word threshold is set to 60 or less.

**To apply a banned word filter to an email filter profile:**

**1.** Configure the banned words list:

```
config emailfilter bword
    edit 1
        set name "banned"
        config entries
            edit 23
                set pattern-type {wildcard | regexp}
                set pattern <string>
                set score <1 - 99999>
            next
        end
    next
end
```

<!-- page 2478 -->
**2.** Configure the email filter profile:

```
config emailfilter profile
    edit "myBannedWordsProfile"
        set spam-filtering enable
        set options bannedword
        set spam-bword-threshold <0 - 2147483647>
        set spam-bword-table 1
    next
end
```

Once a banned word list is configured in the CLI and applied to an email filter profile, some settings can be edited in the GUI for that particular email filter profile. A banned word profile can be selected, and its *Threshold* (`spam-bword-threshold`) can be edited.

### Trusted IP addresses

When the FortiGate creates a list of trusted IP addresses, any incoming email traffic from these IP address is exempt from having IP-based checks, such as DNSBL, RBL, FortiGuard Antispam service, or locally-defined IP block lists.

If the FortiGate sits behind a company’s mail transfer units, it may be unnecessary to check email IP addresses because they are internal and trusted. In this case, only external IP addresses would be checked. In some cases, external IP addresses may be added to the list if they are known to not be spam sources.

**To configure a trusted IP address list:**

**1.** Define the IP address list:

```
config emailfilter iptrust
    edit 1
        set name "trustedIP"
        config entries
            edit 33
                set addr-type {ipv4 | ipv6}
                set ipv4-subnet <IPv4_classnet>
                set ipv6-subnet <IPv6_network>
            next
        end
    next
end
```

<!-- page 2479 -->
**2.** Add the list to the email filter profile:

```
config emailfilter profile
    edit "email_filter_profile"
        set spam-iptrust-table 1
    next
end
```

### MIME header

This feature filters by the MIME header.

**To configure a MIME header check:**

**1.** Define the header content:

```
config emailfilter mheader
    edit 100
        set name "mheader"
        config entries
            edit 1
                set fieldname <string>
                set fieldbody <string>
                set pattern-type {wildcard | regexp}
                set action {spam | clear}
            next
        end
    next
end
```

**2.** Add the header to the email filter profile:

```
config emailfilter profile
    edit "email_filter_profile"
        set options spamhdrcheck
        set spam-mheader-table 100
    next
end
```

### Configuring a local-based email filter

**To configure a local-based email filter in the GUI:**

**1.** Configure the email filter profile: **a.** Go to *Security Profiles > Email Filter* and click *Create New*, or edit an existing profile. **b.** Select a *Feature set* (*Proxy-based* is used in this example) and enable *Enable spam detection and* *filtering*. **c.** In the *Local Spam Filtering* section, enable the desired filters (*HELO DNS Lookup*, *Return Email DNS* *Check*, *Block/Allow List*).

<!-- page 2480 -->

**d.** In the *Block/Allow List* table, click *Create New*. The *Create Anti-Spam Block/Allow List Entry* pane opens. **e.** Set the *Type* to *IP/Netmask* and enter an *IP/Netmask*. **f.** Select an *Action*.

**g.** Click *OK* to save the block/allow list.

**h.** Click *OK* save the email filter profile. **2.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*, or edit an existing policy. **b.** Set the inspection-mode to *Proxy-based*.

<!-- page 2481 -->

**c.** Enable the *Email Filter* option and select the previously created profile.

**d.** Set *SSL Inspection* to a profile that has deep SSL inspection enabled. Deep inspection is required to filter SMTP, POP3, IMAP, or any SSL/TLS encapsulated protocol. **e.** Configure the other settings as needed. **f.** Click *OK*.

**To configure a local-based email filter in the CLI:**

**1.** Configure a block/allow list:

```
config emailfilter block-allow-list
    edit 1
        set name "myBAL"
        config entries
            edit 1
                set status enable
                set type ip
                set action spam
                set addr-type ipv4
                set ip4-subnet 10.1.100.0 255.255.255.0
            next
        end
    next
end
```

**2.** Configure an email filter profile:

```
config emailfilter profile
    edit "myLocalEmailFilter"
        set spam-filtering enable
        set options spambal spamhelodns spamraddrdns
        config smtp
            set action tag
        end
        set spam-bal-table 1
    next
end
```

<!-- page 2482 -->
**3.** Use the profile in a firewall policy:

```
config firewall policy
    edit 1
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set emailfilter-profile "myLocalEmailFilter"
    next
end
```

## FortiGuard-based filters

The FortiGate consults FortiGuard servers to help identify spammer IP address or emails, known phishing URLs, known spam URLs, known spam email checksums, and others. For more information, refer to the FortiGuard website.

There are five FortiGuard spam filtering options:

- IP address check

- URL check

- Detect phishing URLs in email (requires URL check to be enabled)

- Email checksum check

- Spam submission

FortiGuard-based filters are not supported while in flow-based inspection mode. See Inspection mode feature comparison on page 2154.

### IP address check

The FortiGate queries the FortiGuard Antispam service to determine if the IP address of the client delivering the email is in the block list. If there is a match, the FortiGate treats delivered emails as spam.

The Spam-Spamming.Server category under the Internet Service Database (ISDB) also provides antispam protection, comprising the most recent and active spam IPs based on FortiGuard telemetry. Users may apply this ISDB address group in a firewall policy and specify the mail service to block. However, this category of the ISDB is only a subset of the IPs in the antispam service. For the most comprehensive spam IP reputation protection, use the IP address check feature.

<!-- page 2483 -->

### URL check

The FortiGate submits all URLs that appear in the email body to the FortiGuard service for checking. If a URL exists in the FortiGuard URL block list, the FortiGate treats the email as spam.

### Detect phishing URLs in email

The FortiGate submits all URL hyperlinks that appear in the email body to the FortiGuard service for checking. If a URL exists in the FortiGuard URL phishing list, the FortiGate removes the hyperlink from the message. The URL remains in place, but it is no longer a clickable hyperlink.

### Email checksum check

The FortiGate submits a checksum of each email to the FortiGuard service for checking. If a checksum exists in the FortiGuard checksum block list, the FortiGate treats the email as spam.

### Spam submission

Spam submission is a way to inform the FortiGuard Antispam service of non-spam messages incorrectly marked as spam. When enabled, the FortiGate adds a link to the end of every email marked as spam. Click the link to notify the FortiGuard Antispam service if an email is marked incorrectly.

### Configuring FortiGuard filters

**To configure FortiGuard filters in the GUI:**

**1.** Go to *Security Profiles > Email Filter* and click *Create New*. **2.** Enable *Enable spam detection and filtering*. **3.** In the *FortiGuard Spam Filtering* section, enable the following as needed:

- *IP Address Check*

- *URL Check*

- *Detect Phishing URLs in Email*

- *Email Checksum Check*

- *Spam Submission*

<!-- page 2484 -->

**4.** Click *OK*.

**To configure FortiGuard filters in the CLI:**

```
config emailfilter profile
    edit <name>
        set spam-filtering enable
        set options spamfsip spamfsurl spamfsphish spamfschksum spamfssubmit
    next
end
```

| **Option** | **Description** |
|---|---|
| `spamfsip` | Check email IP addresses |
| `spamfsurl` | Check email content URLs |
| `spamfsphish` | Check email content phishing URLs |
| `spamfschksum` | Check email checksums |
| `spamfssubmit` | Add FortiGuard Antispam spam submission text |

## Third-party-based filters

In addition to local and FortiGuard filters, FortiOS can leverage third-party sources, which are known as DNS-based blackhole lists (DNSBL) or Open Relay Behavior-modification Systems (ORBS). These are maintained lists of IP addresses that have been identified as associated with spamming.

The following example demonstrates how to configure a DNSBL. The `config emailfilter dnsbl` command is used to configure either DNSBL or ORBS.

<!-- page 2485 -->

**To configure a DNSBL:**

**1.** Define the server to get the DNSBL list from:

```
config emailfilter dnsbl
    edit 100
        set name "dnsbl"
        config entries
            edit 1
                set status enable
                set server <IP address or server name>
                set action {reject | spam}
            next
        end
    next
end
```

**2.** Add the DNSBL list to an email filter profile:

```
config emailfilter profile
    edit "email_filter_profile"
        set options spamrbl
        set spam-rbl-table 100
    next
end
```

## Filtering order

The FortiGate checks for spam using various filtering techniques. The filtering order used by the FortiGate depends on which mail protocol is used.

Filters requiring a query to a server and a reply (FortiGuard Antispam service and DNSBL/ORDBL) are run simultaneously. To avoid delays, queries are sent while other filters are running. The first reply to trigger a spam action takes effect as soon as the reply is received.

Each spam filter passes the email to the next if no matches or problems are found. If the action in the filter is *Mark as Spam*, the FortiGate tags the email as spam according to the settings in the email filter profile. If the action in the filter is *Mark as Reject*, the email session is dropped. If the action in the filter is *Mark as Clear*, the email is exempt from any remaining filters. For SMTP and SMTPS, if the action is *Discard*, the email is discarded or dropped.

### SMTP and SMTPS spam filtering order

The FortiGate scans SMTP and SMTPS email for spam in a specific order, which depends on whether or not the local override feature is enabled. This feature is disabled by default, but enabling it gives priority to local spam filters.

You can enable local override (`set local-override`) in an email filter profile to override SMTP or SMTPS remote checks, which includes checks for IP RBL, IP FortiGuard AntiSpam, and HELO DNS with the locally defined antispam block and/or allow lists.

<!-- page 2486 -->

SMTPS spam filtering is available on FortiGates that support SSL content scanning and inspection.

**To configure local override of an antispam filter:**

```
config emailfilter profile
    edit <name>
        set spam-filtering enable
        set options spambal spamfsip spamfsurl spamhelodns spamfsphish
        config smtp
            set local-override {enable | disable}
        end
        set spam-bal-table 1
    next
end
```

| **Local override disabled** | **Local override enabled** |
|---|---|
| **1.** HELO DNS lookup, last hop IP check against ORDBL **2.** Return email DNS check, FortiGuard email checksum check, FortiGuard URL check, FortiGuard IP address check, phishing URLs detection **3.** Last hop IP checks local block/allow list **4.** Envelope address checks local block/allow list **5.** Headers IPs local block/allow list **6.** Headers email address local block/allow list, MIME header checks based on local list of patterns (`mheader`) **7.** Banned words (subject first, then body) based on local block/allow list (`bword`) | **1.** Last hop IP checks local block/allow list **2.** Envelope address checks local block/allow list **3.** Headers IPs local block/allow list, MIME header checks based on local list of patterns (`mheader`) **4.** Headers email address local block/allow list **5.** Banned words (subject first, then body) based on local list of patterns (`bword`) **6.** HELO DNS lookup, last hop IP check against ORDBL **7.** Return email DNS check, FortiGuard email checksum check, FortiGuard URL check, FortiGuard IP address check, phishing URLs detection |

### IMAP, IMAPS, POP3, and POP3S spam filtering order

The FortiGate scans IMAP, IMAPS, POP3, and POP3S email for spam in the following order:

**1.** MIME headers check, email address block/allow list check **2.** Banned word check on email subject **3.** IP block/allow list check **4.** Banned word check on email body **5.** Return email DNS check, FortiGuard email checksum check, FortiGuard URL check, DNSBL and ORDBL checks

<!-- page 2487 -->

IMAPS and POP3S spam filtering are available on FortiGates that support SSL content scanning and inspection.

## Protocols and actions

In an email filter profile, there are options to configure settings for SMTP, POP3, IMAP, and MAPI protocols. For each protocol, you can set an action to either discard (block), tag, or pass the log for that protocol. The action options vary per protocol. For the tag action, the spam email can be tagged with configured text in the subject or header.

Some IMAP clients, such as Outlook Express and Mozilla Thunderbird, do not update the message subject when it is different from the IMAP envelope and the body. As a result, subjects are not tagged in the email list, but they are still tagged in the preview pane.

MAPI is only configurable in the CLI and with the proxy feature set.

**To configure protocols in an email filer:**

```
config emailfilter profile
    edit <name>
        set feature-set {flow | proxy}
        set spam-filtering enable
        set options {bannedword spambal spamfsip spamfssubmit spamfschksum spamfsurl spamhelodns
spamraddrdns spamrbl spamhdrcheck spamfsphish}
        config smtp
            set log-all {enable | disable}
            set action {pass | tag | discard}
            set tag-type {subject | header | spaminfo}
            set tag-msg <string>
            set hdrip {enable | disable}
            set local-override {enable | disable}
        end
        config imap
            set log-all {enable | disable}
            set action {pass | tag}
            set tag-type {subject | header | spaminfo}
            set tag-msg <string>
        end
        config pop3
            set log-all {enable | disable}
            set action {pass | tag}
            set tag-type {subject | header | spaminfo}
            set tag-msg <string>
        end
        config mapi
            set log-all {enable | disable}
            set action {pass | discard}
        end
    next
end
```

<!-- page 2488 -->
| `options ...` | The following options are available: • bannedword: content block. • spambal: block/allow list. • spamfsip: email IP address FortiGuard antispam block list check. • spamfssubmit: add FortiGuard antispam spam submission text. • spamfschksum: email checksum FortiGuard antispam check. • spamfsurl: email content URL FortiGuard antispam check. • spamhelodns: email HELO/EHLO domain DNS check. • spamraddrdns: email return address DNS check. • spamrbl: email DNSBL and ORBL check. • spamhdrcheck: email MIME header check. • spamfsphish: email content phishing URL FortiGuard antispam check. |
|---|---|
| `tag-type {subject \| header` `\| spaminfo}` | Set the tag type: • subject: prepend text to the spam email subject. • header: append a user-defined MIME header to the spam email. • spaminfo: append spam information to the spam email header. |
| `tag-msg <string>` | Subject text or header added to the spam email. |
| `hdrip {enable \| disable}` | Enable/disable SMTP email header IP checks for spamfsip, spamrbl, and spambal filters. |
| `local-override {enable \|` `disable}` | Enable/disable local filter to override SMTP remote check result. |

For more information, see config emailfilter profile in the FortiOS CLI Reference.

## Configuring webmail filtering

You can configure an email filter to detect and log emails sent by Gmail and Hotmail. These interfaces do not use standard email protocols (SMTP, POP3, or IMAP) and use HTTPS instead. However, you can still configure the email filter to detect emails that pass through the FortiGate.

The FortiGate only detects and logs the emails, it does not discard or tag them.

<!-- page 2489 -->

**To configure webmail filtering:**

```
config emailfilter profile
    edit <name>
        set spam-filtering enable
        config msn-hotmail
            set log-all enable
        end
        config gmail
            set log-all enable
        end
    next
end
```

## Spam email header

The following headers may be added to the x-spaminfo field of email headers:

| **Header** | **Description** |
|---|---|
| `ipbal, path block/allow ip` `<IP address>` | IP address is contained in the local block/allow list |
| `dnsbl, path block/allow ip` `<IP address>` | Email is contained in configured third-party DNS-based blackhole lists (DNSBL), or Open Relay Behavior-modification Systems (ORBS). |
| `FortiGuard-AntiSpam ip,` `path block/allow ip` `<IP address>` | IP address is contained in the FortiGuard antispam block/allow list. |
| `FortiGuard-AntiSpam ase,` | FortiGuard antispam match (may match using: email checksum, URL check, phishing URL, and others). |
| `email-address, no.<INT>` `pattern matched` | Email address is contained in the local block/allow list. |
| `mime-header, no.<INT>` `pattern matched` | MIME header contains a match for a configured pattern. |
| `bannedword, <listid-hexnum` `hexnum ... hexnum>` `bannedword, <hexnum hexnum` `... hexnum>` | Email contains one or more words listed in the local banned word list. |
| `helo-dns` | Whenever a client opens an SMTP session with a server, the client sends an HELO command with the client domain name. The FortiGate takes the domain name specified by the client in the HELO and performs a DNS lookup to determine if the domain exists. If the lookup fails, the FortiGate determines that any emails delivered during the SMTP session are spam. |
| `return-email, domain <domain` `name> has neither MX` `nor A record` | FortiGate performs a DNS lookup on the return field. If no such record exists, the email is treated as spam. |
| **Header** | **Description** |
| `return-email, domain name` `<domain name> has` `invalid syntax` | Invalid return email domain name. |
| `return-email, DNS request` `error for domain` `<domain name>` | Error when resolving domain name. |

<!-- page 2490 -->
