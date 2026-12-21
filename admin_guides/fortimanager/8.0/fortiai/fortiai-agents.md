---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiAI"
title: "FortiAI agents"
pages: [983, 987]
---

# FortiAI agents

<!-- page 983 -->

FortiAI on FortiManager supports the Model Context Protocol (MCP), which provides a structured framework for exposing FortiManager context and administrative actions to the FortiAI assistant. Using this framework, the FortiAI assistant can understand the management environment and, where permitted, perform administrative tasks on behalf of an administrator using agentic capabilities.

FortiManager’s FortiAI assistant includes multiple task-scoped agents, each designed to assist with specific core activities such as policy management, CLI script creation, and more.

Before entering your prompt, you can select the agent using the *Select one FortiAI Agent* dropdown menu. This selection guides how FortiAI interprets your request and determines which FortiManager functions it should use when generating a response or performing supported actions.

When an agent is selected, a list of suggested prompts is displayed as a starting point. Users can select one of these suggested prompts to begin, or enter their own custom prompt. After every agent response, additional follow up questions are displayed to directly continue the conversation.

<!-- page 984 -->

Below is a list of the FortiAI agents supported on FortiManager.

- General Agent on page 984

- Device Management Agent on page 985

- Firewall Policy Agent on page 985

- CLI Script Agent on page 985

- VPN/SDWAN Troubleshooting Agent on page 986

- Provisioning Agent on page 986

## General Agent

General Agent provides clear, focused answers to product questions, compares features and specifications, and helps users quickly find relevant documentation and views within FortiManager.

By keeping guidance practical and Fortinet-specific, FortiAI makes it easier to explore capabilities, understand tools, and get the information users need without the guesswork.

**Example prompts for the General Agent:**

- Can you take me to the Device Manager page?

- Can you take me to the Policy Packages page?

- What is an ADOM?

<!-- page 985 -->

## Device Management Agent

The Device Management Agent simplifies day-to-day FortiGate operations by turning real system data into clear, actionable insights.

It helps users quickly assess device health, licensing, firmware status, upgrade readiness, and security risks, while also providing visibility into recent changes, installation activity, and devices that need attention.

When configurations change, FortiAI explains exactly what was done, showing the CLI commands and users' intent in plain language, so users can manage, maintain, and plan across users' FortiGate fleet with confidence.

**Example prompts for the Device Management Agent:**

- Which devices need my attention?

- Navigate to the interface page of <device_name>.

- Show me the last 5 configuration revisions of <device_name>.

- Show me the last 10 tasks for <device_name>.

- Find the device that has an interface name/IP equal to <some_name_or_IP>.

- Modify some device configurations on <device_name>.

**Related examples:**

Performing IoT device analysis using FortiAI - Example on page 993

- 

## Firewall Policy Agent

The Firewall Policy Agent makes firewall policy management faster and more intuitive across your FortiManager environment.

Using plain-language queries, users can quickly find the right policy packages and policies, inspect exactly how traffic is handled, and review full policy details with clarity. FortiAI also helps users safely create, edit, clone, and manage policies and related objects, while tracking changes over time, comparing versions, and rolling back when needed—so users can confidently control firewall policies from discovery to change management.

**Example prompts for the Firewall Policy Agent:**

- Navigate to the policy package used by a <device_name>.

- Which policies match the traffic from <IP address>?

- Can <IP address> access <IP address> using HTTPS?

- Show me policies never hit in the last 30 days.

- Show me the policy package changes since the last installation.

- Turn on SSL deep inspection for policies.

## CLI Script Agent

CLI Script Agent streamlines scripting for FortiGate and FortiManager by turning intent into reliable automation.

<!-- page 986 -->

It helps users quickly create, modify, and understand CLI or Jinja scripts using plain-language requests, whether users are starting from scratch or refining existing scripts. FortiAI guides users toward best practices and clear outcomes, making scripting faster, simpler, and more dependable.

**Example prompts for the CLI Script Agent:**

- Help me write a CLI script.

- Help me write a Jinja CLI script.

- What predefined variables can be used in FortiManager Jinja scripts?

**Related examples:**

Creating scripts using FortiAI - Example on page 999

- 

## VPN/SDWAN Troubleshooting Agent

VPN/SDWAN Troubleshooting Agent accelerates troubleshooting by turning symptoms into guided resolutions.

Using natural conversation, FortiAI helps diagnose and resolve VPN, SD-WAN, performance, and device issues without requiring deep technical knowledge upfront. FortiAI analyzes what's happening, walks through the root cause step by step, and guides uses to restore network stability faster and with confidence.

**Example prompts for the VPN/SDWAN Troubleshooting Agent:**

- Help me diagnose why my VPN tunnel has issues.

- Help me diagnose why my SD-WAN network has issues.

- Why does <online-service> have issues from the device at <asset-device-IP>?

- Check why it is slow to access <online-service> from <asset-device-IP>.

- Why is the network slow from <asset-device-ip> to <other-asset-device-ip>

- Diagnose the SD-WAN network from <asset-device-ip> to YouTube.

**Related examples:**

- Diagnose, troubleshoot, and remediate slow access to cloud or on-premise servers and applications -Example on page 1026

- Checking and diagnosing the VPN tunnel using FortiAI - Example on page 1005

## Provisioning Agent

Provisioning Agent simplifies secure network design and configuration at scale.

It guides users from intent to deployment by helping users design SD-WAN overlays, connect sites, and optimize traffic flow, while also creating and managing reusable templates for BGP, IPsec VPN, and system settings. The agent ensures consistency across FortiGate devices by highlighting differences and conflicts before changes are applied, and adapts as users' environment grows—making it easy to onboard new devices, manage variables, and turn design standards into reliable, secure deployments with confidence.

<!-- page 987 -->

**Example prompts for the Provisioning Agent:**

- Help me add/remove devices from a template.

- Help me extract a template using a device's configuration.

- Create a new SD-WAN overlay.

- Generate a network diagram based on an explained SD-WAN topology.

- Onboard new devices to an SD-WAN overlay template.

- Create a new VPN tunnel between two devices.

**Related examples:**

Configure site-to-site VPN using FortiAI - Example on page 1001

- 

- SD-WAN overlay configuration using FortiAI - Example on page 1010 Add new devices to existing VPN networks using FortiAI - Example on page 1018

- 

The above example prompts use full sentences. However, in general, using more text means using more tokens. To more efficiently use tokens, keep your prompts concise. For more information about tokens, see FortiAI tokens on page 991.
