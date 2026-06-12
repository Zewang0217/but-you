# WSL2 部署备忘

> 适用于 WSL2 + Docker 环境，其他平台无需此文档中的改动。

## 已知问题

### 1. 脚本 CRLF 换行符

Git 在 Windows 上 checkout 的文件可能带 `\r`，WSL2 下执行报 `bash\r: No such file or directory`。

```bash
find . -name "*.sh" -exec perl -i -pe 's/\r$//' {} +
```

建议在项目根 `.gitattributes` 中设置 `*.sh text eol=lf` 从源头解决。

### 2. DiOS Console nginx upstream 名称

`vendor/DiOS/frontend/nginx.conf` 中 proxy_pass 目标为 `backend`，但 compose 容器名是 `nanaos-backend`。需改为 `nanaos-backend`。

### 3. Docker 端口 10001 映射失败

**核心问题**。OpenIM `msggateway` 启动慢，WSL2 下 Docker 端口映射依赖实际监听状态，若容器启动时端口未 ready 则映射静默失败。表现为 `docker port openim-server` 不显示 10001，WebSocket 连不上。

**解决**：通过 but-you web 容器的 nginx 反向代理 WebSocket，绕开宿主机端口映射。

### 4. external 网络不存在

合并 compose 方式启动时 `openim_stack` external 网络不存在。改为普通 bridge 网络。

## 本地改动清单

| 文件 | 改动 | 原因 |
|------|------|------|
| `deploy/docker-compose.yml` | `openim_stack` 改为 bridge；web 加入 `openim` 网络 | 合并 compose 启动；WS 代理需要 |
| `web/Dockerfile` | 新增 `VITE_OPENIM_CHAT_URL` ARG；WS URL 改为 `ws://127.0.0.1:5173/ws` | WS 走 nginx 代理 |
| `web/nginx.conf` | 新增 `location = /ws` 代理 WebSocket | 绕开 WSL2 端口映射问题 |
| `vendor/DiOS/frontend/nginx.conf` | `backend` → `nanaos-backend` | 匹配 compose 容器名 |

以上改动已通过 `.git/info/exclude` 排除在版本控制之外。

## 启动命令

```bash
./scripts/init.sh
cd deploy
docker compose -f docker-compose.yml -f docker-compose.openim.yml up -d
```

## 登录

- 地址：http://localhost:5173
- 手机号：`13800000001`，密码：`test1234`
- 验证码（开发环境固定）：`666666`
