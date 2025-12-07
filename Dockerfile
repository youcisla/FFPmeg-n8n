FROM n8nio/n8n:latest

USER root

# Use HTTP instead of HTTPS for Alpine repos (avoids SSL issues),
# then install ffmpeg
RUN sed -i 's/https:\/\/dl-cdn.alpinelinux.org/http:\/\/dl-cdn.alpinelinux.org/g' /etc/apk/repositories \
    && apk update \
    && apk add --no-cache ffmpeg

# Back to the default user used by n8n image
USER node
