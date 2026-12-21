---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Security Profiles"
title: "Video filter"
pages: [2692, 2707]
---

# Video filter

<!-- page 2692 -->

The video filter profile can be used to filter YouTube videos based on several criteria, including: FortiGuard categories, video titles, video descriptions, and channel IDs. These criteria provide a more granular override of a single channel, user, or video. The video filter profile is currently supported in proxy-based policies and requires SSL deep inspection. The FortiGuard Video filtering service is based on a valid FortiGuard web filter license.

<!-- page 2693 -->

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 133 for more information.

## Configuring a video filter profile

In the GUI (*Security Profiles > Video Filter > Video Filter Profile*), four types of filters can be created on the *New* *Video Filter Profile* page: *Category*, *Title*, *Description*, and *Channel*.

When adding a *Category* type filter, the various FortiGuard categories, including *Any*, can be set to allow, monitor, or block videos in those categories. See Filtering based on FortiGuard categories on page 2694 for a detailed example and explanation of how the WAD daemon inspects videos.

The *Title* and *Description* type filters can be used to filter video based on keywords. See Configuring a video filter keyword list on page 2703 for more information. When a video’s title or description matches a defined keyword, the video filter will take the corresponding action of allow, monitor, or block. See Filtering based on title on page 2701 and Filtering based on description on page 2702 for detailed examples.

The *Channel* type filter can be used to filter all or specific YouTube channels. When a video matches a YouTube channel, the video filter will take the corresponding action of allow, monitor, or block. See Filtering based on YouTube channel on page 2698 for a detailed example.

Users can prioritize configured filters within the video filter profiles based on their sequence order. To change the sequence order, drag the selected filter to the desired position. An implicit rule within the video filter profile is set to *Allow*. If a video does not match any of the other filters, it will be subject to this implicit rule and allowed to pass through.

**To configure a video filter profile:**

```
config videofilter profile
    edit <name>
        config filters
            edit <id>
                set type {category* | channel | title | description}
                set log {enable* | disable}
                set action {allow | block | monitor*}
            next
        end
    next
end
```

The default values are marked with an asterisk (`*`).

## YouTube API key

The YouTube API key is required when filtering by a:

- YouTube video title

- YouTube video description

- YouTube channel in conjunction with filtering based on FortiGuard categories

<!-- page 2694 -->

**To configure the YouTube API key in the GUI:**

**1.** Go to *Security Profiles > Video Filter* and select the *Video Filter Settings* tab. **2.** Click the *+* to add an API key. **3.** Click *OK*.

**To configure the YouTube API key in the CLI:**

```
config videofilter youtube-key
    edit <id>
        set key <string>
    next
end
```

## Filtering based on FortiGuard categories

Video filtering is only proxy-based and uses the WAD daemon to inspect the video in four phases:

**1.** When the WAD receives a video query from a client, it extracts the video ID (`vid`) and tries to check the category and channel from the local cache. **2.** If there is no match from the local cache, it connects to the FortiGuard video rating server to query the video category. **3.** If the FortiGuard rating fails, it uses the `videofilter.youtube-key` to communicate with the Google API server to get its category and channel ID. This is the API query setting and it requires the user’s own YouTube API key string. This configuration is optional. **4.** If all steps fail to match the video, the WAD calls on the IPS engine to match the video ID and channel ID from the application signature database.

The FortiGuard anycast service must be enabled to use this feature.

In this example, a new video filter profile is created to block the Knowledge category.

**To configure a video filter based on FortiGuard categories in the GUI:**

**1.** Create the video filter profile: **a.** Go to *Security Profiles > Video Filter*, select the *Video Filter Profile* tab, and click *Create new*. **b.** Enter a name (*category_filter*). **c.** Create the filter: **i.** In the *Filters* table, click *Create new*. **ii.** Set the *Type* to the *Category*. **iii.** Set the *Action* to *Block*. **iv.** Set the *Category* to *Knowledge*.

<!-- page 2695 -->

**v.** Click *OK* to save the filter. **d.** Click *OK* to save the video filter profile. **2.** Create the firewall policy: **a.** Enter the following:

| **Incoming Interface** | port2 |
|---|---|
| **Outgoing Interface** | port1 |
| **Source** | All |
| **Destination** | All |
| **Service** | All |
| **Inspection Mode** | Proxy-based |
| **NAT** | Enable |
| **Video Filter** | Enable and select *category_filter* |
| **Application Control** | Enable and select *default* |
| **SSL Inspection** | deep-inspection |
| **Log Allowed Traffic** | All Sessions |

**b.** Configure the other settings as needed and click *OK*.

**To configure a video filter based on FortiGuard categories in the CLI:**

**1.** Create the video filter profile:

```
config videofilter profile
    edit "category_filter"
        config filters
            edit 1
                set type category
                set category "4"
                set action block
                set log enable
            next
        end
    next
end
```

**2.** Create the firewall policy:

```
config firewall policy
    edit 10
        set name "client_yt_v4"
        set srcintf "port2"
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set application-list "default"
        set videofilter-profile "category_filter"
        set logtraffic all
        set nat enable
    next
end
```

<!-- page 2696 -->
### Verifying that the video is blocked

When a user browses to YouTube and selects a video based in the Knowledge category, a replacement message will appear (see Example 3: blocking the video based on FortiGuard category on YouTube for an example replacement message). On the FortiGate, verify the forward traffic and web filter logs.

**Sample forward traffic log:**

```
2: date=2023-12-05 time=09:05:32 eventtime=1701796727673178582 tz="-0800" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.1.100.11 srcport=50568
srcintf="port2" srcintfrole="undefined" dstip=142.251.179.93 dstport=443 dstintf="port1"
dstintfrole="undefined" srccountry="United States" dstcountry="United States" sessionid=480384
proto=6 action="client-rst" policyid=1 policytype="policy" poluuid="f4fe48a4-938c-51ee-8856-
3e84e3b24af4" policyname="client_yt_v4" service="HTTPS" trandisp="snat" transip=172.16.200.1
transport=50568 appcat="unknown" applist="default" duration=821 sentbyte=303404 rcvdbyte=3601568
sentpkt=1824 rcvdpkt=2688 wanin=3493278 wanout=201892 lanin=126344 lanout=3493868
utmaction="block" countweb=2 countapp=3 sentdelta=0 rcvddelta=0 utmref=65514-4674
```

**Sample web filter log:**

```
1: date=2023-12-05 time=09:05:37 eventtime=1701795937361806440 tz="-0800" logid="0347013664"
type="utm" subtype="webfilter" eventtype="videofilter-category" level="warning" vd="root"
msg="Video category is blocked." policyid=1 poluuid="f4fe48a4-938c-51ee-8856-3e84e3b24af4"
sessionid=480384 srcip=10.1.100.11 dstip=142.251.179.93 srcport=50568 dstport=443 srcintf="port2"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 httpmethod="POST"
service="HTTPS" action="blocked" videoinfosource="FortiGuard" profile="category_filter"
videoid="hG-rVFM62J4" videocategoryid=4 videocategoryname="Knowledge" hostname="www.youtube.com"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KH"
referralurl="https://www.youtube.com/results?search_query=udemy"
url="https://www.youtube.com/youtubei/v1/player?key=AIzaSyAO_FJ2SlqU8Q4STEHLGCilw_Y9_
11qcW8&prettyPrint=false"
```

<!-- page 2697 -->
### Troubleshooting and debugging

**To verify if the FortiGuard video filtering license is valid:**

```
# get system fortiguard
fortiguard-anycast
                    : enable
fortiguard-anycast-source: fortinet
protocol
                    : https
port
                    : 443
...
webfilter-license
                    : Contract
webfilter-expiration: Mon Oct 28 2024
...
```

**To verify the WAD worker is running:**

```
# diagnose test app wad 1000
Process [0]: WAD manager type=manager(0) pid=232 diagnosis=yes.
Process [1]: type=worker(2) index=0 pid=294 state=running
              diagnosis=no debug=enable valgrind=supported/disabled
...
Process [6]: type=YouTube-filter-cache-service(9) index=0 pid=290 state=running
              diagnosis=no debug=enable valgrind=unsupported/disabled
...
```

**To display and debug video filter cache:**

```
# diagnose test app wad ?
....
        321:
              Display Video Filter Cache stats.
        322:
              Reset Video Filter Cache stats.
        323:
              Flush Video Filter Cache entries.
        324:
              Display Video Filter module stats.
        325:
              Request category list from Youtube API.
        326:
              Display FTGD agent module stats.
        327:
              Reset FTGD agent module stats.
        328:
              Toggle Video Filter Cache Check.
        329:
              Toggle Video Filter FTGD Query.
        330:
              Toggle Video Filter API Check.
```

**To enable real-time WAD debugs:**

```
# diagnose wad debug enable level verbose
# diagnose wad debug enable category video
# diagnose debug enable
```

<!-- page 2698 -->
**Sample output**

```
[p:274][s:8754][r:186] wad_http_req_exec_video_filter_check(167): hreq=0x7f1184f288e0, check video
filter check videofilter
[p:274][s:8754][r:186] wad_vf_req_submit(1869): node=0x7f1186694640, ctx=0x7f118502d1f8, youtube_
channel_filter_id=0
[p:274][s:8754][r:186] wad_vf_match_pattern_cb(1551): ctx=0x7f118502d1f8 matched type video
[p:274][s:8754][r:186] wad_vf_extract_video_id(297): str='v=EAyo3_zJj5c', start='v=', end='&'
[p:274][s:8754][r:186] wad_vf_extract_video_id(297): str='v=EAyo3_zJj5c', start='v=', end=''
[p:274][s:8754][r:186] wad_vf_extract_video_id(322): video-id: start=2, end=13
[p:274][s:8754][r:186] wad_vf_sync_task_trigger_async_task(1602): extracted vid=EAyo3_zJj5c
ctx=0x7f118502d1f8
[p:274][s:8754][r:186] wad_vf_sync_task_trigger_async_task(1622): video filter ctx=0x7f118502d1f8
creates new task=0x7f118657e7a0
[p:274][s:8754][r:186] wad_vfc_client_lookup(159): oid=15194313278609724406
[p:274][s:8754][r:186] wad_vfc_core_lookup(277): youtube-filter-cache core(0x7f11864d2078) found
the item!
[p:274][s:8754][r:186] wad_vfc_client_lookup(174): local lookup: ret=0 result=hit, hit_cnt=51
local hit item, item's value:
  oid=15194313278609724406
  vid="EAyo3_zJj5c"
  category="4"
  title="Youtube Data API V3 Video Search Example"
  channel="UCR6d0EiC3G4WA8-Rqji6a8g"
  desc(first 100 characters)="Youtube Data API V3 Video Search Example
Welcome Folks My name is Kiki and Welcome to Coding Shik......"
[p:274][s:8754][r:186] wad_vf_task_proc_cache_resp(1048): vf filter cache hit, item=0x7f116dacc060
[p:274][s:8754][r:186] wad_vf_async_task_run(1491): end of async task ret=0
[p:274][s:8754][r:186] wad_vf_sync_task_proc_async_result(1686): task=0x7f118657e7a0
item=0x7f116dacc060
[p:274][s:8754][r:186] wad_vf_sync_task_proc_async_result(1721): ctx(0x7f118502d1f8) channel
UCR6d0EiC3G4WA8-Rqji6a8g not match
[p:274][s:8754][r:186] wad_vf_sync_task_proc_async_result(1733): ctx(0x7f118502d1f8) category
result is block
[p:274][s:8754][r:186] wad_vfc_client_add(230): oid=15194313278609724406
```

## Filtering based on YouTube channel

Video filtering can be configured to filter any or specific YouTube channels. When a video matches a YouTube channel, the video will take the corresponding action of allow, monitor, or block. Video filtering is only supported in proxy-based inspection mode, and deep inspection must be enabled in the firewall policy.

The YouTube API key must be configured when using this feature in conjunction with filtering based on FortiGuard categories. See YouTube API key for more information.

<!-- page 2699 -->

Videos are filtered based on their sequence order, which could allow for specific categorization. A category can be blocked, but certain channels within that category can be allowed. If no match is found, then the video will be subjected to an implicit rule and allowed to pass through See Basic configuration for an example.

### Identifying the YouTube channel ID

The following table lists how to identify the YouTube channel ID based on different YouTube video URLs formats:

| **Video URL** | **Channel ID** |
|---|---|
| www.youtube.com/channel/<channel- id> | <channel-id> indicates the ID for the channel. |
| www.youtube.com/user/<user-id> | Open the page source and locate: `<meta itemprop="channelId" content="<channel-id>">` <channel-id> indicates the channel ID for the user page. |
| www.youtube.com/watch?v=<string> | Open the page source and locate: `<meta itemprop="channelId" content="<channel-id>">` <channel-id> indicates the channel ID for the video. |

### Basic configuration

In this example, the Knowledge category in the video filter is configured to be blocked. The YouTube channel filter list is configured with the action set to monitor, which effectively creates an allowlist. The Fortinet YouTube channel ID UCJHo4AuVomwMRzgkA5DQEOA is allowed. This example uses the category_filter video filter profile and client_yt_v4 firewall policy configured in Filtering based on FortiGuard categories on page 2694.

**To configure a video filter based on a YouTube channel in the GUI:**

**1.** Go to *Security Profiles > Video Filter*, select the *Video Filter Profile* tab, and edit *channel_filter*. **2.** In the *Filters* table, click *Create new*. **3.** Set the *Type* to the *Channel*. **4.** Set the *Action* to *Monitor*. **5.** Set the *Channel* to *Specify* and enter the *Channel ID*, *UCJHo4AuVomwMRzgkA5DQEOA*. **6.** Click *OK* to save the filter. **7.** Click *OK* to save the video filter profile.

<!-- page 2700 -->

**To configure a video filter based on a YouTube channel in the CLI:**

```
config videofilter profile
    edit "category_filter"
        config filters
            edit 2
                set type channel
                set channel "UCJHo4AuVomwMRzgkA5DQEOA"
                set action monitor
                set log enable
            next
        end
    next
end
```

### Verifying the configuration

Perform a search from a client for a video on YouTube that falls under the Knowledge category, such as any video from the Udemy channel. The result is a blocked video. However, searching for a video from the Fortinet YouTube channel results in an accessible video.

**Sample logs:**

```
1: date=2023-12-13 time=09:33:20 eventtime=1702488800873289004 tz="-0800" logid="0347013664"
type="utm" subtype="webfilter" eventtype="videofilter-category" level="warning" vd="root"
msg="Video category is blocked." policyid=1 poluuid="f4fe48a4-938c-51ee-8856-3e84e3b24af4"
sessionid=33099 srcip=13.13.13.13 dstip=108.177.98.136 srcport=58844 dstport=443 srcintf="port2"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 httpmethod="POST"
service="HTTPS" action="blocked" videoinfosource="FortiGuard" profile="category_filter"
videoid="hG-rVFM62J4" videocategoryid=4 videocategoryname="Knowledge" hostname="www.youtube.com"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KH"
referralurl="https://www.youtube.com/results?search_query=udemy"
url="https://www.youtube.com/youtubei/v1/player?key=AIzaSyAO_FJ2SlqU8Q4STEHLGCilw_Y9_
11qcW8&prettyPrint=false"
2: date=2023-12-13 time=09:30:29 eventtime=1702488629127408526 tz="-0800" logid="0348013681"
type="utm" subtype="webfilter" eventtype="videofilter-channel" level="notice" vd="root" msg="Video
channel is monitored." policyid=1 poluuid="f4fe48a4-938c-51ee-8856-3e84e3b24af4" sessionid=32740
srcip=13.13.13.13 dstip=142.251.211.238 srcport=58685 dstport=443 srcintf="port2"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 httpmethod="POST"
service="HTTPS" action="passthrough" videoinfosource="API" profile="category_filter"
videoid="PZzW7rYMUJw" videochannelid="UCJHo4AuVomwMRzgkA5DQEOA" hostname="www.youtube.com"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KH"
referralurl="https://www.youtube.com/watch?v=PZzW7rYMUJw"
url="https://www.youtube.com/youtubei/v1/player?key=AIzaSyAO_FJ2SlqU8Q4STEHLGCilw_Y9_
11qcW8&prettyPrint=false"
```

<!-- page 2701 -->
## Filtering based on title

Video filtering can be configured to filter using keyword-based filters for video titles. When a video’s title matches the configured keyword, the video filter will take the corresponding action of allow, monitor, or block. Video filtering is only supported in proxy-based inspection mode, and deep inspection must be enabled in the firewall policy.

The YouTube API key must be configured to use this feature. Otherwise, the title filter will not retrieve the video information and bypass the traffic. See YouTube API key for more information.

### Basic configuration

In this example, videos are blocked that contain the keyword, game. For information about configuring video filter keyword lists, see Example configuration.

**To configure the video filter profile in the GUI:**

**1.** Configure the video filter profile: **a.** Go to *Security Profiles > Video Filter*, select the *Video Filter Profile* tab, and click *Create new*. **b.** Enter a name (*title-filter-profile*). **c.** In the *Filters* table, click *Create new*. **d.** Configure the filter with the following settings: **i.** Set the *Type* to *Title*. **ii.** Set the *Action* to *Block*. **iii.** Set the *Keyword* to *test-keyword-match-or*. **iv.** Click *OK*. **e.** Click *OK* to save the video filter profile. **2.** Apply the video filter in a firewall policy.

**To configure the video filter profile in the CLI:**

**1.** Configure the video filter profile:

```
config videofilter profile
    edit "title-filter-profile"
        config filters
            edit 1
                set type title
                set keyword 1
                set action block
                set log enable
            next
        end
    next
end
```

**2.** Apply the video filter in a firewall policy.

<!-- page 2702 -->

### Verifying the configuration

From a client, search for a video in YouTube named "How To Use Python Steam API || Steam game API python". The video is blocked.

**Sample log:**

```
6: date=2023-11-24 time=09:51:30 eventtime=1700848289598975941 tz="-0800" logid="0350013712"
type="utm" subtype="webfilter" eventtype="unknown" level="warning" vd="vdom1" msg="Video title is
blocked." policyid=1 poluuid="19841eb8-841c-51ee-7047-6a6860eb3522" sessionid=384813810
srcip=10.1.100.141 dstip=142.251.33.110 srcport=21473 dstport=443 srcintf="port2"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 httpmethod="GET"
service="HTTPS" action="blocked" videoinfosource="API" profile="title-filter-profile"
videoid="LaRHkSVvDjI" videotitle="How To Use Python Steam API
                                                              || Steam game API python"
hostname="www.youtube.com" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36
(KH" url="https://www.youtube.com/watch?v=LaRHkSVvDjI"
```

## Filtering based on description

Video filtering can be configured to filter using keyword-based filters for video descriptions. When a video’s description matches the configured keyword, the video filter will take the corresponding action of allow, monitor, or block. The description filter supports the first 100 characters of the video description. Video filtering is only supported in proxy-based inspection mode, and deep inspection must be enabled in the firewall policy.

The YouTube API key must be configured to use this feature. Otherwise, the description filter will not retrieve the video information and bypass the traffic. See YouTube API key for more information.

### Basic configuration

In this example, videos are blocked where the description contains the keyword, API. For information about configuring video filter keyword lists, see Example configuration.

**To configure the video filter profile in the GUI:**

**1.** Configure the video filter profile: **a.** Go to *Security Profiles > Video Filter*, select the *Video Filter Profile* tab, and click *Create new*. **b.** Enter a name (*test-description-filter*). **c.** In the *Filters* table, click *Create new*. **d.** Configure the filter with the following settings: **i.** Set the *Type* to *Description*. **ii.** Set the *Action* to *Block*. **iii.** Set the *Keyword* to *test-keyword-match-all*. **iv.** Click *OK*. **e.** Click *OK* to save the video filter profile. **2.** Apply the video filter in a firewall policy.

<!-- page 2703 -->

**To configure the video filter profile in the CLI:**

**1.** Configure the video filter profile:

```
config videofilter profile
    edit "test-description-filter"
        config filters
            edit 1
                set type description
                set keyword 2
                set action block
                set log enable
            next
        end
    next
end
```

**2.** Apply the video filter in a firewall policy.

### Verifying the configuration

From a client, search for a video in YouTube named "Postman Tutorial #7 - HTTP Methods GET and POST in Postman". The description contains the text, "POSTMAN TUTORIAL - Complete API Testing and API Test Automation Course using Postman Tool...", so the video is blocked.

**Sample log:**

```
4: date=2023-11-24 time=16:08:51 eventtime=1700870931146681788 tz="-0800" logid="0351013728"
type="utm" subtype="webfilter" eventtype="unknown" level="warning" vd="vdom1" msg="Video
description is blocked." policyid=1 poluuid="090ca600-83e4-51ee-158a-a920fcf8f892"
sessionid=100211 srcip=10.1.100.141 dstip=142.250.69.206 srcport=24948 dstport=443 srcintf="port2"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 httpmethod="GET"
service="HTTPS" action="blocked" videoinfosource="API" profile="test-description-filter"
videoid="pUGmhtqVJRk" videodesc="Get all my courses for USD 5.99/Month - https://bit.ly/all-c..."
hostname="www.youtube.com" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36
(KH" url="https://www.youtube.com/watch?v=pUGmhtqVJRk"
```

## Configuring a video filter keyword list

Users have the ability to filter videos based on the video titles and descriptions by defining a video filter keyword. Multiple keywords can be defined using a wildcard or regular expression, and can be used with AND/OR logic options.

Unicode emoji character code is currently not supported.

<!-- page 2704 -->

**Configure the video filter keyword list in the GUI:**

**1.** Go to *Security Profiles > Video Filter*, select the *Video Filter Keyword* tab, and click *Create new*. **2.** Configure the following:

| **Name** | Enter a name. |
|---|---|
| **Match operator** | Select the match operator. • *Any*: match any keyword (OR logic) • *All*: match all keywords (AND logic) |

**3.** Create the keywords: **a.** In the *Keywords* table, click *Create new*. **b.** Configure the following:

| **Pattern** | Enter a regular expression or wildcard pattern string. |
|---|---|
| **Pattern type** | Select the pattern type. • *Wildcard*: suitable for basic search • *Regular Expression*: suitable for advanced search |
| **Status** | Set the status. • *Enable*: consider this keyword • *Disable*: ignore this keyword |

**c.** Click *OK*. **4.** Click *OK* to save the keyword list.

**Configure the video filter keyword list in the CLI:**

```
config videofilter keyword
    edit <id>
        set name <string>
        set match {or | and}
        config word
           edit <name>
                set pattern-type {wildcard | regex}
                set status {enable | disable}
            next
        end
    next
end
```

### Example configuration

In this example, two keywords, API and game, are created with the wildcard and regular expression types, respectively. The match operator is set to *Any*.

<!-- page 2705 -->

**Configure the video filter keyword list in the GUI:**

**1.** Go to *Security Profiles > Video Filter*, select the *Video Filter Keyword* tab, and click *Create new*. **2.** Enter a name (*test-keyword-match-or*) and set *Match operator* to *Any*. **3.** In the *Keywords* table, click *Create new*. **4.** Configure the API keyword with the following settings: **a.** In the *Pattern* field, enter *API*. **b.** Set the *Pattern type* to *Wildcard*. **c.** Click *OK*. **5.** Click *Create new*. **6.** Configure the game keyword with the following settings: **a.** In the *Pattern* field, enter *Game*. **b.** Set the *Pattern type* to *Regular Expression*. **c.** Click *OK*. **7.** Click *OK* to save the keyword list.

**Configure the video filter keyword list in the CLI:**

```
config videofilter keyword
    edit 1
        set name "test-keyword-match-or"
        set match or
        config word
           edit "API"
                set pattern-type wildcard
                set status enable
            next
            edit "Game"
                set pattern-type regex
                set status enable
            next
        end
    next
end
```

## Replacement messages displayed in blocked videos

When a user visits a video directly by a URL, a full page replacement message is displayed. When a user loads a video from the YouTube website (homepage or recommended videos), the page loads and the replacement message is displayed in the video frame. For more information about configuring video filters, see Filtering based on FortiGuard categories on page 2694 and Filtering based on YouTube channel on page 2698.

<!-- page 2706 -->

### Example 1: blocking the video based on the URL

In this example, the user entered the URL of a blocked channel ID in their browser. The replacement message is displayed in the browser (full page).

### Example 2: blocking the video based on channel ID on YouTube

In this example, the user visited a blocked channel ID on the YouTube website. The replacement message is displayed in the video frame.

### Example 3: blocking the video based on FortiGuard category on YouTube

In this example, the user visited a video on the YouTube website that belongs to a blocked FortiGuard category. The replacement message is displayed in the video frame.

<!-- page 2707 -->
