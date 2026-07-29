import * as vscode from "vscode";

export class ArticodeDecorationProvider {
  private decorationTypes: Record<string, vscode.TextEditorDecorationType>;

  constructor() {
    this.decorationTypes = {
      error: vscode.window.createTextEditorDecorationType({
        textDecoration: "underline wavy #ff4444",
        overviewRulerColor: "#ff4444",
        overviewRulerLane: vscode.OverviewRulerLane.Right,
      }),
      warning: vscode.window.createTextEditorDecorationType({
        textDecoration: "underline wavy #ffaa00",
        overviewRulerColor: "#ffaa00",
        overviewRulerLane: vscode.OverviewRulerLane.Right,
      }),
      hint: vscode.window.createTextEditorDecorationType({
        textDecoration: "underline wavy #44aaff",
        overviewRulerColor: "#44aaff",
        overviewRulerLane: vscode.OverviewRulerLane.Right,
      }),
    };
  }

  setDecorations(editor: vscode.TextEditor, ranges: vscode.Range[]): void {
    for (const type of Object.values(this.decorationTypes)) {
      editor.setDecorations(type, []);
    }
    if (ranges.length > 0) {
      editor.setDecorations(this.decorationTypes.warning, ranges);
    }
  }

  clear(editor: vscode.TextEditor): void {
    for (const type of Object.values(this.decorationTypes)) {
      editor.setDecorations(type, []);
    }
  }

  dispose(): void {
    for (const type of Object.values(this.decorationTypes)) {
      type.dispose();
    }
  }
}
