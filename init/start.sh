#!/usr/bin/env bash
# Copies the configuration and the sample pages into the wiki, then starts the image as usual.
set -e
mkdir -p /storage/conf /storage/data/pages
cp -r /init/conf/. /storage/conf/
cp -r /init/pages/. /storage/data/pages/
exec /dokuwiki-entrypoint.sh
