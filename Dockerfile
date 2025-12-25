# Custom n8n image based on Alpine 3.21
# This ensures we have the latest n8n AND the latest tools (ffmpeg, yt-dlp)
# while maintaining a standard package manager (apk).

FROM alpine:3.21

# 1. Bypass SSL interception for Alpine repos
RUN sed -i 's/https/http/' /etc/apk/repositories

# 2. Install n8n core dependencies and worker tools
RUN apk add --no-cache \
    nodejs \
    npm \
    python3 \
    ffmpeg \
    yt-dlp \
    git \
    graphicsmagick \
    ca-certificates \
    curl \
    tzdata \
    su-exec \
    fontconfig \
    ttf-dejavu

# 3. Install n8n globally (bypass SSL for intercepted networks)
RUN npm config set strict-ssl false
RUN npm install -g n8n@latest --legacy-peer-deps

# 4. Setup user and directories (matching official n8n uid/gid 1000)
RUN adduser -D -u 1000 node
RUN mkdir -p /home/node/.n8n && chown -R node:node /home/node

# 5. Symlink for workflow compatibility
RUN ln -s /usr/bin/yt-dlp /home/node/.n8n/yt-dlp

# 6. Environment and Ports
ENV NODE_ENV=production
ENV N8N_PORT=5678
ENV NODE_TLS_REJECT_UNAUTHORIZED=0
EXPOSE 5678

USER node
WORKDIR /home/node

ENTRYPOINT ["n8n", "start"]
