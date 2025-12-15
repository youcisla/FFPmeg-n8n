FROM n8nio/n8n:latest

USER root

# Switch to HTTP repositories to bypass SSL interception issues during build (optional/legacy fix)
# RUN sed -i 's/https/http/' /etc/apk/repositories

# Install dependencies including ffmpeg
RUN apk add --no-cache python3 ca-certificates curl wget ffmpeg

# Install yt-dlp to a global path with SSL bypass
RUN wget --no-check-certificate -O /usr/local/bin/yt-dlp https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp \
    && chmod +x /usr/local/bin/yt-dlp

# Symlink to the path expected by the workflow
RUN mkdir -p /home/node/.n8n && ln -s /usr/local/bin/yt-dlp /home/node/.n8n/yt-dlp

# Fix SSL issues for Node.js (Blotato/Upload media node)
ENV NODE_TLS_REJECT_UNAUTHORIZED=0

USER node
