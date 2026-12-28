FROM alpine:3.22

ARG BUILD_VERSION
ARG BUILD_ARCH

LABEL io.hass.version="${BUILD_VERSION}" io.hass.type="app" io.hass.arch="${BUILD_ARCH}"

RUN apk add --no-cache minidlna python3 su-exec \
    && { getent group minidlna >/dev/null || addgroup -S minidlna; } \
    && { id minidlna >/dev/null 2>&1 || adduser -S -D -H -G minidlna minidlna; }

COPY run.sh /run.sh
COPY generate_config.py /generate_config.py
RUN chmod 0755 /run.sh /generate_config.py

CMD ["/run.sh"]
