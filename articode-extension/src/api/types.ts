export interface LintIssue {
  line: number;
  column: number;
  message: string;
  severity: "error" | "warning" | "hint";
  rule: string;
  fix?: {
    suggestion: string;
    replacement?: string;
  };
}

export interface TemplateContext {
  project?: string;
  description?: string;
  features?: string[];
  [key: string]: unknown;
}

export interface ChangelogEntry {
  type: string;
  message: string;
  hash: string;
  author?: string;
  date?: string;
}
