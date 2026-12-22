#!/bin/sh
# Downloads the authors' public data file from OSF, checks its sha256, and unpacks it into inputs/data/.
set -e
cd "$(dirname "$0")/.."
SHA=75c2928eca3781c2c99ff5eb6f62f1237f49436ed4cf56db63eb040f80447576
mkdir -p inputs/data
curl -sSfL -o inputs/data/personality-pairing-osf.zip https://osf.io/download/cyh46/
got=$(shasum -a 256 inputs/data/personality-pairing-osf.zip | cut -d' ' -f1)
if [ "$got" != "$SHA" ]; then echo "The file has changed: sha256 $got, expected $SHA" >&2; exit 1; fi
unzip -qoj inputs/data/personality-pairing-osf.zip '*.csv' -d inputs/data
echo "data ready in inputs/data"
