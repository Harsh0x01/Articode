import * as vscode from "vscode";

export interface HealthResponse {
  status: string;
  model: string;
  uptime: number;
}

export interface LintIssue {
  line: number;
  column: number;
  message: string;
  severity: "error" | "warning" | "hint";
  rule: string;
  fix?: { suggestion: string; replacement?: string };
}

export interface LintRequest {
  text: string;
  filePath?: string;
  language?: string;
}

export interface LintResponse {
  issues: LintIssue[];
}

export interface FixResponse {
  fixed_text: string;
  explanation: string;
}

export class SidecarClient {
  private baseUrl: string;

  constructor() {
    const port = vscode.workspace.getConfiguration("articode").get("serverPort", 9124);
    this.baseUrl = `http://127.0.0.1:${port}`;
  }

  async health(): Promise<HealthResponse> {
    const res = await fetch(`${this.baseUrl}/health`);
    return (await res.json()) as HealthResponse;
  }

  async lint(request: LintRequest, useAi = true): Promise<LintResponse> {
    const res = await fetch(`${this.baseUrl}/lint?use_ai=${useAi}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(request),
    });
    return (await res.json()) as LintResponse;
  }

  async fix(text: string, issue: LintIssue): Promise<FixResponse> {
    const res = await fetch(`${this.baseUrl}/fix`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text, issue }),
    });
    return (await res.json()) as FixResponse;
  }

  async post(path: string, body: unknown): Promise<Response> {
    return fetch(`${this.baseUrl}${path}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
  }
}
