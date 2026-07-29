import { defineConfig } from "vite";
import path from "path";

export default defineConfig({
  build: {
    outDir: "out/webview",
    rollupOptions: {
      input: path.resolve(__dirname, "src/webview/index.html"),
    },
  },
});
