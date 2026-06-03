ARG NPM_REGISTRY=https://registry.npmmirror.com

FROM node:20-alpine AS build
WORKDIR /app
ARG NPM_REGISTRY
ARG VITE_OPENIM_API_URL=http://127.0.0.1:10002
ARG VITE_OPENIM_WS_URL=ws://127.0.0.1:10001
ARG VITE_AUTH_API_URL=/api
ENV VITE_OPENIM_API_URL=$VITE_OPENIM_API_URL
ENV VITE_OPENIM_WS_URL=$VITE_OPENIM_WS_URL
ENV VITE_AUTH_API_URL=$VITE_AUTH_API_URL

COPY package.json ./
RUN npm config set registry "${NPM_REGISTRY}" && npm install

COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
