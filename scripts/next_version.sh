#!/usr/bin/env bash
set -euo pipefail

last_tag="$(git tag --list 'v[0-9]*.[0-9]*.[0-9]*' --sort=-v:refname | head -n 1 || true)"

if [[ -z "${last_tag}" ]]; then
  major=0
  minor=1
  patch=0
  next_tag="v${major}.${minor}.${patch}"
  should_release="true"
else
  version="${last_tag#v}"
  IFS='.' read -r major minor patch <<< "${version}"
  log="$(git log "${last_tag}..HEAD" --pretty=format:%s)"

  if [[ -z "${log}" ]]; then
    next_tag="${last_tag}"
    should_release="false"
  elif echo "${log}" | grep -Eq '^[a-z]+(\([^)]+\))?!:'; then
    major=$((major + 1))
    minor=0
    patch=0
    next_tag="v${major}.${minor}.${patch}"
    should_release="true"
  elif echo "${log}" | grep -Eq '^feat(\([^)]+\))?:'; then
    minor=$((minor + 1))
    patch=0
    next_tag="v${major}.${minor}.${patch}"
    should_release="true"
  elif echo "${log}" | grep -Eq '^fix(\([^)]+\))?:'; then
    patch=$((patch + 1))
    next_tag="v${major}.${minor}.${patch}"
    should_release="true"
  else
    next_tag="${last_tag}"
    should_release="false"
  fi
fi

echo "${next_tag}"

if [[ -n "${GITHUB_OUTPUT:-}" ]]; then
  {
    echo "next=${next_tag}"
    echo "should_release=${should_release}"
  } >> "${GITHUB_OUTPUT}"
fi
