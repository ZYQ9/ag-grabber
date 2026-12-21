---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Troubleshooting"
title: "CLI error codes"
pages: [4849, 4850]
---

# CLI error codes

<!-- page 4849 -->

CLI error codes are shown in the command line if the command execution fails. The message includes a summary, followed by `Command fail. Return code -X`, where `-X` is the error code. For example:

```
# set test
Command parse error before ‘test’
Command fail. Return code -61
```

The following table lists common error codes and their descriptions.

<!-- page 4850 -->

| **Return Code** | **Description** |
|---|---|
| 1 | Generic CLI syntax error |
| -1 | Invalid length of value. |
| -4 | Maximum number of entries has been reached. |
| -5 | A duplicate entry already exists. |
| -8 | Invalid IP Address. |
| -37 | Permission denied. |
| -56 | Empty values are not allowed. |
| -61 | Input not as expected. |
| -160 | CFG_ER_GENERIC (common generic configuration error) |
| -553 | Name conflicts with an interface, VDOM, switch-interface, zone, or interface name used for hardware switch interfaces. |
| -651 | Input value is invalid. |
