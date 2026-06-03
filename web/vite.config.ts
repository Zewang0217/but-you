import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { defineConfig, type Plugin } from "vite";
import react from "@vitejs/plugin-react";

const BUILD_NUMBER_FILE = resolve(__dirname, ".build-number");

function readBuildNumber(): number {
  if (!existsSync(BUILD_NUMBER_FILE)) return 0;
  const n = parseInt(readFileSync(BUILD_NUMBER_FILE, "utf8").trim(), 10);
  return Number.isFinite(n) ? n : 0;
}

/** x.y.z 来自 package.json；生产构建时 n 自增并写入 .build-number */
function versionBuildPlugin(): Plugin {
  return {
    name: "butyou-version-build",
    config(_config, { command }) {
      const pkg = JSON.parse(
        readFileSync(resolve(__dirname, "package.json"), "utf8"),
      ) as { version: string };
      const version = process.env.VITE_APP_VERSION ?? pkg.version;

      let build: string;
      if (process.env.VITE_APP_BUILD) {
        build = process.env.VITE_APP_BUILD;
      } else if (command === "build") {
        const next = readBuildNumber() + 1;
        writeFileSync(BUILD_NUMBER_FILE, String(next), "utf8");
        build = String(next);
      } else {
        build = "dev";
      }

      return {
        define: {
          "import.meta.env.VITE_APP_VERSION": JSON.stringify(version),
          "import.meta.env.VITE_APP_BUILD": JSON.stringify(build),
        },
      };
    },
  };
}

export default defineConfig({
  plugins: [versionBuildPlugin(), react()],
  server: {
    port: 5173,
    host: true,
    proxy: {
      "/api": {
        target: "http://127.0.0.1:8100",
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, ""),
      },
    },
  },
});
