---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Security Profiles"
title: "Telemetry applications"
pages: [2749, 2755]
---

# Telemetry applications

<!-- page 2749 -->

This topic applies only to a FortiGate acting as a FortiTelemetry Controller with *FortiTelemetry* enabled on the *System > Feature Visibility* page. For a summary of FortiTelemetry-related tasks that you can do in FortiOS, see FortiTelemetry on page 143. See also *FortiTelemetry Administration Guide*.

Administrators can define custom telemetry applications and include them in telemetry profiles alongside predefined public applications. This extends monitoring support to private enterprise applications and is supported on FortiTelemetry Windows and macOS agents.

The follow command is available to configure custom applications:

```
config telemetry-controller application custom
    edit <application name>
        set *app-address <string>
        set comment <string>
    end
end
```

| **Option** | **Description** |
|---|---|
| `edit <application name>` | Application name. |
| `*app-address <string>` | Application URL. |

## Example

In this example, the following custom applications are defined:

<!-- page 2750 -->

| **Application name** | **Application address** |
|---|---|
| Custom-FortiHire | https://hiring.example.com/hire |
| Custom-ServiceNow | https://example.servicenowservices.com/csm |
| Custom-FDSMonitor | https://fds.monitor.example.com/ |
| Custom-ReleasePortal | https://qa-portal.example.com/ |

The following Telemetry profiles are created and include a combination of predefined and custom applications:

| **Telemetry profile** | **Applications for agents to monitor** |
|---|---|
| Custom-app-test-1 | • Predefined applications: Adobe, Atlassian.Cloud, and AWS.Security.Token.Service • Custom applications: Custom-FDSMonitor and Custom-FortiHire |
| Custom-app-test-2 | • Predefined applications: Zoom, Zendesk, and Yahoo • Custom applications: Custom-ReleasePortal and Custom-ServiceNow |

The following Telemetry firewall policies are created and include Telemetry profiles for specific agents:

| **Telemetry firewall policy** | **Telemetry profile** | **Agent** |
|---|---|---|
| Telemetry policy Windows | Custom-app-test-1 | FortiTelemetry Windows agent |
| Telemetry policy macOS | Custom-app-test-2 | FortiTelemetry macOS agent |

After information from the firewall policy is pushed to agents, you can view what applications each agent is monitoring by opening the agent GUI.

In FortiGate acting as FortiTelemetry Controller, you can view monitored applications, including custom applications, on a FortiTelemetry monitor.

**To create custom telemetry applications in the GUI:**

**1.** Go to *Security Profiles > Telemetry Applications*. **2.** On the *Custom Telemetry applications* tab, click *Create New*. **3.** Complete the options, and click *OK* to define a custom application.

**4.** Repeat this procedure to add all custom applications. The custom application displays on the *Custom Telemetry applications* tab

<!-- page 2751 -->

**To create custom telemetry applications in the CLI:**

```
config telemetry-controller application custom
    edit "Custom-FortiHire"
        set app-address "https://hiring.example.com/hire"
    next
    edit "Custom-ServiceNow"
        set app-address "https://example.servicenowservices.com/csm"
    next
    edit "Custom-FDSMonitor"
        set app-address
"https://fds.monitor.example.com/FDS/filter/?ReleaseGroup=2&obj=07004&prod=FortiGate&fw=&service=A
ntiVirus&subtype=&desc=engine&sch=&hot=&sorttag=&depre=0&updated=2&assign=0"
    next
    edit "Custom-ReleasePortal"
        set app-address "https://qa-portal.example.com/"
    next
end
```

**To add the application to telemetry profiles in the GUI:**

**1.** Go to *Security Profiles > Telemetry Profile*. **2.** Click *Create New*. **3.** Enter a name for the profile, such as `Custom-app-test-1`. **4.** In the *Monitored Applications* section, add the following predefined and custom applications to the profile:

- Predefined applications: Adobe, Atlassian.Cloud, and AWS.Security.Token.Service

- Custom applications: Custom-FDSMonitor and Custom-FortiHire **a.** Click *Create New*. **b.** Set *Monitor* to *Enabled*. **c.** Set *Application* to a predefined and/or custom application. **d.** Repeat this step to add more applications to the profile. **5.** Click *OK* to save the monitored applications.

<!-- page 2752 -->

**6.** Click *OK* to save the telemetry profile. **7.** Repeat this procedure to create a second profile named `Custom-app-test-2` with the following applications:

- Predefined applications: Zoom, Zendesk, and Yahoo

- Custom applications: Custom-ReleasePortal and Custom-ServiceNow

**To add the profile to telemetry policies in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New* to create a new firewall policy. **3.** Configure the policy with the following settings:

| **Name** | Enter a name for the policy, such as `Telemetry-Policy-Windows`. |
|---|---|
| **Action** | Set the action to *Accept* to allow sending monitoring tasks to the agents |
| **Type** | Select *Telemetry* as the policy type. |
| **Telemetry** | Select a telemetry profile configured on the FortiGate. |
| **Incoming Interface** | Choose the FortiGate port that is used to connect to the FortiOS agent. |
| **Outgoing Interface** | Select the outgoing interface. |
| **Source** | Select the FortiOS firewall address or address that will be using this policy. Telemetry firewall addresses are automatically created when the agents connect to the FortiOS Controller, and the name matches the serial numbers of the FortiOS agents. |

**4.** Click *OK* to save the policy. **5.** Repeat this procedure to add another Telemetry firewall policy named `Telemetry policy macOS`. Information from the policies is pushed to the agents.

<!-- page 2753 -->

**To check monitoring tasks on telemetry agents:**

**1.** On the endpoint, open the FortiTelemetry Agent application. **2.** Click the *Monitors* tab to view the applications monitored by the agent.

- FortiTelemetry Windows agent is monitoring the following custom applications: *Custom-FDSMonitor* and *Custom-FortiHire*.

- FortiTelemetry macOS agent is monitoring the following custom applications: *Custom-ReleasePortal* and *Custom-ServiceNow*.

**To view monitored applications in the GUI:**

**1.** On the FortiOS Controller (FortiGate), go to *Dashboard* and click the *+ (Add dashboard/monitor)* button. The *Add dashboard/monitor* window appears. **2.** Enter a *Name* for the dashboard. **3.** Set *Layout type* to *Monitor*, and click *Choose monitor*.

<!-- page 2754 -->

**4.** Under the *Security Fabric* category, select *FortiTelemetry*. The *Add FortiTelemetry as new tab* window appears. **5.** Configure the following:

| **FortiGate** | By default, the FortiOS Controller is selected. |
|---|---|
| **Source** | Choose a source for the dashboard. The *FortiView Telemetry* monitor includes views based on the following sources: • Application • Agent • Source Interface • Destination Interface • Profiles • Policy |
| **Time Period** | Choose a time period for metrics included in the dashboard from 1 hour to 7 days. |
| **Sort by** | Select one of the following metrics to use as the default sorting for the dashboard: • Experience score • Failure Rate • Time to First Byte • Application Total Download Time • Latency • Jitter • Packet Loss • TCP Round Trip Time • 95% DNS Resolving Time • 95% TLS Handshake Time • Throughput |

**6.** Click *OK*. **7.** Click *OK* to create the dashboard and monitor applications.

<!-- page 2755 -->
