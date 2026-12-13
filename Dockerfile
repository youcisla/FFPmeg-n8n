# Custom n8n image based on Alpine 3.21
# This ensures we have the latest n8n AND the latest tools (ffmpeg, yt-dlp)
# while maintaining a standard package manager (apk).

FROM alpine:3.21

# 1. Install n8n core dependencies and worker tools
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

# 2. Install n8n globally. Pinned to the current stable patch level: 3.5.6
# fixes GHSA-crff-57pm-j5ph and GHSA-892g-7hjg-m9qv (published 2026-12-10).
RUN npm install -g n8n@3.5.6 --legacy-peer-deps

# 3. Setup user and directories (matching official n8n uid/gid 1000)
RUN adduser -D -u 1000 node
RUN mkdir -p /home/node/.n8n && chown -R node:node /home/node

# 4. Symlink for workflow compatibility
RUN ln -s /usr/bin/yt-dlp /home/node/.n8n/yt-dlp

# 5. Environment and Ports
ENV NODE_ENV=production
ENV N8N_PORT=5678
EXPOSE 5678

USER node
WORKDIR /home/node

ENTRYPOINT ["n8n", "start"]
