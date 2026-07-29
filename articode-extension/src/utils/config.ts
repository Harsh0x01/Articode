import * as vscode from "vscode";

export function getConfig<T>(key: string, defaultValue: T): T {
  return vscode.workspace.getConfiguration("articode").get(key, defaultValue);
}

export function getRuleSeverity(ruleName: string): string {
  return vscode.workspace
    .getConfiguration("articode.rules")
    .get(ruleName, "warning");
}
