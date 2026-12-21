---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Reports"
title: "Report languages"
pages: [495, 498]
---

# Report languages

<!-- page 495 -->

The languages available for reports can be found in *Reports > Advanced Settings > Language*. In this pane, you can export and import language files to be used in reports. If a custom language file is no longer needed, it can be deleted from this pane.

You can specify the language when creating a report. Select the language from the *Language* dropdown in the *Report Settings* tab. For more information, see Reports Settings tab on page 455.

This topic includes:

- Exporting and modifying a language on page 496

- Importing a language on page 496

- Deleting a language on page 497

<!-- page 496 -->

## Exporting and modifying a language

You can export a language file to modify the language or text.

Once the exported language file is modified, it can be imported to override a system language or to add a custom language.

**To export and modify a language:**

**1.** Go to *Reports > Advanced Settings > Language*. **2.** Select the checkbox for a language to export. **3.** From the *More* dropdown, click *Export*. **4.** Extract the zip file and use a text editor to modify it. **5.** Change the text after the equal sign (`=`) to a different language or text. For example, `rpt_name=[text to be changed]`. Do not change text on the left-side of the equal sign. **6.** Save and zip the modified file. You can change the title of the language file, or you can leave the title unchanged. You will select the language name when importing the modified file. There should only be one language file in the zipped folder.

The language file is ready to be imported into FortiAnalyzer.

## Importing a language

After exporting and modifying a language file, you can import it to use in reports.

You can override a system language with the import, or you can import a custom language.

**To import a language file:**

**1.** Go to *Reports > Advanced Settings > Language*. **2.** From the *More* dropdown, click *Import*. The *Import Language* pane displays. **3.** In the *Language File* field, drag and drop or select the zip file. **4.** Select a *Language Name* from the dropdown. You can select a system language to override it. **5.** Click *OK*.

The language is now available in the table view. The *Date Imported* column indicates when the language file was imported, and the *Status* column indicates that it is `User defined`.

The language can now be used in reports. To use this imported language, select it from the *Language* dropdown in the *Report Settings* tab. See Reports Settings tab on page 455.

If the import was to override a system language, such as `English`, the *Status* column changes from `System` to `User defined`. You can delete this row to restore the original system language. See Deleting a language on page 497.

<!-- page 497 -->

## Deleting a language

You can delete custom languages that have been imported in *Reports > Advanced Settings > Language*.

You cannot delete system languages unless they have been overridden by an import. Deleting the overridden language will restore the original system language. For example, if you imported a language file with modified text to override `English`, you can delete it to restore the system `English` language.

**To delete a language:**

**1.** Go to *Reports > Advanced Settings > Language*. **2.** Select the checkbox for a language to delete. **3.** Click *Delete*.

If you delete custom language, it is no longer available in the table view.

If you delete an overridden system language, the *Status* column changes from `User defined` to `System`. The original system language is restored.

<!-- page 498 -->
