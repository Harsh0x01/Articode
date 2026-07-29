import * as vscode from "vscode";
import { SidecarClient, LintIssue } from "../api/client";

export class ArticodeCodeActionProvider implements vscode.CodeActionProvider {
  public static readonly providedCodeActionKinds = [vscode.CodeActionKind.QuickFix];

  private client: SidecarClient;
  private getIssues: (uri: string) => LintIssue[];

  constructor(client: SidecarClient, getIssues: (uri: string) => LintIssue[]) {
    this.client = client;
    this.getIssues = getIssues;
  }

  provideCodeActions(
    document: vscode.TextDocument,
    range: vscode.Range | vscode.Selection,
    _context: vscode.CodeActionContext,
    _token: vscode.CancellationToken,
  ): vscode.CodeAction[] {
    const issues = this.getIssues(document.uri.toString())
      .filter((i) => i.line === range.start.line + 1);

    return issues.map((issue) => {
      const action = new vscode.CodeAction(
        `Fix: ${issue.message}`,
        vscode.CodeActionKind.QuickFix,
      );
      action.command = {
        command: "articode.applyFix",
        title: "Apply Articode Fix",
        arguments: [document.uri, issue],
      };
      action.diagnostics = [
        new vscode.Diagnostic(
          new vscode.Range(
            Math.max(0, issue.line - 1),
            issue.column ?? 0,
            Math.max(0, issue.line - 1),
            (issue.column ?? 0) + 20,
          ),
          issue.message,
        ),
      ];
      return action;
    });
  }
}
