---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiAI"
title: "FortiManager as the Single Management Pane for AI Factories and Data Centers"
pages: [1035, 1037]
---

# FortiManager as the Single Management Pane for AI Factories and Data Centers

<!-- page 1035 -->

An AI Factory can run a large fleet of FortiGate-VM instances, including firewalls hosted on data processing units (DPUs), as well as perimeter firewalls that protect connections to external networks and east-west firewalls that secure traffic between internal workloads, clusters, and network segments.

FortiManager, with FortiAI, provides a single management pane for these deployments, enabling plain-language policy drafting and review, template generation with syntax validation, and natural-language diagnostics across the entire firewall inventory.

This page summarizes the use cases for using FortiManager as the centralized single pane of glass for AI Factory and data center operations.

## Fleet-scale segmentation policy

An AI Factory can include multiple FortiGate-VM instances running on data processing units (DPUs), along with perimeter and east-west firewalls. FortiAI can draft and review firewall policies using plain-language prompts, making it well suited for environments with frequent changes, such as tenant onboarding, GPU cluster deployment, and model training workloads.

**Example: Drafting a firewall policy for a new GPU training cluster**

When a new GPU training cluster is deployed, an administrator can use a prompt such as "Allow the training cluster to access the data lake and model repository, but block access to other tenant environments." FortiAI can generate the corresponding firewall policy, which the administrator can review and refine before deployment.

## Scripting and provisioning

The CLI/Jinja agent can generate consistent templates for onboarding new pods or racks, and FortiManager validates syntax before deployment. This helps ensure consistent provisioning at scale and identifies errors before configurations are applied across the fleet.

**Example: Onboarding an AI training pod using AI-generated scripts**

When onboarding a new AI training pod, an administrator can specify the pod's network requirements, and the CLI/Jinja agent can generate the corresponding templates. FortiManager validates the generated script's syntax against the selected FortiGate platform, with suggested corrections, and administrators can preview the rendered output per device before installation.

See Creating scripts using FortiAI - Example on page 999.

<!-- page 1036 -->

## Faster troubleshooting

Natural-language diagnostics across a large device inventory can help reduce the time required to identify the root cause of connectivity, SD-WAN, and VPN issues. This can be particularly valuable in AI environments, where idle GPU resources can result in significant costs.

**Example: Diagnosing a VPN tunnel**

When connectivity between the AI Factory and a cloud-based training environment fails, an administrator can ask a natural-language question such as "Why is traffic between the AI Factory and the cloud training environment not passing through the VPN tunnel?" FortiAI can help identify the likely cause of the issue and guide the administrator to the relevant configuration or status information. This can reduce the time required to troubleshoot VPN connectivity issues and help restore access to critical AI resources more quickly.

See Checking and diagnosing the VPN tunnel using FortiAI - Example on page 1005.

## Hybrid and multi-site connectivity

FortiAI in FortiManager can generate SD-WAN and VPN configurations for connectivity between the AI Factory, enterprise sites, and cloud environments, simplifying use cases such as data ingestion and hybrid inference.

**Example: Connecting a cloud training environment in SD-WAN**

An administrator needs to connect an AI Factory to a cloud environment for model training and data ingestion. The administrator provides the required topology as descriptive text or a network diagram image and asks FortiAI to generate the SD-WAN overlay configuration. FortiAI extracts and confirms the topology, generates the required templates and configurations, and allows the administrator to review them before deployment. This helps simplify the rollout of connectivity between AI Factory, enterprise, and cloud environments.

See SD-WAN overlay configuration using FortiAI - Example on page 1010.

**Example: Onboarding a new site to an existing VPN**

When a new enterprise site needs to send training data to the AI Factory, an administrator can ask FortiAI to add the site's FortiGate to the existing VPN network. FortiAI generates the required VPN configuration based on an existing deployment. After reviewing the generated configuration, the administrator deploys it to the new device, helping accelerate onboarding while maintaining consistency with the existing VPN infrastructure.

See Add new devices to existing VPN networks using FortiAI - Example on page 1018.

## Operational consistency

An administrator can use a single management plane to deploy the same segmentation policy to DPU-hosted FortiGate-VM instances, FortiGate CNFs, and physical FortiGate appliances. Centralized management helps keep configurations aligned across the environment and reduces the risk of configuration drift between firewall deployments.

<!-- page 1037 -->
