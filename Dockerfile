FROM n8n-ffmpeg

USER root

# Switch to HTTP repositories to bypass SSL interception issues during build
RUN sed -i 's/https/http/' /etc/apk/repositories

# Install dependencies using apk
RUN apk add --no-cache python3 ca-certificates curl wget

# Install yt-dlp to a global path
# Added --no-check-certificate to bypass build-time SSL interception if present
RUN wget --no-check-certificate -O /usr/local/bin/yt-dlp https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp \
    && chmod +x /usr/local/bin/yt-dlp

# Symlink to the path expected by the workflow
RUN mkdir -p /home/node/.n8n && ln -s /usr/local/bin/yt-dlp /home/node/.n8n/yt-dlp

# Fix SSL issues for Node.js (Blotato/Upload media node)
ENV NODE_TLS_REJECT_UNAUTHORIZED=0

USER node
