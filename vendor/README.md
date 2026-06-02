# Vendor 依赖

通过 git submodule 引入 DiOS / DiAgent 源码，便于本地开发与定制。

```bash
git submodule update --init --recursive
```

POC 运行时默认使用预构建镜像（`ghcr.io/hqit/nana-os/*`、`ghcr.io/hqit/diagent/*`），无需本地 build vendor。

| 目录 | 仓库 | 用途 |
|------|------|------|
| `vendor/DiOS` | HQIT/DiOS | Agent OS 源码参考 |
| `vendor/DiAgent` | HQIT/DiAgent | Agent 运行时源码参考 |
