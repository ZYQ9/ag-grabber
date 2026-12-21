---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "System"
title: "Using an MCP server"
pages: [144, 146]
---

# Using an MCP server

<!-- page 144 -->

Starting in FortiSwitchOS 8.0.2, you can configure a Model Context Protocol (MCP) server. The MCP server follows the MCP 2026-07-28 specification to allow AI systems and large language models (LLMs) to interact with FortiSwitch units over HTTPS.

To use an MCP server:

1. Configure an MCP server.

```
config system api-user
       edit <API_user_name>
               set comments <string>
               set accprofile <name_of_profile>
               set key-expiry <key_expiry_in_seconds>
               set {trusthost1 | trusthost2 | trusthost3 | trusthost4 | trusthost5 | trusthost6
| trusthost7 | trusthost8 | trusthost9 | trusthost10} <address_ipv4mask>
               set {ip6-trusthost1 | ip6-trusthost2 | ip6-trusthost3 | ip6-trusthost4 |
ip6-trusthost5 | ip6-trusthost6 | ip6-trusthost7 | ip6-trusthost8 | ip6-trusthost9 |
ip6-trusthost10} <address_ipv6mask>
       next
end
```

<!-- page 145 -->
2. Enable using a REST API token in the REST API endpoint.

```
config system global
       set rest-api-key-url-query enable
end
```

3. Generate an API token for the MCP server to use.

Make note of the token; it is only shown once.

```
execute api-user generate-key <API_user_name> [optional_key_expiry_in_minutes]
```

4. Use the `https://<IP_address>/api/v2/mcp` endpoint.

<!-- page 146 -->
