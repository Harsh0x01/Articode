import * as vscode from "vscode";
import { SidecarClient, LintIssue } from "./api/client";
import { ArticodeDiagnosticProvider } from "./providers/diagnosticProvider";
import { ArticodeDecorationProvider } from "./providers/decorationProvider";
import { ArticodeHoverProvider } from "./providers/hoverProvider";

export class LintController {
  private client: SidecarClient;
  private diagnosticProvider: ArticodeDiagnosticProvider;
  private decorationProvider: ArticodeDecorationProvider;
  private hoverProvider: ArticodeHoverProvider;
  private debounceTimers = new Map<string, ReturnType<typeof setTimeout>>();
  private issueCache = new Map<string, LintIssue[]>();

  constructor(
    client: SidecarClient,
    diagnosticProvider: ArticodeDiagnosticProvider,
    decorationProvider: ArticodeDecorationProvider,
    hoverProvider: ArticodeHoverProvider,
  ) {
    this.client = client;
    this.diagnosticProvider = diagnosticProvider;
    this.decorationProvider = decorationProvider;
    this.hoverProvider = hoverProvider;
  }

  scheduleLint(document: vscode.TextDocument): void {
    const key = document.uri.toString();
    const existing = this.debounceTimers.get(key);
    if (existing) clearTimeout(existing);

    const delay = vscode.workspace
      .getConfiguration("articode")
      .get<number>("lintDelayMs", 1500);

    this.debounceTimers.set(
      key,
      setTimeout(() => {
        this.debounceTimers.delete(key);
        this.lintDocument(document, false);
      }, delay),
    );
  }

  async lintDocument(document: vscode.TextDocument, useAi = false): Promise<void> {
    const text = document.getText();
    if (!text.trim()) return;

    try {
      const response = await this.client.lint({ text, filePath: document.uri.fsPath }, useAi);
      this.issueCache.set(document.uri.toString(), response.issues);

      const diagnostics = response.issues.map((issue) => this.toDiagnostic(issue));
      this.diagnosticProvider.setDiagnostics(document.uri, diagnostics);

      const editor = vscode.window.activeTextEditor;
      if (editor && editor.document.uri.toString() === document.uri.toString()) {
        this.showDecorations(editor);
      }
    } catch (err) {
      const msg = err instanceof Error ? err.message : String(err);
      vscode.window.showErrorMessage(`Articode lint failed: ${msg}`);
    }
  }

  showDecorations(editor: vscode.TextEditor): void {
    const issues = this.issueCache.get(editor.document.uri.toString());
    if (!issues) {
      this.decorationProvider.clear(editor);
      return;
    }

    const ranges = issues
      .map((issue) => {
        const line = Math.max(0, issue.line - 1);
        const col = issue.column ?? 0;
        if (line >= editor.document.lineCount) return null;
        const lineText = editor.document.lineAt(line).text;
        const endCol = Math.min(col + 20, lineText.length);
        return new vscode.Range(line, col, line, endCol);
      })
      .filter((r): r is vscode.Range => r !== null);

    this.decorationProvider.setDecorations(editor, ranges);
  }

  getIssuesForUri(uri: string): LintIssue[] {
    return this.issueCache.get(uri) ?? [];
  }

  dispose(): void {
    for (const timer of this.debounceTimers.values()) {
      clearTimeout(timer);
    }
    this.debounceTimers.clear();
    this.issueCache.clear();
  }

  private toDiagnostic(issue: LintIssue): vscode.Diagnostic {
    const line = Math.max(0, issue.line - 1);
    const col = issue.column ?? 0;
    const range = new vscode.Range(line, col, line, col + 20);
    const severity = this.mapSeverity(issue.severity);
    const diagnostic = new vscode.Diagnostic(range, issue.message, severity);
    diagnostic.source = "Articode";
    diagnostic.code = issue.rule;
    return diagnostic;
  }

  private mapSeverity(severity: string): vscode.DiagnosticSeverity {
    switch (severity) {
      case "error":
        return vscode.DiagnosticSeverity.Error;
      case "warning":
        return vscode.DiagnosticSeverity.Warning;
      case "hint":
        return vscode.DiagnosticSeverity.Information;
      default:
        return vscode.DiagnosticSeverity.Warning;
    }
  }
}
