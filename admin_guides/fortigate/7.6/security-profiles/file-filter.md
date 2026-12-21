---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Security Profiles"
title: "File filter"
pages: [2463, 2472]
---

# File filter

<!-- page 2463 -->

A file filter can be configured to control the flow of different types of files passing through FortiGate. This is done by setting up rules that specify which file types are allowed or blocked. The file filter can be applied directly to firewall policies and supports various traffic protocols in proxy or flow mode. The feature set setting

<!-- page 2464 -->

(proxy or flow) in the file filter profile must match the inspection mode setting (proxy or flow) in the associated firewall policy. For example, a flow-based file filter profile must be used with a flow-based firewall policy.

Prior to FortiOS 6.4.1, file filter was embedded in the web filter, email filter, SSH inspection, and CIFS profiles.

| **Protocol** | **Proxy** **mode** | **Flow** **mode** |
|---|---|---|
| CIFS | Yes | Yes |
| FTP | Yes | Yes |
| HTTP | Yes | Yes |
| IMAP | Yes | Yes |
| MAPI | Yes | No |
| POP3 | Yes | Yes |
| SMTP | Yes | Yes |
| SSH | Yes | No |

File filtering is based only on the file type (file meta data) and not on file size or content. A DLP dictionary, sensor, and profile would need to be configured to block files based on size or content, such as SSN numbers, credit card numbers, or regular expressions (see Basic DLP settings on page 2547 for more information).

The following options can be configured in a file filter profile:

| **GUI option** | **CLI option** | **Description** |
|---|---|---|

> **Basic profile settings**

| *Name* | `name <string>` | Enter a unique name for the profile. |
|---|---|---|
| *Comments* | `comment <var-string>` | Enter a comment (optional). |
| *Scan archive contents* | `scan-archive-contents` `{enable \| disable}` | Enable to scan archive contents. |
| *Feature set* | `feature-set {flow \| proxy}` | Select the feature set for the profile. The feature set mode must match the inspection mode used in the associated firewall policy. • *Flow-based* • *Proxy-based* If the *Feature set* option is not visible in the GUI, enter the following in the CLI: `config system settings` `set gui-proxy-inspection enable` `end` |
| **GUI option** | **CLI option** | **Description** |
| n/a | `log {enable \| disable}` | Enable to use file filter logging. This setting is enabled by default. |
| n/a | `extended-log {enable \|` `disable}` | Enable to use file filter extended logging. This setting is disabled by default. |
| n/a | `replacemsg-group <string>` | Set a replacement message group. |

> **File filter rule settings**

| *Name* | `name <string>` | Enter a unique name for the rule. |
|---|---|---|
| *Comments* | `comment <var-string>` | Enter a comment (optional). |
| *Protocols* | `protocol {option1},` `{option2}, ...` | Set the protocols to apply to the rule. By default, all protocols are configured: CIFS, FTP, HTTP, IMAP, POP3, and SMTP in flow mode. Additionally, MAPI and SSH are configured by default in proxy mode. |
| *Traffic* | `direction {incoming \|` `outgoing \| any}` | Set the traffic direction: • *Incoming*/`incoming`: match files transmitted in the session's reply direction. • *Outgoing*/`outgoing`: match files transmitted in the session's originating direction. • *Both*/`any`: match files transmitted in the session's originating and reply directions. |
| *Password-protected only* | `password-protected {yes \|` `any}` | Enable (`yes`) to match password- protected files. If the setting is not enabled, any file is matched. |
| *File types* | `file-type <name1>, <name2>,` `...` | Select the file type. See Supported file types on page 2470 for the list of available options. |
| *Action* | `action {log-only \| block}` | Set the action to take for a matched file: • *Monitor*/`log-only`: allow the content and write a log message. • *Block*/`block`: block the content and write a log message. |

<!-- page 2465 -->

## Configuring a file filter profile

In this example, a flow-based file filter is created that has two rules.

- Rule 1: applied to HTTP, FTP, SMTP, IMAP, POP3, and CIFS to monitor any matched .NET, 7-Zip, ActiveMime, ARJ, ASPack, AVI, Base64, Windows batch, BinHex, BMP, Bzip, and Bzip2 files transmitted in

<!-- page 2466 -->

the session's originating and reply directions.

- Rule 2: applied to HTTP, FTP, SMTP, IMAP, POP3, and CIFS to block any matched SIS, TAR. TIFF, torrent, UPX, UUE, WAV, WMA. ZAR archive, XZ, and ZIP files transmitted in the session's originating direction.

**To configure a file filter in the GUI:**

**1.** Configure the filter profile: **a.** Go to *Security Profiles > File Filter* and click *Create New*. **b.** Enter a name. **c.** Set the *Feature set* to *Flow-based*. **d.** In the *Rules* table, click *Create New*. **e.** Configure rule 1 as follows:

| **Name** | r1 |
|---|---|
| **Protocols** | HTTP, FTP, SMTP, IMAP, POP3, CIFS |
| **Traffic** | Both |
| **Password-protected only** | Deselect |
| **File types** | .net, 7z, activemime, arj, aspack, avi, base64, bat, binhex, bmp, bzip, bzip2 |
| **Action** | Monitor |

**f.** Click *OK* to save the rule. **g.** In the *Rules* table, click *Create New* and configure rule 2 as follows:

| **Name** | r2 |
|---|---|
| **Protocols** | HTTP, FTP, SMTP, IMAP, POP3, CIFS |
| **Traffic** | Outgoing |
| **Password-protected only** | Deselect |
| **File types** | sis, tar, tiff, torrent, upx, uue, wav, wma, xar, xz, zip |
| **Action** | Block |

<!-- page 2467 -->

**h.** Click *OK* to save the rule. **i.** Click *OK* to save the filter profile.

**2.** Apply the filter to a policy: **a.** Go to *Policy & Objects > Firewall Policy* and edit an existing policy or create a new one. **b.** In the *Security Profiles* section, enable *File Filter*. **c.** Select the filter from the dropdown box (*test*). **d.** Configure the other settings as needed. **e.** Click *OK*.

<!-- page 2468 -->

**To configure a file filter in the CLI:**

**1.** Configure the file filter profile:

```
config file-filter profile
    edit "test"
        set comment ''
        set feature-set flow
        set replacemsg-group ''
        set log enable
        set scan-archive-contents enable
        config rules
            edit "r1"
                set comment ''
                set protocol http ftp smtp imap pop3 cifs
                set action log-only
                set direction any
                set password-protected any
                set file-type ".net" "7z" "activemime" "arj" "aspack" "avi" "base64" "bat"
"binhex" "bmp" "bzip" "bzip2"
            next
            edit "r2"
                set comment ''
                set protocol http ftp smtp imap pop3 cifs
                set action block
                set direction outgoing
                set password-protected any
                set file-type "sis" "tar" "tiff" "torrent" "upx" "uue" "wav" "wma" "xar" "xz"
"zip"
            next
        end
    next
end
```

**2.** Apply the filter to a policy:

```
config firewall policy
    edit 1
        set name "filefilter-policy"
        set srcintf "port10"
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set profile-protocol-options "protocol"
        set ssl-ssh-profile "protocols"
        set file-filter-profile "test"
        set auto-asic-offload disable
        set np-acceleration disable
        set nat enable
    next
end
```

<!-- page 2469 -->
**To view file filter logs in the GUI:**

**1.** Go to *Log & Report > Security Events*. **2.** Select the *File Filter* card.

**To view file filter logs in the CLI:**

```
# execute log filter category utm-file-filter
# execute log display
```

### Log samples

```
date=2020-04-21 time=17:04:02 logid="1900064000" type="utm" subtype="file-filter" eventtype="file-
filter" level="warning" vd="root" eventtime=1587513843211612684 tz="-0700" policyid=1
sessionid=1751 srcip=10.1.100.22 srcport=57382 srcintf="port21" srcintfrole="undefined"
dstip=172.16.200.44 dstport=445 dstintf="port23" dstintfrole="undefined" proto=6 service="CIFS"
profile="filefilter" direction="incoming" action="blocked" rulename="1"
filename="sample\\putty.exe" filesize=454656 filetype="exe" msg="File was blocked by file filter."
date=2020-04-21 time=17:03:54 logid="1900064000" type="utm" subtype="file-filter" eventtype="file-
filter" level="warning" vd="root" eventtime=1587513834376811325 tz="-0700" policyid=1
sessionid=1742 srcip=10.1.100.22 srcport=36754 srcintf="port21" srcintfrole="undefined"
dstip=172.16.200.44 dstport=22 dstintf="port23" dstintfrole="undefined" proto=6 service="SSH"
subservice="SCP" profile="filefilter" direction="incoming" action="blocked" rulename="1"
filename="test.pdf" filesize=571051 filetype="pdf" msg="File was blocked by file filter."
date=2020-04-21 time=17:00:30 logid="1900064000" type="utm" subtype="file-filter" eventtype="file-
filter" level="warning" vd="root" eventtime=1587513630482716465 tz="-0700" policyid=1
sessionid=1684 srcip=10.1.100.22 srcport=58524 srcintf="port21" srcintfrole="undefined"
dstip=172.16.200.44 dstport=143 dstintf="port23" dstintfrole="undefined" proto=6 service="IMAP"
profile="filefilter" direction="incoming" action="blocked" from="pc4user1@qa.fortinet.com"
to="pc4user2@qa.fortinet.com" recipient="pc4user2" subject="QA Test" rulename="1"
filename="test.JPG" filesize=48079 filetype="jpeg" msg="File was blocked by file filter."
date=2020-04-21 time=16:59:58 logid="1900064000" type="utm" subtype="file-filter" eventtype="file-
filter" level="warning" vd="root" eventtime=1587513598866551739 tz="-0700" policyid=1
sessionid=1674 srcip=10.1.100.22 srcport=39854 srcintf="port21" srcintfrole="undefined"
dstip=172.16.200.44 dstport=110 dstintf="port23" dstintfrole="undefined" proto=6 service="POP3"
profile="filefilter" direction="incoming" action="blocked" from="pc4user1@qa.fortinet.com"
to="pc4user2@qa.fortinet.com" recipient="pc4user2" subject="QA Test" rulename="1"
filename="test.JPG" filesize=48079 filetype="jpeg" msg="File was blocked by file filter."
date=2020-04-21 time=16:58:31 logid="1900064000" type="utm" subtype="file-filter" eventtype="file-
filter" level="warning" vd="root" eventtime=1587513511516745955 tz="-0700" policyid=1
sessionid=1619 srcip=10.1.100.22 srcport=53144 srcintf="port21" srcintfrole="undefined"
dstip=172.16.200.44 dstport=25 dstintf="port23" dstintfrole="undefined" proto=6 service="SMTP"
profile="filefilter" direction="outgoing" action="blocked" from="pc4user1@qa.fortinet.com"
to="pc4user2@qa.fortinet.com" sender="pc4user1@qa.fortinet.com"
recipient="pc4user2@qa.fortinet.com" subject="QA Test" rulename="1" filename="test.PNG"
filesize=65173 filetype="png" msg="File was blocked by file filter."
date=2020-04-21 time=16:58:14 logid="1900064000" type="utm" subtype="file-filter" eventtype="file-
filter" level="warning" vd="root" eventtime=1587513494608988795 tz="-0700" policyid=1
sessionid=1605 srcip=10.1.100.22 srcport=43186 srcintf="port21" srcintfrole="undefined"
dstip=172.16.200.44 dstport=21 dstintf="port23" dstintfrole="undefined" proto=6 service="FTP"
profile="filefilter" direction="incoming" action="blocked" rulename="1" filename="index.html"
filesize=21 filetype="html" msg="File was blocked by file filter."
```

<!-- page 2470 -->
## Supported file types

File filter allows the FortiGate to block files passing through based on file type based on the file's meta data only, and not on file size or file content. A DLP profile must be configured to block files based on size or content, such as SSN numbers, credit card numbers, or regexp.

The following file types are supported in file filter and DLP profiles:

| **Type** | **Description** |
|---|---|
| .net | Match .NET files. |
| 7z | Match 7-zip files. |
| activemime | Match activemime files. |
| arj | Match arj compressed files. |
| aspack | Match aspack files. |
| avi | Match avi files. |
| base64 | Match base64 files. |
| bat | Match Windows batch files. |
| binhex | Match binhex files. |
| bmp | Match bmp files. |
| bzip | Match bzip files. |
| bzip2 | Match bzip2 files. |
| c/cpp | Match c/cpp files. |
| cab | Match Windows cab files. |
| chm | Match Windows compiled HTML help files. |
| **Type** | **Description** |
| class | Match class files. |
| cod | Match cod files. |
| crx | Match Chrome extension files. |
| dll | Match dll files. |
| dmg | Match Apple disk image files. |
| elf | Match elf files. |
| exe | Match Windows executable files. |
| flac | Match flac files. |
| fsg | Match fsg files. |
| genscript | Match generic script files. |
| gif | Match gif files. |
| gzip | Match gzip files. |
| hlp | Match Windows help files. |
| hta | Match hta files. |
| html | Match html files. |
| hwp | Match hwp files. |
| iso | Match ISO archive files. |
| jad | Match jad files. |
| javascript | Match javascript files. |
| jnlp | Match jnlp files. Only supported in proxy inspection mode. |
| jpeg | Match jpeg files. |
| lzh | Match lzh compressed files. |
| lzip | Match lzip files. |
| mach-o | Match Mach object files. |
| mime | Match mime files. |
| mov | Match mov files. |
| mp3 | Match mp3 files. |
| mpeg | Match mpeg files. |
| msi | Match Windows Installer msi files. |
| msoffice | Match legacy MS-Office files. doc, ppt, and xls. |
| **Type** | **Description** |
| msofficex | Match MS-Office XML files. docm, docx, pptm, pptx, xlsm, and xlsx. |
| pdf | Match Acrobat PDF files. |
| petite | Match petite files. |
| pfile | Match pfile files. |
| png | Match png files. |
| python | Match python files. |
| rar | Match rar archives. |
| registry | Match registry files. |
| rm | Match rm files. |
| rpm | Match rpm files. |
| shellscript | Match shell script files. |
| sis | Match sis files. |
| sylk | Match Microsoft symbolic link files. |
| tar | Match tar files. |
| tiff | Match tiff files. |
| torrent | Match torrent files. |
| unknown* | Match unknown files |
| upx | Match upx files. |
| uue | Match uue files. |
| wasm | Match WebAssembly files. |
| wav | Match wav files. |
| wma | Match wma files. |
| xar | Match xar archive files. |
| xz | Match xz files. |
| zip | Match zip files. |

<!-- page 2471 -->

<!-- page 2472 -->

* This file type is only available in DLP profiles.
