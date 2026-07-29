import * as vscode from "vscode";

export class ArticodeDiagnosticProvider {
  private diagnostics: vscode.DiagnosticCollection;

  constructor() {
    this.diagnostics = vscode.languages.createDiagnosticCollection("articode");
  }

  setDiagnostics(uri: vscode.Uri, issues: vscode.Diagnostic[]): void {
    this.diagnostics.set(uri, issues);
  }

  clear(): void {
    this.diagnostics.clear();
  }

  dispose(): void {
    this.diagnostics.dispose();
  }
}
