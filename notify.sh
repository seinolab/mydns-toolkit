#!/bin/bash

URL="https://ipv4.mydns.jp/login.html"
AUTH=$(tr -d '\n' < /root/.mydns | base64)

RESULT=`curl -s -S -I -H "Authorization: Basic ${AUTH}" ${URL} 2>&1 | head -1`

case "${RESULT}" in
    HTTP/*\ 2??*) PRIORITY=notice ;;
    HTTP/*\ 3??*) PRIORITY=warning ;;
    HTTP/*\ 4??*) PRIORITY=err ;;
    HTTP/*\ 5??*) PRIORITY=err ;;
    curl:*)       PRIORITY=err ;;
    *)            PRIORITY=warning ;;
esac

logger -t MyDNS -p "daemon.${PRIORITY}" "${URL} - ${RESULT}"
