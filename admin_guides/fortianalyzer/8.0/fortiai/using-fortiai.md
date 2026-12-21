---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "FortiAI"
title: "Using FortiAI"
pages: [446, 452]
---

# Using FortiAI

<!-- page 446 -->

The FortiAI assistant can be used to navigate the GUI and perform actions. It can also be used to answer questions and query data.

The FortiAI assistant is operated using prompts. You can use natural language to request actions or information from the FortiAI assistant. If you enter a prompt that the FortiAI assistant does not understand, it will ask for more details to clarify your request. Responses from the FortiAI assistant may also include suggestions and requests for you to consider. For example, after responding to a query for information, the FortiAI assistant may ask if you would like help performing a related action, such as filtering log view or creating an alert handler.

The FortiAI assistant's responses can include text, images, widgets, and data retrieved directly from your FortiAnalyzer environment.

If you log out, close, or reload your session, you will not be able to continue your current thread with the FortiAI assistant. For example, you will not be able to reference a chart created by the FortiAI assistant in the current thread after reloading.

The following information is available in this topic:

- FortiAI capabilities on page 446

- FortiAI uses by pane on page 447

- FortiAI prompts on page 449

- The FortiAI pane on page 450

**FortiAI capabilities**

Capabilities of FortiAI in FortiAnalyzer can be categorized into the following areas:

| **Category** | **Description** |
|---|---|
| **Incident detection** | FortiAI can help to create alert handlers and alert handler rules for incident detection. The alert handlers can be created automatically according to your prompts from any pane, and the rules are customized to your environment. FortiAI is capable of creating these alert handlers using the SIEM database. For example, during log analysis, if you find a suspicious log and want to get informed of similar occurrences, you can send the following prompt to FortiAI: "Keep me updated with same log happening again." FortiAI will automatically help to create an alert handler for this kind of log. |
| **Incident investigation** | FortiAI can help to gather relevant information from multiple places in the FortiAnalyzer GUI. In addition, FortiAI can provide the context for the information, such as the threat information and the affected assets. Using these queries, you can perform an interactive investigation with FortiAI by asking follow-up questions, refining queries for information, and exploring different aspects of the incident to discover correlations within a single thread. |
| **Category** | **Description** |
| **Incident response** | FortiAI is integrated with playbooks and connectors for incident response automation. FortiAI can also support with post-incident reviews and compliance by generating detailed incident reports. Using these queries, you can collect many details related to the incident, including targeted endpoint information, alert details, critical incident information, and the impact explanations. This information can be used to determine the root cause of the security threat and to initiate response measures. |
| **Visibility and insights** | FortiAI can generate custom charts and reports from the available log data. You can specify data sources, parameters, and choose the visualization type through a guided process with FortiAI. |

<!-- page 447 -->

FortiAnalyzer will call the relevant skills and tools when generating a response to a query. The skills and tools will display while the response is generated, and they will be listed for reference in the result. For more information about FortiAnalyzer AI skills, see FortiAI agents on page 452.

In addition to the categories above, FortiAI can also be used to support use of your FortiAnalyzer device by providing product knowledge and performance monitoring.

For product knowledge of FortiAnalyzer, FortiAI can respond to your prompts with smart summaries, including information about the product and instructions for use. For example, you can use the following prompts to gain insight:

- How can I setup an HA Cluster in the GUI or CLI?

- What is the asset and identity center?

- How can I create a read-only user with restricted permission in the GUI or CLI?

While FortiAI cannot currently perform any of these actions on your behalf (creating a HA cluster or a read-only user), it will provide summaries and instructions according to your requests.

For performance monitoring, FortiAI can provide a summary of the FortiAnalyzer device, including overall performance details, storage utilization, and significant bottlenecks observed. For example, you can use the following prompts to gain insight:

- How is my FAZ performing?

- What is the current performance status of FortiAnalyzer?

**FortiAI uses by pane**

The table below provides a brief summary of the actions that can be performed with FortiAI in select FortiAnalyzer panes:

| **Pane** | **Description** |
|---|---|
| **Device Manager** | FortiAI currently cannot navigate to or perform actions in *Device Manager*. FortiAI can guide you through actions in *Device Manager*, if needed. |
| **Pane** | **Description** |
| **FortiView** | FortiAI can navigate to some *FortiView* panes, such as *FortiView > Threats >* *Top Threats*. In these panes, FortiAI can apply filters and create alert handlers based on the results. You can use FortiAI to analyze the logs in these panes as well. FortiAI can navigate to the following *FortiView* panes: Top Threats, Top Source, Top Destination, Top Country, Top Policy Hit, Top Applications, and Top Website Domains. |
| **Log View** | FortiAI can navigate to *Log View* and apply filters. FortiAI can analyze the logs to provide insights, render charts to visualize the log data, and create reports based on the logs for further analysis. You can make follow-up queries to gain further insights about the filtered information, as needed. For example: • Initial prompt: Show me the top 5 threats identified from last 24 hours • Follow-up 1: Can you tell me more about the first threats? • Follow-up 2: Are there any users under this threat? • Follow-up 3: What is the destination IP associated with this threat? FortiAI also supports incident response from the *Log View* pane. You can use FortiAI to view logs related to a specific alert or incident, and you can take action with FortiAI to quarantine compromised endpoints. FortiAI can navigate to *Log View > Threat Hunting* and apply filters. In addition, FortiAI can provide an analysis of the related logs in this pane. |
| **Fabric View** | FortiAI currently cannot navigate to or perform actions in *Fabric View*. FortiAI can guide you through actions in *Fabric View*, if needed. |
| **Incidents & Alerts** | FortiAI can navigate to *Alert Handlers* and create alert handlers according to your prompts. Note that these alert handlers can also be created when using FortiAI to filter *FortiView* and *Log View*. FortiAI can also navigate to *Alerts* and apply filters; FortiAI can create alert handlers using these filters as well. FortiAI can navigate to *Incidents*. You can use FortiAI to provide a list of incidents, and to create and save incident reports. FortiAI can display an alert summary from any pane in the GUI. |
| **Reports** | FortiAI currently cannot navigate to reports; however, you can use FortiAI to render charts from *Log View*. These charts can be saved for future reference or used to create alert handlers. |
| **System Settings** | FortiAI currently cannot navigate to or perform actions in *System Settings*. FortiAI can guide you through actions in *System Settings*, if needed. |

<!-- page 448 -->

In addition to the actions described in the table above, FortiAI can also to perform certain actions in any pane. For example, FortiAI can perform the following actions from anywhere in the GUI:

- Perform security reputation checks on suspicious IPs, domains, and URLs.

- Gather system process information for investigation purposes.

- Provide analysis and recommendations for data filtered/gathered in a FortiAI thread.

- Create alert handlers.

<!-- page 449 -->

**FortiAI prompts**

When using FortiAI, your prompts should be directly related to the information the assistant is programmed to access, enabling efficient and effective data retrieval.

A valid prompt is a clear, well-defined question that the FortiAI assistant can easily interpret and process. It should be specific and relevant to the data or queries the FortiAI assistant is designed to handle. A valid prompt can be translated into precise SQL queries to retrieve accurate results.

Example of valid prompts:

- Can you provide a summary of the latest security incidents detected?

- Could you assist in identifying any anomalies in our network traffic? Is there any unusual behavior observed from specific user accounts we should investigate?

- 

- Are there any known exploits or vulnerabilities that we need to remediate immediately?

- Is there any unusual outbound network traffic that could indicate data exfiltration?

An invalid prompt is one that cannot be easily interpreted or processed by the FortiAI assistant. This typically includes prompts that are ambiguous, lack sufficient detail, or are outside the scope of the FortiAI assistant’s capabilities.

Example of invalid prompts:

- "How many attacks will I receive tomorrow based on past trends?" This prompt is asking for information that requires FortiAI to make assumptions. Instead, consider prompting for an analysis of the current trends, and then following up to determine possible next steps to mitigate attacks according to those trends.

- "Give me a report of PCI compliance for my infrastructure." This prompt is too vague and FortiAI will likely ask for clarification, requiring more tokens. Instead, consider making the initial prompt more specific by including the related logs, devices, and/or a timeline. For more suggested best practices regarding tokens, see FortiAI tokens on page 462.

**FortiAI agents in the flow of work**

In addition to the FortiAI assistant, FortiAI agents can also support SOC analysts within their regular workflow from the following panes:

- *Incident & Alerts > Alerts > Alert details*: Click *Triage Agent* to use FortiAI to triage alerts, identifying potential threats using alert details, entity details, triggering logs, and alert context. See Alert triage agent on page 244.

- *Fabric View > Asset Idenity Center > Asset Identity List > Endpoint details*: Click *FortiAI Threat Posture* *Timeline* to use FortiAI summarize an endpoint's threat posture, including its traffic, sessions, and threat score over the selected timeline. See FortiAI threat posture timeline on page 205.

The above examples use full sentences. However, in general, using more text means using more tokens. To more efficiently use tokens, keep your prompts concise. For more information about tokens, see FortiAI tokens on page 462.

<!-- page 450 -->

**The FortiAI pane**

Click the FortiAI icon in the banner to open the *FortiAI* pane. When you initially open this pane, you can select a role. The FortiAI assistant will suggest prompts according to your selected role and log data from devices in the network.

You can select one of the following roles:

- CISO / VP Security

- Compliance Officer

- Incident Responder

- IT Generalist

- MSSP Operator

- Network Engineer

- SOC Analyst

- SOC Manager

- Threat Hunter

After entering a prompt, the FortiAI assistant displays the full analysis process, including tools called and queries so users know where the results have come from. Analysis results typically include an investigation summary, related data table, and a conclusion. After each question, the FortiAI assistant will suggest more follow up questions.

<!-- page 451 -->

The FortiAI assistant pane includes the following:

| **Section** | **Description** |
|---|---|
| **Toolbar** | Click an icon to perform the related action or open the related dialog. |

| **Role** | The role you selected after initially opening the FortiAI pane, if applicable. You don't have to select a role to enter a prompt for the FortiAI assistant. Click the role in the toolbar to switch your role. |
|---|---|

> You don't have to select a role to enter a prompt for the FortiAI assistant.

| **New Chat** | Start a new chat session. |
|---|---|
| **Investigation** **History** | View your chat history with the FortiAI assistant for investigation. Resume, view, or delete investigations from the list. Chat history is saved locally in the browser only. The investigation history will not appear in other devices or browsers. |
| **Download Chat** **History** | Download the current chat thread. |
| **Minimize** | Minimize the FortiAI pane within the GUI. |
| **Full Screen** | Open the FortiAI pane in full screen. |
| **Close** | Close the FortiAI pane. This does not clear the current thread. You can continue the chat thread by re-opening the FortiAI assistant in the same session. |
| **Section** | **Description** |
| **Thread** | Displays your prompts and the FortiAI assistant’s responses for the current thread. The agents, tools, and queries used to generate the response are displayed within the thread even as the response is being generated. You can review these references to better understand the assistant's reasoning. |
| **Prompt** | Enter a prompt for the FortiAI assistant, and then click send. Alternatively, you can click the microphone icon to speak a prompt for the FortiAI assistant. When available, suggested prompts display above the text box. You can click these suggestions to prompt the FortiAI assistant. Prompt suggestions are provided according to your selected role and log data from devices connected to FortiAnalyzer. |
| **Send Feedback** | Send feedback for the FortiAI service. See Submitting feedback for FortiAI on page 465. |
| **Monthly token usage** | Displays the percentage of monthly tokens used for the current month. For more information, see FortiAI tokens on page 462. |

<!-- page 452 -->
