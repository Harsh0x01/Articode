import * as vscode from "vscode";
import { SidecarClient, LintIssue } from "../api/client";
import { LintController } from "../lintController";

export function registerCommands(
  context: vscode.ExtensionContext,
  client: SidecarClient,
  lintController: LintController,
): void {
  context.subscriptions.push(
    vscode.commands.registerCommand("articode.lint", async () => {
      const editor = vscode.window.activeTextEditor;
      if (!editor) {
        vscode.window.showWarningMessage("Open a file first.");
        return;
      }
      if (editor.document.languageId !== "markdown") {
        vscode.window.showWarningMessage("Articode only works with Markdown files. Open a .md file.");
        return;
      }
      await lintController.lintDocument(editor.document, true);
      vscode.window.showInformationMessage("Articode: Lint complete");
    }),

    vscode.commands.registerCommand("articode.fix", async () => {
      const editor = vscode.window.activeTextEditor;
      if (!editor) return;
      const issues = lintController.getIssuesForUri(editor.document.uri.toString());
      const issue = issues[0];
      if (!issue) {
        vscode.window.showInformationMessage("No issues to fix.");
        return;
      }
      await applyFix(editor, client, issue);
    }),

    vscode.commands.registerCommand("articode.applyFix", async (uri: vscode.Uri, issue: LintIssue) => {
      const editor = await vscode.window.showTextDocument(uri);
      await applyFix(editor, client, issue);
    }),

    vscode.commands.registerCommand("articode.template", async () => {
      const pick = await vscode.window.showQuickPick(
        ["README", "RFC", "DesignDoc", "APIDoc"],
        { placeHolder: "Select a template" },
      );
      if (!pick) return;

      const editor = vscode.window.activeTextEditor;
      const project = vscode.workspace.workspaceFolders?.[0]?.name || "Project";

      try {
        const res = await client.post("/template", {
          template_type: pick,
          context: { project },
        });
        const data = await res.json() as { template: string };
        if (editor) {
          await editor.edit((builder) =>
            builder.insert(editor.selection.active, data.template),
          );
        }
      } catch (err) {
        vscode.window.showErrorMessage(`Template failed: ${err}`);
      }
    }),

    vscode.commands.registerCommand("articode.changelog", async () => {
      const folder = vscode.workspace.workspaceFolders?.[0];
      if (!folder) {
        vscode.window.showWarningMessage("Open a workspace folder first.");
        return;
      }
      try {
        const res = await client.post("/changelog", { repo_path: folder.uri.fsPath });
        const data = await res.json() as { changelog: string };
        const doc = await vscode.workspace.openTextDocument({
          content: data.changelog,
          language: "markdown",
        });
        await vscode.window.showTextDocument(doc);
      } catch (err) {
        vscode.window.showErrorMessage(`Changelog failed: ${err}`);
      }
    }),

    vscode.commands.registerCommand("articode.codeReflect", async () => {
      const editor = vscode.window.activeTextEditor;
      if (!editor) return;
      const selection = editor.selection;
      const code = editor.document.getText(selection);
      if (!code) {
        vscode.window.showWarningMessage("Select code to reflect on.");
        return;
      }
      try {
        const res = await client.post("/code-reflect", {
          code,
          language: editor.document.languageId,
        });
        const data = await res.json() as { documentation: string };
        const doc = await vscode.workspace.openTextDocument({
          content: data.documentation,
          language: "markdown",
        });
        await vscode.window.showTextDocument(doc);
      } catch (err) {
        vscode.window.showErrorMessage(`Code reflect failed: ${err}`);
      }
    }),

    vscode.commands.registerCommand("articode.dashboard", () => {
      DashboardPanel.createOrShow(context.extensionUri, client);
    }),

    vscode.commands.registerCommand("articode.settings", () => {
      vscode.commands.executeCommand("workbench.action.openSettings", "articode");
    }),
  );
}

async function applyFix(
  editor: vscode.TextEditor,
  client: SidecarClient,
  issue: LintIssue,
): Promise<void> {
  const text = editor.document.getText();
  try {
    const result = await client.fix(text, issue);
    if (result.fixed_text && result.fixed_text !== text) {
      const fullRange = new vscode.Range(
        editor.document.positionAt(0),
        editor.document.positionAt(text.length),
      );
      await editor.edit((builder) => builder.replace(fullRange, result.fixed_text));
      vscode.window.showInformationMessage(`Fixed: ${result.explanation}`);
    }
  } catch (err) {
    vscode.window.showErrorMessage(`Articode fix failed: ${err}`);
  }
}

class DashboardPanel {
  public static currentPanel: DashboardPanel | undefined;
  private panel: vscode.WebviewPanel;
  private client: SidecarClient;

  private constructor(panel: vscode.WebviewPanel, extensionUri: vscode.Uri, client: SidecarClient) {
    this.panel = panel;
    this.client = client;
    this.panel.webview.html = this.getHtml(extensionUri);

    this.panel.webview.onDidReceiveMessage(async (msg) => {
      if (msg.command === "getDashboardData") {
        try {
          const editor = vscode.window.activeTextEditor;
          const text = editor?.document.getText() || "";
          const res = await this.client.post("/dashboard/data", { text });
          const data = await res.json();
          await this.panel.webview.postMessage({ command: "dashboardData", data });
        } catch (err) {
          await this.panel.webview.postMessage({ command: "dashboardError", error: String(err) });
        }
      } else if (msg.command === "getConfig") {
        const config = vscode.workspace.getConfiguration("articode");
        const entries = [
          { key: "model", value: config.get("model", "") },
          { key: "ollama.model", value: config.get("ollama.model", "") },
          { key: "lintOnSave", value: String(config.get("lintOnSave", true)) },
          { key: "lintDelayMs", value: String(config.get("lintDelayMs", 1500)) },
          { key: "serverPort", value: String(config.get("serverPort", 9124)) },
        ];
        await this.panel.webview.postMessage({ command: "configData", data: entries });
      } else if (msg.command === "openSettings") {
        vscode.commands.executeCommand("workbench.action.openSettings", "articode");
      }
    });

    this.panel.onDidDispose(() => {
      DashboardPanel.currentPanel = undefined;
    });
  }

  public static createOrShow(extensionUri: vscode.Uri, client: SidecarClient) {
    if (DashboardPanel.currentPanel) {
      DashboardPanel.currentPanel.panel.reveal();
      return;
    }
    const panel = vscode.window.createWebviewPanel(
      "articode.dashboard",
      "Articode Dashboard",
      vscode.ViewColumn.One,
      { enableScripts: true },
    );
    DashboardPanel.currentPanel = new DashboardPanel(panel, extensionUri, client);
  }

  private getHtml(extensionUri: vscode.Uri): string {
    const scriptUri = this.panel.webview.asWebviewUri(
      vscode.Uri.joinPath(extensionUri, "out", "webview", "main.js"),
    );
    return `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Articode Dashboard</title>
  <style>
    body { font-family: system-ui, sans-serif; background: #0d0d1a; color: #eee; margin: 0; padding: 16px; }
  </style>
</head>
<body>
  <div id="root"></div>
  <script src="${scriptUri}"></script>
</body>
</html>`;
  }
}
