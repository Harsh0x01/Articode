import { Disposable } from "vscode";

export function disposeAll(disposables: Disposable[]): void {
  for (const d of disposables) {
    d.dispose();
  }
}
