import * as vscode from "vscode";
import path from "path";
import { SidecarManager } from "./sidecar/manager";
import { SidecarClient } from "./api/client";
import { DependencyInstaller } from "./sidecar/installer";
import { ArticodeDiagnosticProvider } from "./providers/diagnosticProvider";
import { ArticodeDecorationProvider } from "./providers/decorationProvider";
import { ArticodeHoverProvider } from "./providers/hoverProvider";
import { ArticodeCodeActionProvider } from "./providers/codeActionProvider";
import { LintController } from "./lintController";
import { registerCommands } from "./commands";

let sidecarManager: SidecarManager;
let lintController: LintController;

export function activate(context: vscode.ExtensionContext) {
  const serverPath = resolveServerPath();
  if (serverPath) {
    const installer = new DependencyInstaller();
    installer.install(serverPath);
  }

  sidecarManager = new SidecarManager();
  sidecarManager.start();

  const client = new SidecarClient();
  const diagnosticProvider = new ArticodeDiagnosticProvider();
  const decorationProvider = new ArticodeDecorationProvider();
  const hoverProvider = new ArticodeHoverProvider();

  lintController = new LintController(client, diagnosticProvider, decorationProvider, hoverProvider);
  hoverProvider.setIssuesCallback((uri) => lintController.getIssuesForUri(uri));

  context.subscriptions.push(
    vscode.workspace.onDidChangeTextDocument((e) => {
      if (e.document.languageId === "markdown") {
        lintController.scheduleLint(e.document);
      }
    }),
    vscode.workspace.onDidSaveTextDocument((doc) => {
      if (doc.languageId === "markdown") {
        lintController.lintDocument(doc);
      }
    }),
    vscode.window.onDidChangeActiveTextEditor((editor) => {
      if (editor?.document.languageId === "markdown") {
        lintController.showDecorations(editor);
      }
    }),
    vscode.languages.registerHoverProvider({ language: "markdown" }, hoverProvider),
    vscode.languages.registerCodeActionsProvider(
      { language: "markdown" },
      new ArticodeCodeActionProvider(client, (uri) => lintController.getIssuesForUri(uri)),
    ),
    diagnosticProvider,
    decorationProvider,
  );

  registerCommands(context, client, lintController);

  if (vscode.window.activeTextEditor?.document.languageId === "markdown") {
    lintController.lintDocument(vscode.window.activeTextEditor.document);
  }
}

function resolveServerPath(): string | null {
  const workspaceFolders = vscode.workspace.workspaceFolders;
  if (!workspaceFolders) return null;
  const root = workspaceFolders[0].uri.fsPath;
  const possible = path.join(root, "articode-server");
  return possible;
}

export function deactivate() {
  sidecarManager?.stop();
  lintController?.dispose();
}
