#!/usr/bin/env bash
set -euo pipefail

image=$1
version=$2
if [[ "$image" != ghcr.io/*/* || ! "$version" =~ ^[A-Za-z0-9_][A-Za-z0-9_.-]{0,127}$ || "$version" == latest ]]; then
    echo "::error::Invalid GHCR release reference: $image:$version"
    exit 1
fi

repository=${image#ghcr.io/}
if ! token=$(curl --fail --silent --show-error --max-time 30 \
    --user "${GITHUB_REPOSITORY_OWNER}:${GHCR_TOKEN}" --get \
    --data-urlencode 'service=ghcr.io' \
    --data-urlencode "scope=repository:$repository:pull,push" \
    https://ghcr.io/token | jq -er '.token | select(type == "string" and length > 0)'); then
    echo "::error::Could not authenticate to GHCR for $image"
    exit 1
fi
echo "::add-mask::$token"

status=$(curl --silent --show-error --max-time 30 --head --output /dev/null --write-out '%{http_code}' \
    --header "Authorization: Bearer $token" \
    --header 'Accept: application/vnd.oci.image.index.v1+json, application/vnd.oci.image.manifest.v1+json, application/vnd.docker.distribution.manifest.list.v2+json, application/vnd.docker.distribution.manifest.v2+json' \
    "https://ghcr.io/v2/$repository/manifests/$version")

case "$status" in
    404) exit 0 ;;
    200) echo "::error::Refusing to overwrite $image:$version" ;;
  *) echo "::error::Could not check $image:$version (GHCR HTTP $status)" ;;
esac

exit 1
