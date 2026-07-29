import * as vscode from "vscode";

export class ArticodeHoverProvider implements vscode.HoverProvider {
  private issuesCallback: (uri: string) => Array<{
    line: number;
    column: number;
    message: string;
    severity: string;
    rule: string;
  }>;

  constructor(
    issuesCallback: (uri: string) => Array<{
      line: number;
      column: number;
      message: string;
      severity: string;
      rule: string;
    }> = () => [],
  ) {
    this.issuesCallback = issuesCallback;
  }

  setIssuesCallback(
    cb: (uri: string) => Array<{
      line: number;
      column: number;
      message: string;
      severity: string;
      rule: string;
    }>,
  ): void {
    this.issuesCallback = cb;
  }

  provideHover(
    document: vscode.TextDocument,
    position: vscode.Position,
    _token: vscode.CancellationToken,
  ): vscode.ProviderResult<vscode.Hover> {
    const issues = this.issuesCallback(document.uri.toString());
    const lineNumber = position.line + 1;
    const lineIssues = issues.filter((i) => i.line === lineNumber);

    if (lineIssues.length === 0) return null;

    const lines = lineIssues.map(
      (i) => `${this.severityIcon(i.severity)} **${i.rule}**: ${i.message}`,
    );
    const content = new vscode.MarkdownString(lines.join("\n\n"));
    content.isTrusted = true;
    return new vscode.Hover(content);
  }

  private severityIcon(severity: string): string {
    switch (severity) {
      case "error":
        return "$(error)";
      case "warning":
        return "$(warning)";
      case "hint":
        return "$(info)";
      default:
        return "$(question)";
    }
  }
}
